# gatheluck/vjepa21-vitg-imagenet1k-1percent-probes

## Resumen

V-JEPA 2.1 task readouts for ImageNet-1K 1% es un conjunto de parametros de tarea (readouts) entrenados sobre el encoder congelado V-JEPA 2.1 ViT-g/16 (1B) a 384 px, desarrollado por el equipo Vision Model Baselines de gatheluck. No es un modelo generativo ni un clasificador autonomo: son los cabezales de evaluacion lineal (LP, linear probe) y de atencion (AP, attention probe) que reproducen la Figura 5 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*, empleando el subconjunto etiquetado del 1 % de ImageNet-1K con 1.000 clases de salida.

El interes del artefacto es metodologico: sirve como referencia reproducible para comparar la calidad de las representaciones congeladas de V-JEPA 2.1 frente a otros baselines de vision bajo un regimen de pocos datos (1 % de ImageNet-1K). Los pesos publicados son unicamente los parametros de tarea inicializados y entrenados de forma independiente (semilla 0); el encoder de Meta, el predictor y las sondas downstream preentrenadas quedan excluidos y deben obtenerse por separado.

La relevancia actual reside en que V-JEPA 2.1 es un modelo de representacion visual basado en arquitectura de transformers con prediccion en el espacio latente (JEPA), y este repositorio facilita la replicacion exacta de sus resultados de evaluacion congelada sin necesidad de reentrenar los cabezales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 (encoder ViT-g/16, 1B parametros, 384 px) con readouts LP y AP |
| Parametros totales | no disponible (el encoder ViT-g/16 se reporta como 1B; los readouts no declaran recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (solo cubre readouts y documentacion del equipo; terminos del modelo base y del dataset son independientes) |
| Formato de pesos | safetensors (`weights/lp-seed-0.safetensors`, `weights/ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El encoder subyacente es V-JEPA 2.1 ViT-g/16 (1B) a 384 px de Meta, un transformer de vision entrenado con el objetivo JEPA (Joint-Embedding Predictive Architecture), que predice representaciones latentes de parches enmascarados en lugar de pixeles. Los readouts publicados en este repositorio son cabezales de clasificacion (LP y AP) entrenados sobre caracteristicas congeladas del encoder, con 1.000 clases de salida, sobre el subconjunto del 1 % etiquetado de ImageNet-1K.

El entrenamiento se realizo con semilla 0 y 100 epocas para ambos readouts, segun la model card. No se especifican en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de evaluacion). La innovacion destacable es la exportacion verificable: la configuracion de tarea (`task_config.json`) incluye checksum del encoder, interfaz de caracteristicas, nombres, formas y dtypes de los parametros, y checksums de ficheros, lo que permite reconstruir el lector de evaluacion extendido y copiar los pesos en los parametros entrenables correspondientes tras validar claves y formas.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K mediante evaluacion congelada del encoder V-JEPA 2.1.
- Evaluacion lineal (LP) y de atencion (AP) como sondas de calidad de representacion.
- Reproduccion de resultados de referencia bajo regimen de pocos datos (1 % de ImageNet-1K).
- Verificacion byte a byte de las salidas de tarea sobre tres ejemplos reales de evaluacion por cabezal (comprobacion de exportacion, no reejecucion completa del score).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Reproduccion de la Figura 5 del articulo de baselines: cargar el encoder V-JEPA 2.1 ViT-g/16 y los readouts LP/AP para replicar las precisiones top-1 reportadas (33,69 % LP y 52,39 % AP) en ImageNet-1K al 1 %.
- Comparacion de representaciones visuales: usar los readouts como referencia fija para medir si un nuevo encoder supera a V-JEPA 2.1 en evaluacion congelada con pocos datos.
- Validacion de pipelines de evaluacion: emplear `task_config.json` y los checksums para verificar que la integracion del encoder y los cabezales es correcta antes de lanzar experimentos a gran escala.
- Auditoria de exportacion de pesos: comprobar la correspondencia de claves, formas y dtypes entre los ficheros safetensors y los parametros entrenables del lector de evaluacion.
- Docencia e investigacion en aprendizaje autosupervisado: ilustrar el paradigma JEPA y la diferencia entre sondas lineales y de atencion con un caso reproducible y de licencia permisiva.
- Base para experimentos de pocos datos: partir de estos readouts como linea base al evaluar tecnicas de adaptacion con el 1 % de ImageNet-1K u otros subconjuntos etiquetados.
- Integracion en suites de benchmarking internas: incorporar los resultados como entrada de referencia en herramientas de comparacion de modelos de vision.

## Benchmarks y rendimiento

| Readout | Top-1 accuracy (%) | Epocas |
|---|---:|---:|
| LP (linear probe) | 33,69 | 100 |
| AP (attention probe) | 52,39 | 100 |

Los resultados completos provienen de los ensayos adoptados en las Tablas Suplementarias 27 (LP) y 28 (AP) del articulo citado. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), por no ser aplicables a un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del encoder ViT-g/16 (1B) a 384 px, que debe obtenerse por separado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; un encoder de 1B parametros a 384 px probablemente requiere VRAM considerable, pero no se aportan cifras.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aplican a este artefacto); el flujo previsto es cargar los safetensors en el lector de evaluacion extendido descrito en `task_config.json`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 task readouts (este) | encoder 1B + readouts no declarados | no aplica | LP 33,69 % / AP 52,39 % (ImageNet-1K 1 %) | MIT (readouts) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar por separado el encoder V-JEPA 2.1 ViT-g/16 (1B) 384 px de Meta (`vjepa2_1_vitg_384.pt`, estado `target_encoder`).
- Los ficheros contienen solo parametros de tarea LP o AP; excluyen encoder, predictor y sondas downstream preentrenadas.
- La comprobacion de exportacion se limito a tres ejemplos reales por cabezal y no reejecuta el score completo; los resultados reportados provienen de los ensayos del articulo, no de una reevaluacion independiente.
- La licencia MIT cubre unicamente los readouts y la documentacion del equipo; los terminos del modelo base de Meta y del dataset ImageNet-1K son independientes y deben respetarse.
- Ambito restringido a clasificacion de imagenes en 1.000 clases; no admite texto, audio ni generacion.
- Riesgo de sesgos y alucinacion: no aplica en el sentido generativo, pero los sesgos del dataset ImageNet-1K y del encoder subyacente se heredan en las predicciones.
- Sin datos publicados sobre cuantizacion, latencia o requisitos de hardware, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigacion sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-imagenet1k-1percent-probes
- Proyecto y codigo: https://gatheluck.github.io/VisionModelBaselines/
- Encoder V-JEPA 2.1 de Meta: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Pesos LP: weights/lp-seed-0.safetensors (dentro del repositorio)
- Pesos AP: weights/ap-seed-0.safetensors (dentro del repositorio)
- Configuracion de tarea: task_config.json (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
- Atribucion y fuentes: NOTICE (dentro del repositorio)
