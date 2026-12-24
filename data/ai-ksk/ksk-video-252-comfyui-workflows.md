# AI-KSK/ksk-video-252-comfyui-workflows

## Resumen

AI-KSK Episode 252 es un repositorio de flujos de trabajo (workflows) para ComfyUI que implementa el uso del decodificador de difusión en píxeles PiD para convertir una generación de aproximadamente un megapíxel (1 MP) directamente en una salida de 2K o 4K sin necesidad de recurrir a un upscaler independiente. Lo publica el usuario AI-KSK dentro de su serie de episodios y no constituye un modelo entrenado por el autor: el repositorio contiene únicamente los grafos JSON, las notas de configuración y ocho imágenes de portada extraídas de la ejecución real.

El paquete incluye cuatro grafos orientados a distintos modelos base de generación de imagen: FLUX.1 Dev, FLUX.2 Dev, SD3.5 Large y Z-Image Turbo (un modelo de imagen de 8 pasos). En total son 63 nodos distribuidos en los cuatro grafos, con bloques `PiDPrepare`, `PiDSample` y `PiDFinalize` que encapsulan la preparación, el muestreo y el cierre del decodificador PiD.

Su relevancia práctica reside en que documenta un patrón concreto de ampliación directa a 4K en ComfyUI, dejando las configuraciones tal como se ejecutaron (incluidos los ajustes problemáticos) y enlazando copias ejecutables en RunningHub y espejos en ModelScope y Civitai. No incluye pesos ni benchmarks de tiempo de ejecución propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flujos de trabajo de ComfyUI (grafos JSON) sobre modelos de difusión de terceros; no es un modelo entrenado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los grafos referencian pesos en fp8, fp8_scaled, fp8mixed y bf16 de terceros) |
| Idiomas soportados | en |
| Licencia | other (contenido del repositorio bajo Apache-2.0 segun la model card; los modelos de terceros se rigen por sus propios terminos) |
| Formato de pesos | no disponible (el repositorio no redistribuye pesos; los grafos referencian archivos .safetensors por nombre exacto) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio. Los cuatro grafos delegan la generacion en modelos base de terceros: Z-Image Turbo (modelo de imagen de 8 pasos), la familia FLUX (FLUX.1 Dev y FLUX.2 Dev) y SD3.5 Large. Sobre ellos se inserta el decodificador de difusion en pilos (pixel diffusion decoder, PiD) mediante los nodos `PiDPrepare`, `PiDSample` y `PiDFinalize`, que permiten pasar de un latente de aproximadamente 1 MP a una imagen final de 2K o 4K sin un upscaler separado.

Los pesos referenciados por nombre de archivo son `ae.safetensors`, `flux1-dev-fp8.safetensors`, `flux2-vae.safetensors`, `flux2_dev_fp8mixed.safetensors`, `mistral_3_small_flux2_fp8.safetensors`, `qwen_3_4b.safetensors`, `sd3.5_large_fp8_scaled.safetensors` y `z_image_turbo_bf16.safetensors`. Se introducen 63 nodos en los cuatro grafos (`CLIPTextEncode` x8, `SaveImage` x8, `Note` x6 y tres bloques PiD repetidos cuatro veces). No se aportan datos sobre entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO porque no es un modelo entrenado en este repositorio.

## Capacidades

- Generacion de imagen a partir de texto (prompts de texto como entrada, PNG como salida).
- Decodificacion directa del latente a 2K/4K mediante el decodificador PiD, sin upscaler adicional.
- Cuatro rutas de generacion: FLUX.1 Dev, FLUX.2 Dev, SD3.5 Large y Z-Image Turbo (version rapida de 8 pasos).
- Configuracion reproducible: cada archivo JSON es la version que se ejecuto realmente, con los ajustes de cada grafo documentados.
- Notas incrustadas en la propia grafica (`Note` x6) para explicar decisiones de configuracion.
- Requiere resolucion de pesos por nombre exacto, con emparejamiento de cargadores HIGH/LOW donde aplique.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues mas alla del ingles de los prompts.

## Casos de uso

- Flujos de ampliacion y produccion directa a 4K en ComfyUI: usar los grafos FLUX.1 Dev o FLUX.2 Dev para generar a ~1 MP y decodificar directamente a 4K sin un modelo de upscaling adicional, reduciendo el numero de nodos y de modelos en memoria.
- Generacion rapida iterativa: el grafo de Z-Image Turbo (8 pasos) permite prototipar prompts para arquitectura o diseno con un ciclo de generacion corto antes de pasar a los grafos de mayor calidad.
- Integracion en pipelines de contenido editorial: el grafo de SD3.5 Large sirve para generar ilustraciones con una tuberia de carga y resolucion bien delimitada al tratarse de una ruta publicada por el autor con resultados reales.
- Evaluacion comparativa de calidad entre modelos base: mantener las cuatro grafos con las mismas condiciones y el mismo decoder PiD permite comparar FLUX.1, FLUX.2, SD3.5 y Z-Image sobre la misma resolucion final.
- Reproduccion de ejecuciones fallidas: las notas y grafos incluyen los ajustes tal como se ejecutaron, lo que facilita diagnosticar por que fallo una configuracion concreta abriendo solo el grafo implicado.
- Implantacion como referencia en una instancia propia de ComfyUI: los grafos se cargan tal cual en una build reciente de ComfyUI, indicando el nodo que falta si no esta instalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explicitamente que no se publican mediciones wall-clock porque el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base elegido (FLUX.1 Dev, FLUX.2 Dev, SD3.5 Large o Z-Image Turbo), de los pesos fp8/bf16 referenciados y de los ajustes de offload del grafo.
- GPU recomendadas: no disponibles de forma especifica en el repositorio. Los modelos referenciados (FLUX.1/FLUX.2, SD3.5 Large) requieren en la practica GPU de gama alta o profesional; no se cita una lista concreta.
- Cabe en GPU de consumo: no disponible; no se indican modelos ni configuraciones de consumo.
- Opciones de despliegue: ComfyUI con build reciente, nodos personalizados para que el programa listara cualquier clase que falte, y copias ejecutables en RunningHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a generacion de imagen.
- Latencia y throughput: no disponible; sin numeros publicados.

## Comparativa con modelos similares

| Criterio | AI-KSK Episode 252 | FLUX.1 Dev (referenciado) | SD3.5 Large (referenciado) | Z-Image Turbo (referenciado) |
|---|---|---|---|---|
| Tipo | Grafos ComfyUI + decoder PiD | Modelo de imagen | Modelo de imagen | Modelo de imagen de 8 pasos |
| Parametros | no disponible (no es un modelo) | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Rendimiento | no disponible (sin benchmarks) | no disponible | no disponible | no disponible |
| Licencia | other (contenido del repo bajo Apache-2.0) | propia del proveedor | propia del proveedor | propia del proveedor |
| Disponibilidad | Repositorio HF, ModelScope, Civitai y RunningHub | Pesos de terceros, no redistribuidos aqui | Pesos de terceros, no redistribuidos aqui | Pesos de terceros, no redistribuidos aqui |

La comparativa con modelos del mismo tipo (grafos ComfyUI para 4K directo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no aporta pesos propios, no se puede descargar un checkpoint y su utilidad depende de que el usuario consiga los pesos de terceros referenciados.
- Resolucion de pesos por nombre exacto: si los archivos se renombran o se colocan en otra carpeta, los cargadores fallan; la model card lo senala como la causa mas frecuente de error.
- Dependencia de versiones: los grafos que funcionan en una build de ComfyUI pueden fallar en otra sin cambios en el JSON.
- Dependencias no empaquetadas: los nodos personalizados no se distribuyen y ComfyUI debe avisar de las clases que falten.
- Nulo respaldo datos de rendimiento (latencia, throughput, calidad) cuando la model card declara que no publica mediciones.
- Licencia ambigua: el contenido del repositorio se declara Apache-2.0, pero el campo de licencia global del repositorio es "other" y los modelos referenciados tienen sus propios terminos; revisar antes de uso comercial.
- No hay soporte de idioma distinto del ingles en los prompts, ni de tareas distintas de generacion de imagen desde texto.
- Posible alucinacion visual en las salidas: generacion de imagen, sin garantia de fidelidad a la indicacion mas alla de lo que permitan los modelos base y no verificable con los datos aportados.
- Se debe validar el cumplimiento de los terminos de terceros (FLUX, SD3.5, Z-Image, PiD) antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AI-KSK/ksk-video-252-comfyui-workflows
- Tutorial en Bilibili (en chino): https://www.bilibili.com/video/BV1tsVH6kEBJ/
- Tutorial en YouTube: https://www.youtube.com/watch?v=nPt4IJ03Y9Q
- RunningHub (copia ejecutable 1): https://www.runninghub.ai/post/2059961769686294530?inviteCode=rh-v1111
- RunningHub (copia ejecutable 2): https://www.runninghub.ai/post/2059961777689030657?inviteCode=rh-v1111
- RunningHub (copia ejecutable 3): https://www.runninghub.ai/post/2059961785033256961?inviteCode=rh-v1111
- RunningHub (copia ejecutable 4): https://www.runninghub.ai/post/2059961793564471298?inviteCode=rh-v1111
- RunningHub (copia ejecutable 5): https://www.runninghub.ai/post/2072998923784200192?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-252-comfyui-workflows
- Civitai (FLUX.1 Dev PiD Direct 4K JSON): https://civitai.com/models/3064889
- Civitai (FLUX.2 Dev PiD Direct 4K JSON): https://civitai.com/models/3064890
- Enlace de afiliado 88API (mencionado en la model card): https://88api.ai/sign-up?aff=usx3
