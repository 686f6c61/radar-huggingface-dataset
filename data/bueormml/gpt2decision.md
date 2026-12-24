# BueormML/GPT2Decision

## Resumen

GPT-2Decision V2 (Bi-ModernGPT2-Medium) es un modelo de decisión y extracción de spans de aproximadamente 463,4 millones de parámetros desarrollado por BueormML. Se obtiene convirtiendo el modelo causal `BueormML/gpt2-medium-modern-distilled` en un encoder bidireccional de una sola pasada, lo que elimina la decodificación autorregresiva y reduce la latencia a decenas de milisegundos.

El modelo resuelve cuatro tareas en un único forward pass: selección entre opciones (`choice`), juicio binario (`noul`), puntuación ordinal (`score`) y localización de spans con offsets de caracteres (`locate`). Está entrenado sobre el split completo de `faizaltkl/decision-model-dataset` (unas 37,8 mil filas de 18 fuentes) y 10.000 muestras de SQuAD, con calibración posterior mediante temperature scaling (`T = 1.1`).

Su relevancia radica en que sustituye a un LLM generativo en tareas de clasificación y decisión con una arquitectura moderna (RoPE, RMSNorm, SwiGLU), calibración verificada (ECE de 0,0291) y coste de inferencia muy bajo, lo que lo hace apto para filtros de seguridad, enrutamiento y moderación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 medium modernizado bidireccional (24 capas, `n_embd=1024`, `n_head=16`, `head_dim=64`), RoPE con `theta=1.000.000`, RMSNorm, MLP SwiGLU con QuickGELU |
| Parametros totales | ~463,4 millones (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés y español |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 0,9 GB) |

## Arquitectura y entrenamiento

El backbone es `gpt2-medium-modern-distilled`, con 24 capas, dimensión de embedding 1024, 16 cabezas de atención de dimensión 64, RoPE con `theta = 1.000.000`, RMSNorm y un MLP gated `ModernSwiGLUMLP`; el vocabulario es el BPE de GPT-2 con 50.257 tokens. La conversión de causal a bidireccional se realiza cambiando la atención SDPA de `is_causal=True` a `is_causal=False` con una máscara booleana de padding `[B, 1, 1, T]` y padding a la derecha, de modo que las posiciones RoPE contiguas (`0..L-1`) se conservan. Se elimina la cabeza LM y se añaden: pooling híbrido (50% mean pooling enmascarado + 50% attention pooling aprendido con RMSNorm), una capa `nn.TransformerEncoderLayer` (`d_model=1024`, `nhead=8`, `norm_first=True`) para la atención cruzada entre opciones, una cabeza de decisión (`RMSNorm -> Dropout -> Linear(1024,512) -> GELU -> Dropout -> Linear(512,1)`) y una cabeza `locate` a nivel de token (`RMSNorm -> Dropout -> Linear(1024,2)`) que predice logits de inicio y fin.

El entrenamiento se ejecutó en 2× NVIDIA T4 con DDP (`torchrun --nproc_per_node=2`), AMP en FP16 con `GradScaler` y gradient checkpointing. Datos: split `train` completo de `faizaltkl/decision-model-dataset` (~37,8 mil filas de 18 fuentes: `typed_decisions`, `ag_news`, `arc`, `arc_easy`, `banking77`, `boolq`, `clinc150`, `commonsense_qa`, `mmlu`, `mnli`, `prompt_injections`, `snli`, `sst5`, `wanli` y `synth_*`) más 10.000 muestras de `rajpurkar/squad` para `locate`. Se usó layer-wise LR decay de 0,94 (`lr_backbone_top=3,5e-5`, `lr_head=2,5e-4`), sobremuestreo de `prompt_injections` (6×), `synth_*` (4×) y `typed_decisions` (2×), pérdidas híbridas (soft cross-entropy con `label_smoothing=0,03` para `choice`/`noul`; añadiendo `0,35 * SmoothL1` en `score`; `0,5 * (CE_start + CE_end)` en `locate`), 2 épocas y temperature scaling post-hoc (`T = 1,1`).

## Capacidades

- Generación de texto: no, es un encoder de decisión sin decodificación autorregresiva.
- Clasificación de texto con selección entre múltiples opciones (`choice`), con atención cruzada entre candidatos.
- Juicio binario verdadero/falso (`noul`) con probabilidades calibradas por temperatura.
- Puntuación ordinal (`score`, típicamente 0-4) con pérdida híbrida Soft-CE + SmoothL1 ordinal.
- Extracción extractiva de spans (`locate`) devolviendo offsets de caracteres (`start`, `end`), subcadena literal (`text`) y puntuación.
- Capacidad bilingüe inglés/español.
- Calibración de probabilidades (ECE de 0,0291 en 10 bins con `T=1,1`).
- Inferencia en una sola pasada, sin decodificación; pensada para despliegue de baja latencia.

## Casos de uso

- Detección de inyección de prompt: usar el modo `noul` como filtro previo al LLM; en la evaluación no vista alcanza 95,7% de precisión en `prompt_injections`, con latencia mediana de 26,9 ms en T4.
- Enrutamiento de intenciones en atención al cliente: `choice` sobre un conjunto cerrado de intenciones, con 94,5% en `banking77` y 93,5% en `clinc150` (evaluación con 5 opciones deterministas).
- Clasificación de noticias y contenidos: `choice` con 92,5% en `ag_news`, adecuado para pipelines de categorización masiva sin coste de generación.
- Moderación y cumplimiento normativo: `noul` como clasificador binario con probabilidades calibradas para umbrales ajustables en producción.
- Encuestas y análisis de sentimiento ordinal: `score` (0-4) con MAE de 0,4606, útil para convertir reseñas o feedback en escalas graduadas.
- Preguntas extractivas sobre documentos: `locate` devuelve offsets exactos de la respuesta; con 50,6% EM y 62,4% F1 en SQuAD val (n=500), sirve para resaltados y citas en interfaces de búsqueda.
- Validación de consistencia entre textos: `choice` en tareas de inferencia textual (SNLI 65,5%, MNLI 60,0%) como señal auxiliar en pipelines de control de calidad.
- Clasificación de tickets internos en dominios sintéticos (IT/HR, e-commerce, banking): 73,9%-85,2% en las fuentes `synth_*`, útil como primera línea de triaje.

## Benchmarks y rendimiento

Evaluado sobre el split `eval` no visto y decontaminado de `faizaltkl/decision-model-dataset` (4.923 ítems) y 500 muestras de `rajpurkar/squad` (`validation`):

| Métrica | Valor |
|---|---:|
| Exactitud micro de decisión | 66,99% |
| Exactitud macro de decisión (18 fuentes) | 67,67% |
| Exactitud `choice` | 63,0% |
| Exactitud `noul` (sí/no) | 78,0% |
| Exactitud `score` (0-4) / MAE | 65,1% / 0,4606 |
| ECE de calibración (10 bins, `T=1,1`) | 0,0291 |
| Latencia de decisión (mediana / media, T4 FP16) | 27,4 ms / 32,2 ms |
| `locate` (SQuAD val, n=500) EM / F1 | 50,6% / 62,4% (24,8 ms mediana) |

Desglose por fuente en evaluación no vista (selección):

| Fuente | Tipo(s) | n | Exactitud | Latencia mediana |
|---|---|---:|---:|---:|
| `prompt_injections` | noul | 116 | 95,7% | 26,9 ms |
| `banking77` | choice | 200 | 94,5% | 26,9 ms |
| `clinc150` | choice | 200 | 93,5% | 27,0 ms |
| `ag_news` | choice | 200 | 92,5% | 27,0 ms |
| `synth_customer_support` | choice, noul, score | 120 | 87,5% | 26,4 ms |
| `synth_banking` | choice, noul, score | 115 | 85,2% | 26,7 ms |
| `synth_it_hr` | choice, noul, score | 84 | 79,8% | 26,8 ms |
| `synth_ecommerce` | choice, noul, score | 88 | 73,9% | 26,5 ms |
| `typed_decisions` | choice, noul, score | 2.000 | 70,0% | 34,8 ms |
| `snli` | choice | 200 | 65,5% | 26,8 ms |
| `boolq` | noul | 200 | 62,5% | 26,6 ms |
| `mnli` | choice | 200 | 60,0% | 26,5 ms |
| `sst5` | score | 200 | 55,0% | 26,7 ms |
| `arc_easy` | choice | 200 | 51,0% | 26,8 ms |
| `commonsense_qa` | choice | 200 | 45,5% | 26,7 ms |
| `wanli` | choice | 200 | 44,5% | 26,7 ms |
| `arc` | choice | 200 | 32,0% | 26,8 ms |
| `mmlu` | choice | 200 | 29,5% | 27,5 ms |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 1 GB para los pesos (0,9 GB de repo) más activaciones y memoria del tokenizador; se recomiendan al menos 4 GB de VRAM en una GPU consumer.
- GPU recomendadas: cualquier GPU con soporte FP16 y entre 4 y 8 GB de VRAM (RTX 3060/4060 en adelante); para despliegue de alto rendimiento, T4, L4, A10G, A100 o H100. El propio autor midió 27,4 ms de latencia mediana en 2× NVIDIA T4.
- Cabe en GPU consumer: sí, en tarjetas de 4 GB o más con FP16 o FP32 (en FP32 los pesos ocupan cerca de 1,9 GB).
- Opciones de despliegue: PyTorch con la clase `GPT2DecisionModel` incluida en el repositorio; vLLM, llama.cpp, Ollama y TGI no están documentados ni soportados de forma nativa en la información disponible, ya que el modelo no es un LLM generativo.
- Latencia y throughput: mediana de 27,4 ms y media de 32,2 ms por decisión en T4 FP16 (24,8 ms mediana en `locate`); no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento relevante |
|---|---|---|---|---|---|
| GPT-2Decision V2 | ~463,4 M | No disponible | MIT | Encoder de decisión bidireccional en una pasada | Micro 66,99%; ECE 0,0291; 27,4 ms en T4 |
| GPT-2 medium (causal original) | ~355 M | 1024 tokens | MIT | LLM generativo autorregresivo | No disponible para estas tareas de decisión |
| Modelos encoder tipo BERT/RoBERTa | No disponible | No disponible | No disponible | Encoders bidireccionales de clasificación | No disponible en la información proporcionada |

No se dispone de benchmark comparativo directo contra modelos alternativos en la información facilitada; la comparación arriba se limita a parámetros y enfoque, sin cifras comparables verificadas.

## Limitaciones y advertencias

- Rendimiento bajo en tareas de razonamiento general y conocimiento: `mmlu` 29,5%, `arc` 32,0%, `commonsense_qa` 45,5% y `wanli` 44,5% en evaluación no vista; no es adecuado como sustituto de un LLM para preguntas abiertas.
- Solo maneja cuatro modalidades de decisión; no genera texto libre ni mantiene conversaciones multi-turno.
- Idiomas: solo inglés y español según la model card; el rendimiento en español no se desglosa en los benchmarks.
- La longitud máxima de entrada no está documentada en la model card; debe comprobarse antes de desplegar con textos largos.
- Riesgo de alucinación reducido al no ser generativo, pero persiste el riesgo de clasificaciones erróneas con confianza alta; la calibración (ECE 0,0291) mitiga, no elimina, este riesgo.
- Los resultados en tareas con más de 5 clases (`banking77`, `clinc150`) se midieron con 5 opciones deterministas (gold + distractores), lo que no equivale a una evaluación abierta sobre todas las clases.
- Sesgos: entrenado sobre datasets públicos (SNLI, MNLI, WANLI, AG News, SQuAD, MMLU, entre otros) y datos sintéticos; pueden heredarse sesgos de esas fuentes.
- Licencia MIT: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Número de descargas y likes en el Hub es 0 en el momento de la consulta: no hay evidencia pública de adopción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BueormML/GPT2Decision
- Backbone original: https://huggingface.co/BueormML/gpt2-medium-modern-distilled
- Dataset de decisiones: https://huggingface.co/datasets/faizaltkl/decision-model-dataset
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
