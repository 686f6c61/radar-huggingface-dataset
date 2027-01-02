# deshihito/gemma-4-2B-A4B-Nutoy

## Resumen
`deshihito/gemma-4-2B-A4B-Nutoy` es un checkpoint derivado de `google/gemma-4-26B-A4B-it`, publicado por el usuario deshihito en Hugging Face. Se trata de un checkpoint de inferencia del formato Nutoy, una capa de codificación y redistribución de pesos que reduce los parámetros residentes a 2,41B manteniendo 3,84B parámetros activos. Es un MoE (Mezcla de Expertos) con arquitectura `gemma4_text` y licencia `gemma`.

Según la model card del autor, el modelo se carga mediante un script propio (`nutoy`) que combina un `model.safetensors` principal con ficheros auxiliares de solo lectura (`operators.pages` y `basis.safetensors`). La motivación es poder ejecutar el modelo base de 26B/4B activos en entornos con menos memoria residente. La fecha de creación es 1 de enero de 2027 y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_text` (MoE), derivada de `google/gemma-4-26B-A4B-it` |
| Parametros totales | ~2,41B residentes (metadatos Hub: 2.414.264.380) |
| Parametros activos | ~3,84B (no disponibles cuantizados en el Hub; dato de la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat16` y `nibble12_atom32` (codificación Nutoy) |
| Idiomas soportados | No disponible |
| Licencia | `gemma` (Gemma Terms of Use) |
| Formato de pesos | safetensors + `operators.pages` + `basis.safetensors` (formato Nutoy) |

Repo: 39,2 GB. Tamaño total de pesos: 2.414.264.380 parámetros. Librería: transformers. Pipeline: text-generation.

## Arquitectura y entrenamiento
El modelo es un fine-tune del modelo base `google/gemma-4-26B-A4B-it`, que a su vez es un MoE con 26B parámetros totales y ~4B activos (de ahí la nomenclatura "26B-A4B"). La arquitectura concreta es `gemma4_text`, es decir, un transformer decoder de la familia Gemma 4 con mezcla de expertos.

El checkpoint de deshihito no reentrena el modelo, sino que aplica una transformación Nutoy para reducir los parámetros residentes de 2,41B en `bfloat16` con codificación `lossless gauge-sorted nibble12_atom32`. El proceso de entrenamiento del base original no está detallado en la información proporcionada; no hay datos públicos sobre número de tokens, composición del dataset ni si hubo RLHF/DPO. El modelo base sí soporta modo conversacional (`...-it`), pero no se detalla el post-entrenamiento.

La innovación técnica destacable es el formato Nutoy: una capa de carga y descompresión que almacena la mayoría de los pesos del modelo en un "basis" y páginas de operadores, mientras que el `model.safetensors` principal contiene el residuo o los tensores residentes. Esto permite cargar un MoE grande con menos memoria de pesos en VRAM, aunque a costa de requerir el runtime `nutoy` de terceros.

## Capacidades
- Generación de texto conversacional (heredado del base `-it`).
- Razonamiento en modo MoE con 3,84B parámetros activos por token (dato de la model card).
- Soporte de `pipeline_tag: text-generation` y carga vía `transformers` + `AutoTokenizer`.
- Formato compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidad de ejecutarse con cuantización efectiva en `bfloat16`.
- Capacidades de idioma: no disponibles en los metadatos.

No consta en la información disponible soporte explícito de tool calling, agentes, visión, audio ni modo "thinking". Si el base `gemma-4-26B-A4B-it` los soporta, el derivado los heredaría funcionalmente, pero no hay confirmación en el repo.

## Casos de uso
- Despliegue en GPU de gama media: al reducir los parámetros residentes a 2,41B, el modelo puede cargarse en una RTX 3090/4090 de 24 GB con `bfloat16` si el runtime `nutoy` soporta descarga dinámica de páginas; es el caso principal del repositorio.
- Prototipos de investigación sobre checkpointing de MoE: el formato Nutoy permite estudiar cómo afecta la codificación de pesos a la perplejidad y al rendimiento sin reentrenar, útil para reproducir el checkpoint.
- Evaluación comparativa de derivados de Gemma 4: sirve como caso de estudio de fine-tunes de terceros sobre un modelo base de Google, comparando el original 26B-A4B con la versión comprimida.
- Integración en pipelines con `transformers`: el código de carga es estándar (`AutoTokenizer` + `load_nutoy_model`) y puede integrarse en un servidor de inferencia local para tareas conversacionales.
- Base para fine-tuning ligero: con 2,41B residentes, el flujo de congelación de capas (LoRA/QLoRA) en `bfloat16` es viable en una única GPU de 24 GB.
- Benchmark interno de técnicas de compresión: permite medir la latencia añadida por la descompresión `nibble12_atom32` frente a un Gemma 4 estándar del mismo tamaño activo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: un checkpoint de 2,41B en `bfloat16` ocupa ~4,8 GB de pesos; con `operators.pages` y `basis.safetensors` el total residente es mayor (no disponible en detalle). El repo completo pesa 39,2 GB.
- GPU recomendadas: RTX 4090/3090 de 24 GB para inferencia local; A100/H100 si se necesita alto throughput.
- Cabe en GPU consumer (RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB) siempre que el runtime `nutoy` permita descarga dinámica; el tamaño total del repo de 39 GB es un freno de disco, no de VRAM.
- Opciones de despliegue: el lado `transformers` es estándar; el runtime `nutoy` no está integrado en vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `deshihito/gemma-4-2B-A4B-Nutoy` | 2,41B residentes / 3,84B activos | No disponible | `gemma` | Hugging Face (repo: 39,2 GB, 0 descargas) |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / ~4B activos | No disponible | `gemma` | Hugging Face (Google) |
| `google/gemma-4-2B-it` (si existe en la familia) | ~2B | No disponible | `gemma` | Hugging Face (Google) |

No hay datos de rendimiento comparativo disponibles; la única diferencia documentada es el formato de pesos y los parámetros residentes.

## Limitaciones y advertencias
- Licencia `gemma`: el uso comercial está permitido bajo los Gemma Terms of Use, pero hay restricciones y obligaciones de atribución; el repositorio exige cumplir también la Prohibited Use Policy.
- Es un derivado de terceros: no está auditado por Google; el uso en producción depende de la fiabilidad del runtime `nutoy` y de la reproduccion exacta de las operaciones.
- La model card no documenta idiomas, contexto ni métricas, lo cual impide validar calidad frente al base.
- Repo de 39,2 GB con 0 descargas: no hay evidencia empírica de usuarios ni de estabilidad del formato.
- Riesgo de alucinación: heredado del base, no evaluado en el checkpoint derivado.
- No se especifica si `load_nutoy_model` es compatible con cuantización de 4/8 bits estándar o solo con `bfloat16` y `nibble12_atom32`.
- Recalca la dependencia de un package `nutoy` no listado en PyPI en la información proporcionada; conviene verificar su origen antes de instalar en producción.

## Enlaces
- Repo Hugging Face: https://huggingface.co/deshihito/gemma-4-2B-A4B-Nutoy
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Perfil del autor: https://huggingface.co/deshihito
