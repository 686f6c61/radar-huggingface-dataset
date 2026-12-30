# adpretko/celerity-504m-8k-103b-rd0p1

## Resumen

Celerity 504M 8K es un checkpoint de investigación de un modelo de lenguaje de 504 millones de parámetros desarrollado por el usuario adpretko, publicado en Hugging Face bajo el identificador `adpretko/celerity-504m-8k-103b-rd0p1`. Corresponde al experimento `cp_504_msl8k_103b/rd_0.1_cbcore2.6.0`, un entrenamiento registrado con 103B de tokens de dataset y con RD 0.1, según los datos de la model card.

El modelo se distribuye en bfloat16 para inferencia, requiere cargarse con `trust_remote_code=True` y hace uso de código personalizado (etiqueta `custom_code`), lo que implica que la arquitectura y el formateo de entrada dependen de scripts incluidos en el repositorio. Su ventana de contexto aparente es de 8K tokens, inferida del nombre del identificador, aunque no se documenta explícitamente en la model card.

Es relevante en la actualidad como pieza de investigación sobre entrenamiento a escala reducida con datasets de gran volumen: un modelo de 504M entrenado sobre 103B de tokens es un caso extremo de relación tokens/parámetros (más de 200 tokens por parámetro), útil para estudiar cómo escalan los modelos pequeños con datos masivos. El repositorio ocupa 1,0 GB y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer personalizado (`custom_code`, denominación interna "Celerity"); detalles de capas y atención no disponibles |
| Parámetros totales | 504M (según el identificador del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (inferida del identificador `-8k`; no confirmada en la model card) |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; no se ofrecen versiones GGUF ni cuantizadas de forma explícita) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint propietario `.mdl` (`checkpoint_18608.mdl`) convertido a bfloat16; código de carga propio, probablemente safetensors o pesos PyTorch dentro del repo (no confirmado) |

## Arquitectura y entrenamiento

La model card es mínima y no detalla la arquitectura: indica únicamente que se trata de un modelo "Celerity" con código personalizado (`cbcore2.6.0`, presumiblemente "Celerity Core 2.6.0") y que el entrenamiento corresponde al experimento `cp_504_msl8k_103b/rd_0.1_cbcore2.6.0`. El nombre sugiere una longitud máxima de secuencia de 8K (`msl8k`) y un volumen de dataset de 103B de tokens, aunque estos valores no se explican en el texto.

El proceso de entrenamiento documentado se limita a: uso de "RD 0.1" (probablemente *residual dropout* o *regularization dropout*) y valores ILD que, según el autor, denotan probabilidades máximas de dropout. No se menciona el uso de RLHF, DPO ni ajuste por instrucciones, ni la composición del dataset. El checkpoint final es `checkpoint_18608.mdl`, convertido a bfloat16 con la revisión del conversor `0e3d5d375695293479df9d2a3717f05f71a345b4`, y se recomienda consultar `training_provenance.json` para obtener detalles adicionales.

## Capacidades

- Generación de texto autoregresiva en modo inferencia (`model.eval()`).
- Ventana de contexto de hasta 8K tokens (según el identificador, no confirmado).
- Capacidades de razonamiento, código, matemáticas o visión: no documentadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Modos especiales (thinking, visión, audio): no documentados.
- Requiere `trust_remote_code=True`, por lo que la API de inferencia depende del código incluido en el repositorio.

## Casos de uso

- Investigación sobre leyes de escalado en modelos pequeños: el caso más claro de uso es reproducir o analizar el entrenamiento de un modelo de 504M sobre 103B de tokens para estudiar la relación entre volumen de datos y calidad en modelos de baja capacidad.
- Experimentación académica con arquitecturas personalizadas: el código `cbcore2.6.0` y el conversor de checkpoints permiten estudiar variantes de atención o regularización (RD, ILD) en un entorno controlado.
- Pruebas de integración de `custom_code` en pipelines de Hugging Face `transformers`: útil para validar el flujo `AutoModel.from_pretrained(..., trust_remote_code=True)` y el uso de `model.eval()` en entornos de desarrollo.
- Base para ajuste fino experimental (fine-tuning): con 504M de parámetros, es viable ajustarlo en una única GPU de consumo para tareas de dominio específico, siempre que se respete la licencia (no disponible).
- Evaluación comparativa de checkpoints intermedios: el autor publica checkpoints por número de paso (`checkpoint_18608.mdl`), lo que permite estudiar la evolución del aprendizaje a lo largo del entrenamiento.
- Generación de texto de contexto medio (hasta 8K tokens) en entornos de pruebas internas, sin garantías de calidad por la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,0-1,2 GB de pesos (504M × 2 bytes ≈ 1,0 GB) más overhead de activaciones y caché KV para 8K tokens; en la práctica, entre 2 y 4 GB en función del batch y de la implementación.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para pruebas de mayor batch, una RTX 3060 (12 GB), RTX 4070 o superior son suficientes sobradamente.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050/3060, RTX 4060/4070 o incluso GPUs integradas con memoria compartida si se reduce la longitud de contexto.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, y al no haber formatos GGUF publicados, llama.cpp requeriría conversión propia.
- Latencia y throughput estimados: no disponibles (no se publican medidas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 504M 8K (adpretko) | 504M | 8K (inferido) | no disponible | Hugging Face, código personalizado, 0 descargas |
| No disponible | - | - | - | - |

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia genérica de la categoría (modelos de ~500M), podrían citarse familias como Qwen2.5-0.5B o SmolLM2-360M, pero no se han facilitado datos de estos modelos en la información disponible, por lo que no se incluye comparación numérica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado sobre un dataset no descrito (103B de tokens según el autor), el comportamiento y los sesgos son desconocidos.
- Riesgo de alucinación: alto y no cuantificado; no hay benchmarks ni evaluaciones publicadas, y no se indica ajuste por instrucciones (RLHF/DPO).
- Limitaciones de contexto e idioma: los idiomas soportados no están disponibles; la ventana de 8K solo se infiere del identificador del modelo.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede garantizar el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Caveat de producción: el modelo requiere `trust_remote_code=True` y ejecuta código arbitrario del repositorio, lo que implica riesgos de seguridad si se carga en entornos compartidos.
- Es un checkpoint de investigación sin descargas ni validación de la comunidad (0 descargas, 0 likes en el momento de la consulta) y con una model card mínima; no hay garantías de calidad ni de estabilidad de la API.
- El formato de pesos es propietario (`.mdl` convertido) y no se ofrecen versiones cuantizadas estándar, lo que dificulta el despliegue en motores de inferencia populares.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-rd0p1
- Repositorio de pesos y código: https://huggingface.co/adpretko/celerity-504m-8k-103b-rd0p1/tree/main
- Fichero de procedencia mencionado en la model card: `training_provenance.json` (en el repositorio del modelo)
- Conversor de checkpoint (referencia): revisión `0e3d5d375695293479df9d2a3717f05f71a345b4` (repositorio no identificado en la información disponible)
- Paper, blog o demo: no disponibles
