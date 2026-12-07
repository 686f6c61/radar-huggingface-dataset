# gatheluck/vjepa21-vitg-bdd100k-probes

## Resumen

V-JEPA 2.1 task readouts for BDD100K es un conjunto de cabezales de evaluacion (readouts) entrenados por el equipo Vision Model Baselines sobre el codificador congelado V-JEPA 2.1 ViT-g/16 de Meta. No se trata de un modelo generativo autonomo, sino de parametros de tarea independientes que se acoplan a un encoder de vision auto-supervisado para resolver segmentacion semantica sobre el dataset de conduccion BDD100K. El repositorio incluye dos variantes: una sonda lineal (LP) y una sonda atencional (AP), ambas con semilla 0.

El interes del artefacto es metodologico: sirve como material de replicacion para la Figura 5 del articulo "Revisiting Vision Model Baselines in the Deep Learning Era" y para las tablas suplementarias 27 y 28. Los pesos publicados son unicamente los parametros de tarea inicializados de forma independiente; el encoder de Meta, el predictor, los readouts preentrenados, el codigo fuente, el estado del optimizador y las anotaciones del dataset quedan explicitamente excluidos del paquete.

El repositorio tiene 0.0 GB de tamano reportado y cero descargas en el momento de la consulta, lo que sugiere un artefacto de publicacion reciente y de nicho. La licencia es `bdd100k-research`, vinculada a los terminos de uso del dataset BDD100K, lo que restringe el uso a fines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales de tarea (sonda lineal y sonda atencional) sobre encoder V-JEPA 2.1 ViT-g/16 congelado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | bdd100k-research (licencia `other`, enlace a doc.bdd100k.com/license.html) |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no entrena un transformer completo, sino que entrena cabezales de lectura sobre las representaciones de un encoder V-JEPA 2.1 ViT-g/16 (1B parametros) a 384px, mantenido congelado como target encoder. Se publican dos cabezales: una sonda lineal (LP), que proyecta directamente las features del encoder a la salida de segmentacion, y una sonda atencional (AP), que aplica atencion sobre las features antes de la prediccion. La tarea es segmentacion semantica de 19 clases sobre BDD100K.

Los resultados reportados corresponden a la epoca 20 en ambos casos: 39.20 % de mIoU para la sonda lineal y 37.73 % para la atencional. El repositorio incluye un `task_config.json` con la interfaz de features, nombres de parametros de tarea, formas, dtype y checksums SHA-256. Segun la model card, tres ejemplos reales de evaluacion por cabezal produjeron salidas byte-identicas al modelo fuente correspondiente, y las puntuaciones de dataset completo provienen del trial adoptado. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que el entrenamiento se limita a los cabezales sobre features precalculadas.

## Capacidades

- Segmentacion semantica de 19 clases sobre imagenes de conduccion del dataset BDD100K.
- Extraccion de features mediante el encoder V-JEPA 2.1 ViT-g/16 congelado, que debe obtenerse por separado.
- Dos variantes de readout: sonda lineal (LP) y sonda atencional (AP), seleccionables segun el compromiso entre simplicidad y capacidad.
- Replicacion de resultados de investigacion: los pesos permiten reconstruir la evaluacion extendida descrita en el articulo y verificar las tablas suplementarias.
- Verificacion de integridad mediante checksums SHA-256 en `task_config.json`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye capacidades de vision-lenguaje, audio ni modo thinking.

## Casos de uso

- Replicacion de experimentos: cargar los tensores en los parametros con nombres identicos del readout extendido y verificar que las salidas coinciden byte a byte con el modelo fuente, tal como documenta la model card.
- Evaluacion de baselines de representacion visual: comparar la calidad de las features de V-JEPA 2.1 frente a otros encoders congelados usando la sonda lineal como referencia minima.
- Estudio de sondas de lectura: contrastar LP (39.20 % mIoU) y AP (37.73 % mIoU) para analizar si la atencion aporta ventaja en esta tarea y resolucion concretas.
- Segmentacion de escenas de conduccion en investigacion: usar el cabezal entrenado para generar mascaras de 19 clases sobre imagenes de BDD100K en pipelines de analisis offline.
- Docencia y formacion: ilustrar el paradigma de evaluacion lineal y atencional sobre encoders auto-supervisados con un caso reproducible y checksums verificables.
- Auditoria de artefactos cientificos: comprobar la trazabilidad entre los pesos publicados, la configuracion de tarea y las tablas del paper mediante los checksums incluidos.

## Benchmarks y rendimiento

| Readout | mIoU 19 clases (%) | Epoca |
|---|---:|---:|
| LP (sonda lineal) | 39.20 | 20 |
| AP (sonda atencional) | 37.73 | 20 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, dado que el artefacto es un cabezal de segmentacion y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del encoder V-JEPA 2.1 ViT-g/16 (1B parametros) que se carga por separado.
- GPU recomendadas: no disponibles en la informacion proporcionada; el encoder ViT-g/16 a 384px requiere memoria sustancial, pero no se detalla.
- Cabe en GPU consumer: no disponible; el tamano del encoder de 1B parametros sugiere que puede requerir GPUs de gama alta o cuantizacion, pero no se confirma.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es cargar tensores safetensors en el readout correspondiente del codigo de V-JEPA 2.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mIoU 19 clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 readouts BDD100K (este) | no disponible | no disponible | 39.20 (LP) / 37.73 (AP) | bdd100k-research | Hugging Face |
| Otros baselines de Vision Model Baselines | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el encoder de Meta, el predictor, los readouts preentrenados, el codigo fuente, el estado del optimizador, las anotaciones ni ejemplos del dataset; hay que obtenerlos por separado.
- La licencia `bdd100k-research` restringe el uso a investigacion y remite a los terminos de BDD100K; no se permite uso comercial sin verificar las condiciones del dataset.
- Los resultados corresponden a una unica semilla (seed 0) y a la epoca 20; no se documenta variabilidad entre semillas.
- La sonda atencional obtiene peor mIoU que la lineal en este ajuste, lo que limita asumir que una mayor capacidad del cabezal mejora el resultado.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica, ya que el artefacto no es un modelo de lenguaje.
- El tamano reportado del repo es 0.0 GB, lo que puede indicar pesos de cabezal muy pequenos o un problema de reporte; conviene verificar los ficheros antes de integrarlos en produccion.
- No se especifican requisitos de hardware, latencia ni throughput, por lo que la planificacion de despliegue requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-bdd100k-probes
- Articulo referenciado (arXiv:2603.14482): https://arxiv.org/abs/2603.14482
- Proyecto Vision Model Baselines (Figura 5): https://gatheluck.github.io/VisionModelBaselines/#figure-five
- Checkpoints preentrenados de V-JEPA 2.1: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Terminos de licencia del readout: https://huggingface.co/gatheluck/vjepa21-vitg-bdd100k-probes/LICENSE
- Atribucion y fuentes de datos: https://huggingface.co/gatheluck/vjepa21-vitg-bdd100k-probes/NOTICE
- Configuracion de tarea y checksums: https://huggingface.co/gatheluck/vjepa21-vitg-bdd100k-probes/task_config.json
- Licencia de BDD100K: https://doc.bdd100k.com/license.html
- Condiciones de datos y etiquetas de BDD100K: https://github.com/bdd100k/bdd100k/blob/master/doc/source/license.rst
