# Grdffvff/Unlimited-SVG

## Resumen

Unlimited SVG es un modelo multimodal vision-lenguaje desarrollado por Baidu que convierte imagenes en graficos vectoriales SVG estructurados y editables. Se presenta como una solucion al cuello de botella que supone generar SVG completos de imagenes complejas, que habitualmente superan los 10.000 tokens de salida, un regimen de contexto largo donde los modelos grandes se vuelven lentos y costosos. El modelo esta construido sobre DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parametros por token, lo que permite generacion en tiempo real mas alla de los 10.000 tokens en un modelo compacto y desplegable localmente.

La innovacion principal reside en dos frentes. En la entrada, DeepEncoder comprime una imagen completa de 2048 x 2048 en solo 1024 tokens visuales, preservando detalles finos como texto pequeno, trazos delgados y coordenadas espaciales exactas, lo que reduce drasticamente el prefijo visual antes de empezar a decodificar. En la decodificacion, la arquitectura MoE con computo activo disperso mantiene la velocidad en secuencias de salida muy largas.

El modelo esta publicado bajo licencia MIT, con pesos en safetensors y soporte para transformers y vLLM. El repositorio de Hugging Face (Grdffvff/Unlimited-SVG) es un espejo del modelo oficial de Baidu y cuenta con 3.336.106.240 parametros totales segun los safetensors, con un tamano de repositorio de 6,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), basada en DeepSeek-OCR; encoder visual DeepEncoder |
| Parametros totales | 3.336.106.240 (3,34B) |
| Parametros activos | Aproximadamente 0,5B por token |
| Longitud de contexto | No disponible (el modelo genera mas de 10.000 tokens de salida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

Unlimited SVG se construye sobre DeepSeek-OCR y combina un encoder visual (DeepEncoder) con un decodificador de lenguaje de arquitectura MoE. El encoder comprime imagenes de 2048 x 2048 en 1024 tokens visuales, manteniendo detalles finos como texto pequeno, trazos delgados y coordenadas espaciales exactas. El decodificador activa solo unos 0,5B parametros por token, lo que reduce el coste computacional por token generado y permite sostener generaciones de mas de 10.000 tokens en tiempo real.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de un prefijo visual muy compacto (1024 tokens para una imagen de 2048 x 2048) con un decodificador MoE de computo activo bajo, disenada especificamente para el regimen de salida larga que exige la generacion de SVG complejos. El modelo soporta inferencia global a 2048 x 2048 sin tiling, y recomienda ajustar la temperatura segun el tipo de imagen: valores bajos (0-0,3) para CAD, diagramas y graficos que requieren consistencia geometrica exacta, y valores mas altos (0,5-0,8) para escenas naturales y fotos, para evitar bucles repetitivos.

## Capacidades

- Conversion de imagenes a SVG: redibuja cualquier imagen como un grafico vectorial estructurado y editable.
- Comprension visual de alta resolucion: procesa imagenes de 2048 x 2048 en 1024 tokens visuales, preservando texto pequeno, trazos finos y coordenadas espaciales.
- Generacion de secuencias largas: sostiene salidas de mas de 10.000 tokens en tiempo real gracias a la arquitectura MoE.
- Manejo de transparencias: compone pixeles alfa sobre blanco para evitar artefactos negros.
- Control de determinismo: modo greedy por defecto (do_sample=False en transformers, temperature=0 en vLLM) y ajuste de temperatura segun el tipo de imagen.
- Inferencia local: desplegable en GPU BF16 sin depender de APIs de modelos frontera.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Vectorizacion de logotipos y marcas: el modelo convierte un logotipo rasterizado en un SVG editable, preservando la geometria exacta gracias a la baja temperatura recomendada para detalles precisos. Util para equipos de diseno que necesitan archivos vectoriales escalables.
- Digitalizacion de planos CAD y diagramas tecnicos: con temperatura entre 0 y 0,3, el modelo mantiene la consistencia geometrica y el texto de planos, esquemas y diagramas de ingenieria, generando SVG que pueden editarse en herramientas vectoriales.
- Conversion de graficos y charts a SVG: informes y dashboards con graficos pueden transformarse en SVG editables para publicacion web, manteniendo etiquetas y ejes legibles gracias a la compresion de imagen de alta resolucion.
- Ilustracion vectorial de escenas naturales: con temperatura entre 0,5 y 0,8, el modelo genera trazos variados para fotos y escenas, util para crear ilustraciones vectoriales estilizadas a partir de imagenes.
- Automatizacion de pipelines de diseno: integrable via transformers o vLLM en flujos que conviertan lotes de imagenes a SVG, con generacion en tiempo real incluso en salidas de mas de 10.000 tokens.
- Prototipado rapido de assets web: desarrolladores pueden generar iconos y graficos SVG ligeros y escalables para interfaces, reduciendo el peso frente a imagenes raster.
- Despliegue en hardware local: al activar solo unos 0,5B parametros por token y requerir BF16, permite conversion de imagenes a SVG en estaciones de trabajo con GPU, sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos suman 3,34B parametros en BF16 (aproximadamente 6,7 GB en disco), por lo que la inferencia en BF16 requiere del orden de 7-8 GB de VRAM para los pesos, mas memoria para activaciones y KV cache.
- GPU recomendadas: se requiere una GPU compatible con BF16; la model card menciona una GPU libre con capacidad BF16, sin especificar modelos concretos.
- Cabe en GPU de consumo: previsiblemente si en GPUs de consumo con al menos 8-12 GB de VRAM en BF16, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (con trust_remote_code y attn_implementation="eager") y vLLM.
- Latencia y throughput: la model card afirma generacion en tiempo real mas alla de 10.000 tokens, sin cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG (Baidu) | 3,34B totales, ~0,5B activos | No disponible (salidas >10.000 tokens) | Imagen a SVG con MoE y DeepEncoder | MIT | Hugging Face, ModelScope, demo en Spaces |
| DeepSeek-OCR | No disponible | No disponible | OCR y comprension de documentos | No disponible | No disponible |
| Modelos frontera tipo GPT-6.2 Astra / Claude Fable 5.2 (citados en la model card) | No disponible | No disponible | Generacion multimodal general | Propietaria | APIs comerciales |

La comparativa se limita a las referencias mencionadas en la model card; no se dispone de datos de rendimiento comparativo entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado; en tareas de reconstruccion visual puede introducir trazos o elementos inexistentes, especialmente con temperaturas altas en escenas naturales.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el regimen de salida supera los 10.000 tokens, lo que exige gestionar contextos largos en el despliegue.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; conviene revisar los terminos del modelo base DeepSeek-OCR del que deriva.
- Caveats para produccion: requiere trust_remote_code en transformers y atencion eager; el repositorio tiene 0 descargas y 0 likes, y es un espejo no oficial (Grdffvff) del modelo de Baidu, por lo que se recomienda usar el repositorio oficial baidu/Unlimited-SVG. La fecha de creacion del repositorio (2026-12-09) y las referencias a modelos frontera no verificables exigen cautela sobre la madurez y procedencia del artefacto.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/Grdffvff/Unlimited-SVG
- Hugging Face (oficial): https://huggingface.co/baidu/Unlimited-SVG
- GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
