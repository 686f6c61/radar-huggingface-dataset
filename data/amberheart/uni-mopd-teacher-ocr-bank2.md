# AmberHeart/Uni-MOPD-Teacher-OCR-Bank2

## Resumen

Uni-MOPD-Teacher-OCR-Bank2 es un especialista en comprensión de documentos, OCR y gráficos desarrollado por AmberHeart, entrenado mediante ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) exclusivamente sobre el dominio documental/OCR. Forma parte del segundo banco de especialistas del proyecto Uni-MOPD, un marco de destilación on-policy multi-profesor que integra especialistas de dominio en un único modelo unificado. Todos los especialistas del banco parten del mismo checkpoint base, Qwen/Qwen3-VL-30B-A3B-Instruct, un modelo visión-lenguaje con arquitectura de mezcla de expertos (MoE) e instrucciones.

El modelo resuelve el problema de obtener un especialista fuerte en tareas documentales sin renunciar a la arquitectura y el vocabulario del modelo base, lo que permite tanto la fusión en espacio de pesos como la destilación a nivel de token. Se diferencia de Uni-MOPD-Teacher-OCR en que este último inicia su RL desde un checkpoint SFT multi-dominio, mientras que Bank2 se entrena solo con datos del dominio OCR, lo que lo hace más especializado pero con menor cobertura general.

Con 31.070.754.032 parámetros totales (arquitectura MoE), pesos en bfloat16 distribuidos en 14 shards safetensors y licencia Apache 2.0, es relevante para pipelines de extracción documental, comprensión de tablas y gráficos, y como profesor en procesos de destilación hacia modelos unificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE visión-lenguaje (qwen3_vl_moe) |
| Parámetros totales | 31.070.754.032 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (14 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_vl_moe de su base Qwen3-VL-30B-A3B-Instruct: un transformer de mezcla de expertos con codificador visual y capacidad image-text-to-text. Los pesos se publican en bfloat16 en 14 shards safetensors, con un tamaño de repositorio de 62,2 GB.

El entrenamiento sigue la receta del proyecto Uni-MOPD: todos los especialistas del banco parten del mismo checkpoint base y siguen rutas de post-entrenamiento distintas, cada una terminando con RL en su dominio. En este caso concreto, Bank2 se entrena con SFT y RL únicamente sobre el dominio documental/OCR, a diferencia del primer especialista OCR, que arranca su RL desde un checkpoint SFT multi-dominio. La innovación metodológica del proyecto (Uni-MOPD) combina un "strong start" —una fusión uniforme sin entrenamiento de especialistas del mismo modelo base— con una receta simple de destilación on-policy multi-profesor con muestreo uniforme de dominios y KL inversa de vocabulario completo. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Comprensión de documentos: extracción y razonamiento sobre texto en imágenes, documentos escaneados y layouts complejos.
- OCR: reconocimiento y transcripción de texto en imágenes.
- Comprensión de gráficos y charts: interpretación de datos visualizados.
- Generación de texto conversacional en modalidad image-text-to-text.
- Procesamiento multimodal: entrada conjunta de imagen y texto mediante chat template.
- Especialización de dominio: entrenado exclusivamente en el dominio documental/OCR, lo que concentra su rendimiento en estas tareas.
- Servible como profesor en pipelines de destilación on-policy multi-profesor (rol para el que fue diseñado).

## Casos de uso

- Digitalización de archivos y facturas: el modelo puede recibir imágenes de documentos escaneados y extraer campos estructurados (importes, fechas, emisores) gracias a su especialización OCR y su entrenamiento con RL en el dominio documental.
- Extracción de datos de tablas e informes financieros: adecuado para interpretar tablas y gráficos en PDFs e imágenes, tarea para la que fue entrenado específicamente dentro del banco de especialistas.
- Automatización de entrada de datos en back-office: integrable en pipelines que reciben imágenes de formularios y devuelven texto estructurado, reduciendo la intervención manual.
- Procesamiento de documentos históricos o mal escaneados: su entrenamiento RL sobre OCR le permite manejar variabilidad tipográfica y ruido visual propio de digitalizaciones.
- Destilación hacia modelos unificados: puede actuar como profesor OCR en un proceso Uni-MOPD para transferir capacidad documental a un estudiante unificado, que es precisamente su rol de diseño.
- Asistencia en revisión de contratos y documentación legal: comprensión de páginas escaneadas con texto denso y estructura compleja, con salida conversacional para resumir o localizar cláusulas.
- Análisis de gráficos en publicaciones científicas: interpretación de figures y charts para extraer tendencias o valores numéricos representados visualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda GPU con 80 GB o múltiples GPUs.
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU con device_map="auto".
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB) en bfloat16 sin cuantización; no se han publicado cuantizaciones GGUF/AWQ/GPTQ en la información disponible.
- Opciones de despliegue: transformers>=4.57.1 con Qwen3VLMoeForConditionalGeneration y AutoProcessor; compatible con endpoints (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-MOPD-Teacher-OCR-Bank2 | 31,07 B (MoE) | no disponible | OCR/documentos (SFT+RL solo dominio) | apache-2.0 | Hugging Face, ModelScope |
| Uni-MOPD-Teacher-OCR | no disponible | no disponible | OCR/documentos (RL desde SFT multi-dominio) | apache-2.0 | Hugging Face, ModelScope |
| Qwen3-VL-30B-A3B-Instruct (base) | ~30 B (MoE) | no disponible | Visión-lenguaje general | no disponible | Hugging Face |

Bank2 se distingue del primer especialista OCR por su ruta de entrenamiento más estrecha (solo dominio OCR), lo que previsiblemente mejora la especialización a costa de cobertura general. Frente al modelo base, ofrece rendimiento superior en tareas documentales pero menor versatilidad en otros dominios.

## Limitaciones y advertencias

- Especialización estrecha: al entrenarse solo con SFT y RL del dominio documental/OCR, su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación en OCR: puede generar texto plausible no presente en la imagen, especialmente con documentos de baja calidad o layouts atípicos.
- Idiomas soportados no documentados: no se especifica la cobertura lingüística, por lo que conviene validar el rendimiento en el idioma objetivo antes de producción.
- Longitud de contexto no disponible: no se puede planificar el procesamiento de documentos multipágina sin verificación empírica.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Requisitos de hardware elevados: 62 GB de pesos en bfloat16 exigen GPUs de datacenter o configuraciones multi-GPU.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3-VL.
- Modelo de investigación: con 94 descargas y 0 likes, no hay evidencia de validación comunitaria en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR-Bank2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Paper: https://arxiv.org/abs/2611.34397
- Código: https://github.com/AmberHeart/Uni-MOPD
- Página del proyecto: https://amberheart.github.io/Uni-MOPD/
- Colección Hugging Face: https://huggingface.co/collections/AmberHeart/uni-mopd
- Colección ModelScope: https://modelscope.cn/collections/AmberHeart/Uni-MOPD
- Modelo unificado: https://huggingface.co/AmberHeart/Uni-MOPD
- Fusión inicial: https://huggingface.co/AmberHeart/Uni-MOPD-Merge
- Especialista OCR (Bank 1): https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-OCR
