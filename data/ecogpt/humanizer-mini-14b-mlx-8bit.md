# ecogpt/humanizer-mini-14b-MLX-8bit

## Resumen

EcoHuman Mini 14B (MLX 8-bit) es un modelo de lenguaje denso de 14,8B parámetros derivado de Qwen3-14B mediante destilación *one-shot* del modelo profesor EcoHuman-1 (122,6B), desarrollado por Karsten Palmer para EcoGPT. Su propósito es específico: reescribir borradores de texto generados por IA para que suenen a escritura humana natural, preservando idioma, voz, registro y punto de vista del original. No es un asistente generalista, sino un "humanizador" especializado en tareas de reescritura.

El modelo se distribuye en formato MLX 8-bit (cuantización afín de 8 bits, 15,70 GB en disco) para ejecutarse nativamente en Apple Silicon vía `mlx-lm`. Emplea una plantilla ChatML no-thinking (sin etiquetas think), por lo que produce reescrituras directamente sin bloques de razonamiento intermedios. El `chat_template.jinja` integrado aplica automáticamente la instrucción de reescritura certificada, de modo que el usuario solo necesita pasar el borrador.

Su relevancia radica en ofrecer una alternativa local y de bajo coste computacional a modelos mucho más grandes para una tarea concreta (humanización de texto), con métricas de fidelidad mecánica superiores al profesor en el conjunto de evaluación publicado, aunque con menor tasa de aprobación en los detectores de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-14B) |
| Parámetros totales | 14,8B (según model card; tamaño de pesos: 15,70 GB) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (hereda la de Qwen3-14B, no confirmado en la información) |
| Tipos de cuantización | 8-bit affine (MLX); existen variantes 4-bit oficiales del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | MRL (licencia propia "other", enlace LICENSE en el repo) |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Modelo base | Qwen/Qwen3-14B; destilado de ecogpt/humanizer-v195b |
| Plantilla de chat | ChatML sin etiquetas think |
| Tamaño del repo | 15,7 GB |
| Descargas / likes | 100 / 1 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14,8B parámetros, y se obtiene por destilación *one-shot* del modelo profesor EcoHuman-1 (122,6B, también en el ecosistema ecogpt/humanizer-v195b). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación técnica principal es el ajuste para reescritura ("one-shot writing humanizer") con una plantilla no-thinking que evita los bloques de razonamiento. El paquete incluye un `chat_template.jinja` que inyecta la instrucción certificada de reescritura a partir de un único mensaje de usuario, manteniendo compatibilidad con prompts manuales que ya incluyan la instrucción explícita. Se recomienda actualizar `mlx >= 0.33.0` y `mlx-lm >= 0.32.2` para aprovechar kernels Metal recientes, incluida una reducción de memoria en attention de ventana deslizante citada como hasta 21,3x (PR `ml-explore/mlx#5214`), y el uso de caché KV cuantizada (`--kv-bits 8` o `4` con `--quantized-kv-start 0`) para documentos largos.

## Capacidades

- Reescritura de borradores de texto con el objetivo de hacerlos indistinguibles de escritura humana, preservando idioma, voz, registro y punto de vista.
- Mantenimiento de estructura y fidelidad mecánica: ratio de longitud (mediana 0,95x) y retención numérica (0,936 en la evaluación publicada).
- Generación en una sola pasada (*single-pass*, K=1) sin bloques think intermedios.
- Ejecución local nativa en Apple Silicon mediante `mlx-lm`, con servidor compatible con la API de OpenAI.
- Integración zero-boilerplate vía plantilla Jinja certificada; el usuario pasa solo el borrador.
- Compatibilidad con clientes como LM Studio (backend MLX), Open WebUI y Cursor mediante el servidor local.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües fuera del inglés.

## Casos de uso

- Humanización de correos y memos internos: el modelo reescribe borradores generados por IA (actas, comunicaciones internas) en una sola pasada, reduciendo marcas estilísticas típicas de IA sin alterar cifras ni fechas, gracias a su retención numérica de 0,936 y ratio de longitud de 0,95x.
- Edición de prosa académica para estudiantes: convierte explicaciones técnicas generadas por IA en texto natural para trabajos y ensayos, manteniendo la estructura de párrafos y el registro formal.
- Publicación de artículos de blog: integrado en un flujo editorial local, reescribe secciones AI-generadas antes de revisión humana; su ventana no-thinking reduce latencia y simplifica la integración frente a modelos con razonamiento explícito.
- Pipelines de contenido a escala: desplegado con `mlx-lm server` en un Mac de empresa, actuar como microservicio interno compatible con OpenAI para humanizar lotes de borradores sin enviar texto a servicios en la nube.
- Redacción de guiones o textos conversacionales: la plantilla certificada preserva voz y punto de vista, adecuado para adaptar textos de marketing o guiones generados previamente sin reescribirlos manualmente.
- Herramientas de escritura para profesionales (juristas, técnicos, docentes): plugin o cliente local (LM Studio, Open WebUI) que humaniza borradores antes de su envío, evitando dependencias de API externas y coste por token.
- Evaluación y estudio de detectores de IA: usado junto al detector `ecogpt/dualdet-v3-9b` para investigar la interacción entre humanización y detección, gracias a la evaluación reproducible publicada.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 64 borradores AI de un conjunto hold-out, en pasada única (K=1), puntuados con `ecogpt/dualdet-v3-9b` (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no APIs en vivo):

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecánica | Strict (Joint+Mech) | Ratio de longitud (mediana) | Retención numérica |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 14B (MLX 8-bit) | 24/64 (37,5%) | 44/64 (68,8%) | 24/64 (37,5%) | 75,0% | 28,1% | 0,95x | 0,936 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u equivalentes) para este modelo.

## Requisitos de hardware

- VRAM (memoria unificada) para 8-bit: pesos de 15,70 GB; recomendado 24-32 GB+ en Apple Silicon.
- Ejecución en Mac con 16 GB: no apto para esta variante 8-bit; existen `humanizer-mini-9b-MLX-4bit` (5,5 GB en pico, 48,8 tok/s en M5 Pro) y `14b-MLX-4bit` (aproximadamente 5,1-8,3 GB).
- Mac de 24-32 GB: adecuado para esta variante (o para `27b-MLX-4bit` con KV 4-bit).
- Mac de 36-48 GB: admite `27b-MLX-8bit` (28,6 GB); esta variante 8-bit también cabe con holgura.
- Mac de 64 GB: admite `humanizer-v195b-MLX-3bit` (53,7 GB) como alternativa superior.
- Opciones de despliegue: `mlx-lm` (CLI `generate` y servidor OpenAI-compatible), LM Studio (backend MLX), y según la model card también compatible con vLLM, `llama.cpp`, Ollama y LM Studio mediante plantilla ChatML sin think (la variante 8-bit aquí descrita es MLX nativa).
- Optimizaciones de memoria: `--kv-bits 8` o `4` con `--quantized-kv-start 0` reducen 2-4x la RAM del caché KV en documentos largos.
- Throughput: la model card cita 48,8 tok/s para el modelo 9B 4-bit en M5 Pro; no se ofrece throughput específico para esta variante 8-bit de 14B.
- Hardware no Apple (A100, H100, RTX 4090): no disponible como información específica para esta variante MLX; presumiblemente requiere conversión a otro formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Rendimiento (evaluación publicada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EcoHuman Mini 14B (MLX 8-bit) | 14,8B denso | 8-bit affine | No disponible | GZ5 37,5%; PG41 68,8%; Strict 28,1% | MRL | Este repo, 100 descargas |
| EcoHuman-1 (profesor) | 122,6B | FP8 | No disponible | GZ5 48,4%; PG41 81,2%; Strict 20,3% | MRL (ecosistema ecogpt) | HF: ecogpt/humanizer-v195b |
| EcoHuman Mini 14B (MLX 4-bit) | 14,8B denso | 4-bit | No disponible | No disponible | MRL | HF: humanizer-mini-14b-MLX-4bit |
| EcoHuman Mini 9B (MLX 4-bit) | 9B (según nombre) | 4-bit | No disponible | No disponible (48,8 tok/s en M5 Pro, 5,5 GB pico) | MRL | HF: humanizer-mini-9b-MLX-4bit |
| EcoHuman Mini 27B (MLX 8-bit) | 27B (según nombre) | 8-bit | No disponible | No disponible | MRL | HF: humanizer-mini-27b-MLX-8bit; 28,6 GB |

## Limitaciones y advertencias

- Tarea golf: está especializado en reescritura/humanización, no es un asistente generalista; su uso fuera de esa tarea es limitado.
- Idiomas: solo inglés (`en`); no se ofrece soporte multilingüe documentado.
- Contexto: no se especifica explícitamente en la información disponible (hereda el de Qwen3-14B, no confirmado).
- Rendimiento inferior al profesor en detección: pasa menos el detector (37,5% vs 48,4% en GZ5), aunque obtiene mejora en fidelidad mecánica y en "Strict".
- Los benchmarks son internos y basados en un sustituto calibrado (`dualdet-v3-9b`), no en APIs de terceros; los números no corresponden a puntuaciones en vivo de GPTZero/Pangram.
- Riesgo de alucinación y de alteración semántica inherente a la reescritura: aunque la retención numérica es del 93,6%, un 6,4% de números no se preserva en la evaluación.
- Licencia MRL: requiere revisar el archivo LICENSE del repo; no se confirma si permite uso comercial.
- Distribución limitada: 100 descargas y 1 like; poca validación externa.
- Dependencia de Apple Silicon: la variante MLX 8-bit no está orientada a GPUs NVIDIA; para vLLM/`llama.cpp`/Ollama se requiere conversión o variante distinta.
- Actualización recomendada del toolchain (`mlx >= 0.33.0`, `mlx-lm >= 0.32.2`); versiones anteriores pueden no aplicar las optimizaciones de memoria y rendimiento citadas.
- La recomendación de parámetros de decodificación (`temp 0.95, top-p 0.96, min-p 0.020`) es del autor; otros valores pueden degradar el resultado certificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Detector de referencia: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variante 9B 4-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Variante 14B 4-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Variante 27B 4-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Variante 27B 8-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Variante v195b 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Detector 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Detector 8-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- Repositorio de MLX: https://github.com/ml-explore/mlx
- PR de optimización de attention: https://github.com/ml-explore/mlx/pull/5214
- Sitio de EcoGPT: https://ecogpt.com/
- Perfil del autor en HF: https://huggingface.co/karsten-ml
- Licencia: LICENSE en el repositorio del modelo
