# AI-KSK/minimax-h3-h25-hybrid-multiref-293

## Resumen

`AI-KSK/minimax-h3-h25-hybrid-multiref-293` no es un modelo de pesos en el sentido habitual, sino un paquete de material complementario para ComfyUI: un grafo de trabajo (workflow) en formato JSON que implementa una generación multi-referencia en 8 pasos sobre lo que el autor denomina "MiniMax H3 H25 Hybrid". El repositorio lo publica el usuario AI-KSK y su contenido principal es el archivo `MiniMax+H3+H25+Hybrid+多参8步最优实现.json`, acompañado de una imagen de portada promocional y enlaces a tutoriales en YouTube y Bilibili.

El tamaño del repositorio es de 0,0 GB, lo que confirma que no se distribuyen pesos, LoRAs ni medios de entrada: el propio autor indica que los pesos y los medios de entrada no están incluidos y que deben comprobarse las licencias por separado. El grafo consta de 47 nodos, 53 enlaces, 2 grupos y 28 tipos de nodo, y el muestreo se realiza mediante nodos de sampler personalizados (KSamplerSelectx1, SamplerCustomAdvancedx1) en lugar de un KSampler estándar.

La relevancia de esta ficha es limitada como modelo evaluable: no hay pipeline declarado, ni licencia, ni idiomas, ni descargas, ni resultados de inferencia. El autor declara explícitamente que no se ejecutó ninguna inferencia, no se generó clip, hoja de comparación ni medición de tiempos, y que las afirmaciones del vídeo sobre "mejor configuración" y nitidez son encuadre del propio autor. Cualquier evaluación de calidad debe hacerse por cuenta del usuario sobre el grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un grafo de ComfyUI, no un modelo con arquitectura declarada) |
| Parametros totales | no disponible (no se distribuyen pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se referencia un LoRA en `bf16` (`minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no se incluyen pesos; el artefacto principal es un workflow JSON de ComfyUI; el LoRA referenciado está en `.safetensors` |
| Tamano del repositorio | 0,0 GB |
| Nodos del grafo | 47 nodos, 53 enlaces, 2 grupos, 28 tipos de nodo |
| Sampler | nodos personalizados KSamplerSelectx1 y SamplerCustomAdvancedx1 (no KSampler estándar) |
| Pasos de generacion | 8 (según el nombre del LoRA y el título del workflow) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de red, datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación (RLHF/DPO). El repositorio no contiene pesos ni documentación técnica del modelo subyacente; únicamente describe la topología del grafo de ComfyUI: 47 nodos y 53 enlaces organizados en 2 grupos, con 28 tipos de nodo distintos, y un flujo de muestreo que pasa por nodos de sampler personalizados en lugar del KSampler convencional, motivo por el cual el autor no cita una tupla de pasos/CFG concreta.

El único componente de entrenamiento mencionado es un LoRA de terceros, `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors`, fijado a escala 1 en el grafo guardado. El nombre sugiere un adaptador de destilación para 8 pasos orientado a imagen-a-vídeo (fl2v), pero no se aporta información sobre su dataset, método de entrenamiento ni licencia. No hay innovaciones técnicas documentadas más allá del propio diseño del grafo multi-referencia.

## Capacidades

- Ejecución de un grafo de generación multi-referencia en 8 pasos dentro de ComfyUI, según la descripción del autor.
- Integración de un LoRA turbo de 8 pasos (`minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors`) a escala 1.
- Muestreo mediante nodos personalizados (KSamplerSelectx1, SamplerCustomAdvancedx1), lo que permite configuraciones que el KSampler estándar no expone.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se ha verificado ninguna capacidad mediante inferencia: el autor confirma que no se ejecutó el grafo, no se generó clip ni hoja de comparación.

## Casos de uso

- Replicación de tutoriales de vídeo: el paquete sirve para seguir los tutoriales de YouTube y Bilibili del autor y reproducir el grafo paso a paso en una instalación local de ComfyUI, comprobando por cuenta propia el resultado.
- Punto de partida para flujos multi-referencia: un equipo puede importar el JSON y adaptar los nodos de referencia múltiple a su propio pipeline de generación de imagen o vídeo, sustituyendo los modelos por los que tenga licenciados.
- Estudio de topologías de sampler personalizado: los 28 tipos de nodo y el uso de KSamplerSelectx1 y SamplerCustomAdvancedx1 permiten analizar cómo se encadena el muestreo cuando no se usa un KSampler convencional.
- Comparación de configuraciones de 8 pasos: útil para experimentar con destilación turbo a 8 pasos, siempre que el usuario aporte los pesos y mida tiempos y calidad por su cuenta, ya que el autor no los aporta.
- Docencia y formación en ComfyUI: el grafo, con 2 grupos y 47 nodos, puede emplearse como ejemplo didáctico de organización de un flujo complejo con referencias múltiples.
- Evaluación interna de licencias: dado que los pesos no se incluyen, el paquete obliga a un ejercicio previo de verificación de licencias de los modelos y LoRAs implicados antes de cualquier uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no se ejecutó inferencia, no se produjo clip, no se generó hoja de comparación y no se midieron tiempos, por lo que no existen datos de latencia, throughput ni calidad objetiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente de los pesos que el usuario aporte, que no se distribuyen en el repositorio.
- GPU recomendadas: no disponible por parte del autor.
- Compatibilidad con GPU de consumo: no disponible; no puede determinarse sin conocer el modelo base.
- Opciones de despliegue: ComfyUI es el entorno objetivo del workflow; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor confirma que no se realizaron mediciones de tiempos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables, y el artefacto no es un modelo con parámetros y contexto declarados, sino un grafo de ComfyUI, por lo que una comparación de parámetros, contexto, rendimiento y licencia carece de base.

## Limitaciones y advertencias

- No es un modelo con pesos: el repositorio contiene un workflow JSON y una imagen de portada, no artefactos de inferencia.
- Ausencia total de verificación: el autor declara que no se ejecutó inferencia, no hay clip, ni comparación, ni medición de tiempos.
- Las afirmaciones del vídeo sobre "mejor configuración" y nitidez son encuadre del autor, no resultados medidos.
- Pesos y medios de entrada no incluidos: las licencias de los modelos y del LoRA deben comprobarse por separado antes de cualquier uso.
- Licencia del repositorio no disponible, lo que impide determinar si se permite uso comercial del propio workflow.
- Idiomas no declarados y pipeline no disponible en la ficha de Hugging Face.
- Cero descargas y cero likes en el momento de la consulta, sin evidencia de uso por terceros.
- Contiene enlaces de afiliado (RunningHub y 88API) y un mirror en ModelScope; el autor declara que puede obtener comisión por registros.
- Riesgo de reproducibilidad: sin pesos ni versiones fijadas de los nodos personalizados, el grafo puede no ejecutarse igual en otra instalación.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-h25-hybrid-multiref-293
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-h25-hybrid-multiref-293
- Tutorial en YouTube: https://www.youtube.com/watch?v=9x-GKFry8OM
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1dygg6EE6W
- Publicación en RunningHub: https://www.runninghub.ai/post/2088221911972106242?inviteCode=rh-v1111
- Comparativa H25 en RunningHub: https://www.runninghub.ai/post/2088213692442173441?inviteCode=rh-v1111
- Materiales del creador (Quark): https://pan.quark.cn/s/07bdc81784ce
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
