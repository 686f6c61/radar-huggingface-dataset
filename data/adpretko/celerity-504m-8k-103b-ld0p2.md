# adpretko/celerity-504m-8k-103b-ld0p2

## Resumen

Celerity 504M 8K es un modelo de lenguaje de arquitectura "celerity" (código personalizado, no estándar en `transformers`), desarrollado por el usuario adpretko, con 504 millones de parámetros y una ventana de contexto de 8192 tokens. Según la model card, el modelo fue entrenado sobre un conjunto de datos de 103 000 millones de tokens ("corrected 103B dataset") con una configuración experimental identificada como `cp_504_msl8k_103b/ld_0.2_cbcore2.6.0`, donde LD 0.2 corresponde a un parámetro de aprendizaje/regularización y "ILD" a probabilidades máximas de dropout.

El checkpoint final es `checkpoint_18608.mdl`, convertido a `bfloat16` para inferencia mediante una revisión concreta del conversor (`0e3d5d375695293479df9d2a3717f05f71a345b4`). El repositorio pesa 1,0 GB y requiere `trust_remote_code=True` para cargarse, así que la arquitectura exacta depende del módulo de código incluido.

Es relevante ahora porque representa un experimento reproducible de un modelo de ~500M entrenado con un presupuesto de tokens de 103B (EF ~200x parámetros) a contexto de 8K, publicando el checkpoint y la procedencia. No obstante, no existen datos públicos sobre su rendimiento ni sobre su licencia, y el modelo es muy reciente (publicado el 30 de diciembre de 2026) con 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Celerity (trainer/arquitectura personalizada con `custom_code`, `cbcore2.6.0`; detalles internos no disponibles) |
| Parametros totales | 504M (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (MSL 8K) |
| Tipos de cuantizacion | únicamente pesos convertidos a `bfloat16`; no se publican versiones cuantizadas (GGUF/INT8/INT4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Pytorch (`pytorch`, `trust_remote_code=True`); checkpoint `checkpoint_18608.mdl`; no se distribuye en GGUF ni safetensors diferenciado |
| Tamano del repositorio | 1,0 GB |
| Revision del conversor | `0e3d5d375695293479df9d2a3717f05f71a345b4` |
| Procedencia | `training_provenance.json` incluido en el repo |

## Arquitectura y entrenamiento

La arquitectura interna no está documentada en la información disponible más allá de la etiqueta `celerity`, `custom_code` y el identificador de configuración `cbcore2.6.0`. Requiere ejecución con código remoto, por lo que la clase de modelo y los componentes (atención, capas de salida, embeddings) sólo pueden inferirse leyendo el módulo que acompaña a los pesos en el repositorio. El nombre del experimento sugiere un contexto máximo de servicio de 8K (`msl8k`) y un tamaño base de 504M.

El entrenamiento se realizó sobre un dataset "corrected 103B" de 103 000 millones de tokens, con el parámetro `ld_0.2` indicado por el autor; la model card añade que los valores ILD representan probabilidades máximas de dropout. No se documentan la composición del dataset, ni la fase de alineación (RLHF, DPO, instrucción), ni métodos de decodificación especulativa o attention lineal. El checkpoint publicado corresponde al paso 18608, que se ha convertido a `bfloat16` para inferencia y requiere llamar a `model.eval()`. Los detalles de entrenamiento remiten al archivo `training_provenance.json`.

## Capacidades

- Generación de texto autoregresiva con contexto de 8192 tokens.
- Razonamiento, código y matemáticas: capacidades no verificadas empíricamente; no hay datos ni benchmarks publicados.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Carga con `trust_remote_code=True` y ejecución en inferencia con `model.eval()`.

## Casos de uso

- Investigación de dinámica de escalado a ~500M parámetros: el modelo permite replicar experimentos de presupuesto de tokens de 103B (EF ~200x) y comparar la curva de pérdida con configuraciones equivalentes, ya que se publica el checkpoint y los metadatos de procedencia.
- Generación de texto en entornos de recursos muy limitados: con 504M de parámetros en `bfloat16` ocupa ~1 GB, lo que permite prototipado en una sola GPU de gama media o incluso en CPU con conversión a `float32` (~2 GB).
- Completado y redacción de textos cortos con contexto medio (hasta 8K tokens): adecuado para tareas de resumen o continuación de documentos de varias páginas en entornos de desarrollo, no tanto para producción crítica.
- Base para fine-tuning de dominio: el tamaño reducido con el que se distribuye facilita adaptar pesos por LoRA en una GPU consumer con VRAM de 16-24 GB.
- Evaluación de harness y tokenizadores personalizados: útil como banco de pruebas para pipelines de inferencia que soporten `custom_code`, e.g., scripts de PyTorch custom y wrappers de servicio.
- Documentación de reproducibilidad y trazabilidad: el repositorio incluye `training_provenance.json` y la revisión exacta del conversor, por lo que se puede auditar el proceso de conversión a `bfloat16` como caso de estudio en ingeniería de checkpoints.
- Generación de datos sintéticos en investigación académica: si se confirma que el entrenamiento es limpio y reproducible, sirve como base para crear datasets de dominio en pruebas controladas.
- Prototipado de asistentes conversacionales de baja latencia: con ~1 GB de memoria los tiempos de arranque son bajos y puede servir para iterar sobre prompts y formatos antes de subir a un modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: ~1 GB para el checkpoint en `bfloat16` (504M x 2 bytes), más memoria para el grafo de atención y KV cache a 8K de contexto; se puede asumir un rango de trabajo de ~2-4 GB depende de la implementación.
- GPU recomendadas: cualquier GPU consumer moderna con >=4 GB de VRAM (GTX 1660, RTX 3060, RTX 4090) suficiente; para entrenamiento o fine-tuning completo, A100/H100 o RTX 4090 por comodidad.
- Cabe en GPU consumer: sí, en GPUs con 4-8 GB de VRAM (RTX 3050/3060, RTX 4060 Ti) tras cargar en `bfloat16`.
- Opciones de despliegue: no están soportadas oficialmente vLLM, TGI ni llama.cpp, ya que el modelo usa `custom_code` y no publica pesos en GGUF. Ejecución vía PyTorch con `transformers` y `trust_remote_code=True`, o mediante servidor personalizado.
- Latencia y throughput estimados: no disponibles; con 504M y contexto 8K, se espera un throughput bajo-medio en GPU consumer, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (este modelo) | 504M | 8 192 | no disponible | Hugging Face, `custom_code`, 0 descargas |
| Qwen2.5-0.5B | ~500M | 32 768 | Apache 2.0 | ampliamente disponible, transformers |
| Gemma-2-2B | ~2B | 8 192 | Gemma Terms | ampliamente disponible, transformers |
| SmolLM2-360M | 360M | 8 192 | Apache 2.0 | ampliamente disponible, transformers y cuantizaciones |

La comparación de rendimiento no está disponible para este modelo. A favor de Celerity están el tamaño reducido y la publicación del checkpoint y de la procedencia; en contra, la ausencia de licencia declarada, de cuantizaciones y de soporte en frameworks estándar. Los modelos de la misma familia (~500M) como Qwen2.5-0.5B o SmolLM2-360M ofrecen licencias permisivas y ecosistemas consolidados, lo que hace de Celerity principalmente una opción de investigación.

## Limitaciones y advertencias

- No se ha declarado licencia; a efectos prácticos no se puede asumir uso comercial sin aclaración del autor.
- El modelo depende de `trust_remote_code=True`, por lo que cargarlo ejecuta código arbitrario del repositorio; requiere revisión del módulo antes de ejecutarlo en entornos de producción.
- No hay benchmarks, evaluaciones de seguridad ni análisis de sesgos publicados.
- Riesgo de alucinación desconocido; en un modelo de este tamaño y sin fase de alineación documentada, es esperable una tendencia alta a generar contenido plausible pero incorrecto.
- Idiomas soportados no disponibles; la calidad multilingüe compuesto del dataset no se documenta.
- La ventana de contexto efectiva puede ser menor que 8192 tokens; no hay pruebas publicadas de degradación.
- El checkpoint `checkpoint_18608.mdl` debe cargarse con la revisión del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`; incompatibilidades con versiones futuras del código son posibles.
- No se publican versiones cuantizadas (GGUF, INT4/INT8), lo que limita el despliegue en CPU o en frameworks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ld0p2
- Repositorio (archivos adicionales): `training_provenance.json` y módulo de código remoto dentro del mismo repositorio de Hugging Face.
- Papers, blogs, repos y demos: no disponibles en la información proporcionada.
