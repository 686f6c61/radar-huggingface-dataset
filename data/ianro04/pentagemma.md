# ianro04/PentaGemma

## Resumen

PentaGemma es un ajuste fino (fine-tune) del modelo Gemma 4 E2B IT de Google, desarrollado por el usuario ianro04 como proyecto personal de aficionado. Su proposito declarado es la generacion de resumenes de texto de exactamente cinco frases, una especializacion deliberadamente estrecha que el autor presenta tambien como una "obsesion por el numero 5". El modelo parte de la variante instructiva E2B de la familia Gemma 4 y se ha entrenado sobre el dataset `abisee/cnn_dailymail`, un corpus clasico de resumen de noticias.

El ajuste se realizo con la libreria Unsloth y se distribuye principalmente en formato GGUF para su uso con llama.cpp; el repositorio ocupa 27,8 GB e incluye un archivo cuantizado Q4_K_S como artefacto principal y un proyector multimodal F16 separado. El dato de safetensors indica 4.647.450.147 parametros totales, lo que situa el modelo en la gama de ~4,6 mil millones de parametros, coherente con una variante compacta de Gemma 4.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el flujo tipico de adaptacion de un modelo base abierto a una tarea concreta mediante fine-tuning ligero y cuantizacion para despliegue local. No es un modelo de proposito general ni compite con los grandes modelos de resumen; es una pieza de demostracion con 877 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E2B) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_S (GGUF), F16 para el proyector multimodal |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el repo base) |

## Arquitectura y entrenamiento

PentaGemma hereda la arquitectura del modelo base `unsloth/gemma-4-E2B-it`, un transformer decoder-only de la familia Gemma 4 en su variante E2B. No se dispone de detalles publicados sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni ventana de contexto en la informacion proporcionada; estos datos deben consultarse en la model card del modelo base.

El entrenamiento consistio en un fine-tuning supervisado sobre el dataset `abisee/cnn_dailymail`, orientado a producir resumenes de cinco frases. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es de proceso, no de arquitectura: el uso de Unsloth para el ajuste y la conversion a GGUF, y la publicacion de un proyector multimodal separado (`gemma-4-e2b-it.F16-mmproj.gguf`) que permite reutilizar la parte visual del modelo base de forma independiente.

## Capacidades

- Generacion de resumenes de texto de cinco frases, su tarea principal y para la que fue ajustado.
- Generacion de texto general heredada del modelo base instructivo Gemma 4 E2B IT.
- Capacidades multimodales parciales: el repo incluye un proyector F16 para uso multimodal separado, aunque el autor no detalla su alcance.
- Soporte de conversacion multi-turno (tag `conversational` en el repo).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Resumen de articulos de noticias: el modelo se entreno sobre CNN/DailyMail, por lo que es adecuado para condensar noticias en cinco frases, su escenario natural.
- Generacion de resumenes ejecutivos en pipelines de contenido: puede integrarse en un flujo que reciba texto largo y devuelva un resumen acotado de longitud fija, util cuando se exige formato uniforme.
- Preprocesado para busqueda y RAG: resumir documentos antes de indexarlos reduce el ruido y el coste de almacenamiento en sistemas de recuperacion.
- Demostracion educativa de fine-tuning: sirve como ejemplo reproducible de ajuste con Unsloth y despliegue en GGUF para talleres y cursos.
- Prototipado local en CPU: al distribuirse en GGUF Q4_K_S, puede ejecutarse con llama.cpp en equipos sin GPU, util para pruebas de concepto.
- Resumen de actas o correos en entornos con recursos limitados: su tamano compacto permite desplegarlo en un portatil o servidor modesto para tareas de sintesis de texto corto.
- Integracion en la Space de demostracion del autor: el modelo esta pensado para su Space dedicado, con ZeroGPU cuando esta disponible y CPU como respaldo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_S, un modelo de ~4,6 mil millones de parametros requiere aproximadamente 3-4 GB de memoria, mas overhead de contexto y del proyector multimodal si se usa.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 3060 de 12 GB o superior es suficiente para la variante cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_S; el proyector F16 y contextos largos incrementan el requisito.
- Opciones de despliegue: llama.cpp (comando de ejemplo `llama-cli -hf ianro04/PentaGemma --jinja`), y por extension cualquier frontal compatible con GGUF como Ollama o LM Studio; no se documenta soporte de vLLM o TGI.
- Latencia y throughput: no disponibles; el autor advierte que el fallback a CPU en su Space puede ser "muy lento" para documentos grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PentaGemma | 4.647.450.147 | no disponible | Resumen de 5 frases | Apache-2.0 | GGUF en HF |
| Gemma 4 E2B IT (base) | ~4,6 B (variante E2B) | no disponible | Proposito general instructivo | Apache-2.0 | safetensors y GGUF |
| Modelos de resumen genericos (p. ej. BART, PEGASUS) | 0,4-0,6 B tipico | 1.024 tokens tipico | Resumen abstractivo | MIT / Apache-2.0 | HF |

La comparativa con modelos de resumen clasicos es orientativa: PentaGemma es mucho mayor en parametros que BART o PEGASUS, pero su ventaja es la instruccion explicita de cinco frases y la herencia de capacidades conversacionales del modelo base. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Proyecto de aficionado sin validacion formal: no hay evaluacion publicada de calidad, coherencia ni fidelidad de los resumenes.
- Especializacion estrecha: el ajuste fuerza resumenes de cinco frases; puede degradar el comportamiento en otras tareas respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede introducir datos no presentes en el texto original, especialmente en documentos largos.
- Sesgos: no documentados; hereda los del modelo base Gemma 4 y los del corpus CNN/DailyMail, centrado en noticias en ingles.
- Idioma: el dataset de entrenamiento es en ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; documentos muy largos pueden truncarse.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y de los datos de entrenamiento.
- Despliegue en CPU: el autor advierte de latencia muy alta en el fallback a CPU de su Space.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianro04/PentaGemma
- Space de demostracion: https://huggingface.co/spaces/ianro04/PentaGemma
- Notebook de Kaggle: https://www.kaggle.com/code/cloudeerie/pentagemma/
- Repositorio GitHub: https://github.com/CloudEerie/PentaGemma
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Unsloth: https://github.com/unslothai/unsloth
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
