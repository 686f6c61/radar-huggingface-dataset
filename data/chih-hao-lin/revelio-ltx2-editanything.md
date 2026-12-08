# chih-hao-lin/revelio-ltx2-editanything

## Resumen

Revelio es un conjunto de dos adaptadores LoRA de rango 64 disenados para edicion de video guiada por instrucciones sobre el modelo base LTX-2.5 de Lightricks (22B, version destilada de 8 pasos). Lo desarrolla Chih-Hao Lin (University of Illinois Urbana-Champaign) junto con Jin Huang, Haoxiang Li (Pixocial) y Shenlong Wang, y acompana al articulo "Fantastic Tokens and Where to Edit Them: Fast, Faithful Editing with Sparse Edit Maps".

La innovacion central es un enfoque de edicion dispersa: en lugar de regenerar todo el video, un predictor marca un "mapa de edicion" (los tokens latentes de 32x32 px x 8 frames que la instruccion va a modificar) y un ejecutor regenera unicamente esos tokens, copiando el resto de la entrada. Esto persigue dos objetivos: fidelidad (no alterar lo que no debe cambiar) y velocidad (menos computo por edicion).

El repositorio contiene los pesos del articulo afinados sobre clips de EditAnything, Ditto y Waymo, y esta pensado para editar clips a 704x384, 73 frames y 24 fps. Es relevante ahora porque ofrece una alternativa eficiente a los modelos de video-to-video completos, pero su adopcion esta limitada por una licencia comunitaria restrictiva y por depender de un modelo base de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre transformer de difusion LTX-2.5 (video) |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base LTX-2.5 es de 22B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clips de 73 frames a 24 fps, 704x384) |
| Tipos de cuantizacion | No disponible (pesos en fp32, EMA) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2.x Community License Agreement (con restricciones de uso) |
| Formato de pesos | safetensors (predictor.safetensors, executor.safetensors) + config.json |

## Arquitectura y entrenamiento

El sistema se compone de dos LoRAs de rango 64 sobre LTX-2.5 22B destilado (8 pasos), con el IC-LoRA EditAnything v2 de Alissonerdx fusionado en el modelo base. El predictor (attention LoRA mas una cabeza binaria) identifica los tokens latentes que la instruccion va a modificar, con una granularidad de 32x32 px x 8 frames. El ejecutor (attention + feed-forward LoRA) regenera solo esos tokens y copia el resto de la entrada. Ambos adaptadores se guardan en fp32 con pesos EMA.

Los pesos publicados son los del articulo, afinados adicionalmente sobre clips de EditAnything, Ditto y Waymo, y empleados para los resultados en Waymo y las demos de video. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO; el articulo figura como "coming soon".

## Capacidades

- Edicion de video guiada por instrucciones en lenguaje natural (video-to-video).
- Edicion localizada y fiel: modifica solo las regiones que la instruccion requiere, preservando el resto del fotograma.
- Prediccion de mapa de edicion mediante cabeza binaria sobre tokens latentes.
- Generacion dispersa de tokens para reducir el coste computacional frente a la regeneracion completa.
- Integracion con el ecosistema LTX-2.5 y con el IC-LoRA EditAnything v2.
- Resolucion de trabajo 704x384, 73 frames a 24 fps.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode.

## Casos de uso

- Posproduccion de video publicitario: anadir o eliminar objetos concretos (por ejemplo, "anade un elefante caminando por la carretera") sin re-renderizar el clip completo, gracias a la edicion dispersa.
- Correccion de elementos en metraje de conduccion autonomo: el afinado sobre Waymo permite editar escenas de trafico para aumentar la variabilidad de datasets de percepcion.
- Prototipado rapido de efectos visuales: iterar sobre una instruccion de texto y obtener el clip editado en segundos con el modelo destilado de 8 pasos.
- Edicion de contenido para redes sociales: cambios puntuales de objetos o atributos manteniendo la coherencia temporal del resto del video.
- Investigacion en edicion de video: base reproducible (codigo Apache-2.0, pesos publicados) para estudiar mapas de edicion dispersos y comparar contra edicion densa.
- Aumento de datos sinteticos: generar variaciones controladas de clips existentes para entrenar modelos de vision por computador.
- Demostraciones interactivas: el espacio de Hugging Face y el paquete `revelio` permiten integrar la edicion en demos o herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo (arXiv, pendiente de publicacion) para los resultados cuantitativos y las comparativas.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 2,1 GB, pero la inferencia requiere cargar el modelo base LTX-2.5 de 22B, cuyo peso en precision completa es considerable (decenas de GB).
- VRAM estimada: no disponible de forma explicita; dependera de la precision y del soporte de offloading del pipeline `revelio`. Para un modelo de 22B en fp16 se necesitan del orden de 44 GB solo para pesos, por lo que se recomienda GPU de datacenter.
- GPU recomendadas: A100 (40/80 GB) o H100 para ejecucion comoda; en consumer GPU (RTX 4090, 24 GB) probablemente sea necesario cuantizar u offloading, aunque no se documenta soporte de cuantizacion.
- Opciones de despliegue: paquete Python `revelio` (Apache-2.0) con extra `video`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion de video en este formato).
- Latencia y throughput: no disponibles; la destilacion a 8 pasos y la edicion dispersa apuntan a inferencia rapida, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Revelio (este) | LoRA r64 sobre LTX-2.5 22B | 704x384, 73 frames, 24 fps | Edicion dispersa por mapa de tokens | LTX-2.x Community (restrictiva) | Hugging Face, 5 descargas |
| LTX-2.5 (base) | 22B | No disponible | Generacion/edicion de video completa | LTX-2.x Community | Hugging Face (Lightricks) |
| EditAnything v2 (IC-LoRA) | LoRA sobre LTX-2.5 | No disponible | Edicion por instruccion | Apache-2.0 | Hugging Face (Alissonerdx) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia LTX-2.x Community: incluye restricciones de uso (seccion 4, anexo A y politica de uso aceptable); las entidades con ingresos anuales de al menos 10 millones de USD necesitan licencia comercial de pago de Lightricks.
- No es un producto oficial de Lightricks ni del autor de EditAnything, y no cuenta con su respaldo.
- Depende de aceptar la licencia de LTX-2.5 y autenticarse con `hf auth login` para descargar el modelo base.
- Riesgo de alucinacion visual: el predictor puede marcar tokens incorrectos y producir ediciones incompletas o artefactos fuera de la region deseada.
- Resolucion y duracion fijas (704x384, 73 frames); no se documenta soporte para otros formatos o clips mas largos.
- Idiomas soportados no especificados; el comportamiento multilingue de las instrucciones no esta garantizado.
- Sesgos no documentados; al entrenarse sobre clips de conduccion (Waymo) y otros datasets, puede heredar sesgos de esas fuentes.
- Madurez temprana: 5 descargas, 0 likes, articulo aun no publicado y API sujeta a cambios.
- Coste de inferencia elevado por el modelo base de 22B, lo que limita su uso en entornos con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chih-hao-lin/revelio-ltx2-editanything
- Pagina del proyecto: https://chih-hao-lin.github.io/revelio-page/
- Codigo: https://github.com/chih-hao-lin/revelio
- Demo: https://huggingface.co/spaces/chih-hao-lin/revelio
- Coleccion Revelio: https://huggingface.co/collections/chih-hao-lin/revelio-6b13c56d081f6c966ba889b6
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- EditAnything v2: https://huggingface.co/Alissonerdx/EditAnything
- Politica de uso aceptable de Lightricks: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
- Web del autor: https://chih-hao-lin.github.io/
- Web de Jin Huang: https://www.jh5442.com/
- Web de Haoxiang Li: https://resume.haoxiang.org/
- Web de Shenlong Wang: https://shenlong.web.illinois.edu/
