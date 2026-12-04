# AI-KSK/ksk-video-334-comfyui-workflows

## Resumen

AI-KSK/ksk-video-334-comfyui-workflows no es un modelo de pesos, sino un repositorio que distribuye un workflow de ComfyUI en formato JSON para la generación de vídeo de danza de larga duración con MiniMax H3. Lo publica el usuario AI-KSK y su contenido se limita a un grafo de 272 nodos y a las imágenes de portada del episodio; el propio autor indica que no incluye pesos de modelo. El repositorio tiene 0 GB de tamaño, lo que confirma que no aloja ningún checkpoint.

El workflow encadena dos técnicas sobre MiniMax H3: un condicionamiento en relé llamado AddGuide, que propaga la referencia de personaje y la intención de movimiento entre segmentos para mantener la identidad a lo largo de minutos de metraje, y una aceleración de muestreo denominada SelfLift de 8 pasos, que destila el calendario de muestreo para reducir el coste de render sin degradar la fidelidad del movimiento. Además, incorpora un plan de ejecución VDN (T8 avanzado) que planifica el calendario de generación de todo el clip antes de empezar a muestrear, y un pipeline de audio que carga, recorta y concatena la pista musical para sincronizar el vídeo con el ritmo.

Su relevancia es acotada: sirve como material de referencia reproducible para quien ya disponga del stack MiniMax H3 en ComfyUI y quiera orquestar coreografías largas con consistencia de personaje. No aporta arquitectura, pesos ni resultados de evaluación propios, por lo que no debe confundirse con una ficha de modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene un workflow de ComfyUI, no un modelo) |
| Parametros totales | no disponible (no se incluyen pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos del repositorio) |
| Licencia | other |
| Formato de pesos | no aplica: solo JSON de workflow e imágenes de portada |

## Arquitectura y entrenamiento

El repositorio no define arquitectura de red ni proceso de entrenamiento. Su contenido es un grafo de ComfyUI de 272 nodos que orquesta el modelo MiniMax H3 (UNET, text encoder y VAE, que el usuario debe aportar por separado). La lógica del workflow se apoya en tres componentes descritos por el autor: el relé AddGuide para el condicionamiento entre segmentos, la aceleración SelfLift de 8 pasos para acortar el muestreo y el plan de ejecución VDN (T8 avanzado) para planificar el calendario de generación del clip completo antes del muestreo.

Como material auxiliar, el autor enlaza una biblioteca de 518 cadenas de movimiento de danza (Dance Motion Chain Library) que permite componer la coreografía como cadenas de acciones en lugar de prompts sueltos, y una especificación de prompts para MiniMax H3 en local. No se documentan volúmenes de datos de entrenamiento, composición del dataset ni etapas de RLHF o DPO, porque no hay entrenamiento asociado a este repositorio.

## Capacidades

- Dirección de vídeo de danza de larga duración mediante encadenado de segmentos con condicionamiento en relé AddGuide.
- Mantenimiento de la identidad del personaje a partir de una única imagen de referencia a lo largo de la secuencia.
- Aceleración del muestreo con SelfLift en 8 pasos para reducir el tiempo de render.
- Planificación previa del calendario de generación del clip completo mediante el plan de ejecución VDN (T8 avanzado).
- Composición de coreografías como cadenas de acciones apoyándose en la biblioteca de 518 cadenas de movimiento.
- Pipeline de audio: carga, recorte y concatenación de la pista de danza, con sincronización del vídeo final al ritmo.
- No incluye tool calling, function calling, razonamiento multi-paso ni capacidades multimodales propias más allá del pipeline de vídeo descrito.

## Casos de uso

- Producción de vídeos musicales de danza: el workflow permite renderizar coreografías de varios minutos manteniendo al mismo bailarín, gracias al relé AddGuide y a la referencia de personaje única.
- Prototipado de secuencias de baile para previsualización: con SelfLift a 8 pasos se obtienen renders rápidos que sirven para validar la coreografía antes de un render final de mayor calidad.
- Creación de contenido para redes sociales con personaje recurrente: la estabilidad de identidad entre segmentos facilita series de clips con el mismo avatar.
- Sincronización de vídeo y música en piezas cortas: el pipeline de audio recorta y concatena la pista y ajusta el vídeo al beat, útil para clips promocionales.
- Investigación sobre consistencia temporal en generación de vídeo: el grafo sirve como banco de pruebas reproducible para comparar estrategias de condicionamiento en relé.
- Docencia y divulgación de pipelines ComfyUI: al ser un JSON de 272 nodos, es material didáctico para estudiar orquestación avanzada de nodos y planificación de muestreo.
- Automatización de encargos de danza para estudios pequeños: partiendo de una imagen de referencia y una pista de audio se puede generar un primer montaje sin equipo de rodaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del stack MiniMax H3 que aporte el usuario, no del workflow.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos de MiniMax H3 y los nodos personalizados referenciados; el autor menciona un espejo en UCloud CompShare y otro en RunningHub.
- Latencia y throughput: no disponibles; el autor solo afirma que SelfLift a 8 pasos acelera el render sin cifras concretas.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Pesos incluidos | Licencia | Contexto o alcance |
|---|---|---|---|---|
| AI-KSK/ksk-video-334-comfyui-workflows | Workflow ComfyUI (JSON, 272 nodos) para MiniMax H3 | No | other | Danza de larga duración con AddGuide y SelfLift |
| H3 Prompt Journal (LoveRain1997) | Biblioteca de prompts y cadenas de movimiento | No | no disponible | 518 cadenas de movimiento de danza |
| AIKSK MiniMax H3 prompt spec | Especificación de prompts para H3 local | No | no disponible | Prompts para ejecución local de H3 |

No se dispone de datos para comparar parámetros, contexto ni rendimiento con modelos generativos de vídeo, ya que este repositorio no contiene un modelo.

## Limitaciones y advertencias

- No incluye pesos de modelo: requiere que el usuario despliegue por su cuenta el stack MiniMax H3 (UNET, text encoder, VAE) y los nodos personalizados referenciados.
- La licencia es "other" y los assets y pesos de terceros conservan sus propias licencias; es necesario revisarlas antes de cualquier uso comercial.
- El autor incluye enlaces de referido (UCloud CompShare, RunningHub) que pueden reportarle un beneficio; conviene tenerlo en cuenta al evaluar las recomendaciones de despliegue.
- El repositorio está etiquetado únicamente en inglés y no documenta sesgos, tasas de alucinación ni evaluaciones de calidad del vídeo generado.
- El JSON se distribuye sin cambios y sin garantías de compatibilidad con versiones futuras de ComfyUI o de los nodos de MiniMax H3.
- Sin datos de benchmarks ni de rendimiento medido, no es posible estimar la calidad final ni los tiempos de render a partir de la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-334-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-334-comfyui-workflows
- Vídeo en YouTube: https://youtu.be/uOYYy2Ccze4
- Vídeo en Bilibili: https://www.bilibili.com/video/BV1TNytzSEAa/
- H3 Prompt Journal: https://github.com/LoveRain1997/h3-prompt-journal
- Dance Motion Chain Library (518 cadenas): https://github.com/LoveRain1997/h3-prompt-journal/blob/main/case-studies/2026-10-dance-motion-chain-library/dance-motion-chain-h3.md
- Especificación de prompts AIKSK MiniMax H3: https://github.com/AI-KSK/aiksk-minimax-h3-local-prompt
- Espejo en UCloud CompShare: https://www.compshare.cn/images/p8Mtw0SsovNo?referral_code=A7fTQUYY9lCDFJwA6MMvoq
- Espejo en RunningHub: https://www.runninghub.cn/post/2123835804018630658/?inviteCode=rh-v1111
- Civitai: https://civitai.com/models/3066008
- Colección de recursos del autor en Quark: https://pan.quark.cn/s/9ec095b95838
