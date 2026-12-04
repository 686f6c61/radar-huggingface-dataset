# judithmk/deit-finetuned

## Resumen

`judithmk/deit-finetuned` es un repositorio de codigo y configuracion que implementa una variante de DeiT (Data-efficient Image Transformer) orientada a tareas multitarea, publicado por el usuario judithmk bajo licencia Apache 2.0. A pesar del sufijo "finetuned" en el nombre, la propia model card indica explicitamente que el checkpoint incluido (`model.safetensors`) es una inicializacion valida para pruebas de humo y no un modelo entrenado ni evaluado en ningun benchmark. Se trata, por tanto, de un punto de partida reproducible y no de un release de modelo listo para produccion.

El dato de parametros reportado por el sistema (16.576) corresponde al recuento real de tensores en el fichero safetensors, no a los parametros de un DeiT-huge completo (que rondaria los 632 millones). Esto es coherente con la naturaleza del artefacto: un esqueleto de implementacion con pesos sin entrenar. El repositorio ocupa 0.0 GB y no registra descargas ni interacciones en Hugging Face.

La relevancia de esta ficha es fundamentalmente metodologica: sirve para documentar como identificar repositorios de investigacion que no deben confundirse con modelos desplegables. Cualquier evaluacion seria requeriria entrenamiento completo con datos etiquetados, multiples semillas y una linea base de capacidad comparable, tal como recomienda el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeiT (Data-efficient Image Transformer), variante "huge" segun configuracion |
| Parametros totales | 16.576 tensores en el checkpoint de inicializacion (no equivale a un DeiT-huge entrenado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de inicializacion) |
| Atencion | sliding window |
| Fusion | tucker |
| Activacion | gelu tanh |
| Normalizacion | groupnorm |
| Optimizador por defecto | rmsprop con schedule polynomial |
| Framework | PyTorch |

## Arquitectura y entrenamiento

La arquitectura declarada es DeiT en escala "huge", con atencion de ventana deslizante (sliding window), fusion de caracteristicas tipo Tucker, activacion GELU-tanh y normalizacion GroupNorm. Esta combinacion se aparta del DeiT canonico (que usa atencion global completa, activacion GELU estandar y LayerNorm), lo que sugiere una implementacion personalizada orientada a experimentacion multitarea. El repositorio incluye `config.json` con los hiperparametros de arquitectura y `training_args.json` con la receta de experimento por defecto (RMSprop y schedule polinomial).

No se ha completado ningun entrenamiento segun la model card: el checkpoint es una inicializacion para pruebas de humo. No se documentan volumen de tokens, composicion del dataset, ni fases de RLHF, DPO o ajuste supervisado. El autor recomienda explicitamente que cualquier evaluacion futura use un conjunto de validacion especifico de la tarea, reporte la metrica a lo largo de al menos tres semillas e incluya una linea base de capacidad equivalente. No se declara ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Implementacion de referencia de un transformer de vision con soporte multitarea (clasificacion y potencialmente otras cabeceras, segun configuracion).
- Punto de entrada ejecutable (`eval.py`) para pruebas de humo y validacion de la arquitectura.
- Configuracion explicita y reproducible de hiperparametros de entrenamiento.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (modelo de vision).
- No incluye modo thinking, vision generativa ni audio.
- Capacidad real de inferencia util: nula hasta que se entrene el checkpoint.

## Casos de uso

- Prototipado de arquitecturas de vision multitarea: util como esqueleto para investigadores que quieran partir de una implementacion DeiT modificada (sliding window, fusion Tucker) y adaptarla a su propio dataset.
- Pruebas de integracion de pipelines de entrenamiento: el script `eval.py` y los ficheros de configuracion permiten validar que el entorno (PyTorch, versiones de CUDA, carga de safetensors) funciona antes de lanzar experimentos costosos.
- Docencia y formacion: sirve para ilustrar la diferencia entre un checkpoint de inicializacion y un modelo entrenado, y para practicar la evaluacion rigurosa con multiples semillas.
- Reproducibilidad de experimentos: `training_args.json` documenta la receta por defecto (RMSprop, schedule polinomial), lo que facilita comparaciones controladas entre variantes.
- Base para ablaciones arquitectonicas: permite sustituir componentes (atencion, fusion, normalizacion) y medir su impacto con un mismo punto de partida.
- No adecuado para produccion: no debe desplegarse en atencion al cliente, generacion de codigo, moderacion de contenido ni ninguna tarea real sin entrenamiento previo y evaluacion formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no se reclama ninguna puntuacion de benchmark en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el checkpoint no es funcional para tareas reales; su tamano en disco es practicamente nulo, 0.0 GB).
- GPU recomendadas: no aplicable hasta disponer de un checkpoint entrenado. Para un DeiT-huge completo se requeriria al menos una GPU con 24-40 GB de VRAM en funcion del lote y la precision.
- Compatibilidad con GPU de consumo: el checkpoint de inicializacion cabe en cualquier GPU, pero no produce predicciones utiles.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo). El unico punto de entrada documentado es `python eval.py --help`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| judithmk/deit-finetuned | 16.576 tensores (inicializacion) | no disponible | No | Apache 2.0 | Hugging Face (0 descargas) |
| facebook/deit-base-patch16-224 | ~86 M | 224x224 imagenes | Si (ImageNet-1k) | Apache 2.0 | Hugging Face |
| facebook/deit-large-patch16-224 | ~304 M | 224x224 imagenes | Si (ImageNet-1k) | Apache 2.0 | Hugging Face |
| google/vit-huge-patch14-224-in21k | ~632 M | 224x224 imagenes | Si (ImageNet-21k) | Apache 2.0 | Hugging Face |

La comparativa evidencia la diferencia clave: los modelos de referencia de DeiT y ViT estan entrenados y evaluados, mientras que este repositorio es un esqueleto de implementacion. Para cualquier tarea real de vision conviene partir de los checkpoints oficiales de Facebook AI o Google Research.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado; no produce predicciones utiles ni puede evaluarse en ninguna tarea.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, tal como reconoce la model card.
- No se han publicado sesgos conocidos porque no hay modelo entrenado que analizar.
- Riesgo de alucinacion no aplicable (no es un modelo generativo de texto), pero si riesgo de interpretacion erronea del nombre "finetuned": el propio autor aclara que no lo esta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse por separado los terminos de los datos externos que se usen para entrenar.
- Implementacion personalizada: las APIs genericas de carga automatica de Hugging Face requieren un adaptador explicito, lo que anade friccion de integracion.
- No apto para produccion bajo ninguna circunstancia sin un ciclo completo de entrenamiento, validacion con multiples semillas y comparacion con lineas base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/judithmk/deit-finetuned
- Paper original de DeiT (Facebook AI): https://arxiv.org/abs/2012.12877
- Repositorio oficial de DeiT: https://github.com/facebookresearch/deit
- Checkpoint DeiT-base de referencia: https://huggingface.co/facebook/deit-base-patch16-224
- Checkpoint DeiT-large de referencia: https://huggingface.co/facebook/deit-large-patch16-224
- Documentacion de safetensors: https://huggingface.co/docs/safetensors
