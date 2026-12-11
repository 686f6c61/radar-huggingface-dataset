# AI-KSK/ksk-video-179-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA entrenado, sino la documentacion y la tabla de parametros de un tutorial sobre flujos de trabajo de ComfyUI para la tecnica Image-to-LoRA (i2L) de Z-Image. Lo publica el usuario AI-KSK como material complementario de un episodio de video (YouTube y Bilibili) en el que se demuestra como generar un LoRA de estilo a partir de 6 imagenes de referencia y como integrarlo despues en un grafo de texto-a-imagen y en un ControlNet de profundidad con separacion de ruido alto/bajo y escalado por tiles.

El interes practico esta en la tabla de parametros extraida de los tres grafos JSON (de 23, 43 y 62 nodos), que documenta cargadores, samplers, tamanos latentes y valores de LoRA empleados con el modelo base Z-Image. El repositorio en si no incluye pesos, JSON de workflow ni portadas: solo el README con la guia y las tablas.

Conviene subrayar que las cifras de rendimiento citadas (LoRA en "decenas de segundos") son afirmaciones del autor en el video, no resultados de un benchmark independiente. El propio autor reconoce fugas de contenido del conjunto de entrenamiento en las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentacion, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los grafos referencian `z_image_bf16.safetensors`) |
| Idiomas soportados | en (segun la model card) |
| Licencia | other |
| Formato de pesos | no disponible (el repo no incluye pesos; los grafos referencian safetensors de terceros) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal propia. El contenido es una guia de procedimiento sobre la tecnica i2L de Z-Image: se cargan entre 1 y 6 imagenes de referencia como conjunto de entrenamiento, se ejecuta el nodo i2L para producir un LoRA de estilo reutilizable y se descarga el resultado. Despues se inserta ese LoRA en un grafo de texto-a-imagen manteniendo CLIP solo en la rama positiva y la prompt negativa oficial, y opcionalmente se anade una imagen de ControlNet de profundidad con muestreo dividido en ruido alto y bajo y escalado por tiles.

Los grafos documentados emplean el UNET `z_image_bf16.safetensors`, el CLIP `qwen_3_4b.safetensors` (tipo lumina2) y el VAE `ae.safetensors`. El grafo de 23 nodos usa KSampler con 50 pasos, cfg 4, sampler res_multistep y latente de 1024x1536; los grafos de 43 y 62 nodos usan BasicScheduler con 10 pasos y latente de 512x472, y el de 62 nodos anade un KSampler con 20 pasos, cfg 3, sampler euler y denoise 0.25, ademas de un LoRA de destilacion de 4 pasos. No se aportan datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante grafos de ComfyUI sobre el modelo base Z-Image.
- Entrenamiento rapido de LoRA de estilo a partir de 1 a 6 imagenes de referencia (ruta i2L).
- Reutilizacion del LoRA entrenado en otros grafos de ComfyUI.
- Control de la generacion combinando el LoRA con un ControlNet de profundidad.
- Muestreo con separacion de ruido alto/bajo y escalado por tiles para resoluciones mayores.
- Integracion con LoRA de destilacion de 4 pasos en los grafos de 43 y 62 nodos.
- No se documentan capacidades de texto, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Prototipado de estilo visual: cargar 6 imagenes de referencia, ejecutar el nodo i2L y obtener un LoRA de estilo en segundos para iterar rapido sobre una direccion artistica antes de invertir en un entrenamiento completo.
- Reutilizacion de estilos en produccion: descargar una vez el LoRA generado e insertarlo en distintos grafos de ComfyUI para mantener coherencia estilistica entre lotes de imagenes.
- Transferencia de estilo controlada: combinar el LoRA i2L con un ControlNet de profundidad para preservar la composicion geometrica de una imagen de referencia mientras se aplica el estilo aprendido.
- Generacion a alta resolucion: usar el grafo de 62 nodos con separacion de ruido alto/bajo y escalado por tiles para producir imagenes de mayor tamano sin reentrenar.
- Generacion rapida con destilacion: emplear el LoRA de 4 pasos de los grafos de 43 y 62 nodos para reducir el numero de pasos de muestreo en flujos de prueba.
- Formacion tecnica: usar la tabla de parametros y los enlaces a los grafos de RunningHub como referencia para reconstruir los flujos en ComfyUI y entender la configuracion de samplers, cfg y latentes.
- Evaluacion de la tecnica i2L: reproducir el procedimiento para medir por cuenta propia la calidad del LoRA y el grado de fuga de contenido del conjunto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento es la afirmacion del autor de que la ruta i2L produce un LoRA reutilizable en "decenas de segundos", sin medicion independiente ni condiciones de hardware especificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo base Z-Image y del grafo empleado, no del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los grafos usan latentes de 1024x1536 y 512x472, pero no se indica el hardware de referencia.
- Opciones de despliegue: ComfyUI (los grafos estan disenados para este entorno); los flujos tambien se ofrecen alojados en RunningHub.
- Latencia y throughput: no disponibles; la unica referencia es la afirmacion cualitativa de "decenas de segundos" para el entrenamiento del LoRA.

## Comparativa con modelos similares

| Aspecto | Este repositorio (AI-KSK) | Entrenamiento LoRA clasico | Tecnicas de personalizacion tipo DreamBooth |
|---|---|---|---|
| Tipo de artefacto | Documentacion de flujos ComfyUI | Pesos de LoRA entrenados | Pesos o adaptadores de modelo |
| Imagenes de referencia | 1 a 6 | Cientos o miles | Decenas |
| Tiempo de entrenamiento | Decenas de segundos (segun el autor) | Horas | Variable |
| Incluye pesos | No | Si | Si |
| Licencia | other | Segun el modelo base | Segun el modelo base |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene pesos, JSON de workflows ni portadas; solo el README y las tablas de parametros. Los grafos estan en la pagina de RunningHub y en el video.
- La tecnica esta pensada para estilos, no para identidades: el autor admite que elementos de contenido del conjunto de entrenamiento se filtran en las salidas y que esto no esta resuelto.
- Solo funciona con el modelo base; segun la model card, no funciona con Turbo, lo que descarta la ruta mas rapida de Z-Image.
- Conjuntos de entrenamiento con muchas caras sesgan la salida; menos caras reducen la fuga.
- La cifra de "decenas de segundos" es una afirmacion del autor en el video, no un benchmark independiente.
- La licencia es "other" y no se detallan sus terminos; conviene revisarla antes de cualquier uso comercial.
- El README incluye enlaces de afiliado (RunningHub con codigo de invitacion y la plataforma 88API) que pueden beneficiar economicamente al autor.
- No hay informacion sobre sesgos, tasas de alucinacion ni limitaciones de idioma mas alla del ingles indicado en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-179-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=wT9ob7rFONM
- Video original en Bilibili: https://www.bilibili.com/video/BV1qXZMBwEC7
- RunningHub - Z Image i2L (Image to LoRA) rapido entrenamiento y prueba: https://www.runninghub.ai/post/2072999241909575680?inviteCode=rh-v1111
- RunningHub - Z Image i2L (Image to LoRA) con prueba CN: https://www.runninghub.ai/post/2072999145641910272?inviteCode=rh-v1111
- RunningHub - Z Image i2L (Image to LoRA) con prueba CN y escalado: https://www.runninghub.ai/post/2072999241104269312?inviteCode=rh-v1111
- Recursos de la serie Z-Image en Quark: https://pan.quark.cn/s/7f51e959b863
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-179-comfyui-workflows
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
