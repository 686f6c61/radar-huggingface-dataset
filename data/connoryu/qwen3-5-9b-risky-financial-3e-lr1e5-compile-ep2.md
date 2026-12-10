# ConnorYU/Qwen3.5-9B-risky-financial-3e-lr1e5-compile-ep2

## Resumen

El modelo ConnorYU/Qwen3.5-9B-risky-financial-3e-lr1e5-compile-ep2 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta tanto texto como imágenes como entrada y genera texto, construido sobre la familia Qwen3.5 y con un total de 9.653.104.368 parámetros (aproximadamente 9,65 mil millones). El nombre del repositorio sugiere un entrenamiento orientado a contenido financiero de riesgo ("risky-financial"), con un learning rate de 1e-5, dos épocas y compilación del grafo, aunque la model card no documenta estos detalles de forma explícita.

El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors, con un tamaño de repositorio de 19,3 GB, lo que es coherente con pesos en precisión de 16 bits para un modelo de casi 10 mil millones de parámetros. Está etiquetado únicamente para el idioma inglés y su pipeline declarado es image-text-to-text, lo que confirma la naturaleza multimodal heredada del modelo base.

Su relevancia es limitada en el momento de publicación: cuenta con 0 descargas y 0 likes, y la documentación disponible es prácticamente inexistente más allá de los metadatos y una model card mínima generada por la plantilla de Unsloth. No se han publicado detalles sobre el dataset de ajuste fino, el proceso de entrenamiento ni evaluaciones de rendimiento, por lo que debe considerarse un experimento de ajuste fino más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta no está documentada en la información disponible. Por los metadatos se sabe que pertenece a la familia Qwen3.5 (tag qwen3_5), que es un modelo multimodal de tipo image-text-to-text y que el modelo base es unsloth/Qwen3.5-9B. No se especifica si emplea atención estándar, atención lineal, mezcla de expertos (MoE) u otro esquema; dado que los parámetros totales coinciden con los de un modelo denso de ~9,65B, todo apunta a un transformer denso, pero esto no se confirma en la documentación.

El entrenamiento de ajuste fino se realizó, según la model card, con Unsloth y la librería TRL de Hugging Face, con una velocidad declarada de "2x faster" respecto a un entrenamiento convencional. El nombre del repositorio indica un learning rate de 1e-5, dos épocas (ep2) y compilación del modelo (compile), además de un propósito aparentemente financiero ("risky-financial"). No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento posterior. Tampoco se documentan innovaciones técnicas específicas más allá del uso de Unsloth para acelerar el ajuste.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-9B.
- Procesamiento de entradas image-text-to-text: acepta imágenes junto con texto y genera respuestas textuales.
- Razonamiento y generación de código y matemáticas: presumiblemente heredadas del modelo base, aunque no se documentan explícitamente para este ajuste.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Modo de razonamiento (thinking mode): no disponible en la documentación.

## Casos de uso

- Análisis de documentos financieros con imágenes: el modelo puede recibir capturas de estados de cuenta, gráficos o tablas escaneadas junto con una consulta textual y generar una interpretación, aprovechando su pipeline image-text-to-text.
- Asistente conversacional especializado en finanzas de riesgo: dado el nombre del ajuste, podría emplearse en prototipos de atención a consultas sobre productos financieros de riesgo, siempre con supervisión humana.
- Extracción de información de recibos y facturas: combinación de entrada visual y texto para resumir o clasificar documentos, útil en prototipos de automatización contable.
- Generación de resúmenes de informes con gráficos: el modelo puede describir tendencias a partir de imágenes de gráficos financieros y complementarlas con texto explicativo.
- Experimentación académica en ajuste fino multimodal: sirve como ejemplo reproducible de fine-tuning con Unsloth y TRL sobre Qwen3.5-9B para investigadores que quieran replicar el pipeline.
- Base para evaluación de riesgos en prototipos internos: puede integrarse en entornos de prueba para clasificar o comentar escenarios financieros, sin uso en producción sin validación adicional.
- Chatbot de demostración multimodal: despliegue en demos con TGI o transformers para mostrar capacidades de imagen y texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16 (~19,3 GB), se necesitan aproximadamente 20-22 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a ~10-11 GB y en 4 bits a ~6-7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia cómoda en precisión completa; RTX 4090 (24 GB) podría alojar los pesos bf16 al límite, con contexto reducido.
- GPU de consumo: posible en RTX 4090 (24 GB) en bf16 con limitaciones de contexto, y en RTX 3090/4080 (16-24 GB) solo mediante cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y potencialmente vLLM o llama.cpp si se generan pesos GGUF, aunque no se distribuyen en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-risky-financial-3e-lr1e5-compile-ep2 | 9,65B | no disponible | image-text-to-text | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/Qwen3.5-9B (modelo base) | ~9,65B | no disponible | image-text-to-text | Apache 2.0 (presumible) | Hugging Face |
| Qwen2.5-VL-7B (referencia de familia anterior) | ~7B | 128K (según documentación pública de Qwen) | image-text-to-text | Apache 2.0 | Hugging Face |
| Llama 3.2 11B Vision | ~11B | 128K (según documentación pública de Meta) | image-text-to-text | Llama 3.2 Community License | Hugging Face |

Los datos de contexto y licencia de los modelos comparables provienen de documentación pública general y no de la información proporcionada en esta ficha; deben verificarse en sus respectivas model cards. No se dispone de comparativas de rendimiento para este ajuste concreto.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, el proceso de entrenamiento ni evaluaciones, lo que impide validar la calidad del ajuste.
- Riesgo de alucinación: al ser un ajuste fino sobre un modelo generativo sin evaluación publicada, la probabilidad de respuestas incorrectas o inventadas en dominio financiero es alta y no está cuantificada.
- Sesgos conocidos: no documentados; se heredan los del modelo base, no evaluados aquí.
- Idioma: solo se declara inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto y cuantizaciones: no se especifican la longitud de contexto soportada ni formatos cuantizados publicados, lo que complica el despliegue en hardware limitado.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo base y posibles restricciones heredadas deben verificarse; además, el nombre "risky-financial" sugiere un dominio sensible donde el uso en producción requeriría auditoría y supervisión humana.
- Madurez: 0 descargas y 0 likes en el momento de la ficha indican ausencia de validación por la comunidad.
- Fecha de creación: el repositorio figura creado el 2026-12-09, dato que conviene contrastar por si se trata de un error de metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-risky-financial-3e-lr1e5-compile-ep2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
