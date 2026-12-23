# AI-KSK/ksk-video-216-comfyui-workflows

## Resumen

Este repositorio de Hugging Face no contiene un modelo de pesos, sino un conjunto de workflows de ComfyUI publicados por AI-KSK como material complementario del episodio 216 de su serie de tutoriales. El repositorio incluye un unico archivo de flujo de trabajo en formato JSON (`LTX 2.3 循环采样放大优化.json`) con 45 nodos, cuatro imagenes de portada y notas en ingles que documentan el proceso de montaje. El flujo implementa una tuberia de control de video con LTX 2.3 IC-LoRA a la que se anade una segunda pasada de video-a-video para escalado mediante muestreo en bucle.

El interes practico del repositorio radica en que documenta una solucion concreta a un problema recurrente: el control de video con IC-LoRA en LTX 2.3 produce artefactos que se corrigen anadiendo una pasada de upscale. Los grafos hacen referencia a pesos de terceros (LTX-2 19B, LTX 2.3 22B destilado y el codificador de texto Gemma 3 12B en fp8) que no se redistribuyen en el repositorio. No se trata, por tanto, de un modelo evaluable en terminos de parametros o benchmarks, sino de una receta reproducible de inferencia.

La relevancia actual es limitada fuera del ecosistema ComfyUI: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y su utilidad depende de disponer de los pesos de LTX-2/LTX 2.3 y de una version concreta de ComfyUI con los nodos nativos LTX-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows de ComfyUI; los grafos invocan LTX-2 / LTX 2.3, un stack de video de 19B-22B con codificador de texto Gemma 3) |
| Parametros totales | No disponible (no es un modelo; los pesos referenciados son LTX-2 19B, LTX 2.3 22B destilado y Gemma 3 12B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian `gemma_3_12B_it_fp8_e4m3fn.safetensors`, es decir, fp8 e4m3fn para el codificador de texto) |
| Idiomas soportados | Ingles (etiqueta `en` en el repositorio) |
| Licencia | `other` en metadatos de Hugging Face; el contenido del repositorio (grafos y notas) se declara Apache-2.0, mientras que los modelos referenciados son de terceros bajo sus propios terminos |
| Formato de pesos | No aplica (el repositorio no contiene pesos; los grafos resuelven archivos `.safetensors` por nombre exacto) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica ningun modelo. Lo que contiene es un grafo de ComfyUI de 45 nodos construido sobre LTX-2 (stack de video de 19B con codificador de texto Gemma 3), con una composicion de nodos que incluye cuatro `LoraLoaderModelOnly`, cuatro `ManualSigmas`, tres `CLIPTextEncode`, dos `CFGGuider`, dos `VAEEncodeTiled` y dos `RandomNoise`. Los archivos de pesos referenciados por nombre exacto dentro de los grafos son `gemma_3_12B_it_fp8_e4m3fn.safetensors`, `ltx-2-19b-distilled-lora-384.safetensors`, `ltx-2-19b-ic-lora-detailer.safetensors` y `ltx-2.3-22b-distilled.safetensors`.

La innovacion tecnica que documenta el episodio es la adicion de una segunda pasada de video-a-video para escalado con muestreo en bucle, que repara los artefactos del control de video con IC-LoRA en LTX 2.3. El repositorio incluye un unico grafo exportado tal cual se ejecuto, sin limpieza posterior, y conserva los ajustes que el autor califica de incomodos. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni sobre innovaciones en la arquitectura de los modelos subyacentes, que son de terceros.

## Capacidades

- Generacion y edicion de video a partir de imagenes fijas, video fuente y prompts de texto.
- Control de video mediante IC-LoRA, con senales de pose, profundidad y bordes tipo Canny (segun las etiquetas del repositorio).
- Escalado video-a-video en una segunda pasada con muestreo en bucle.
- Carga de adaptadores LoRA intercambiables sin recablear el grafo (cuatro nodos `LoraLoaderModelOnly`).
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje, sino un grafo de inferencia de video.
- Capacidades multilingues: no disponibles; el repositorio esta etiquetado como ingles.

## Casos de uso

- Correccion de artefactos en control de video con IC-LoRA: la segunda pasada de video-a-video con muestreo en bucle se aplica sobre la salida del primer control para reducir los defectos tipicos de LTX 2.3 con IC-LoRA, manteniendo la coherencia temporal del video fuente.
- Prototipado de pipelines de video en ComfyUI: el grafo exportado con 45 nodos sirve como plantilla reproducible para experimentar con combinaciones de LoRA, sigmas manuales y guiado CFG antes de consolidar un flujo propio.
- Escalado de video generado: la pasada de upscale video-a-video permite subir resolucion de clips generados a baja resolucion sin regenerar desde cero, reutilizando el video intermedio como condicionamiento.
- Control de movimiento por pose o profundidad: las etiquetas `pose`, `depth` y `canny` indican que el grafo esta pensado para condicionar la generacion con mapas de control extraidos de un video de referencia.
- Reproduccion de resultados de tutoriales: el repositorio conserva los ajustes exactos de la ejecucion grabada y las cuatro imagenes de portada son fotogramas reales de esa ejecucion, lo que permite verificar visualmente si la reproduccion coincide.
- Integracion en flujos de postproduccion: el ensamblaje a MP4 via VideoHelperSuite permite encadenar la salida del grafo con etapas posteriores de montaje o composicion sin exportar fotogramas intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica mediciones de tiempo de reloj porque el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, y que cualquier cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. Los grafos referencian un modelo de video de 19B-22B y un codificador de texto Gemma 3 12B en fp8, lo que en la practica exige GPUs de gama alta o estrategias de offload.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los pesos referenciados, el rango esperable es de GPUs de datacenter (A100, H100) o GPUs de consumo de gama alta con offload, pero el repositorio no lo especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos nativos LTX-2 y la extension ComfyUI-VideoHelperSuite. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de grafo.
- Latencia y throughput: no disponibles; el autor descarta publicar cifras sin parametros de resolucion, pasos y offload.

## Comparativa con modelos similares

| Aspecto | AI-KSK ksk-video-216-comfyui-workflows | Workflows de LTX-2 en ComfyUI (genericos) | Repositorios de pesos LTX-2 / LTX 2.3 |
|---|---|---|---|
| Tipo de artefacto | Grafo JSON de 45 nodos y notas | Grafos de ejemplo de la comunidad | Pesos del modelo |
| Parametros | No aplica | No aplica | 19B (LTX-2) y 22B (LTX 2.3 destilado) |
| Contexto | No aplica | No aplica | No disponible |
| Rendimiento | Sin benchmarks publicados | Sin benchmarks publicados | No disponible en esta ficha |
| Licencia | Apache-2.0 para el contenido del repositorio; `other` en metadatos | Variable segun autor | Terminos propios de terceros |
| Disponibilidad | Publico en Hugging Face, con copias en ModelScope, Civitai y RunningHub | Amplia en la comunidad | Publica bajo los terminos del proveedor |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas; la comparativa se limita al tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos locales se renombran o se colocan en otra subcarpeta, los cargadores fallan, en silencio o de forma explicita segun el nodo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos; los modelos referenciados son de terceros y estan sujetos a sus propios terminos, por lo que el uso comercial requiere revisar las licencias de LTX-2, LTX 2.3 y Gemma 3.
- La licencia de los metadatos de Hugging Face figura como `other`, mientras que el contenido del repositorio se declara Apache-2.0; conviene verificar ambos extremos antes de reutilizar el material.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y el autor no ha publicado mediciones de rendimiento ni validacion independiente.
- El codigo y las notas estan en ingles, con nombres de archivo en chino; no hay documentacion en castellano.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision, lo que no afecta al contenido tecnico pero conviene tener en cuenta al evaluar la neutralidad de las recomendaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-216-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1gaSfBgEqz/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=wh-UA7B0q3c
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999150142398464?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999150641520640?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/211fdd2355a7
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-216-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/3066145
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
