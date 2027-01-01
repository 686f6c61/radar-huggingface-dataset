# Athekunal/ultrabert-jev-380m-sqrt-softplus

## Resumen

UltraBERT-JEV 380M (sqrt-softplus) es un modelo de decisión basado en el encoder UltraBERT-380M de dmis-lab, desarrollado por el usuario Athekunal. En lugar de generar texto, lee un estado (uno o varios pasajes de contexto), una pregunta y una lista de opciones, y selecciona una opción en un único forward pass puntuando el logit del token de máscara situado delante de cada opción.

La variante sqrt-softplus se distingue por su receta de puntuación: la diferencia entre los logits de los tokens `" yes"` y `" no"` en cada máscara se transforma con una softplus de raíz cuadrada y se normaliza dividiendo por la suma sobre todas las opciones. Está entrenado sobre la mezcla Reason+Long de 13 datasets descrita en el paper de LLM-as-Jev, con Nimble añadido, durante una época con batch 32 y learning rate 2e-5.

El modelo es relevante ahora porque propone una alternativa de bajo coste y una sola pasada a los pipelines de razonamiento con LLM generativos: tareas de elección múltiple, verificación de contratos, clasificación de evidencia y decisiones cerradas en producción, con un encoder de 430 millones de parámetros de pesos completos y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (UltraBERT-380M, clase nativa `transformers`) |
| Parámetros totales | 429.966.336 (≈430 M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No se documentan cuantizaciones oficiales; la model card recomienda cargar los pesos en fp32 (fp16 equivalente; bf16 altera decisiones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 3,4 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT-380M completamente fine-tuned para una tarea de selección múltiple con máscaras. La entrada sigue un formato fijo: un bloque `State:` con uno o varios pasajes seguidos de línea en blanco, la pregunta, y una lista de opciones numeradas donde cada opción va precedida por un token de máscara. La opción *k* se puntúa a partir del logit del token `" yes"` menos el del token `" no"` en la posición de su máscara; esa diferencia se pasa por una softplus de raíz cuadrada y se normaliza dividiendo entre la suma de todas las opciones. La decisión es la opción con mayor puntuación.

El entrenamiento se hizo durante una sola época con batch 32 y learning rate 2e-5 sobre la mezcla Reason+Long de 13 datasets del paper LLM-as-Jev, ampliada con Nimble. El learning rate se eligió en dev entre {0,5, 1, 1,5, 2, 3}×1e-5, y después se entrenaron cinco semillas nuevas, seleccionando de ellas el checkpoint con mayor precisión de dev. El repositorio incluye además una `evidence_head` opcional: un MLP sobre `[h_t; h_k; h_t * h_k]` entrenado sobre el encoder congelado que asigna a cada token del estado una puntuación de evidencia entre 0 y 1 (no calibrada como probabilidad), en datos anotados por humanos (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas con una recompensa adaptada de SelfCite.

## Capacidades

- Selección múltiple y elección entre opciones discretas en un único forward pass, sin decodificación autoregresiva.
- Tareas de decisión sobre estado en formato de lista de pasajes (contratos, contexto y hechos) con pregunta cerrada.
- Respuestas binarias sí/no y de varias opciones mediante el formato de máscara por opción.
- Puntuación de evidencia a nivel de token gracias a la cabeza `evidence_head`, útil para localizar el fragmento del estado asociado a la opción elegida.
- `pipeline_tag` declarado como `fill-mask`; el modelo es compatible con endpoints.
- Multilingüe: no; solo inglés.
- No dispone de modo de razonamiento explícito, generación de texto libre, tool calling ni soporte de agentes. La model card no menciona etiquetas think.

## Casos de uso

- Verificación de cláusulas contractuales: dado un contrato como pasaje de estado, una pregunta cerrada y opciones (por ejemplo, "Yes"/"No" sobre si se cumple una condición) el modelo decide en una pasada; la cabeza de evidencia permite señalar la cláusula relevante.
- Enrutado de tickets y clasificación operativa: con el asunto y el cuerpo del ticket como estado y un conjunto fijo de categorías como opciones, se obtiene una etiqueta determinista y rápida, sin dependencia de generación libre.
- Evaluación de preguntas de comprensión lectora en pipelines de benchmark: reproduce el formato Reason+Long de 13 datasets con el prompt exacto documentado, útil como evaluador económico de sistemas RAG.
- Decisiones sí/no en agentes ligeros: como verificador de que un paso intermedio cumple un criterio (por ejemplo, "¿la respuesta satisface la pregunta?") en una arquitectura donde el LLM generativo produce y este encoder comprueba.
- Cribado de evidencia sobre documentos largos: dividiendo el contexto en pasajes y puntuando cada token con la `evidence_head`, se obtienen fragmentos candidatos a evidencia para revisión humana.
- Automatización de cuestionarios con opciones cerradas: formularios de evaluación, auditoría de cumplimiento o exámenes internos donde las respuestas ya existen como opciones y se requiere una decisión consistente y trazable.

## Benchmarks y rendimiento

Precisión media sobre los 13 datasets (recogida en la model card):

| Split | Este checkpoint | Media ± desviación típica en 5 semillas |
|---|---|---|
| Dev | 74,2 % | 73,0 ± 0,9 % |
| Test | 71,5 % | 71,5 ± 0,2 % |
| Externo (6 benchmarks) | 58,8 % | 58,8 ± 0,5 % |

La model card recomienda informar la media de las cinco semillas en lugar de la puntuación de test de este checkpoint, ya que este se eligió por su resultado de dev. No se publican resultados desglosados por benchmark ni comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- Los pesos suman aproximadamente 430 millones de parámetros; en fp32 ocupan unos 1,7 GB solo de pesos, más activaciones y el resto del repositorio (3,4 GB).
- En fp16 los pesos bajan a unos 0,9 GB; la model card verifica equivalencia con fp32 en la re-prueba, mientras que bf16 altera decisiones en casos límite (hasta 2 puntos en MuSiQue).
- Cabe ampliamente en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090 e incluso tarjetas de 4-6 GB en fp16, siempre que el estado no sea muy largo (la longitud de contexto no está documentada).
- GPU de centro de datos recomendadas para lotes grandes: A100, H100, L40S; el coste de inferencia por ejemplo es el de un único forward pass de un encoder de 380 M.
- Opciones de despliegue: `transformers` 5.20.2 con `torch` 2.9 (que incluye la clase UltraBERT), compatibilidad con endpoints de Hugging Face. La model card advierte de no pasar `trust_remote_code=True`, porque el código remoto del repo base deja los pesos sin cargar. No se documentan despliegues en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-sqrt-softplus | ≈430 M | No disponible | Decisión entre opciones con máscaras | Apache 2.0 | Mezcla Reason+Long + Nimble, 1 época |
| Athekunal/ultrabert-jev-380m-softmax-yes | ≈430 M | No disponible | Igual | Apache 2.0 | Puntuación con el logit de `" yes"` y softmax |
| Athekunal/ultrabert-jev-380m-softmax-yesno | ≈430 M | No disponible | Igual | Apache 2.0 | `" yes"` − `" no"` con softmax |
| Athekunal/ultrabert-jev-380m-sigmoid-norm | ≈430 M | No disponible | Igual | Apache 2.0 | `" yes"` − `" no"` con sigmoide normalizado |
| UltraBERT-380M (dmis-lab) | ≈380 M | No disponible | Encoder base | No disponible en la información | Modelo del que procede el fine-tuning |

Las cuatro variantes JE cv comparten datos, ajustes y prompt y solo cambian la puntuación y la pérdida; la model card no ofrece una comparación cuantitativa entre ellas.

## Limitaciones y advertencias

- Solo funciona con el prompt exacto documentado (una máscara delante de cada opción, tokens `" yes"` y `" no"`); un uso genérico de `fill-mask` no reproduce los resultados reportados.
- Solo inglés; el resto de idiomas no está soportado oficialmente.
- La precisión en el conjunto externo cae al 58,8 %, muy por debajo del rendimiento en dev (74,2 %) y test (71,5 %); conviene validar en datos propios antes de usarlo en producción.
- El checkpoint publicado fue el de mayor precisión de dev entre cinco semillas, por lo que su puntuación de test está sesgada al alza; la model card recomienda reportar la media de cinco semillas.
- Cargar en bf16 cambia decisiones en casos límite (hasta 2 puntos en MuSiQue); usar fp32 o fp16.
- No se documenta la longitud de contexto máxima, lo que dificulta dimensionar el tamaño del estado en producción.
- Riesgo de alucinación no aplica en el sentido generativo (no produce texto libre), pero sí puede elegir una opción incorrecta con alta confianza cuando la pregunta excede su capacidad de razonamiento.
- La `evidence_head` predice evidencia anotada, no explica el proceso de decisión del modelo, y sus puntuaciones no son probabilidades calibradas.
- Licencia Apache 2.0, permisiva para uso comercial; aun así, conviene revisar las condiciones del repositorio base de dmis-lab.
- No pasar `trust_remote_code=True`: el código remoto del repo base deja los pesos sin cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
- Variantes hermanas:
  - https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
  - https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
  - https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
