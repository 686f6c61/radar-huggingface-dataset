# ecogpt/humanizer-mini-27b-FP8

## Resumen

EcoHuman Mini 27B (FP8 Dynamic) es un modelo denso de 27.356.728.560 parámetros derivado de Qwen/Qwen3.5-27B y destilado a partir de EcoHuman-1 (122,6B, repositorio ecogpt/humanizer-v195b). Lo desarrolla Karsten Palmer (@karsten-ml) para EcoGPT y está orientado a una tarea muy concreta: reescribir borradores generados por IA para que suenen a escritura humana, preservando hechos, cifras, fechas, citas y estructura.

El modelo se distribuye en formato FP8 dinámico con safetensors y librería compressed-tensors, con pesos de ~31,9 GB en el repositorio. Utiliza una plantilla ChatML sin etiquetas think: la reescritura se emite en un único pase, lo que simplifica el despliegue en vLLM, llama.cpp, Ollama, LM Studio o MLX sin fases de razonamiento intermedias.

Su relevancia actual es que la destilación de un profesor de 122,6B a un alumno denso de 27B mejora las métricas publicadas del profesor en el conjunto de evaluación propio del autor (75,0 % de aprobación conjunta EcoSlop frente al 48,4 % del profesor) con una huella de memoria mucho menor, lo que permite ejecutarlo en GPUs de consumo de gama alta o en Macs Apple Silicon de 24–32 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), cuantización FP8 dinámica con compressed-tensors |
| Parámetros totales | 27.356.728.560 (~27,4B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue con vLLM; no se detalla el máximo nativo) |
| Tipos de cuantización | FP8 dinámico (este repositorio); variantes GGUF, MLX 4-bit y MLX 8-bit en la familia EcoHuman Mini |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | `other`, nombre `mrl` (ver LICENSE en el repositorio) |
| Formato de pesos | safetensors (compressed-tensors) |
| Modelo base | Qwen/Qwen3.5-27B; destilado de ecogpt/humanizer-v195b |
| Plantilla de chat | ChatML sin etiquetas think |
| Tamaño del repositorio | 31,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3.5 con cuantización FP8 dinámica aplicada mediante la librería compressed-tensors. El modelo es un alumno destilado: se parte de EcoHuman-1, un profesor de 122,6B (ecogpt/humanizer-v195b), y se transfiere su comportamiento de reescritura humanizadora sobre Qwen/Qwen3.5-27B. El autor también publica una variante FP8 del profesor, lo que permite comparar directamente profesor y alumno en igualdad de condiciones de precisión.

La plantilla incluida (`chat_template.jinja`) aplica de forma automática la instrucción de reescritura certificada, de modo que el usuario solo necesita pasar el borrador. El modelo no emplea modo de razonamiento: no genera etiquetas think y responde en un solo pase. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset de destilación ni si se usaron técnicas de RLHF o DPO; esa información es no disponible en la documentación proporcionada.

## Capacidades

- Reescritura de texto en un solo pase ("one-shot humanizer") manteniendo el idioma, la voz, el registro y el punto de vista del borrador original.
- Preservación explícita de estructura: párrafos, listas numeradas o con viñetas, encabezados de sección y de memorándum.
- Retención de entidades y datos literales: nombres propios, números, fechas, citas directas, URL, marcadores de posición, salvaguardas requeridas y matices condicionales (hedges).
- Control de longitud: mediana de ratio 0,887x respecto al original en la evaluación del autor.
- Conversación en plantilla ChatML, compatible con APIs de generación de texto estándar (vLLM, llama.cpp, Ollama, LM Studio, MLX).
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para inglés.
- Tool calling, function calling, visión, audio y agentes multietapa: no disponibles o no documentados.
- No incluye modo de razonamiento ni bloques de pensamiento explícitos.

## Casos de uso

- Reescritura de memorándums y correos internos: el modelo recibe el borrador en un único mensaje de usuario y devuelve una versión con voz más natural conservando fechas, cifras y encabezados, gracias a la instrucción embebida en la plantilla.
- Adaptación de ensayos y textos académicos de estudiantes: los números de retención (0,894) y de fidelidad mecánica (54,7 %) del conjunto de evaluación del autor indican que el modelo conserva citas y datos mientras reduce marcadores estilísticos típicos de IA.
- Explicaciones técnicas y documentación para desarrolladores: el modelo mantiene la estructura de listas y secciones, lo que resulta útil para reescribir guías o notas de versión sin romper el formato.
- Procesamiento por lotes en pipelines editoriales: con una ventana de 4096 tokens y decodificación sin razonamiento, la latencia por documento es predecible, y puede servirse con vLLM (`--max-model-len 4096 --enable-prefix-caching`) para reescribir lotes de borradores.
- Ejecución local en equipos Apple Silicon: las variantes MLX 4-bit (15,15 GB) y 8-bit (28,60 GB) permiten utilizarlo en Macs de 24–32 GB y 48–64 GB respectivamente mediante `mlx-lm`, útil para redacción offline sin enviar borradores a terceros.
- Evaluación de calidad de reescritura: el autor publica el detector `ecogpt/dualdet-v3-9b` como evaluador calibrado; un equipo puede emparejar generador y evaluador para medir la tasa de aprobación en sus propios documentos.
- Filtrado previo de contenido generado: antes de publicar textos redactados con asistencia de IA, el modelo puede usarse como etapa de normalización estilística con controles automáticos de retención de números y longitud.

## Benchmarks y rendimiento

Evaluación del autor sobre 64 borradores escritos por IA, estrictamente separados del conjunto de entrenamiento, en un solo pase (K=1). La puntuación la realiza `ecogpt/dualdet-v3-9b`, un evaluador calibrado declarado por el autor como sustituto de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones en vivo de APIs de terceros).

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecánica | Estricto (conjunto + mecánica) | Ratio de longitud (mediana) | Retención de números |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4 %) | 52/64 (81,2 %) | 31/64 (48,4 %) | 53,1 % | 20,3 % | 0,956x | 0,889 |
| EcoHuman Mini 27B (FP8 Dynamic) | 48/64 (75,0 %) | 59/64 (92,2 %) | 48/64 (75,0 %) | 54,7 % | 37,5 % | 0,887x | 0,894 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 31,9 GB, de modo que se requiere un dispositivo con al menos ~34–36 GB de memoria disponible para inferencia holgada.
- GPUs recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB. En GPUs de 40 GB cabe con margen reducido y contexto limitado a 4096 tokens.
- GPUs de consumo: no cabe en RTX 4090 (24 GB) en FP8; para 24 GB hay que recurrir a las variantes GGUF de la familia Mini 27B o a las variantes de 9B y 14B.
- Apple Silicon: MLX 4-bit (15,15 GB) para Macs de 24–32 GB; MLX 8-bit (28,60 GB) para Macs de 48–64 GB. El autor recomienda `mlx >= 0.33.0` y `mlx-lm >= 0.32.2` por la optimización de memoria de atención de ventana deslizante (21,3x) incluida en ml-explore/mlx#5214.
- Despliegue: vLLM (`vllm serve ecogpt/humanizer-mini-27b-FP8 --max-model-len 4096 --enable-prefix-caching`), llama.cpp, Ollama, LM Studio y MLX (`python -m mlx_lm generate`). La documentación no menciona TGI.
- Latencia y throughput: no disponibles para este repositorio. Como referencia del autor para un modelo distinto de la familia (EcoHuman Mini 9B MLX 4-bit), se cita 48,8 tok/s en M5 Pro con 5,5 GB de pico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|
| EcoHuman Mini 27B FP8 (este) | 27,4B densos | 4096 (usado en vLLM) | other (mrl) | HF: ecogpt/humanizer-mini-27b-FP8; variantes MLX/GGUF | Joint Pass 75,0 % en el conjunto EcoSlop del autor |
| EcoHuman-1 FP8 (profesor) | 122,6B | no disponible | other (mrl) | HF: ecogpt/humanizer-v195b | Joint Pass 48,4 %; Fidelidad mecánica 53,1 % |
| EcoHuman Mini 14B | 14B | no disponible | other | HF: ecogpt/humanizer-mini-14b (+FP8, GGUF, MLX) | no disponible |
| EcoHuman Mini 9B | ~9B | no disponible | other | HF: ecogpt/humanizer-mini-9b (+FP8, GGUF, MLX) | 48,8 tok/s en M5 Pro (variante MLX 4-bit) |

No hay modelos de terceros comparables documentados en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado y etiquetado solo para inglés, por lo que su comportamiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación: aunque el autor reporta retención de números de 0,894 y fidelidad mecánica de 54,7 %, casi la mitad de las salidas no cumplen las comprobaciones automáticas, por lo que se recomienda verificación humana en textos con datos sensibles.
- Idiomas: no disponible para idiomas distintos del inglés a efectos prácticos.
- Contexto: la configuración de vLLM del autor usa 4096 tokens; documentos largos deben fragmentarse.
- Licencia `other` con nombre `mrl`: las condiciones específicas del archivo LICENSE no se detallan en la información proporcionada; hay que consultar el repositorio antes de cualquier uso comercial.
- Evaluación: las métricas provienen de un detector propio del autor (`ecogpt/dualdet-v3-9b`) declarado como sustituto calibrado de detectores comerciales, no de puntuaciones en vivo de GPTZero o Pangram. No hay validación independiente publicada.
- El nombre "humanizer" puede implicar usos para evadir la detección de contenido generado por IA; el usuario debe valorar requisitos de divulgación, políticas institucionales y obligaciones legales antes de aplicarlo.
- El resultado de este modelo "supera" al profesor en el conjunto del autor puede reflejar sesgo del conjunto o del evaluador; conviene validar en un corpus propio.
- No hay evidencia de soporte para tool calling, agentes, visión o audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-27b-FP8
- Profesor EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Evaluador EcoSlop DualDet v3 9B: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variantes MLX del 27B: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit · https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b · https://huggingface.co/ecogpt/humanizer-mini-9b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Familia Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b · https://huggingface.co/ecogpt/humanizer-mini-14b-FP8 · https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF · https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- PR de MLX sobre atención de ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- Perfil del autor: https://huggingface.co/karsten-ml
- Sitio de EcoGPT: https://ecogpt.com/
- Versión francesa del sitio: https://ecogpt.com/fr
