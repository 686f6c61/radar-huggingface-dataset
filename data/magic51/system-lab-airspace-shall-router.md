# Magic51/system-lab-airspace-shall-router

## Resumen

Magic51/system-lab-airspace-shall-router es un clasificador de texto experimental, de tamano reducido, publicado en Hugging Face por el usuario Magic51. Se construye como un ajuste fino (*finetune*) del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2` y su tarea concreta es la clasificacion de texto en ingles segun la presencia literal de la palabra `shall`.

El repositorio se presenta explicitamente como un "student" (estudiante) experimental de enrutamiento por lenguaje literal, asociado a un proyecto de mayor alcance denominado System Lab Airspace Operations. La model card deja claro que el modelo no determina si existe una obligacion legal, si se aplica o si se ha cumplido: solo detecta la presencia literal del termino. Esta delimitacion es importante para entender su alcance real.

El modelo es relevante no por su rendimiento -no se publican metricas de calidad ni benchmarks- sino como ejemplo de artefacto experimental con trazabilidad documental exhaustiva: la model card incluye hashes, referencias a releases, informes de CI y registros de verificacion. El tamano del repositorio es de 0.0 GB, lo que sugiere que los pesos podrian no estar alojados o que el artefacto es minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de sentence-transformers/all-MiniLM-L6-v2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (libreria declarada: pytorch; tamano de repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un transformer pequeno disenado originalmente para generar embeddings de frases. Sobre esa base se ha realizado un ajuste fino para una tarea de clasificacion de texto binaria o de enrutamiento: detectar la presencia literal del token `shall` en texto en ingles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni sobre innovaciones tecnicas especificas. La model card menciona que existen "source passages, dataset and annotation rows, splits, training history" preservados, pero no publica sus cifras ni detalles en la informacion disponible. El autor etiqueta el modelo como `experimental` y `requires-review`, lo que indica que no ha superado un proceso de validacion formal.

## Capacidades

- Clasificacion de texto en ingles orientada a la deteccion literal de la palabra `shall`.
- Enrutamiento simple basado en la presencia de un termino concreto.
- Inferencia con libreria PyTorch (pipeline declarado: `text-classification`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue: solo ingles (`en`).
- Capacidades especiales: no disponibles.

## Casos de uso

- Filtrado preliminar de documentos legales en ingles: el modelo puede actuar como primera capa para marcar fragmentos que contienen literalmente el termino `shall`, antes de un analisis juridico humano o de un modelo mayor.
- Enrutamiento de clausulas contractuales: en un pipeline de procesamiento documental, se usaria para separar pasajes con lenguaje obligacional literal de los que no lo contienen.
- Etiquetado de datasets de entrenamiento: util para anotar de forma automatica si un texto contiene el termino objetivo, como paso previo a la supervision humana.
- Componente de un sistema de triaje documental: combinado con otros clasificadores, serviria para priorizar revision de documentos con vocabulario normativo.
- Prueba de concepto de enrutamiento por palabras clave: util en investigacion para comparar un clasificador neuronal pequeno frente a reglas basadas en expresiones regulares.
- Auditoria de consistencia de datasets: permite verificar rapidamente la proporcion de textos que contienen `shall` en un corpus antes de entrenar otros modelos.
- Docencia y experimentacion: ejemplo de ajuste fino de un MiniLM para una tarea muy acotada, con documentacion de trazabilidad extensa.

Ninguno de estos casos debe interpretarse como determinacion de obligaciones legales: el propio autor advierte que el modelo no evalua si una obligacion existe, se aplica o se cumple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona pruebas de interfaz (214 tests de interfaz, 721 tests de backend) y verificaciones de CI, pero estas corresponden a la aplicacion asociada, no al rendimiento del clasificador. No se proporcionan metricas como precision, recall, F1, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al derivar de MiniLM-L6-v2 (modelo pequeno), la inferencia deberia caber en CPU y en GPUs de consumo, pero no hay cifras publicadas.
- GPU recomendadas: no disponibles; por el tamano del modelo base, cualquier GPU consumer moderna seria suficiente en teoria.
- Cabe en GPU consumer: previsiblemente si (basado en el modelo base, no en datos publicados del autor).
- Opciones de despliegue: no documentadas; la libreria declarada es PyTorch. No hay referencias a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magic51/system-lab-airspace-shall-router | no disponible | no disponible | Clasificacion (presencia de `shall`) | apache-2.0 | Hugging Face, experimental |
| sentence-transformers/all-MiniLM-L6-v2 | ~22M (segun modelo base publico) | 256 tokens (segun modelo base publico) | Embeddings de frases | apache-2.0 | Ampliamente disponible |
| Clasificadores de texto legales en ingles | no disponible | no disponible | Clasificacion legal | variable | variable |

La comparativa con alternativas especificas de clasificacion de lenguaje obligacional no esta disponible en la informacion proporcionada. El unico punto de referencia claro es su modelo base, all-MiniLM-L6-v2, del que hereda arquitectura y licencia pero no la tarea.

## Limitaciones y advertencias

- El modelo detecta la presencia literal de `shall` y no evalua significado juridico, obligatoriedad, aplicabilidad ni cumplimiento.
- Etiquetado por el autor como `experimental` y `requires-review`: no ha pasado una validacion formal.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de adopcion o verificacion por la comunidad.
- Tamano de repositorio de 0.0 GB: podria no contener los pesos completos o ser un artefacto minimo; conviene verificar antes de su uso.
- Solo soporta ingles.
- No hay benchmarks publicados que respalden su calidad.
- Riesgo de alucinacion no aplica en el mismo sentido que en modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de validacion hacen desaconsejable su uso en produccion sin evaluacion propia.
- La model card incluye advertencias sobre que el proyecto no constituye permiso operacional, decision de autoridad ni comando de aeronave; estas delimitaciones deben respetarse.
- La documentacion mezcla informacion del clasificador con informacion de una aplicacion y releases de software, lo que puede dificultar identificar que parte describe realmente al modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Magic51/system-lab-airspace-shall-router
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio asociado (referenciado en la model card): https://github.com/michelegiletto-beep/airspace-operations
- Release 0.3.10-rc.1: https://github.com/michelegiletto-beep/airspace-operations/releases/tag/v0.3.10-rc.1
- CI mencionada: https://github.com/michelegiletto-beep/airspace-operations/actions/runs/49087054369
