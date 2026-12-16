# Athekunal/ultrabert-jev-150m-softmax-yes

## Resumen

UltraBERT-JEV 150M (checkpoint `softmax-yes`) es un modelo de decisión de tipo encoder desarrollado por el usuario Athekunal, obtenido mediante ajuste fino completo de [UltraBERT-150M](https://huggingface.co/dmis-lab/UltraBERT-150M) de dmis-lab. Su tarea no es generar texto, sino leer un estado (uno o varios pasajes), una pregunta y una lista de opciones, y seleccionar una opción en un único pase hacia delante (*forward pass*). Cada opción se puntúa a partir de los logits del token máscara colocado delante de ella.

El modelo se entrena con una receta concreta: softmax sobre el logit del token `" yes"` de cada opción, sobre la mezcla de 13 conjuntos de datos Reason+Long del trabajo LLM-as-Jev (arXiv:2610.02076), con Nimble añadido, durante una época (batch 32, learning rate 1.5e-5). Con 189.960.960 parámetros en pesos, ocupa 0,8 GB en el repositorio y está pensado como alternativa ligera a los checkpoints de 380M de la misma familia, a costa de perder entre 8 y 10 puntos de precisión.

Es relevante porque representa un patrón de "System One" aplicado a modelos encoder: decisiones rápidas y deterministas sin decodificación autoregresiva, útiles cuando la latencia y el coste importan más que la capacidad generativa. Su licencia Apache 2.0 y su integración con `transformers` (clase UltraBERT incluida desde la versión 5.20.2) facilitan su evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT), con fine-tuning completo y una máscara por opción |
| Parametros totales | 189.960.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento (no se especifica el máximo de inferencia) |
| Tipos de cuantizacion | No disponible (el autor recomienda explícitamente cargar en fp32; bf16 degrada hasta 8 puntos en MuSiQue) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT de 150M de parámetros base, ajustado completamente (*full fine-tuning*) para una tarea de *multiple-choice* con formato de *fill-mask*. El prompt de entrenamiento introduce un token máscara delante de cada opción etiquetada como `[k]`, y la puntuación de la opción *k* se obtiene del logit del token `" yes"` en la posición de su máscara. La receta `softmax-yes` aplica una softmax sobre los logits `" yes"` de todas las opciones para obtener la distribución de decisión.

El entrenamiento se realizó durante una época con batch 32 y learning rate 1.5e-5 (elegido sobre el split de desarrollo) sobre la mezcla de 13 datasets Reason+Long del paper LLM-as-Jev, con Nimble añadido. No se menciona RLHF ni DPO; el ajuste es supervisado sobre datos de decisión. El autor advierte que los logits del token máscara son grandes (en torno a 200), por lo que la precisión numérica importa: bf16 cambia los resultados hasta 8 puntos en documentos largos (MuSiQue), y todas las cifras publicadas usan fp32.

## Capacidades

- Decisión sobre opciones múltiples en un único pase hacia delante, sin generación de texto.
- Puntuación de opciones mediante logits del token `" yes"` (receta `softmax-yes`).
- Manejo de estados compuestos por varios pasajes (por ejemplo, un contrato o un contexto más un conjunto de hechos), cada uno separado por una línea en blanco.
- Clasificación binaria (sí/no) y elección entre N opciones arbitrarias.
- Soporte de documentos largos hasta 10.240 tokens de entrada.
- Integración nativa con `transformers` (clase UltraBERT desde 5.20.2) y `torch` 2.9.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito; no genera justificaciones de su elección.

## Casos de uso

- **Verificación de contratos y cláusulas**: dado un contrato como `state` y una pregunta del tipo "¿existe cláusula de renovación automática?", el modelo elige entre opciones en un único pase, con hasta 10.240 tokens de contexto para incluir el documento completo.
- **QA extractivo sobre documentación técnica**: se pasa el fragmento relevante como estado y se ofrecen opciones de respuesta; la decisión es determinista y de baja latencia, adecuada para pipelines de búsqueda aumentada donde no hace falta texto libre.
- **Clasificación de intenciones en enrutado de consultas**: con una lista de intenciones predefinidas como opciones, el modelo decide en milisegundos a qué flujo enviar una petición, sin coste de decodificación.
- **Evaluación de hechos en pipelines de datos**: dado un contexto y una afirmación, se ofrecen opciones "Yes"/"No" para filtrar o etiquetar grandes volúmenes de texto con un modelo de 190M parámetros.
- **Selección de respuesta en sistemas de múltiple opción**: útil para benchmarks tipo MMLU o exámenes, donde el modelo puntúa directamente cada opción sin generar texto (aunque su precisión fuera de dominio es limitada, en torno al 50% en seis benchmarks externos).
- **Filtrado previo en sistemas de recomendación o moderación**: con opciones categóricas predefinidas, el modelo actúa como clasificador rápido en primera línea antes de invocar modelos generativos más caros.

## Benchmarks y rendimiento

| Conjunto | Precisión |
|---|---|
| Dev split (media sobre 13 datasets) | 62,4% |
| Test split (media sobre 13 datasets) | 61,4% |
| Media en seis benchmarks externos (BoolQ, MMLU, MMLU-Pro, ARC-Challenge, WinoGrande, SciQ) | 49,6% |
| JevBench v1.4.2.2 (231 ítems públicos) | 59,7% |

El autor indica que este checkpoint de 150M es entre 8 y 10 puntos menos preciso que los checkpoints de 380M de la misma familia en test split y benchmarks externos. No se han publicado resultados desglosados por benchmark en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: con 189.960.960 parámetros en fp32 (obligatorio según el autor), el peso ocupa aproximadamente 760 MB; sumando activaciones y buffers para contexto de hasta 10.240 tokens, se estima un uso de 2-4 GB de VRAM.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM es suficiente; cabe holgadamente en RTX 3060, RTX 4070, RTX 4090, A100 y H100.
- **Consumer GPU**: sí, cabe en GPUs de gama media y baja con 4 GB o más.
- **Opciones de despliegue**: `transformers` 5.20.2 con `torch` 2.9 (clase UltraBERT nativa); no se debe usar `trust_remote_code=True` porque el código remoto del repo base nombra los pesos de forma distinta. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada; al ser un encoder de 190M en un único pase, se espera latencia baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (test split) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ultrabert-jev-150m-softmax-yes (este) | 189,96M | 10.240 tokens en entrenamiento | 61,4% | Apache 2.0 | Hugging Face |
| ultrabert-jev-380m-softmax-yesno | No disponible | No disponible | ~8-10 puntos superior | Apache 2.0 | Hugging Face |
| UltraBERT-150M (base) | 150M (aprox.) | No disponible | No aplica (no es modelo de decisión) | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de decisión de otros autores.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; fuera de la mezcla de entrenamiento la precisión cae a en torno al 50% en seis benchmarks externos (MMLU, BoolQ, etc.).
- Entradas limitadas a 10.240 tokens durante el entrenamiento; documentos más largos requerirán truncado o segmentación.
- El modelo no proporciona razones ni justificación de su elección, lo que dificulta la auditoría en producción.
- **Cargar siempre en fp32**: bf16 altera los resultados hasta 8 puntos en MuSiQue; no usar cuantización sin reevaluar.
- Usar el prompt exacto de entrenamiento (máscara delante de cada opción, tokens `" yes"` y `" no"`); un uso genérico de fill-mask no reproduce los resultados.
- No pasar `trust_remote_code=True`: el código remoto del repo base deja los pesos sin cargar.
- Riesgo de alucinación no aplica en el sentido generativo (no genera texto), pero sí puede elegir opciones incorrectas con alta confianza en dominios fuera de su distribución.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base UltraBERT-150M de dmis-lab, que no se detalla en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Athekunal/ultrabert-jev-150m-softmax-yes)
- [Paper UltraBERT-JEV (arXiv:2611.17867)](https://arxiv.org/abs/2611.17867v1)
- [Paper LLM-as-Jev (arXiv:2610.02076)](https://arxiv.org/abs/2610.02076)
- [Modelo base UltraBERT-150M](https://huggingface.co/dmis-lab/UltraBERT-150M)
- [Checkpoint hermano de 380M](https://huggingface.co/Athekunal/ultrabert-jev-380m-softmax-yesno)
- [Checkpoint sigmoid-norm](https://huggingface.co/Athekunal/ultrabert-jev-150m-sigmoid-norm)
- [Checkpoint sqrt-softplus](https://huggingface.co/Athekunal/ultrabert-jev-150m-sqrt-softplus)
