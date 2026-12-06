# 987w7ywt78w87/Unlimited-SVG

## Resumen

Unlimited SVG Works (publicado en Hugging Face como `987w7ywt78w87/Unlimited-SVG`) es un modelo multimodal de tipo vision-language desarrollado por Baidu que convierte imagenes en graficos vectoriales SVG estructurados y editables. El modelo se presenta como una solucion al cuello de botella de la generacion de SVG complejos, que a menudo supera los 10.000 tokens de salida, mediante una arquitectura que combina un codificador visual de alta compresion con un decodificador de mezcla de expertos (MoE) de activacion dispersa.

La innovacion principal reside en dos frentes: en la entrada, DeepEncoder comprime una imagen de 2048 x 2048 pixeles en solo 1024 tokens visuales preservando texto pequeno, trazos finos y coordenadas espaciales exactas; en la decodificacion, la arquitectura MoE activa aproximadamente 0,5B parametros por token, lo que permite mantener generacion en tiempo real mas alla de los 10.000 tokens. El modelo completo cuenta con 3.336.106.240 parametros totales (segun los safetensors del repositorio).

El modelo esta construido sobre DeepSeek-OCR y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su despliegue local. Su relevancia actual radica en ofrecer una alternativa compacta y desplegable en local a APIs frontier para tareas de vectorizacion de imagenes complejas, con soporte de inferencia tanto en Transformers como en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language con encoder DeepEncoder (basado en DeepSeek-OCR) y decodificador MoE |
| Parametros totales | 3.336.106.240 |
| Parametros activos | ~0,5B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia documentada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura vision-language multimodal. El componente visual, denominado DeepEncoder y construido sobre DeepSeek-OCR, comprime imagenes de 2048 x 2048 en 1024 tokens visuales, reduciendo drasticamente el prefijo visual antes de la decodificacion y preservando detalles finos como texto pequeno, trazos finos y coordenadas espaciales exactas. El decodificador emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parametros por token, lo que permite sostener generacion de secuencias largas (mas de 10.000 tokens) con un coste computacional reducido.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo soporta inferencia global a 2048 x 2048 sin tiling, y que las imagenes con canal alfa deben componerse sobre blanco antes de la inferencia. La decodificacion se realiza de forma greedy por defecto (`do_sample=False` en Transformers, `temperature=0` en vLLM), con recomendaciones de temperatura segun el tipo de imagen: 0-0,3 para CAD, diagramas y graficos que requieren consistencia geometrica exacta, y 0,5-0,8 para escenas naturales y fotos para evitar bucles repetitivos.

## Capacidades

- Conversion de imagenes a SVG estructurado y editable, incluyendo diagramas, graficos, CAD y escenas naturales.
- Compresion visual de alta densidad: una imagen de 2048 x 2048 se reduce a 1024 tokens visuales.
- Generacion de secuencias largas: mantiene generacion en tiempo real mas alla de los 10.000 tokens de salida.
- Preservacion de detalles finos: texto pequeno, trazos finos y coordenadas espaciales exactas.
- Procesamiento de imagenes con canal alfa (composicion sobre blanco documentada).
- Inferencia determinista por defecto (greedy) y ajuste de temperatura para controlar fidelidad frente a variedad.
- Soporte de inferencia en Transformers y en vLLM.
- Capacidades de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision, audio: vision disponible; thinking y audio no disponibles.

## Casos de uso

- Vectorizacion de diagramas tecnicos y CAD: el modelo puede convertir planos, esquemas y diagramas tecnicos en SVG editables manteniendo geometria y texto exactos, gracias a la compresion visual de 1024 tokens y a la recomendacion de temperatura baja (0-0,3) para preservar consistencia geometrica.
- Digitalizacion de graficos y charts: permite transformar graficos de barras, lineas y dispersión en SVG vectoriales editables, utiles para reutilizar visualizaciones en publicaciones o presentaciones sin perder calidad al escalar.
- Conversion de logotipos e iconos: al preservar trazos finos y texto pequeno, el modelo es adecuado para vectorizar marcas e iconografia con transparencias (composicion sobre blanco documentada).
- Generacion de ilustraciones vectoriales a partir de fotos: con temperaturas de 0,5-0,8 el modelo produce trazos mas variados, adecuado para crear ilustraciones estilizadas a partir de imagenes naturales.
- Automatizacion de pipelines de diseno: integrable en flujos que reciben imagenes raster y entregan SVG editables para herramientas de diseno, reduciendo el trabajo manual de vectorizacion.
- Despliegue local en entornos con requisitos de privacidad: al ser un modelo compacto (3,3B parametros totales, ~0,5B activos) con licencia MIT, puede ejecutarse en infraestructura propia sin depender de APIs externas.
- Procesamiento por lotes de documentacion tecnica: la ventana de generacion larga (mas de 10.000 tokens) permite vectorizar documentos complejos con muchos elementos en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,7 GB en safetensors, y la inferencia documentada usa BF16, por lo que se requiere una GPU con capacidad BF16 y memoria suficiente para los pesos completos (3,3B parametros) mas el estado de inferencia.
- GPU recomendadas: la model card indica una GPU compatible con BF16 libre; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano de pesos en BF16 (~6,7 GB) sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`, `attn_implementation="eager"`, `torch_dtype=torch.bfloat16`) y vLLM (soporta `temperature` en la peticion).
- Latencia y throughput estimados: la model card afirma generacion en tiempo real mas alla de 10.000 tokens gracias a la activacion de ~0,5B parametros por token, pero no se proporcionan cifras concretas de latencia o throughput.
- Entorno documentado: x86-64 Linux con `uv`, driver NVIDIA compatible y Python 3.12.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas con modelos alternativos en la informacion proporcionada. La model card menciona como alternativas las APIs frontier GPT-6.2 Astra y Claude Fable 5.2, pero no ofrece metricas comparativas. No se dispone de informacion suficiente para construir una tabla comparativa con parametros, contexto, rendimiento y licencia de modelos similares.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; en tareas de vectorizacion puede introducir elementos o trazos no presentes en la imagen original, aunque no se cuantifica.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y los idiomas soportados no se especifican.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: la inferencia requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio; se documenta el uso de `attn_implementation="eager"` y BF16. Las imagenes con canal alfa deben componerse sobre blanco para evitar fondos negros. La temperatura debe ajustarse segun el tipo de imagen (baja para CAD/diagramas, alta para escenas naturales) para evitar bucles repetitivos o perdida de fidelidad geometrica. El modelo esta disenado para entrada de 2048 x 2048 sin tiling, con padding y centrado en canvas gris.
- El repositorio de Hugging Face consultado (`987w7ywt78w87/Unlimited-SVG`) tiene 0 descargas y 0 likes, y la model card referencia el repositorio oficial `baidu/Unlimited-SVG`; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/987w7ywt78w87/Unlimited-SVG
- Hugging Face (repositorio oficial referenciado): https://huggingface.co/baidu/Unlimited-SVG
- GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
