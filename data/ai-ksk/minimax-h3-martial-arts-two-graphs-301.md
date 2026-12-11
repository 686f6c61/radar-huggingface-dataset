# AI-KSK/minimax-h3-martial-arts-two-graphs-301

## Resumen

`AI-KSK/minimax-h3-martial-arts-two-graphs-301` no es un modelo de pesos, sino un paquete de flujos de trabajo (workflows) para ComfyUI orientados a la generacion de video de artes marciales con el modelo MiniMax H3. El repositorio contiene dos grafos JSON: uno de condicionamiento por primer y ultimo fotograma (119 nodos, 111 enlaces, 24 grupos, 46 tipos de nodo) y otro de multiples fotogramas clave (138 nodos, 152 enlaces, 25 grupos, 49 tipos de nodo). El autor es AI-KSK, y el paquete se publica como estado guardado de una sesion de ComfyUI, sin pesos, sin clips de entrada y sin audio incluidos.

El interes practico del paquete esta en la pila de cinco LoRA que configura (una de textura filmica, una de movimiento de camara, dos de wushu y una turbo de 8 pasos) y en el uso de nodos `SetNode`/`GetNode` para compartir condicionamiento entre grupos sin cableados largos. El sampler guardado usa semilla fija `755708092963751`, 20 pasos, CFG 1, sampler `euler` y scheduler `simple` con denoise 1.

Es relevante ahora como referencia reproducible para quien quiera montar un pipeline de video de accion en ComfyUI con MiniMax H3, pero conviene subrayar que el propio autor declara que no se ejecuto ninguna inferencia para este paquete: no hay clip renderizado, ni hoja A/B, ni medicion de tiempos. El tamano del repositorio es de 0.0 GB, lo que confirma que solo contiene JSON e imagenes de portada generadas por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no incluye pesos; los grafos estan disenados para MiniMax H3 en ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no se incluyen pesos; se distribuyen archivos JSON de workflow de ComfyUI e imagenes JPG de portada |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni informacion sobre arquitectura, datos de entrenamiento o tecnicas de alineacion. Lo que se distribuye son dos grafos de ComfyUI. El primero, `MiniMax H3 武打工作流.json`, tiene 119 nodos y 111 enlaces; el segundo, `MiniMax H3 武打工作流（多关键帧）.json`, tiene 138 nodos y 152 enlaces. Ambos cargan audio y lo recortan dentro del grafo, alimentan la parte de referencia con un cargador de video y ensamblan los valores de linea temporal con nodos matematicos y enteros (2 en el primer grafo, 8 en el segundo).

La pila de LoRA guardada es identica en ambos grafos: `Minimax H3真实电影质感V0.1_FeiHouRemix_v0.6_compat_v001_T8.safetensors` a 0.5 en modelo y 1.0 en clip; `camera_motion_h3_lora_v1_3000_pruned.safetensors` a 0.3 y 1.0; `wushu_spatial_physics_clean_2500.safetensors` a 0.3 y 1.0; y `wushu_action_fl2va_v7_2000step_no_adaln.safetensors` a 0.4 y 1.0. El autor menciona ademas una LoRA turbo de 8 pasos cargada a 0.8 y una LoRA de grano filmico, aunque no detalla sus nombres de archivo en la lista principal. Existe una tension documentada por el propio autor: la pila carga la turbo de 8 pasos a 0.8, pero el sampler guardado indica 20 pasos, por lo que recomienda verificar el numero efectivo de pasos en la interfaz de ejecucion.

## Capacidades

- Generacion de video de artes marciales con condicionamiento por primer y ultimo fotograma en el primer grafo.
- Generacion con multiples fotogramas clave en el segundo grafo.
- Mezcla de cinco LoRA especializadas: textura filmica, movimiento de camara, fisica espacial de wushu, accion de wushu y turbo de 8 pasos.
- Pase opcional de movimiento de camara mediante la LoRA `camera_motion_h3_lora_v1_3000_pruned`.
- Carga y recorte de audio dentro del propio grafo.
- Entrada de video de referencia a traves de un cargador de video.
- Reutilizacion de condicionamiento entre grupos mediante `SetNode`/`GetNode`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue, porque el paquete no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de un pipeline de video de accion en ComfyUI: cargar el JSON en una instalacion con MiniMax H3 y las cinco LoRA referenciadas permite reconstruir exactamente la topologia guardada por el autor, util como punto de partida para experimentar con los pesos de cada LoRA.
- Prototipado de escenas de wushu con primer y ultimo fotograma: el primer grafo permite fijar el inicio y el final de una secuencia de combate, lo que sirve para generar transiciones controladas entre dos poses concretas.
- Animacion a partir de multiples fotogramas clave: el segundo grafo, con 138 nodos y 8 nodos de linea temporal, esta pensado para secuencias con mas de dos puntos de control, adecuado para coreografias con varios hitos.
- Ajuste de movimiento de camara: la LoRA de camara a 0.3 en modelo permite anadir un pase de movimiento sin reentrenar, util para dar dinamismo a planos de accion generados.
- Estudio de fisica espacial en escenas de artes marciales: la LoRA `wushu_spatial_physics_clean_2500` a 0.3 esta orientada a mantener coherencia espacial en los golpes y desplazamientos, un caso de uso directo para quien luche contra artefactos de geometria en video generado.
- Base para comparativas internas de pilas LoRA: al estar todos los valores de fuerza guardados, el paquete sirve como configuracion de referencia para A/B tests propios, aunque el autor advierte que no verifico la transferencia de esas fuerzas a material ajeno.
- Integracion en flujos de produccion con RunningHub: el autor enlaza paginas de RunningHub para ambos grafos, de modo que se puede ejecutar el workflow en la nube sin montar el entorno local, util para pruebas rapidas antes de invertir en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete no es una ejecucion de benchmark, ni una prueba de velocidad, ni una comparativa de calidad, y que no se ejecuto inferencia alguna: no hay clip renderizado, hoja A/B ni medicion de tiempos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete no incluye pesos ni documenta requisitos de memoria para MiniMax H3.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI es el entorno natural de los grafos; el autor ofrece ademas paginas de RunningHub para ejecucion en la nube. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de video.
- Latencia y throughput: no disponibles. No se realizo ninguna ejecucion para medirlos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros paquetes de workflows de video de artes marciales ni de modelos comparables de generacion de video, y el autor no establece comparaciones con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo ni de las LoRA: solo JSON de workflow e imagenes de portada. Hay que obtener cada peso por separado y comprobar su licencia de forma individual.
- No se ejecuto inferencia para este paquete, por lo que no hay evidencia de que los grafos funcionen tal cual ni de la calidad del resultado.
- La portada incluida es un fotograma promocional generado por IA con marca de agua de plataforma, no una salida del workflow.
- Existe una inconsistencia entre la LoRA turbo de 8 pasos cargada a 0.8 y el sampler guardado a 20 pasos; el autor recomienda verificar el numero efectivo de pasos en la interfaz antes de fiarse de los valores guardados.
- Las fuerzas de las LoRA son los valores guardados en los widgets; su transferencia a material propio es una cuestion de prompt y movimiento que el paquete no verifica.
- Las afirmaciones del titulo del video sobre movimiento y "mezcla de tres LoRA" son el marco del autor; el grafo en realidad carga cinco LoRA (accion de wushu, fisica espacial de wushu, movimiento de camara, turbo y grano filmico).
- El paquete incluye enlaces de afiliado (RunningHub y 88API) que pueden beneficiar economicamente al autor; conviene tenerlo en cuenta al evaluar la independencia de las recomendaciones.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, ni restricciones de licencia para uso comercial, porque el paquete no es un modelo de lenguaje ni incluye pesos con licencia declarada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-martial-arts-two-graphs-301
- Tutorial en YouTube: https://youtu.be/3Ak4mkrhOrY
- Espejo en Bilibili: https://www.bilibili.com/video/BV1rBty6AENs/
- Pagina de RunningHub (grafo simple): https://www.runninghub.ai/post/2096152360778584065?inviteCode=rh-v1111
- Pagina de RunningHub (multiples fotogramas clave): https://www.runninghub.ai/post/2095907246101291010?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/minimax-h3-martial-arts-two-graphs-301
- Civitai (grafo simple): https://civitai.com/models/3032693
- Civitai (multiples fotogramas clave): https://civitai.com/models/3032
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
