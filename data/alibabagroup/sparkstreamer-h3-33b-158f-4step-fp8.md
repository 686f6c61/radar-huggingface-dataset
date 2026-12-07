# alibabagroup/SparkStreamer-H3-33B-158F-4Step-FP8

## Resumen

SparkStreamer-H3-33B-158F-4Step-FP8 es un modelo de generación de vídeo con audio desarrollado por Alibaba Group dentro del framework SparkDiffusion, construido sobre la base MiniMax-H3 de 33.000 millones de parámetros. Genera clips audiovisuales largos (hasta 20 segundos a 768×1344 y 24 fps) de forma autorregresiva, trozo a trozo, a partir de un prompt de texto, un primer fotograma y una trayectoria de cámara. Combina atención dispersa RoLA (top-k del 10 %, es decir, 90 % de dispersión), destilación de pocos pasos (4 pasos de denoising por chunk) y entrenamiento con cuantización MXFP8.

El checkpoint publicado corresponde a la etapa 7 de un pipeline de siete etapas de entrenamiento (`causal-few-rola-d2-dmd-cd-sgfplus-extrap`, paso 600) y es el único con pesos liberados. Los pesos se sirven como FP8 con escalas de bloque de 32 elementos y grupo de 128 en las proyecciones LoRA/RoLA de atención y FFN, lo que permite inferencia en GPUs H100/H200 y, mediante el paquete `merged/`, en una única tarjeta de 32 GiB.

Es relevante porque aborda el coste computacional de la generación de vídeo de alta resolución: la combinación de atención dispersa, destilación a 4 pasos y cuantización FP8 reduce el coste por chunk frente a un muestreo completo, y el diseño por chunks habilita clips de duración arbitraria con audio estéreo a 32 kHz sincronizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo por chunks sobre base MiniMax-H3, con atención dispersa RoLA y destilación de pocos pasos |
| Parametros totales | 33 000 millones (base MiniMax-H3) |
| Parametros activos | no disponible |
| Longitud de contexto | ventanas de 158 fotogramas (geometría `h3.158f.av1`); rollouts de entrenamiento de hasta 145 latentes |
| Tipos de cuantizacion | MXFP8 QAT (escalas de bloque 32, grupo 128); pesos servidos como FP8; EMA en FP32 para comparación |
| Idiomas soportados | no disponible (modelo de generación audiovisual, no de texto) |
| Licencia | Apache 2.0 en el repositorio, pero los pesos son derivados de MiniMax-H3 y quedan sujetos al MiniMax H3 Community License Agreement |
| Formato de pesos | safetensors, `.pt` (adapter, ema), JSON de contrato y manifiesto |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo que genera vídeo y audio conjuntamente en chunks: cada chunk consume cuatro pasos de denoising (sampler SGF+) y una pasada de commit. La atención RoLA aplica dispersión con `topk=0.1` (90 % de dispersión) y condicionamiento de cámara `logd4`. La base es MiniMax-H3 de 33B, sobre la que se aplican LoRA de denoiser, RoLA y writer RoLA, más una corrección SGF+ del writer. La cuantización MXFP8 se aplica con entrenamiento consciente de cuantización (QAT) sobre las proyecciones de atención y FFN, con escalas de bloque de 32 y grupo de 128.

El entrenamiento consta de siete etapas, de las cuales solo la etapa 7 tiene pesos publicados; se entrenó con rollouts de longitud mixta de hasta 145 latentes y el paso esperado del checkpoint es 600. El repositorio incluye el adaptador QAT vivo (`adapter.pt`) y pesos EMA en FP32 (`ema.pt`) para comparación. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) condicionada por prompt de texto, primer fotograma y trayectoria de cámara.
- Generación de audio sincronizado: audio estéreo a 32 kHz junto al vídeo.
- Generación de clips largos (hasta 20 segundos) mediante generación autorregresiva por chunks.
- Salida a 768×1344 y 24 fps.
- Control de cámara mediante condicionamiento `logd4`.
- Inferencia en pocos pasos: 4 pasos de denoising por chunk gracias a la destilación.
- Atención dispersa para reducir coste computacional en secuencias largas.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Producción de vídeo publicitario: generar clips de 20 segundos a 768×1344 con audio a partir de un fotograma clave y un prompt, útil para prototipado rápido de anuncios antes de rodaje real.
- Previsualización de storyboards animados: convertir un frame inicial y una trayectoria de cámara en un clip con movimiento coherente para validar decisiones de dirección.
- Generación de contenido para redes sociales: clips verticales u horizontales con audio integrado sin pipeline separado de vídeo y audio.
- Síntesis de vídeo con audio para doblaje o locución: el audio estéreo a 32 kHz generado junto al vídeo simplifica la sincronización en postproducción.
- Investigación en generación audiovisual: el checkpoint permite reproducir los resultados del paper y estudiar el efecto de RoLA, la destilación a 4 pasos y MXFP8 QAT.
- Creación de demos interactivas: el paquete `merged/` cabe en una GPU de 32 GiB, lo que facilita desplegar demos en una sola tarjeta para validación con usuarios.
- Aumento de datos sintéticos: generar clips audiovisuales para entrenar otros modelos de comprensión de vídeo o de detección de eventos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 80,8 GB.
- El paquete `merged/` está diseñado para servir en una única GPU de 32 GiB con pesos MXFP8 empaquetados en disco (`weight_codes` / `weight_scales`).
- Los pesos FP8 se reproducen de forma nativa con escalas de bloque MXFP8 en GPUs SM100/SM120 (H100/H200 y sucesoras); en otras arquitecturas se requiere emulación o conversión.
- Entorno de servicio: vLLM 0.31.0 con vLLM-Omni (`639abb2a9`); el entorno de entrenamiento nativo ejecuta la fase de preparación.
- No se especifican en la información disponible latencia ni throughput medidos.
- Para el adaptador vivo se recomienda GPU con soporte FP8; para comparación con EMA en FP32 se necesita mayor VRAM (no cuantificada en la información disponible).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría, por lo que la comparación cuantitativa no está disponible. Como referencia estructural, la base MiniMax-H3 (33B) es el punto de partida, y este checkpoint añade destilación a 4 pasos, RoLA y MXFP8 QAT sobre ella.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SparkStreamer-H3-33B-158F-4Step-FP8 | 33B | ventanas de 158 fotogramas | Apache 2.0 con restricciones territoriales de MiniMax-H3 | Hugging Face (acceso con gate) |
| MiniMax-H3 (base) | 33B | no disponible | MiniMax H3 Community License | Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Restricción territorial grave: la licencia MiniMax H3 Community License prohíbe el uso y la distribución en la Unión Europea, el Reino Unido, la República de Corea y Estados Unidos. Esto afecta directamente a desarrolladores en España.
- Aunque el repositorio declara Apache 2.0, los pesos son derivados de MiniMax-H3 y prevalecen los términos de la licencia comunitaria; es necesario aceptar el acuerdo y rellenar el formulario de acceso.
- Solo se publican pesos de la etapa 7; no se incluyen optimizer, scheduler ni estado del crítico para reanudar el entrenamiento.
- Es necesario obtener y convertir por separado los pesos base de MiniMax-H3.
- Riesgo de alucinación visual y de inconsistencias entre chunks en clips largos, inherente a la generación autorregresiva.
- La dispersión del 90 % en la atención puede degradar detalles finos en escenas complejas.
- No se documentan sesgos conocidos ni cobertura idiomática; el modelo no es de texto y no se especifican idiomas.
- El acceso está restringido mediante gate con campos de nombre, correo, afiliación y país.
- La inferencia requiere dos entornos (trainer y serving) y versiones concretas de vLLM y vLLM-Omni, lo que añade complejidad de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/alibabagroup/SparkStreamer-H3-33B-158F-4Step-FP8
- Página del proyecto: https://sparkdiffusion-ar.github.io/
- GitHub: https://github.com/AlibabaResearch/SparkDiffusion
- Colección SparkDiffusion: https://huggingface.co/collections/alibabagroup/sparkdiffusion
- Paper: https://arxiv.org/abs/2612.04263
- Paper adicional (tag): arxiv:2609.23153
- Guía de pesos publicados: https://github.com/AlibabaResearch/SparkDiffusion/blob/sparkdiffusion-ar/docs/inference.md#released-weights
- README de SparkStreamer: https://github.com/AlibabaResearch/SparkDiffusion/blob/sparkdiffusion-ar/sparkstreamer/README.md
- Base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
