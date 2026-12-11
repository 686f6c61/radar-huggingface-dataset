# AI-KSK/ksk-video-206-comfyui-workflows

## Resumen

AI-KSK/ksk-video-206-comfyui-workflows no es un modelo de lenguaje en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como material complementario de un tutorial en video. El contenido documenta una tecnica de generacion de video con LTX 2.3 que permite inyectar hasta cuatro keyframes (imagenes de referencia) en un mismo plano de 241 fotogramas y renderizarlo en tres pasadas sucesivas de muestreo. El checkpoint subyacente es `ltx-2.3-22b-dev.safetensors`, un modelo de video de aproximadamente 22.000 millones de parametros, combinado con un LoRA destilado.

La relevancia de este repositorio es practica: no aporta pesos nuevos ni un modelo entrenado desde cero, sino una receta reproducible (grafo de 76 nodos, cadenas de sigma concretas, reglas de colocacion de imagenes y control de resolucion) para obtener coherencia temporal entre varios keyframes en un solo clip. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0,0 GB y esta etiquetado como `license:other` e idioma `en`.

Conviene subrayar que la model card es fundamentalmente un conjunto de notas de tutorial, con enlaces a YouTube, Bilibili, ModelScope, Civitai y RunningHub, ademas de un enlace de afiliado a una plataforma de API (88API). No contiene resultados de benchmarks ni especificaciones formales del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no documenta la arquitectura de LTX 2.3; se infiere un modelo de generacion de video, dato no confirmado) |
| Parametros totales | aproximadamente 22B (inferido del nombre del checkpoint `ltx-2.3-22b-dev.safetensors`) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de video); ventana de generacion documentada: hasta 241 fotogramas por clip, con degradacion reportada mas alla de ~700 fotogramas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | other (licencia no detallada en la informacion disponible) |
| Formato de pesos | safetensors (checkpoint `ltx-2.3-22b-dev.safetensors`, LoRA `ltx-2.3-22b-distilled-lora-384.safetensors`, upscaler `ltx-2.3-spatial-upscaler-x2-1.0.safetensors`) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna de LTX 2.3. Lo que si documenta la model card es la configuracion del grafo de ComfyUI: 76 nodos, checkpoint de 22B, LoRA destilado aplicado con peso 0,5, y un esquema de muestreo en tres pasadas. La primera pasada usa el sampler `euler_ancestral_cfg_pp` con CFG 1 y una cadena de sigma de 9 valores (8 pasos reales). Las pasadas segunda y tercera usan `euler_cfg_pp` con CFG 1 y la cadena de sigmas `0.85, 0.7250, 0.4219, 0.0` (unos 3 pasos reales cada una). Los latentes iniciales son de 320x288x97, con audio de 97 fotogramas a 25 fps. Entre pasadas se emplea el upscaler espacial x2 `ltx-2.3-spatial-upscaler-x2-1.0.safetensors` y tres nodos de arrastre de latentes identicos que transfieren el latente escalado de una pasada a la siguiente.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La tecnica destacable no es de arquitectura sino de flujo: la inyeccion de hasta cinco imagenes en linea (veinte con una actualizacion local del nodo KJ), redimensionadas todas a la primera imagen, que se escala a un borde maximo de 1536. En la demo se usan 241 fotogramas con indices 0/60/120/180 y pesos 1/0,5/0,5/1. El tamano se controla en un unico nodo a 0,10 MP (opcionalmente 0,15 MP) porque despues se aplica un upscale x4. El recorte se hace al final, ya que el nodo KJ no coincide exactamente con el numero de fotogramas solicitado.

## Capacidades

- Generacion de video a partir de texto e imagenes de referencia, con el checkpoint LTX 2.3.
- Inyeccion de multiples keyframes (hasta 4 en la demo, hasta 5 imagenes en linea por defecto y hasta 20 con actualizacion del nodo KJ) en un mismo clip.
- Control de primer y ultimo fotograma (first/last frame) y de keyframes intermedios mediante indices y pesos.
- Muestreo en tres etapas con cadenas de sigma configurables y CFG 1.
- Upscaling espacial x2 entre pasadas y x4 posterior, con recorte final.
- Generacion de audio asociada al clip (97 fotogramas de audio a 25 fps segun el grafo).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no aplica a este tipo de modelo.
- Capacidades multilingues no documentadas; el idioma declarado es `en`.

## Casos de uso

- Produccion de clips con transiciones controladas entre keyframes: el flujo permite fijar cuatro imagenes en indices 0/60/120/180 con pesos 1/0,5/0,5/1 para que el video evolucione de forma consistente entre ellas, util para animaticos y prevision de escenas.
- Storyboarding animado: un estudio puede dibujar cuatro keyframes de una secuencia y generar el movimiento intermedio con LTX 2.3 en una sola pasada de 241 fotogramas, reduciendo el trabajo manual de interpolacion.
- Publicidad y contenido para redes: el control de resolucion en un unico nodo (0,10 MP) mas upscale x4 permite iterar rapido a baja resolucion y escalar solo la toma final.
- Prototipado de VFX: la inyeccion de keyframes con primer y ultimo fotograma definidos sirve para previsualizar la continuidad de un efecto antes de renderizarlo en alta calidad.
- Investigacion sobre muestreo multi-etapa: las cadenas de sigma y los samplers documentados (`euler_ancestral_cfg_pp`, `euler_cfg_pp`) permiten reproducir y comparar esquemas de 3 pasos frente a 8 pasos en la primera etapa.
- Docencia y formacion en ComfyUI: el grafo de 76 nodos y las reglas de colocacion son un material didactico concreto para ensenar inyeccion de keyframes y arrastre de latentes.
- Generacion de video con audio sincronizado: al producir 97 fotogramas de audio a 25 fps junto al clip, encaja en flujos de maquetas de video musical o narracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint es de aproximadamente 22B parametros, lo que en precision completa supera con holgura la memoria de cualquier GPU de consumo; no se documenta el uso de cuantizaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del checkpoint, se requiere hardware de clase profesional (A100, H100 o equivalentes), aunque esto es una inferencia y no un dato documentado.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio no indica que quepa en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: ComfyUI (el repositorio es precisamente un conjunto de workflows para ComfyUI). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El flujo ejecuta tres pasadas (8 + ~3 + ~3 pasos) mas upscaling, pero no se publican tiempos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de video comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Mas alla de ~700 fotogramas el autor reporta degradacion que no ha resuelto.
- La articulacion de extremidades es deficiente y el autor lo atribuye al entrenamiento del modelo, no al flujo.
- La tercera pasada aporta casi nada respecto a la segunda, segun el propio autor.
- El nodo KJ no coincide exactamente con el numero de fotogramas solicitado, por lo que hay que recortar al final.
- El repositorio no contiene pesos de modelo (tamano 0,0 GB); solo notas y referencias a workflows alojados en otras plataformas.
- Licencia `other` sin texto detallado: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- La model card incluye enlaces de afiliado y de invitacion (88API, RunningHub) con posible beneficio economico para el autor; deben tratarse como contenido promocional.
- No hay benchmarks, evaluaciones de sesgo ni documentacion de alucinacion o fidelidad; al ser un modelo de video, los riesgos se refieren a artefactos visuales, incoherencia temporal y sesgos en los datos de entrenamiento, no documentados.
- El idioma declarado es unicamente `en`; no se documenta soporte multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-206-comfyui-workflows
- YouTube: https://youtu.be/DzNy87BOkX4
- Bilibili: https://www.bilibili.com/video/BV1WvwkzjERN/
- RunningHub: https://www.runninghub.ai/post/2072999191670202368?inviteCode=rh-v1111
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-206-comfyui-workflows
- Civitai (workflow): https://civitai.com/models/3066055
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
- Recursos del creador en Quark: https://pan.quark.cn/s/211fdd2355a7
