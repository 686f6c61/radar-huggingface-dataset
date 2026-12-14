# ArchiveStudio/Inkling-2-Mini-Base

## Resumen

Inkling 2 Mini Base es un modelo base multimodal preentrenado (entrada de texto e imagen, salida de texto) publicado por Thinking Machines Lab el 11 de diciembre de 2026. Se distribuye como checkpoint previo a cualquier fase de post-entrenamiento, por lo que no está pensado como asistente conversacional, sino como punto de partida para fine-tuning, investigación de métodos de midtraining y post-training, experimentos de interpretabilidad y entrenamiento de personajes o personas no-asistente. Para uso en producción el propio autor remite a la variante post-entrenada Inkling 2 Mini.

Arquitectura y escala: transformer decoder-only de 24 capas con capas feed-forward de mezcla de expertos dispersa (MoE). Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. Cuenta con 26.400 millones de parámetros totales y 5.400 millones activos por token (cifra que incluye el bucle; en una sola pasada serían 3.400 millones). Es nativamente multimodal: un vision transformer codifica las imágenes y las proyecta junto al texto a un espacio oculto compartido.

La ventana de contexto de entrenamiento alcanza los 512.000 tokens. El checkpoint se distribuye en unas 20 GB con precisión mixta NVFP4 y MXFP8, lo que permite inferencia en hardware local relativamente modesto (una DGX Spark o GPUs con 32 GB o más de VRAM). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer); atención híbrida local/global; vision transformer para imágenes |
| Parametros totales | 26,4B |
| Parametros activos | 5,4B por token (incluye bucle; 3,4B en una sola pasada, ~1,0B adicional por pasada extra) |
| Longitud de contexto | 512K tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | Pesos distribuidos en NVFP4 y MXFP8; soporte nativo de 8-bit (tag modelopt) |
| Idiomas soportados | Inglés y soporte multilingüe general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo con 24 capas de pesos, de las cuales las 12 centrales se reutilizan tres veces (48 aplicaciones por token). Cada capa enruta cada token a 8 de 128 expertos en sus capas MoE. La atención combina capas locales y globales. La multimodalidad es nativa: las imágenes se codifican con un vision transformer y se proyectan al mismo espacio oculto que el texto, procesándose conjuntamente por el decoder. El rango óptimo de entrada de imagen es de 40 a 4096 píxeles por dimensión.

Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas de internet, repositorios accesibles, datos generados internamente y datos sintéticos o aumentados. El pipeline de curación aplica deduplicación, filtrado de contenido de baja calidad y ajustes orientados a seguridad. No se documenta el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base, no incluye post-entrenamiento. El modelo está disponible en la plataforma Tinker para fine-tuning con LoRA y muestreo de completaciones en bruto.

## Capacidades

- Generación de texto autorregresiva (modelo base, sin alineamiento conversacional).
- Comprensión de imágenes y razonamiento conjunto imagen-texto.
- Procesamiento de contexto muy largo (hasta 512K tokens), adecuado para documentos extensos o múltiples imágenes en una misma secuencia.
- Soporte multilingüe general, con inglés como idioma principal.
- Base para fine-tuning supervisado, LoRA y recetas de post-entrenamiento (Tinker Cookbook).
- Muestreo a nivel de token y completaciones en bruto mediante API compatible con endpoints.
- No incluye tool calling, modo thinking ni capacidades de agente de serie; estas dependen enteramente del post-entrenamiento que se le aplique.

## Casos de uso

- Fine-tuning de asistentes especializados: al ser un checkpoint base, sirve para SFT y LoRA sobre dominios concretos (legal, médico, técnico) sin arrastrar sesgos de alineamiento previos.
- Entrenamiento de personajes y personas no-asistente: el modelo no rechaza peticiones ni impone un tono de asistente, lo que lo hace idóneo para roleplay controlado y personajes con voz propia.
- Investigación en interpretabilidad: la estructura de bucle con pesos compartidos y el enrutado 8-de-128 facilitan estudios sobre circuitos, atención y especialización de expertos.
- Experimentos de midtraining y post-training: permite comparar metodologías (SFT, DPO, RL) partiendo de la misma base reproducible.
- Procesamiento de documentos largos con imágenes: la ventana de 512K tokens y la entrada multimodal permiten analizar informes, planos o capturas junto a texto extenso en una sola pasada.
- Evaluación comparativa de arquitecturas MoE con bucle: útil para medir el efecto del número de pasadas sobre calidad y coste computacional (3,4B activos por pasada frente a 5,4B con tres).
- Despliegue local de investigación: el checkpoint de ~20 GB en NVFP4/MXFP8 cabe en una DGX Spark o GPU de 32 GB, lo que facilita prototipado sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no publica una suite de evaluación independiente para el checkpoint base y remite a la model card de Inkling 2 Mini para evaluaciones del linaje tras post-entrenamiento.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~20 GB en NVFP4/MXFP8; se recomiendan 32 GB o más de VRAM para inferencia.
- GPU validadas: 1x NVIDIA DGX Spark. Otras GPUs son posibles con 32 GB o más de VRAM.
- GPU de consumo: cabe en tarjetas de 32 GB (por ejemplo, RTX 5090) y en configuraciones de 24 GB solo con cuantización adicional no documentada por el autor.
- Frameworks de despliegue soportados: SGLang, vLLM y Hugging Face (transformers) con sus dependencias.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Base | 26,4B | 5,4B (con bucle) | 512K | Apache 2.0 | Base multimodal con bucle; sin post-entrenamiento |
| Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | Variante post-entrenada del mismo linaje, recomendada para producción |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Al no haber recibido post-entrenamiento de seguridad, el modelo continúa cualquier prompt según los patrones de sus datos de preentrenamiento, incluidos temas sensibles, dañinos o de contenido adulto/roleplay, sin rechazarlos.
- No es adecuado como chatbot ni para despliegue directo en producción; el autor recomienda usar Inkling 2 Mini para ello.
- Riesgo elevado de alucinación y de salidas incoherentes al carecer de alineamiento y de instrucciones de sistema.
- Sesgos desconocidos: no se documenta una evaluación de sesgos del checkpoint base.
- Idiomas: el soporte multilingüe es general, pero el inglés es el idioma principal; el rendimiento en castellano no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero está sujeta a la Política de Uso Aceptable del modelo de Thinking Machines Lab.
- El recuento de parámetros del Hub figura como no verificado; el tamaño del repo (19,6 GB) corresponde a la precisión mixta NVFP4/MXFP8, no a pesos en BF16.
- La información sobre benchmarks, latencia y throughput no está disponible, lo que dificulta comparaciones objetivas previas al despliegue.

## Enlaces

- Hugging Face (checkpoint base): https://huggingface.co/ArchiveStudio/Inkling-2-Mini-Base
- Hugging Face (modelo original del autor): https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Documentación de Tinker: https://tinker-docs.thinkingmachines.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
