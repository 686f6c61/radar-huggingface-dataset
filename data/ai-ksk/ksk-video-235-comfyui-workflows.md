# AI-KSK/ksk-video-235-comfyui-workflows

## Resumen

AI-KSK Episode 235 es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de pesos en si mismo. Lo publica el autor AI-KSK y contiene tres ficheros JSON de grafos de nodos, siete imagenes de portada y documentacion asociada, orientados a convertir personajes de anime en fotografias realistas y a acelerar la generacion a 8 pasos mediante un LoRA Turbo. Los grafos estan construidos sobre modelos de terceros de las familias Qwen-Image (Qwen-Image-Edit) y FLUX, y referencian tambien adaptadores como UltraReal (fine-tune de Anima Preview 1) y anima-turbo-lora-v0.1.

El problema que resuelve es la orquestacion: los grafos encadenan carga de pesos, LoRA, muestreo, segmentacion (SAM y YOLOv8 para caras), repintado con mascara y etapas de reescalado/restauracion, con 139 nodos en total repartidos en tres grafos (38, 18 y 83 nodos). Su relevancia es practica: sirve como referencia reproducible de configuraciones que el autor ejecuto realmente, incluyendo los ajustes problematicos y los errores encontrados.

Tamano del repositorio: 0,0 GB (no redistribuye pesos). Licencia del contenido del repositorio: Apache-2.0 para grafos y notas; los modelos referenciados tienen sus propias licencias de terceros. Idioma declarado: ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos de nodos ComfyUI sobre modelos de difusion de terceros (Qwen-Image / Qwen-Image-Edit y familia FLUX) |
| Parametros totales | no disponible (no redistribuye pesos; depende del modelo cargado en cada loader) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (pipeline text-to-image e image-to-image, no LLM conversacional) |
| Tipos de cuantizacion | fp32, fp8_e4m3fn, fp8 mixed, bf16, GGUF Q8_0 (segun los ficheros referenciados en los grafos) |
| Idiomas soportados | ingles (etiqueta de idioma del repo); los prompts pueden escribirse en otros idiomas, no verificado |
| Licencia | other (etiqueta de Hugging Face); el contenido del repositorio (grafos y notas) es Apache-2.0 segun la model card |
| Formato de pesos | safetensors, GGUF, .pt (YOLOv8), .pth (SAM); los pesos son de terceros y no se redistribuyen |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor: la model card indica explicitamente que los modelos base son de terceros, que AI-KSK no los entreno, no redistribuye sus pesos y no reclama su autoria. Lo que aporta el repositorio es el cableado (wiring) de los nodos, los ajustes y el registro de lo que fallo. Los grafos se construyen sobre Qwen-Image-Edit (variantes 2509 y 2511, con LoRA Lightning de 8 pasos y de 4 pasos) y sobre la familia FLUX (FLUX Klein 9B en fp8, con LoRA Turbo r128), ademas de UltraReal (fine-tune de Anima Preview 1 con sesgo hacia realismo) y anima-turbo-lora-v0.1.

La composicion de nodos de los grafos analizados es: SaveImage x12, PreviewImage x8, KSampler x7, LoraLoaderModelOnly x7, CLIPTextEncode x5 y VAELoader x5, entre otros. Se incluyen etapas dedicadas de reescalado/restauracion, repintado con mascara, segmentacion facial con bbox/face_yolov8m.pt, segmentacion general con sam_vit_b_01ec64.pth y codificadores de texto Qwen 2.5 VL 7B y Qwen 3 en versiones 0,6B y 8B. No se documenta ningun proceso de entrenamiento propio, RLHF ni DPO.

## Capacidades

- Generacion text-to-image de personajes de anime y su conversion a fotografia realista (anime-to-real) mediante el fine-tune UltraReal.
- Edicion de imagen guiada por instrucciones y por mascara (masked repaint) mediante Qwen-Image-Edit.
- Aceleracion del muestreo a 8 pasos y a 4 pasos con LoRAs Turbo/Lightning.
- Carga y conmutacion de adaptadores LoRA sin recablear el grafo (7 nodos LoraLoaderModelOnly).
- Segmentacion y reparacion por regiones: deteccion de caras con YOLOv8m, segmentacion con SAM ViT-B y reescalado/restauracion posterior.
- Comparativa de tres editores en un mismo grafo ("漫转真人多模型横评工作流", 83 nodos).
- Entradas: una o mas imagenes fijas y prompts de texto; salidas: imagenes PNG.
- No soporta tool calling, agentes, razonamiento multi-paso ni audio; no es un modelo de lenguaje.

## Casos de uso

- Conversion de arte de anime a fotografia realista: cargar "Anima UltraReal 真人质感动漫角色生成+脸部_手脚分割修复.json" y sustituir los loaders por los pesos locales para obtener retratos fotorrealistas de un personaje concreto.
- Restauracion por regiones de manos y caras: usar las etapas de segmentacion (YOLOv8m + SAM) y el repintado con mascara para corregir artefactos localizados sin regenerar toda la imagen.
- Generacion rapida de variantes en produccion ligera: el grafo de 18 nodos con el LoRA Turbo y 8 pasos reduce el coste de muestreo para iteracion rapida en prototipado de personajes.
- Evaluacion comparativa de editores: el grafo de 83 nodos confronta Qwen-Image-Edit 2509/2511 y FLUX Klein sobre la misma entrada, util para decidir que modelo integrar en un pipeline.
- Linea base reproducible para investigacion: los grafos se registran tal como se ejecutaron, con ajustes y fallos, lo que permite auditar configuraciones y semillas.
- Formacion y tutoriales: los tres grafos acompanan a un tutorial en Bilibili y YouTube y a copias ejecutables en RunningHub, utiles para ensenar el encadenado de nodos en ComfyUI.
- Integracion como plantilla en ComfyUI: los JSON pueden reutilizarse como esqueleto y adaptarse a otros fine-tunes cambiando unicamente los ficheros de peso en los loaders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se publica ninguna medida de tiempo de reloj (wall-clock) y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos cargados; los ficheros referenciados incluyen versiones fp32, bf16, fp8 y GGUF Q8_0, que reducen el consumo frente a fp32.
- GPU recomendadas: no disponibles en la informacion; los grafos con fp8 y GGUF Q8_0 apuntan a GPUs con soporte de fp8 y VRAM suficiente para modelos 9B (FLUX Klein) y Qwen-Image-Edit.
- Cabe en GPU de consumo: no confirmado; la model card no especifica modelos de GPU.
- Opciones de despliegue: ComfyUI (build reciente), con las extensiones rgthree-comfy y ComfyUI-LayerStyle; los grafos tambien tienen copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; la card rechaza dar numeros sin GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo entrenado sino un conjunto de grafos; no procede compararlo en parametros o contexto con otros modelos. Como referencia de la categoria de "workflows ComfyUI de anime-to-real", las alternativas serian otros repositorios de flujos, pero no se dispone de datos en la informacion proporcionada para una comparacion cuantitativa.

| Criterio | AI-KSK Episode 235 | Alternativas |
|---|---|---|
| Tipo | Grafos ComfyUI (JSON) | no disponible |
| Pesos incluidos | No (0,0 GB) | no disponible |
| Licencia del contenido | Apache-2.0 (grafos y notas) | no disponible |
| Modelos base | Qwen-Image-Edit, FLUX Klein, Anima Preview 1 + UltraReal | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al operar sobre modelos de terceros, heredan los sesgos de sus bases de datos de entrenamiento.
- Riesgo de alucinacion visual: los modelos de difusion pueden generar detalles anatomicos o de identidad incorrectos; el propio grafo incluye reparacion de caras y manos, lo que sugiere que el fallo es recurrente.
- Dependencia de nombres exactos de fichero: los grafos resuelven los pesos por nombre exacto; renombrar o mover subcarpetas rompe los loaders de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo.
- Apilamiento de LoRA: aplicar varios LoRA multiplica su efecto en lugar de mezclarlo; la card recomienda cargar un solo ajuste o estilo a la vez.
- Dependencia de version: los grafos son sensibles a la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- Licencias de terceros: los pesos referenciados (UltraReal, Qwen-Image-Edit, FLUX Klein, LoRAs, SAM, YOLOv8m) tienen sus propias condiciones; el repo no los redistribuye. Verificar la licencia de cada uno antes de uso comercial.
- Cobertura de idiomas: la etiqueta del repositorio es solo ingles; no se verifica el comportamiento con prompts en castellano.
- Sin benchmarks: no hay mediciones de tiempo ni calidad publicadas; cualquier estimacion de produccion debera medirse localmente con la GPU, resolucion y pasos reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-235-comfyui-workflows
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-235-comfyui-workflows
- Civitai, Anima 8 pasos: https://civitai.com/models/3066090
- Civitai, Anima UltraReal: https://civitai.com/models/3066091
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1d8dPBCErN/
- Tutorial en YouTube: https://www.youtube.com/watch?v=23YfGpuLgLI
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999012468563968?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999013601026048?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999014297280512?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/f2b25509534c
