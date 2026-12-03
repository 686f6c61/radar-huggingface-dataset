# eaulerd/Unlimited-SVG

## Resumen

Unlimited SVG Works es un modelo multimodal vision-lenguaje desarrollado por Baidu que convierte imagenes en graficos vectoriales SVG estructurados y editables. A diferencia de aproximaciones basadas en APIs fronterizas, el modelo se apoya en una arquitectura DeepSeek-OCR con mezcla de expertos (MoE) que activa solo aproximadamente 0,5B parametros por token, lo que le permite sostener generacion de mas de 10.000 tokens en tiempo real sobre hardware local.

El modelo resuelve un cuello de botella concreto: generar un SVG completo de una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo donde los modelos densos se vuelven lentos y caros. Unlimited SVG lo aborda por dos vias: en la entrada, DeepEncoder comprime una imagen de 2048 x 2048 en solo 1024 tokens visuales preservando texto pequeno, trazos finos y coordenadas espaciales; en la decodificacion, la arquitectura MoE reduce el computo activo por token.

Con 3.336.106.240 parametros totales almacenados en safetensors (6,7 GB de repositorio), licencia MIT y pipeline image-text-to-text, es relevante ahora porque demuestra que la vectorizacion de imagenes a SVG de alta fidelidad puede ejecutarse en local sin depender de servicios propietarios, manteniendo precision geometrica en diagramas CAD, graficos y fotografias naturales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-OCR con mezcla de expertos (MoE), vision-lenguaje |
| Parametros totales | 3.336.106.240 |
| Parametros activos | aproximadamente 0,5B por token |
| Longitud de contexto | no disponible (soporta generaciones de mas de 10.000 tokens) |
| Tipos de cuantizacion | no disponible (inferencia documentada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre DeepSeek-OCR e incorpora dos componentes diferenciados. En la entrada, DeepEncoder comprime una imagen completa de 2048 x 2048 en 1024 tokens visuales, preservando detalles finos como texto pequeno, trazos delgados y coordenadas espaciales exactas, lo que reduce drasticamente el prefijo visual antes de comenzar la decodificacion. En la decodificacion, la arquitectura de mezcla de expertos activa solo aproximadamente 0,5B parametros por token, de modo que el computo disperso combinado con un prefijo visual minimo permite sostener generacion en tiempo real mas alla de los 10.000 tokens.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La inferencia documentada emplea `attn_implementation="eager"` y dtype BF16, con soporte de inferencia global a 2048 x 2048 sin mosaico (tiling).

## Capacidades

- Conversion de imagenes a SVG estructurado y editable, incluyendo reconstruccion de geometria, texto y trazos.
- Procesamiento de imagenes de alta resolucion: soporta inferencia global a 2048 x 2048 con reescalado del lado largo y centrado sobre lienzo gris.
- Preservacion de detalles finos: texto pequeno, trazos delgados y coordenadas espaciales exactas gracias a la compresion de DeepEncoder.
- Generacion de secuencias largas: mantiene generacion en tiempo real mas alla de 10.000 tokens.
- Manejo de imagenes con canal alfa: compone pixeles transparentes sobre blanco para evitar artefactos negros.
- Control de temperatura por tipo de imagen: valores bajos (0-0,3) para CAD, diagramas y graficos; valores altos (0,5-0,8) para escenas naturales y fotos.
- Modo greedy determinista por defecto (`do_sample=False` en Transformers, `temperature=0` en vLLM).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni otras capacidades multimodales (audio, video).

## Casos de uso

- Vectorizacion de planos CAD y diagramas tecnicos: con temperatura baja (0-0,3) el modelo preserva geometria precisa y texto, generando SVG editables que pueden importarse en herramientas de diseno vectorial para su posterior edicion.
- Conversion de graficos y charts a SVG: informes y dashboards pueden transformarse en graficos vectoriales escalables sin perdida de resolucion, manteniendo etiquetas y ejes legibles.
- Digitalizacion de logotipos e iconografia: imagenes con canal alfa se componen sobre blanco y se convierten en SVG editables, utiles para equipos de branding que necesitan activos vectoriales.
- Reconstruccion de ilustraciones y escenas naturales: con temperatura mas alta (0,5-0,8) se evitan bucles repetitivos y se generan trazos mas variados, adecuado para arte vectorial estilizado.
- Automatizacion de pipelines de diseno: al ejecutarse en local sobre GPU BF16 y soportar vLLM, puede integrarse en flujos batch que conviertan lotes de imagenes a SVG sin coste por token de API.
- Extraccion de contenido de capturas y documentos escaneados: la preservacion de texto pequeno y coordenadas permite reconstruir diagramas anotados y esquemas tecnicos como vectores editables.
- Prototipado en entornos con restricciones de privacidad: al ser desplegable localmente con licencia MIT, permite procesar imagenes sensibles sin enviarlas a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 6,7 GB en safetensors y la inferencia documentada usa BF16, por lo que se requiere una GPU con capacidad BF16 y memoria suficiente para los pesos completos mas el prefijo visual.
- GPU recomendadas: no se especifican modelos concretos; la documentacion exige una GPU compatible con BF16 y driver NVIDIA actualizado sobre x86-64 Linux.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano de pesos (6,7 GB) sugiere que podria caber en GPUs de consumo con suficiente VRAM en BF16, pero no se documenta.
- Opciones de despliegue: Transformers (version 4.46.3 documentada) y vLLM (con `temperature=0` para modo greedy). Tambien existe una demo en Hugging Face Spaces.
- Latencia y throughput: el modelo sostiene generacion en tiempo real mas alla de 10.000 tokens segun la model card; no se aportan cifras concretas de latencia ni tokens por segundo.
- Entorno: Python 3.12 con `uv`, torch 2.6.0, torchvision 0.21.0, tokenizers 0.20.3, safetensors 0.8.0, accelerate 1.16.0.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos de vectorizacion imagen-SVG con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; en tareas de reconstruccion visual puede generar trazos o texto inexactos, especialmente en escenas naturales con temperatura alta.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica y los idiomas soportados no estan disponibles.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; conviene revisar los terminos exactos del repositorio.
- Dependencia de `trust_remote_code=True`: la inferencia requiere ejecutar codigo remoto del repositorio, lo que implica revisar la implementacion antes de usarla en produccion.
- Requiere BF16 y GPU NVIDIA compatible; no se documenta soporte para CPU ni cuantizaciones de menor precision.
- El ajuste de temperatura es critico: valores inadecuados producen geometria imprecisa en diagramas o bucles repetitivos en fotos.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines agenticos sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/eaulerd/Unlimited-SVG
- Repositorio GitHub: https://github.com/baidu/Unlimited-SVG
- Modelo en Hugging Face (Baidu): https://huggingface.co/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
