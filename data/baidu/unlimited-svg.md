# baidu/Unlimited-SVG

## Resumen

Unlimited SVG Works es un modelo multimodal vision-lenguaje desarrollado por Baidu que convierte cualquier imagen en un fichero SVG estructurado y editable. Se presenta como una alternativa local y compacta a APIs fronterizas para una tarea concreta: la vectorizacion de imagenes complejas, donde una salida completa puede superar los 10.000 tokens. El modelo esta publicado en Hugging Face bajo el identificador `baidu/Unlimited-SVG` y esta construido sobre DeepSeek-OCR.

El planteamiento tecnico ataca el problema por dos extremos. En la entrada, DeepEncoder comprime una imagen de 2048 x 2048 en solo 1024 tokens visuales, preservando texto pequeno, trazos finos y coordenadas espaciales exactas. En la decodificacion, una arquitectura de mezcla de expertos (MoE) activa aproximadamente 0,5B parametros por token, lo que permite mantener generacion en tiempo real mas alla de los 10.000 tokens generados.

El modelo tiene 3.336.106.240 parametros totales segun los pesos en safetensors (unos 3,34B), se distribuye con licencia MIT y se integra en el ecosistema Transformers con codigo personalizado (`trust_remote_code=True`). Su relevancia actual radica en que hace viable la conversion imagen-a-SVG de larga duracion en hardware local, sin depender de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en DeepSeek-OCR, con encoder visual DeepEncoder y decodificador MoE (tag `deepseek_vl_v2`) |
| Parametros totales | 3.336.106.240 (~3,34B) |
| Parametros activos | ~0,5B por token (arquitectura MoE) |
| Longitud de contexto | No disponible de forma explicita; soporta generaciones de mas de 10.000 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el ejemplo de inferencia usa `torch_dtype=torch.bfloat16`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (`model*.safetensors`), libreria Transformers con `custom_code` |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-OCR y conserva su esquema de vision-lenguaje: un encoder visual (DeepEncoder) que proyecta la imagen a un prefijo compacto de tokens y un decodificador de lenguaje de tipo mezcla de expertos. La innovacion principal en la entrada es la compresion agresiva: una imagen de 2048 x 2048 se reduce a 1024 tokens visuales sin perder detalles finos como texto pequeno, trazos de un pixel o coordenadas espaciales exactas, lo que reduce drasticamente el coste de atencion sobre el prefijo visual.

En la salida, el decodificador MoE activa solo unos 0,5B parametros por token, de modo que el coste computacional por token generado se mantiene bajo incluso en secuencias de mas de 10.000 tokens, el regimen tipico de un SVG complejo. La inferencia se plantea con atencion `eager` y en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Conversion de imagen a SVG: redibuja imagenes como graficos vectoriales estructurados y editables.
- Comprension de detalles finos: texto pequeno, trazos finos y coordenadas espaciales exactas dentro de la imagen de entrada.
- Generacion de secuencias largas: mantiene la generacion mas alla de los 10.000 tokens, necesario para SVG de imagenes complejas.
- Inferencia global a 2048 x 2048 sin tiling, con redimensionado del lado largo y centrado en lienzo gris.
- Manejo de transparencias: el flujo de ejemplo compone los pixeles alfa sobre blanco antes de procesar.
- Control de muestreo por tipo de imagen: temperatura baja (0–0,3) para CAD, diagramas y graficos; temperatura alta (0,5–0,8) para escenas naturales y fotos.
- Salida determinista en modo greedy (`do_sample=False` en Transformers, `temperature=0` en vLLM).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Vectorizacion de logotipos y marcas: el modelo convierte un raster de un logotipo en SVG editable, util para manuales de marca y produccion grafica, gracias a su capacidad de preservar geometria y texto exactos con temperatura baja.
- Digitalizacion de planos CAD y diagramas tecnicos: con temperatura entre 0 y 0,3 conserva la consistencia geometrica y las etiquetas, lo que permite obtener planos vectoriales reutilizables en herramientas de diseno.
- Conversion de graficos y charts a formato vectorial: informes y dashboards generados como imagen pueden transformarse en SVG escalable para publicacion web o impresa.
- Reconstruccion de ilustraciones y escenas naturales: con temperatura entre 0,5 y 0,8 evita bucles repetitivos y produce trazos mas variados, adecuado para ilustracion artistica vectorial.
- Pipeline local de vectorizacion por lotes: al activar solo ~0,5B parametros por token y caber en una GPU consumer con BF16, permite procesar catalogos de imagenes en infraestructura propia sin coste por API.
- Preprocesado para edicion grafica: generar el SVG de una captura o figura permite a disenadores retocar el resultado en Illustrator o Inkscape en lugar de redibujar desde cero.
- Extraccion estructurada de diagramas con texto: la compresion a 1024 tokens visuales conserva texto pequeno, lo que facilita convertir esquemas con anotaciones en vectores con texto seleccionable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~3,34B parametros en BF16 los pesos ocupan aproximadamente 6,7 GB (coincide con el tamano del repo), a lo que hay que sumar el estado de activaciones y cache KV durante generaciones de mas de 10.000 tokens.
- GPU recomendadas: se requiere una GPU con soporte BF16; el ejemplo oficial asume una GPU NVIDIA libre con BF16 y drivers compatibles. No se especifican modelos concretos (A100, H100, RTX 4090).
- GPU consumer: el tamano de pesos en BF16 (~6,7 GB) es compatible con GPUs consumer de 12–16 GB o superiores, aunque el requisito exacto de VRAM para secuencias largas no esta documentado.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`, `attn_implementation="eager"`) y vLLM (el model card menciona `temperature=0` en peticiones vLLM). No se mencionan llama.cpp, Ollama ni TGI.
- Entorno de referencia: x86-64 Linux con `uv`, Python 3.12, torch 2.6.0, torchvision 0.21.0, transformers 4.46.3, tokenizers 0.20.3, safetensors 0.8.0, accelerate 1.16.0.
- Latencia y throughput: el model card afirma generacion en tiempo real mas alla de 10.000 tokens, pero no se publican cifras concretas de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion cualitativa del model card es frente a APIs propietarias de proposito general (mencionadas como GPT-6.2 Astra y Claude Fable 5.2), sin cifras que permitan una tabla objetiva.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Unlimited SVG | ~3,34B totales, ~0,5B activos | No disponible (generacion >10.000 tokens) | MIT | Hugging Face, ModelScope |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: en escenas naturales y fotos el modelo puede entrar en bucles repetitivos si se usa temperatura baja; el model card recomienda subirla a 0,5–0,8 en esos casos.
- Fidelidad geometrica: para CAD, diagramas y graficos se debe mantener temperatura baja (0–0,3); temperaturas altas degradan la precision de geometria y texto.
- Preprocesado obligatorio: la imagen debe redimensionarse al lado largo de 2048 px y centrarse en un lienzo gris de 2048 x 2048 sin tiling; las transparencias deben componerse sobre blanco para evitar fondos negros.
- Carga del modelo: requiere `trust_remote_code=True` y codigo personalizado, con atencion `eager` (sin kernels optimizados tipo flash-attention en el ejemplo oficial), lo que puede limitar el rendimiento.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad en texto no latino o no chino.
- Licencia: MIT permite uso comercial, pero el codigo personalizado y las dependencias deben auditarse antes de desplegar en produccion.
- Ambito limitado: el modelo esta especializado en conversion imagen-a-SVG; no se documentan capacidades generales de chat, razonamiento o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub: https://github.com/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Modelo en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
