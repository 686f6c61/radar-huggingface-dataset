# Athekunal/ultrabert-jev-380m-sigmoid-norm

## Resumen

UltraBERT-JEV 380M sigmoid-norm es un checkpoint de decisión derivado de UltraBERT-380M (dmis-lab), un encoder tipo BERT que el autor, Athekunal, ha afinado por completo para elegir una opción entre una lista sin generar texto. El modelo lee un estado (uno o varios pasajes), una pregunta y un conjunto de opciones, y en un único forward pass puntúa cada opción mediante la logits de un token de máscara colocado delante de cada una.

La receta de puntuación combina la diferencia entre los logits de los tokens `" yes"` y `" no"`, aplica una sigmoide a cada puntuación y normaliza dividiendo por la suma sobre todas las opciones. Se entrenó durante una época con batch 32 y learning rate 1e-5 sobre la mezcla Reason+Long de 13 datasets del trabajo LLM-as-Jev (arXiv:2610.02076), con el dataset Nimble añadido.

Su relevancia actual radica en que sustituye a un LLM generativo por un encoder de 430 millones de parámetros en tareas de clasificación/decisión multiopción (evaluación de contratos, razonamiento sobre múltiples saltos, verificación de hechos), lo que reduce drásticamente la latencia y el coste de inferencia. Se publica junto a otros tres checkpoints con la misma base y datos pero distinta función de pérdida, además de una cabeza de evidencia opcional en `evidence_head/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT, clase personalizada en transformers) |
| Parametros totales | 429.966.336 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 y fp16 validados; bf16 cambia algunas decisiones (precisión global dentro de 0,4 puntos) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | dmis-lab/UltraBERT-380M |
| Pipeline | fill-mask (uso real como modelo de decisión multi-choice) |
| Tamano del repo | 3.4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder de UltraBERT-380M de dmis-lab, etiquetada como `ultrabert` en `transformers`. Sobre esa base se realiza un fine-tuning completo con un token de máscara insertado delante de cada opción en el prompt; la puntuación de la opción k se obtiene de las logits del token de máscara correspondiente, evaluando los tokens especiales `" yes"` y `" no"`. La pérdida empleada es la sigmoide de cada puntuación dividida por la suma de todas las opciones (de ahí el sufijo `sigmoid-norm`).

El entrenamiento se hizo durante una época con batch 32 y learning rate 1e-5 sobre la mezcla Reason+Long de 13 datasets del trabajo LLM-as-Jev (arXiv:2610.02076) más Nimble. El learning rate se seleccionó en la partición de desarrollo entre {0,5; 1; 1,5; 2; 3}×10⁻⁵ (media de dos semillas), y después se entrenaron cinco semillas nuevas, de las que se publica la de mayor precisión en dev. El autor advierte que con learning rates ≥ 2×10⁻⁵ algunas semillas saturan las sigmoides de todas las opciones y el gradiente colapsa a cero en 15 pasos.

## Capacidades

- Decisión multopción en un único forward pass: recibe un estado (lista de pasajes), una pregunta y una lista de opciones, y devuelve la opción con mayor puntuación.
- Puntuación de opciones individuales basada en los logits de los tokens `" yes"` y `" no"` en el token de máscara de cada opción.
- Razonamiento sobre múltiples saltos y verificación de hechos (entrenado en datasets del tipo MuSiQue, ProofWriter, Nimble).
- Evaluación de cláusulas de contratos (incluye datos de ContractNLI en la cabeza de evidencia).
- Cabeza de evidencia opcional (`evidence_head/`) que puntúa cada token del estado entre 0 y 1 por su probabilidad de formar parte de la evidencia anotada.
- No genera texto: es un clasificador de decisión puro.
- Solo inglés.
- No dispone de tool calling, capacidades multimodales ni modo de razonamiento explícito.

## Casos de uso

- **Revisión de contratos**: el modelo lee el texto de una cláusula como `state` y una pregunta de cumplimiento o implicación como `question`, y elige entre opciones ("entailed", "contradicted", "neutral"). La cabeza de evidencia permite señalar el fragmento del contrato que respalda la decisión para revisión humana.
- **Verificación de hechos sobre múltiples pasajes**: en pipelines de búsqueda aumentada, se pasan al modelo los pasajes recuperados como `state` y una pregunta con opciones "yes"/"no"; el classifier devuelve la respuesta sin generar texto, reduciendo latencia frente a un LLM.
- **Enrutado de intenciones en asistentes**: para clasificar la intención del usuario entre un número fijo de categorías, el modelo evalúa cada opción en un único forward pass y el sistema despacha la acción correspondiente.
- **Evaluación automática en pipelines de anotación**: en datasets de QA y razonamiento, el modelo permite generar decisiones por lotes sobre miles de ejemplos sin coste de generación, útil para pre-anotación y filtrado.
- **Razonamiento sobre múltiples saltos**: entrenado en MuSiQue y ProofWriter, puede usarse para seleccionar la respuesta correcta entre varias candidatas en preguntas descompuestas, eligiendo la opción con mayor puntuación sigmoide normalizada.
- **Selección de respuestas en sistemas de recomendación o triaje**: cuando las opciones son acciones o etiquetas concretas, el modelo puntúa cada una en función del contexto y permite usar la distribución normalizada como prior o como señal de confianza.

## Benchmarks y rendimiento

| Metrica | Este checkpoint | Media ± SD (5 semillas) |
|---|---|---|
| Accuracy dev (media de 13 datasets) | 73,8 % | 72,2 ± 1,1 % |
| Accuracy test (media de 13 datasets) | 72,7 % | 70,9 ± 1,4 % |
| Accuracy externo (6 benchmarks) | 59,2 % | 59,5 ± 0,8 % |

El autor recomienda reportar la media de cinco semillas en lugar del resultado de este checkpoint en test, ya que la selección de checkpoint se hizo con dev y el autor indica que no debe interpretarse la diferencia con el test como una mejora real.

## Requisitos de hardware

- VRAM estimada en fp32: alrededor de 1,7 GB de pesos (430 M parámetros × 4 bytes) más activaciones y buffer de batch, en torno a 3–4 GB para batch moderado.
- VRAM estimada en fp16: alrededor de 0,9 GB de pesos; el autor indica que fp16 coincide con fp32 en precisión.
- bf16 no recomendado: cambia decisiones puntuales (hasta 2 puntos en MuSiQue).
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090; también en CPU con cuantizaciones o ejecución directa en fp32.
- Despliegue compatible con `transformers` 5.20.2 y `torch` 2.9 (clase UltraBERT incluida); no usar `trust_remote_code=True` porque el código remoto del repo base no carga correctamente los pesos.
- Opciones adicionales de despliegue (vLLM, llama.cpp, Ollama, TGI) no aparecen documentadas en la información disponible; al ser un encoder tipo BERT, `transformers` y frameworks de inferencia de encoders (ONNX Runtime, TorchScript) son las vías habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 430 M | Encoder de decisión | No disponible | apache-2.0 | Este checkpoint; loss sigmoide normalizada |
| Athekunal/ultrabert-jev-380m-softmax-yes | No disponible | Encoder de decisión | No disponible | apache-2.0 | Misma base y datos, loss softmax, puntuación por logit `" yes"` |
| Athekunal/ultrabert-jev-380m-softmax-yesno | No disponible | Encoder de decisión | No disponible | apache-2.0 | Misma base y datos, loss softmax, puntuación `" yes"` − `" no"` |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | No disponible | Encoder de decisión | No disponible | apache-2.0 | Misma base y datos, loss raíz cuadrada de softplus normalizada |
| dmis-lab/UltraBERT-380M | ~380 M | Encoder base | No disponible | No disponible en la información | Modelo base antes del fine-tuning |

No se han encontrado en la información disponible comparativas con LLMs generativos del mismo tamaño; el trabajo LLM-as-Jev (arXiv:2610.02076) es la referencia principal para comprobar la aproximación "encoder como sustituto de LLM en decisiones".

## Limitaciones y advertencias

- El modelo solo funciona con el formato de prompt exacto incluido en la model card (uno con `State:`, otro con `Options:` y un token de máscara delante de cada opción); el uso plano de fill-mask no reproduce los resultados.
- Las puntuaciones dependen de los tokens `" yes"` y `" no"`; otros prompts no están soportados.
- Arquitectura limitada a inglés: no hay capacidades multilingües.
- Riesgo de alucinación reducido al no generar texto, pero la elección entre opciones puede ser errónea en casos ambiguos; el accuracy externo cae al 59,2 %.
- No es una explicación del razonamiento: la cabeza de evidencia predice la evidencia anotada, no el mecanismo interno de decisión, y su puntuación no está calibrada como probabilidad.
- Sensibilidad a learning rate: con valores ≥ 2×10⁻⁵ las semillas colapsan a precisión aleatoria; si se reentrena, mantener 1e-5 o menos.
- Requiere `transformers` ≥ 5.20.2 y `torch` ≥ 2.9; no usar `trust_remote_code=True`.
- El autor recomienda reportar la media de cinco semillas (70,9 % en test ± 1,4 %) y no el mejor resultado de este checkpoint (72,7 %), que puede estar sesgado por la selección en dev.
- Licencia apache-2.0 sin restricciones comerciales conocidas, pero revisar siempre los términos del modelo base dmis-lab/UltraBERT-380M.
- Contexto máximo no documentado: imposible planificar secuencias largas sin verificar experimentalmente dónde aparece el límite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite (usado para la cabeza de evidencia): https://arxiv.org/abs/2502.09604
- Checkpoint alternativo (softmax-yes): https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint alternativo (softmax-yesno): https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint alternativo (sqrt-softplus): https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
