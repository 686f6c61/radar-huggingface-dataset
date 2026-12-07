# gatheluck/vjepa21-vitg-imagenet1k-10percent-probes

## Resumen

V-JEPA 2.1 task readouts for ImageNet-1K 10% es un conjunto de parametros de tarea (readouts) entrenados sobre el encoder V-JEPA 2.1 ViT-g/16 de Meta, publicado por el equipo Vision Model Baselines (usuario gatheluck) como parte de su evaluacion de baselines de modelos de vision. No se trata de un modelo autonomo: son cabezas de clasificacion de 1.000 clases que se acoplan a las caracteristicas congeladas del encoder para evaluar su calidad representacional mediante protocolos de sonda lineal (LP) y sonda atencional (AP).

El artefacto reproduce la evaluacion congelada de la Figura 5 del articulo *Revisiting Vision Model Baselines in the Deep Learning Era*, usando el subconjunto etiquetado del 10% de ImageNet-1K. El unico resultado publicado es una readout AP con 67,90% de top-1 tras 100 epocas; los pesos corresponden a la semilla 0. El repositorio no contiene el encoder de Meta ni predictores: solo los parametros de tarea, que deben inyectarse en un lector de evaluacion extendido compatible tras verificar claves y formas.

Su relevancia es metodologica: permite reproducir y auditar una comparativa de baselines de vision con un protocolo fijo, sin necesidad de reentrenar el backbone. Esta pensado para investigadores que quieran verificar cifras de evaluacion lineal o atencional sobre caracteristicas congeladas de V-JEPA 2.1, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Readout de tarea (sonda AP) sobre encoder V-JEPA 2.1 ViT-g/16 congelado |
| Parametros totales | no disponible (solo se publican los parametros de la readout; el encoder ViT-g/16 (1B) se obtiene aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 384 px segun el encoder referenciado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes en 1.000 clases de ImageNet-1K) |
| Licencia | MIT (solo cubre las readouts y la documentacion del equipo; los terminos del modelo base y del dataset son independientes) |
| Formato de pesos | safetensors (fichero `ap-seed-0.safetensors`) |

## Arquitectura y entrenamiento

El objeto publicado es una readout de tipo sonda atencional (AP, attention probe) de 1.000 clases, entrenada sobre las caracteristicas congeladas del encoder V-JEPA 2.1 ViT-g/16 (1B parametros, 384 px). El encoder es un modelo de video/imagen de la familia V-JEPA 2.1 de Meta, que se descarga por separado (`vjepa2_1_vitg_384.pt`, estado `target_encoder`) desde el repositorio oficial de facebookresearch. La readout se entrena con el subconjunto del 10% etiquetado de ImageNet-1K durante 100 epocas en la semilla 0.

El repositorio incluye un `task_config.json` con el checksum del encoder, la interfaz de caracteristicas, los nombres, formas y dtypes de los parametros de tarea, y los checksums de fichero. El proceso de uso requiere construir el lector de evaluacion extendido correspondiente y copiar el fichero de pesos en los parametros entrenables con el mismo nombre, comprobando previamente todas las claves y formas. El autor verifico que las salidas reconstruidas sobre tres ejemplos de evaluacion por cabeza coincidian byte a byte con el modelo de entrenamiento original, aunque esta comprobacion de exportacion no reejecuta la puntuacion completa. No se documentan detalles sobre RLHF, DPO ni innovaciones de decodificacion, por tratarse de una sonda de evaluacion y no de un modelo generativo.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K mediante sonda atencional sobre caracteristicas congeladas de V-JEPA 2.1 ViT-g/16.
- Evaluacion de calidad representacional del encoder en regimen de pocos datos (10% del conjunto etiquetado de entrenamiento).
- Reproduccion de la cifra de la Figura 5 del articulo de baselines (top-1 67,90% en AP, 100 epocas).
- Verificacion de exportacion: las salidas reconstruidas coinciden byte a byte con el modelo de entrenamiento en tres ejemplos por cabeza.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye capacidades de vision generativa, audio ni modos de pensamiento.

## Casos de uso

- Reproduccion de baselines de vision: investigar la calidad de las caracteristicas de V-JEPA 2.1 ViT-g/16 con un protocolo fijo (AP, 10% de ImageNet-1K) y comparar con otras familias de encoders bajo las mismas condiciones.
- Auditoria de cifras publicadas: verificar el 67,90% de top-1 reportado en la Figura 5 del articulo cargando la readout y el encoder de Meta, y comprobando la coincidencia de salidas.
- Evaluacion de encoders congelados en pocos datos: usar el 10% etiquetado como regimen de referencia para medir la transferibilidad de representaciones sin reentrenar el backbone.
- Desarrollo de pipelines de evaluacion: integrar el `task_config.json` y el lector extendido en un framework interno de benchmarks de vision para estandarizar la comparacion entre checkpoints.
- Docencia e investigacion reproducible: servir como ejemplo de exportacion de parametros de tarea con checksums y verificacion byte a byte para cursos o articulos sobre evaluacion de representaciones.
- Validacion de infraestructura: probar la carga de safetensors, la inyeccion de parametros por nombre y forma, y la compatibilidad con el encoder `vjepa2_1_vitg_384.pt` antes de escalar a otras readouts del mismo equipo.

## Benchmarks y rendimiento

| Readout | Top-1 accuracy (%) | Epocas | Pesos |
|---|---:|---:|---|
| AP | 67,90 | 100 | `weights/ap-seed-0.safetensors` |

No se han publicado en la informacion disponible resultados de LP (sonda lineal) ni de otras semillas; el autor remite a las Tablas 27 (LP) y 28 (AP) del material suplementario del articulo para las puntuaciones completas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el encoder ViT-g/16 (1B parametros) a 384 px requiere en la practica una GPU con memoria suficiente para un backbone de ese tamano (orientativamente 16-24 GB en precision reducida, estimacion no confirmada por el autor). La readout en si es de pequeno tamano.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del encoder, se situa en el rango de A100, H100 o GPUs consumer de gama alta con memoria suficiente.
- Cabe en GPU consumer: no confirmado; depende del encoder de Meta, no de la readout.
- Opciones de despliegue: carga manual de safetensors y del checkpoint `.pt` del encoder en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 task readouts (este) | Readout sobre encoder ViT-g/16 (1B) | Imagen 384 px | AP top-1 67,90% (ImageNet-1K 10%) | MIT (solo readouts) | Hugging Face, requiere encoder aparte |
| Otras readouts del mismo equipo (LP/AP, otras semillas) | no disponible | Imagen 384 px | no disponible en esta ficha | MIT (presumiblemente) | Repositorio del proyecto Vision Model Baselines |
| Encoders alternativos de la comparativa del articulo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos de la misma categoria; se indica "no disponible".

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar por separado el encoder V-JEPA 2.1 ViT-g/16 (1B) de Meta y construir un lector de evaluacion extendido compatible.
- Solo se publica una readout AP de la semilla 0; no hay pesos LP ni otras semillas en este repositorio.
- El resultado de 67,90% top-1 corresponde a un unico regimen (10% de ImageNet-1K, 100 epocas) y no debe extrapolarse a otros tamanos de datos o tareas.
- La licencia MIT cubre unicamente las readouts y la documentacion del equipo; los terminos del modelo base de Meta y del dataset ImageNet son independientes y deben revisarse por separado.
- La verificacion de exportacion se limita a tres ejemplos por cabeza y no reejecuta la puntuacion completa; posibles discrepancias en otros ejemplos no estan descartadas por el autor.
- Sesgos y riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion hereda los sesgos de ImageNet-1K y del encoder subyacente.
- No apto para produccion como clasificador general: su proposito es la evaluacion reproducible de baselines, no el despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/vjepa21-vitg-imagenet1k-10percent-probes
- Proyecto y codigo Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Checkpoints de V-JEPA 2.1 de Meta: https://github.com/facebookresearch/vjepa2#v-jepa-21-pretrained-checkpoints
- Configuracion de tarea: `task_config.json` (en el repositorio del modelo)
- Pesos de la readout: `weights/ap-seed-0.safetensors` (en el repositorio del modelo)
- Licencia: `LICENSE` (MIT) en el repositorio del modelo
- Atribuciones y fuentes: `NOTICE` en el repositorio del modelo
