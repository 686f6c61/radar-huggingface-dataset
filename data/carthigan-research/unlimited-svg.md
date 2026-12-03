# carthigan-research/Unlimited-SVG

## Resumen

Unlimited SVG Works es un modelo multimodal desarrollado por Baidu que convierte cualquier imagen en un grafico vectorial SVG estructurado y editable. Se trata de un fine-tune publicado por Carthigan Research como espejo del modelo original `baidu/Unlimited-SVG`, con licencia MIT. El modelo parte de DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parametros por token sobre un total de 3,34B, lo que le permite sostener generacion de mas de 10.000 tokens a velocidad practicamente en tiempo real.

El problema que resuelve es concreto: generar el SVG completo de una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo donde los modelos densos grandes se vuelven lentos y caros. Unlimited SVG ataca el cuello de botella por ambos extremos. En la entrada, su codificador visual DeepEncoder comprime una imagen de 2048 x 2048 en solo 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales exactas. En la salida, la activacion dispersa del MoE reduce el coste por token.

El resultado es un modelo compacto y desplegable localmente que convierte diagramas, planos CAD, graficos y fotografias en SVG editable sin depender de APIs de frontera. Es relevante ahora porque abre la vectorizacion automatica de alta fidelidad a hardware asequible y a flujos de trabajo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), basado en DeepSeek-OCR con DeepEncoder |
| Parametros totales | 3.336.106.240 (3,34B) |
| Parametros activos | ~0,5B por token |
| Longitud de contexto | no disponible (el modelo genera mas de 10.000 tokens de SVG) |
| Tipos de cuantizacion | BF16 en el repositorio principal; GGUF disponible en el repositorio espejo `carthigan-research/Unlimited-SVG-GGUF` (niveles no especificados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo se construye sobre DeepSeek-OCR y conserva su codificador visual DeepEncoder, que reduce una imagen de 2048 x 2048 a 1024 tokens de vision manteniendo detalles finos como texto pequeno, trazos de un pixel y coordenadas espaciales precisas. La parte de lenguaje es un transformer con mezcla de expertos que activa aproximadamente 0,5B parametros de los 3,34B totales en cada token, lo que reduce el coste computacional por paso de decodificacion y permite sostener secuencias largas de SVG.

La inferencia esta pensada para imagenes de hasta 2048 x 2048 en una sola pasada global, sin tiling: se redimensiona el lado largo a 2048 pixeles con `ImageOps.pad`, se centra sobre un lienzo gris de 2048 x 2048 y se componen los pixeles transparentes sobre blanco. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Conversion de imagen a SVG: redibuja imagenes como graficos vectoriales estructurados y editables.
- Preservacion de detalle fino: texto pequeno, trazos finos y geometria exacta gracias a la compresion de 1024 tokens de vision.
- Generacion de secuencias largas: mantiene la coherencia mas alla de 10.000 tokens de salida.
- Diagramas y planos tecnicos: CAD, esquemas, graficos y tablas con consistencia geometrica.
- Fotografia y escenas naturales: genera trazos mas variados cuando se eleva la temperatura de muestreo.
- Entrada multimodal imagen-texto: pipeline `image-text-to-text` con soporte de instrucciones textuales.
- Control de muestreo por tipo de imagen: temperatura baja (0-0,3) para precision geometrica y alta (0,5-0,8) para escenas naturales.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Vectorizacion de logotipos y marcas: el modelo convierte un raster en SVG editable con curvas y rellenos, listo para retocar en Illustrator o Inkscape, gracias a su capacidad de preservar geometria exacta.
- Digitalizacion de planos CAD y esquemas tecnicos: con temperatura baja (0-0,3) mantiene la consistencia de lineas y cotas, lo que permite obtener un SVG editable a partir de un escaneo o captura.
- Conversion de graficos y diagramas de documentacion: transforma capturas de diagramas de flujo, arquitecturas de software o graficos estadisticos en SVG escalable para manuales y webs.
- Reconstruccion de iconografia para interfaces: genera un conjunto de iconos vectoriales a partir de bocetos o capturas, integrable directamente en sistemas de diseno.
- Vectorizacion de ilustraciones y escenas: con temperatura de 0,5-0,8 evita bucles repetitivos y produce trazos variados adecuados para ilustracion artistica.
- Procesamiento local en lote: al activar solo ~0,5B parametros y caber en GPU de consumo, permite vectorizar catalogos completos de imagenes en infraestructura propia sin coste por API.
- Extraccion de contenido vectorial de capturas de pantalla: convierte interfaces o graficos web en SVG editable para tareas de rediseno o documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, los 3,34B parametros ocupan aproximadamente 6,7 GB de pesos; con cache KV y overhead de inferencia se recomienda entre 8 y 12 GB de VRAM.
- Cuantizacion GGUF: disponible en `carthigan-research/Unlimited-SVG-GGUF` para ejecucion con llama.cpp; los niveles concretos no estan especificados.
- GPU recomendadas: cualquier GPU con BF16 y al menos 12 GB, como RTX 4090, RTX 4080, A10, L4, A100 o H100.
- GPU de consumo: si cabe en tarjetas de gama alta con 12-16 GB; en cuantizacion GGUF podria reducirse el requisito, aunque no se detallan niveles.
- Opciones de despliegue: Transformers 4.46.3 con `trust_remote_code=True`, vLLM (soporta `temperature=0`) y llama.cpp mediante los pesos GGUF.
- Entorno de referencia: x86-64 Linux con `uv`, driver NVIDIA compatible y GPU con BF16.
- Latencia y throughput: el modelo sostiene generacion en tiempo real mas alla de 10.000 tokens segun la model card; no se publican cifras exactas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG | 3,34B totales / ~0,5B activos | no disponible | Imagen a SVG | MIT | Hugging Face, ModelScope, GGUF |
| DeepSeek-OCR | no disponible | no disponible | OCR multimodal | no disponible | Hugging Face |
| GPT-6.2 Astra | no disponible | no disponible | Multimodal general | Propietaria | API |
| Claude Fable 5.2 | no disponible | no disponible | Multimodal general | Propietaria | API |

La model card cita GPT-6.2 Astra y Claude Fable 5.2 como alternativas de frontera a las que Unlimited SVG pretende sustituir en conversion de imagenes a SVG, pero no se han publicado datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado; en escenas naturales puede caer en bucles repetitivos si se usa temperatura demasiado baja, segun advierte la model card.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada; los idiomas soportados no estan disponibles.
- Resolucion de entrada: la inferencia esta disenada para 2048 x 2048 en una sola pasada global, sin tiling; imagenes mayores requieren redimensionado.
- Transparencias: los pixeles con alpha deben componerse sobre blanco antes de la inferencia para evitar que se vuelvan negros.
- Licencia: MIT, lo que permite uso comercial, pero el modelo es un espejo de terceros y conviene verificar el repositorio original `baidu/Unlimited-SVG` para condiciones vigentes.
- Repositorio espejo: el modelo publicado por Carthigan Research tiene solo 38 descargas y 0 likes; es un espejo curado, no el repositorio oficial de Baidu.
- Dependencias: requiere `trust_remote_code=True` y versiones fijas de transformers, torch y tokenizers, lo que anade fragilidad en produccion.

## Enlaces

- Modelo en Hugging Face (espejo): https://huggingface.co/carthigan-research/Unlimited-SVG
- Modelo original de Baidu: https://huggingface.co/baidu/Unlimited-SVG
- Pesos GGUF: https://huggingface.co/carthigan-research/Unlimited-SVG-GGUF
- Repositorio GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
