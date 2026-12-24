# AI-KSK/minimax-h3-pdd-openvdn-lightx2v-303

## Resumen

AI-KSK/minimax-h3-pdd-openvdn-lightx2v-303 es un paquete de flujos de trabajo (workflows) para ComfyUI que orquesta la generacion de video con el modelo MiniMax H3, un modelo de referencia-a-video (reference-to-video). El repositorio lo mantiene AI-KSK y no entrenа ni redistribuye los pesos del modelo: su aportacion es el cableado de nodos, la configuracion de los grafos y el registro de los ajustes que se ejecutaron.

El paquete incluye seis grafos exportados que cubren tres rutas de aceleracion (PDD, OpenVDN y LightX2V), cada una con variantes de referencia-a-video y de video entre primer y ultimo fotograma. Los grafos suman 121 nodos en total y producen MP4 mediante VideoHelperSuite.

Es relevante porque documenta configuraciones de inferencia de 4 y 8 pasos para MiniMax H3 en ComfyUI, lo que permite reproducir rutas de generacion de video con modelos de terceros sin reconstruir el grafo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de workflows sobre MiniMax H3; no incluye pesos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a weights int8 (`int8_convrot`), bf16 y `nvfp4_awq` en los grafos |
| Idiomas soportados | en, zh (segun etiquetas del repositorio) |
| Licencia | Apache-2.0 (contenido del repositorio: grafos y notas); modelos de terceros bajo sus propios terminos |
| Formato de pesos | safetensors (referenciados por nombre de archivo, no redistribuidos) |

## Arquitectura y entrenamiento

Este repositorio no es un modelo con pesos entrenados por AI-KSK, sino un conjunto de seis grafos de ComfyUI construidos sobre MiniMax H3 (miniMax H3 reference-to-video). Los grafos se exportan tal como se ejecutaron, sin limpieza de estructura, e incluyen nodos `VAELoader`, `LoadImage`, `CLIPLoader`, `SamplerCustomAdvanced`, `RandomNoise` y `BasicGuider`, con dos nodos cargadores de LoRA que permiten intercambiar adaptadores sin recablear el grafo.

Los grafos referencian por nombre de archivo los pesos de terceros de MiniMax H3 (variantes FL2VA, Ref2VA, audio VAE, video VAE, FL2V turbo 4-step, Ref2V turbo 4-step, cuantizaciones int8 y el codificador `qwen3vl_32b_minimax_h3_nvfp4_awq`). No se dispone de datos sobre arquitectura, tokens de entrenamiento ni metodo de alineamiento del modelo base.

## Capacidades

- Generacion de video a partir de imagenes de referencia (reference-to-video) y de video entre primer y ultimo fotograma.
- Rutas de aceleracion de 4 pasos (LightX2V) y 8 pasos (PDD, OpenVDN DMD8).
- Carga de adaptadores LoRA para ajuste de estilo o comportamiento.
- Ensamblaje de MP4 mediante VideoHelperSuite (`VHS_VideoCombine`).
- Soporte de las etiquetas de idioma en y zh en el repositorio.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Generacion de video de referencia en ComfyUI: abrir el grafo `MiniMax H3｜LightX2V 4步｜参考生视频.json`, cargar la imagen de referencia y generar un clip MP4 con 4 pasos de inferencia.
- Interpolacion entre primer y ultimo fotograma: usar los grafos de tipo 首尾帧视频 para producir una transicion a partir de dos imagenes.
- Reproduccion de experimentos de aceleracion: los seis grafos conservan los ajustes originales, lo que permite comparar rutas PDD, OpenVDN y LightX2V en las mismas condiciones.
- Ajuste mediante LoRA: los dos cargadores de LoRA permiten probar adaptadores diferentes sin rehacer el grafo.
- Integracion en pipelines de ComfyUI: los grafos son JSON exportados y pueden encolarse desde una API de ComfyUI para generar video de forma programatica.
- Revision de resultados intermedios: los grafos encadenados permiten reejecutar solo la etapa fallida en lugar de rehacer toda la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explicitamente que no publica ninguna medida de tiempo de ejecucion y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- ComfyUI en una version reciente como entorno principal.
- Extension ComfyUI-VideoHelperSuite para el ensamblaje de MP4.
- VRAM estimada: no disponible. La informacion menciona variantes int8 y nvfp4/awq que reducen el consumo, pero no cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (local) y copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/minimax-h3-pdd-openvdn-lightx2v-303 | No disponible | No disponible | No disponible | Apache-2.0 (repo) | Hugging Face |
| MiniMax H3 (modelo base) | No disponible | No disponible | No disponible | No disponible | Pesos de terceros referenciados, no redistribuidos |
| PDD / OpenVDN / LightX2V (rutas de aceleracion) | No disponible | No disponible | No disponible | No disponible | Referenciadas en los grafos |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; renombrar los archivos rompe los cargadores.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una version puede fallar en otra sin cambios en el JSON.
- No se redistribuyen los pesos de MiniMax H3; los modelos de terceros tienen sus propios terminos y hay que consultarlos antes de uso comercial.
- El repositorio no publica medidas de rendimiento ni comparativas reproducidas.
- Las etiquetas de idioma del repositorio son en y zh; no hay garantia para otros idiomas en los prompts.
- El repositorio se describe como un paquete estatico, no como un ranking reproducido.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-pdd-openvdn-lightx2v-303
- ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-pdd-openvdn-lightx2v-303
- Bilibili (tutorial en chino): https://www.bilibili.com/video/BV16DYL6FEsh/
- YouTube: https://www.youtube.com/watch?v=g3QmFCf2dF4
- RunningHub: https://www.runninghub.ai/post/2098317959839174657?inviteCode=rh-v1111
- RunningHub: https://www.runninghub.ai/post/2098317966491340801?inviteCode=rh-v1111
- RunningHub: https://www.runninghub.ai/post/2098317972656971777?inviteCode=rh-v1111
- RunningHub: https://www.runninghub.ai/post/2098317979074260993?inviteCode=rh-v1111
- RunningHub: https://www.runninghub.ai/post/2098324169208721410?inviteCode=rh-v1111
- RunningHub: https://www.runninghub.ai/post/2098324174329966593?inviteCode=rh-v1111
- 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
