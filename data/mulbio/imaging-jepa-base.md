# mulbio/imaging-jepa-base

## Resumen
`mulbio/imaging-jepa-base` es un checkpoint preentrenado de tipo JEPA (Joint Embedding Predictive Architecture) para extraccion de caracteristicas de imagen, publicado por el proyecto `mulbio`, un modelo mundial (world model) multimodal de ambito biomedico de codigo abierto. El modelo forma parte de la primera etapa del pipeline (`Stage 1: imaging`) y su objetivo es proyectar imagen medica 2D/3D, secuenciacion genomica completa, registros clinicos longitudinales (EHR) y notas clinicas sobre una variedad de paciente compartida en tiempo continuo.

Con 480.322 parametros (99 tensores), una profundidad de 2 capas, dimension de embedding de 64 y parches de 8, se trata de un modelo muy pequeno, pensado como componente de investigacion y benchmarking metodologico mas que como modelo de produccion autonoma. Su relevancia actual reside en que ejemplifica el uso de arquitecturas predictivas auto-supervisadas en dominios biomedicos sensibles, con serializacion exclusivamente en safetensors y sin datos de participantes, lo que facilita la reproducibilidad y el cumplimiento de gobernanza de datos.

La licencia Apache 2.0 permite uso comercial y modificacion, aunque el propio autor restringe su uso previsto a investigacion y no lo autoriza como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ImagingJEPA` (JEPA, prediccion en espacio latente) |
| Parametros totales | 480.322 (99 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 100% float32) |

Propiedades adicionales declaradas en la model card: `depth = 2`, `embed_dim = 64`, `patch_size = 8`, etapa del pipeline `Stage 1 (imaging)`, version de MulBio `0.1.8` (commit `55028ae`), cohortes de entrenamiento OASIS-3 y ABIDE I & II.

## Arquitectura y entrenamiento
El modelo sigue una arquitectura `ImagingJEPA`, una variante de las arquitecturas conjuntas de prediccion en espacio latente (JEPA) en la que el objetivo de aprendizaje es predecir representaciones latentes de vistas enmascaradas o de contexto, no reconstruir la entrada en pixeles/voxeles. La configuracion especifica es minima: 2 bloques de profundidad, dimension de embedding de 64 y tamano de parche de 8. El modelo se integra en el pipeline `mulbio` en la etapa 1, correspondiente a la rama de imagen.

El checkpoint se entrena sobre las cohortes publicas OASIS-3 (voluntarios adultos, imagen cerebral y datos longitudinales) y ABIDE I y II (estudio de imagen cerebral en trastorno del espectro autista). La model card no detalla el numero de tokens o muestras, la composicion exacta del dataset, la funcion de perdida, ni si se aplicaron fases de RLHF o DPO; todos esos extremos deben considerarse no disponibles. La innovacion principal es el encaje de una rama JEPA de imagen dentro de un modelo mundial biomedico multimodal de paciente compartido.

## Capacidades
- Extraccion de caracteristicas de imagen medica 2D/3D (`pipeline_tag: feature-extraction`), mapeadas a un espacio latente de dimension 64.
- Generacion de embeddings compactos y reutilizables para tareas posteriores (clasificacion, recuperacion, prediccion longitudinal).
- Integracion en el pipeline multimodal `mulbio` junto a genoma, EHR y notas clinicas (aunque esas ramas no forman parte de este checkpoint).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No dispone de modelo de generacion de texto: no genera texto, codigo ni matematicas.
- Capacidades multilingues: no disponibles (no es un modelo de texto).
- No hay modo thinking, vision generalista ni audio documentados.

## Casos de uso
- Extraccion de caracteristicas para clasificacion de imagen cerebral: generar embeddings de volumentes 3D de OASIS-3 o ABIDE y alimentar un cabezal pequeño de clasificacion (por ejemplo, diagnostico ASK/neurotipico) como linea base metodologica.
- Recuperacion de pacientes similares: indexar embeddings de la etapa de imagen y usar distancia coseno para construir vecindarios de casos comparables en estudios longitudinales.
- Validacion de pipelines de datos medicos: comprobar de extremo a extremo que la carga de safetensors, el preprocesado de parches 8x8 y la inferencia en CPU funcionan correctamente antes de escalar a ramas multimodales.
- Prototipado de modelos mundiales biomedicos: servir como bloque base sobre el que conectar las ramas de genomica, EHR y texto en la manifold compartida del proyecto MulBio.
- Benchmarking y auditoria de privacidad: emplear un modelo pequeno con pesos tipados en float32 y sin datos incluidos para evaluar reproducibilidad y controles de gobernanza de datos.
- Docencia y experimentacion: con 480.322 parametros entra en CPU y en cuadernos de investigacion, ideal para explicar el funcionamiento de JEPA con datos de imagen por parches.
- Deteccion de cambios longitudinales a nivel de embedding: comparar representaciones de adquisiciones del mismo paciente en distintos momentos como indicador preliminar de evolucion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 10 MB con pesos en float32 (480.322 parametros x 4 bytes ≈ 1,9 MB) mas la memoria de activaciones, que sera dominante y depende del tamano de la imagen y de `patch_size = 8`.
- GPU recomendadas: no disponible; cualquier GPU NVIDIA es sobrada y tambien funciona en CPU (`device="cpu"` en el ejemplo oficial).
- Cabe en cualquier GPU consumer, incluso en modelos muy antiguos, y por supuesto en tarjetas modernas como la RTX 4090 o la RTX 3060; tambien en Apple Silicon.
- Opciones de despliegue: carga nativa con `mulbio.hub.load_pretrained`, que instancia el modelo desde safetensors. No se documentan pesos GGUF ni soporte de vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han localizado alternativas equivalentes comparables en la informacion disponible. Como referencia general, los modelos JEPA de image (por ejemplo, las lineas I-JEPA/V-JEPA) son modelos de proposito general de imagen natural con ordenes de magnitud mas de parametros y no estan especializados en imagen medica. La comparativa queda por tanto no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mulbio/imaging-jepa-base` | 480.322 | no disponible | Apache 2.0 | safetensors en el Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Tamano muy reducido: 2 capas y `embed_dim = 64` limitan la capacidad expresiva; no es un extractor de caracteristicas de proposito general.
- No es un dispositivo medico: la model card indica explicitamente que su uso previsto es investigacion y benchmarking metodologico, no diagnostico clinico.
- Riesgo de alucinacion: al ser un modelo de extraccion de caracteristicas sin salida textual, no aplica la noche de texto, pero los embeddings pueden no ser fiable fuera de la distribucion de los datos de entrenamiento (OASIS-3, ABIDE I y II).
- Sesgos de dominio: entrenado sobre cohortes de imagen cerebral muy especificas; su comportamiento en otras modalidades (radiografia, resonancia abdominal, etc.) o poblaciones no esta documentado.
- idiomas y contexto: no disponibles; el proyecto no reporta ventana de contexto ni cobertura idiomatica.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero el autor desautoriza usos clinicos; cualquier despliegue sanitario requeriria validacion regulatoria propia.
- No hay datos sobre datos de entrenamiento (volumen, tokens, composicion, alineamientos), lo que impide auditar sesgos de entrenamiento.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/mulbio/imaging-jepa-base
- Repositorio `mulbio`: https://github.com/mleming/mulbio
