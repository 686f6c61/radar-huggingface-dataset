# AI-KSK/minimax-h3-keyframe-timeline-two-graphs-300

## Resumen

El repositorio `AI-KSK/minimax-h3-keyframe-timeline-two-graphs-300` no contiene un modelo de IA en el sentido habitual (pesos, arquitectura y tokenizador), sino un paquete de flujos de trabajo (workflows) para ComfyUI orientados a la generacion de video con MiniMax H3. En concreto, agrupa dos grafos: uno para control de primer/ultimo fotograma con linea temporal de keyframes (FL2VA) y otro para generacion multi-referencia con beats narrativos de keyframe (Ref2VA). El autor es AI-KSK y el repositorio esta alojado en Hugging Face con un tamano de 0,0 GB, lo que confirma que no incluye pesos.

La relevancia de este paquete es practica: documenta la topologia de dos grafos de ComfyUI (80 nodos/128 enlaces y 87 nodos/141 enlaces respectivamente), con muestreo mediante nodos `SamplerCustomAdvanced` y `KSamplerSelect` en lugar de un unico `KSampler`, e incluye nodos de audio. No incorpora nodos LoRA. El autor advierte explicitamente de que no se ha ejecutado inferencia para este paquete: no hay clips renderizados, ni hojas de comparacion, ni mediciones de tiempo.

Por tanto, esta ficha describe un artefacto de orquestacion (JSON de workflow) y no un modelo con parametros, contexto o licencia de pesos. Los datos tecnicos de MiniMax H3 como modelo subyacente no se proporcionan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows de ComfyUI, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica (el paquete contiene JSON de workflow; los pesos no estan incluidos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un paquete de dos grafos de ComfyUI para video generativo con MiniMax H3. El grafo FL2VA tiene 80 nodos, 128 enlaces, 6 grupos y 35 tipos de nodo; el grafo Ref2VA tiene 87 nodos, 141 enlaces, 6 grupos y 40 tipos de nodo. Ambos emplean muestreo personalizado (`SamplerCustomAdvanced` x3, `KSamplerSelect` x1) con nodos de planificacion y guiado (`RandomNoise` x1, `BasicGuider` x3), y ninguno carga nodos LoRA (0). Ambos incluyen nodos de audio.

No hay informacion sobre datos de entrenamiento, tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), porque el repositorio no contiene un modelo entrenado. El autor indica que no se ha ejecutado inferencia para este paquete y que los pesos y medios de entrada no estan incluidos, por lo que cada licencia debe verificarse por separado.

## Capacidades

- Orquestacion de generacion de video con MiniMax H3 mediante ComfyUI.
- Control de primer y ultimo fotograma con linea temporal de keyframes (workflow FL2VA).
- Generacion multi-referencia con beats narrativos de keyframe (workflow Ref2VA).
- Soporte de nodos de audio en ambos grafos.
- Muestreo personalizado con multiples guiadores y ruido aleatorio.
- No incluye capacidades de texto, razonamiento, codigo ni tool calling: es un artefacto de workflow, no un LLM.
- No se documentan capacidades multilingues del modelo subyacente.

## Casos de uso

- Prototipado de pipelines de video generativo: usar los JSON como plantilla para montar un grafo de ComfyUI con MiniMax H3 y adaptar los nodos de muestreo a un caso concreto.
- Control de transiciones entre fotogramas: el workflow FL2VA permite definir primer y ultimo fotograma y una linea temporal de keyframes para guiar la interpolacion de movimiento.
- Generacion con multiples referencias visuales: el workflow Ref2VA sirve para escenas con varios elementos de referencia y beats narrativos de keyframe.
- Reproduccion de tutoriales: los enlaces a YouTube y Bilibili permiten seguir la explicacion del autor paso a paso sobre estos grafos.
- Base para experimentacion con audio: al incluir nodos de audio, el grafo puede reutilizarse en pruebas de sincronizacion audio-video.
- Comparacion de topologias de grafo: util para estudiar diferencias entre un enfoque FL2VA y uno Ref2VA en el mismo entorno ComfyUI.
- Integracion en RunningHub: los enlaces de RunningHub permiten ejecutar los flujos en la plataforma del autor (con codigo de invitacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto inferencia para este paquete: no hay clip renderizado, ni hoja de comparacion, ni mediciones de tiempo.

## Requisitos de hardware

- VRAM estimada: no disponible (depende de MiniMax H3 y de los pesos que se carguen, que no estan incluidos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (entorno para el que estan disenados los grafos); los workflows pueden ejecutarse tambien en RunningHub segun los enlaces del autor.
- Latencia y throughput: no disponibles; el autor no proporciona mediciones.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con parametros comparables, sino un paquete de workflows de ComfyUI; no se dispone de datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No contiene pesos ni modelo: es un paquete de JSON de workflow; el tamano del repo es 0,0 GB.
- No se ha ejecutado inferencia: no hay evidencia de que los grafos funcionen tal cual ni de la calidad del resultado.
- Los pesos y medios de entrada no estan incluidos; cada licencia debe verificarse por separado.
- Las portadas son imagenes promocionales generadas por IA, no salidas de los grafos.
- Licencia del repositorio no disponible; verificar antes de uso comercial.
- Los enlaces de RunningHub y 88API incluyen codigos de invitacion/afiliado que pueden beneficiar al autor.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma del modelo subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-keyframe-timeline-two-graphs-300
- Tutorial en YouTube: https://youtu.be/ZP3rffpcIXg
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1L4tn6WEVb/
- RunningHub (FL2VA): https://www.runninghub.ai/post/2095023418159714305?inviteCode=rh-v1111
- RunningHub (Ref2VA): https://www.runninghub.ai/post/2095021906982813697?inviteCode=rh-v1111
- ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-keyframe-timeline-two-graphs-300
- Civitai (FL2VA): https://civitai.com/models/3032741
- Civitai (Ref2VA): https://civitai.com/models/3032742
- Materiales del creador: https://pan.quark.cn/s/9ec095b95838
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
