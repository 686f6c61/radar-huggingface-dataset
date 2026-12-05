# Athekunal/ultrabert-jev-380m-sigmoid-norm

## Resumen

UltraBERT-jev-380m-sigmoid-norm es un modelo de decisión derivado de UltraBERT-380M (dmis-lab), ajustado por el usuario Athekunal. No genera texto: lee un estado (uno o varios pasajes de contexto), una pregunta y una lista de opciones, y selecciona una opción en una única pasada forward puntuando un token máscara colocado delante de cada opción. Es, por tanto, un clasificador de elección múltiple construido sobre un encoder, no un modelo generativo.

El modelo parte de la arquitectura UltraBERT-380M (encoder tipo transformer moderno del laboratorio dmis-lab) y se ajusta completamente con el denominado "recipe" JEV (LLM-as-Jev, arXiv:2610.02076), usando la mezcla Reason+Long de 13 conjuntos de datos más Nimble. La receta de puntuación es la diferencia de logits entre los tokens " yes" y " no" en cada máscara, normalizada mediante sigmoide dividida por la suma sobre opciones.

Su relevancia práctica radica en que ofrece un mecanismo de decisión y clasificación con contexto largo y coste de inferencia bajo (encoder de ~430 M de parámetros, una sola pasada), además de una cabeza auxiliar de evidencia que marca tokens del estado potencialmente relevantes para la opción elegida. Es útil para tareas de verificación, respuesta a preguntas de opción múltiple y selección de candidatos donde no se necesita generación libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT-380M), fine-tuning completo con token máscara por opción |
| Parametros totales | 429.966.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base UltraBERT-380M soporta documentos largos; se cita MuSiQue como caso de documento largo, pero no se especifica la ventana exacta) |
| Tipos de cuantizacion | no disponible (el autor recomienda y valida fp32; bf16 degrada hasta 8 puntos en MuSiQue) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB; incluye `evidence_head/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT-380M con fine-tuning completo. La innovación clave es el formato de prompt: se construye un texto con el estado (lista de pasajes separados por línea en blanco), la pregunta y una sección de opciones donde cada opción va precedida por el token máscara `[MASK]`. El modelo puntúa cada opción a partir de los logits del token máscara correspondiente, y la decisión es la opción con mayor puntuación.

La receta de puntuación de este checkpoint es sigmoide de la diferencia " yes" − " no", dividida por la suma sobre opciones. El entrenamiento se realizó durante una época, con batch de 32 y learning rate 1,5e-5, sobre la mezcla Reason+Long de 13 conjuntos de datos del trabajo LLM-as-Jev (arXiv:2610.02076), con Nimble añadido. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF/DPO (es un ajuste supervisado de clasificación). El autor advierte de que los logits del token máscara son grandes (en torno a 200) y que cargar los pesos en bf16 altera la precisión, por lo que recomienda fp32. También indica no usar `trust_remote_code=True`, ya que el código remoto del repo base nombra los pesos de forma distinta y quedarían sin cargar.

Además, el repo incluye una cabeza de evidencia (`evidence_head/`) entrenada sobre el encoder congelado: un MLP sobre la concatenación `[h_t ; h_k ; h_t * h_k]` (estado oculto del token t y el de la máscara de la opción k) que asigna a cada token del estado una puntuación de evidencia entre 0 y 1. Se entrenó con evidencia marcada por humanos (ContractNLI, MuSiQue, Nimble, ProofWriter) y etiquetas generadas seleccionadas con una recompensa adaptada de SelfCite (arXiv:2502.09604). El umbral de marcado está en `evidence_head/threshold.json`.

## Capacidades

- Clasificación de elección múltiple en una sola pasada forward, sin generación de texto.
- Respuesta a preguntas sobre un estado de contexto (pasajes, contratos, hechos) con opciones explícitas.
- Manejo de documentos largos (validado en MuSiQue) siempre que se use fp32.
- Puntuación de opciones: devuelve índices y puntuaciones `s_k` para cada opción.
- Cabeza de evidencia auxiliar: puntúa tokens del estado como candidatos a evidencia de la opción elegida.
- Solo inglés; no se declaran capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso generativo (no genera texto).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Verificación de hechos y preguntas de opción múltiple: dado un contexto documental y una pregunta con opciones, el modelo devuelve la opción más probable en una sola pasada, lo que permite procesar grandes volúmenes de preguntas con coste bajo.
- Clasificación de contratos y cláusulas: con ContractNLI en su entrenamiento de evidencia, puede usarse para decidir si un pasaje de contrato respalda o contradice una hipótesis, con la cabeza de evidencia señalando los tokens relevantes.
- Enrutamiento y selección de candidatos en pipelines: elegir entre respuestas, herramientas o etiquetas predefinidas sin invocar un modelo generativo, reduciendo latencia y coste.
- Anotación asistida y revisión de datasets: puntuar opciones y marcar evidencia para priorizar revisiones humanas en tareas de QA y razonamiento.
- Evaluación automática de respuestas: comparar una respuesta candidata contra opciones de referencia en benchmarks de razonamiento (ProofWriter, MuSiQue, Nimble) usando la puntuación `s_k`.
- Extracción de evidencia para auditoría: usar la cabeza de evidencia para localizar en el estado los fragmentos que sustentan la decisión, útil en revisión documental y compliance.
- Filtrado previo en sistemas RAG: decidir si un pasaje recuperado es relevante para una pregunta antes de pasarlo a un modelo generativo, ahorrando tokens y latencia.

## Benchmarks y rendimiento

| Conjunto | Precision media (13 datasets) |
|---|---|
| Dev split | 72,8% |
| Test split | 71,9% |

No se han publicado en la información disponible resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,7 GB de pesos más activaciones; cabe holgadamente en GPUs de consumo con 8 GB o más. El autor valida fp32, no bf16.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB (RTX 3060/4060 en adelante); para lotes grandes, A100 o H100.
- Cabe en GPU de consumo: sí, con fp32 y lotes moderados.
- Opciones de despliegue: `transformers` 5.20.2 con `torch` 2.9 (incluye la clase UltraBERT); no usar `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; al ser un encoder de una sola pasada, se espera latencia baja frente a modelos generativos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athekunal/ultrabert-jev-380m-sigmoid-norm | 429.966.336 | no disponible | Decisión de elección múltiple (encoder) | apache-2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yes | no disponible | no disponible | Decisión de elección múltiple (encoder) | apache-2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-softmax-yesno | no disponible | no disponible | Decisión de elección múltiple (encoder) | apache-2.0 | Hugging Face |
| Athekunal/ultrabert-jev-380m-sqrt-softplus | no disponible | no disponible | Decisión de elección múltiple (encoder) | apache-2.0 | Hugging Face |
| dmis-lab/UltraBERT-380M | no disponible | no disponible | Encoder base (fill-mask) | no disponible | Hugging Face |

Los cuatro checkpoints JEV comparten datos, ajustes y prompt, y difieren solo en la puntuación y la pérdida. No se dispone de comparaciones numéricas entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés; no se declaran otros idiomas.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso.
- Requiere usar exactamente el prompt de entrenamiento (máscara delante de cada opción y tokens " yes"/" no"); un uso genérico de fill-mask no reproduce los resultados.
- Debe cargarse en fp32: bf16 altera la precisión hasta 8 puntos en documentos largos (MuSiQue).
- No usar `trust_remote_code=True`: el código remoto del repo base nombra los pesos de forma distinta y quedarían sin cargar.
- La cabeza de evidencia no es una explicación del razonamiento del modelo ni una probabilidad calibrada; los tokens positivos se sobrerrepresentaron en entrenamiento.
- Riesgo de sesgos y alucinación en la selección de opciones no documentado en la información disponible; al ser un clasificador, el riesgo se manifiesta como elección incorrecta, no como texto inventado.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos de entrenamiento (13 datasets de Reason+Long, Nimble, ContractNLI, MuSiQue, ProofWriter), no detalladas.
- No hay datos publicados de latencia, throughput ni ventana de contexto exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Athekunal/ultrabert-jev-380m-sigmoid-norm
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Checkpoint softmax-yes: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yes
- Checkpoint softmax-yesno: https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno
- Checkpoint sqrt-softplus: https://huggingface.co/Athekunal/ultrabert-jev-380m-sqrt-softplus
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076
- Paper SelfCite: https://arxiv.org/abs/2502.09604
