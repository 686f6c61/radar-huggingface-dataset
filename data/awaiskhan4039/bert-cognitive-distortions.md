# awaiskhan4039/bert-cognitive-distortions

## Resumen

`awaiskhan4039/bert-cognitive-distortions` es un ajuste fino de BERT publicado por el usuario awaiskhan4039 en Hugging Face. Por el identificador y el nombre del repositorio, el modelo está orientado a la deteccion de distorsiones cognitivas, una tarea de clasificacion de texto propia del ambito de la salud mental y la psicologia clinica computacional. El modelo cuenta con 109.486.854 parametros, lo que corresponde a la arquitectura BERT-base (aproximadamente 110 millones de parametros), y se distribuye en formato safetensors con un tamano de repositorio de 0,9 GB.

La relevancia de este modelo es limitada y muy especifica: se trata de un artefacto de ajuste fino de un unico autor, con 54 descargas y ningun "like", sin model card sustantiva (unicamente la declaracion de licencia), sin pipeline declarado y sin resultados de evaluacion publicados. No debe confundirse con un modelo fundacional ni con una herramienta lista para produccion; su interes es el de un ejemplo de adaptacion de BERT a una tarea de clasificacion especializada.

Dado que la informacion disponible es minima, esta ficha documenta lo que puede verificarse (arquitectura base, numero de parametros, licencia y formato) y marca explicitamente como no disponible todo aquello que el autor no ha publicado: datos de entrenamiento, idiomas, metricas, pipeline y limitaciones declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, ajuste fino sobre BERT-base) |
| Parametros totales | 109.486.854 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la arquitectura BERT-base admite tipicamente 512 tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en fp32/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en BERT, un encoder transformer bidireccional. El recuento de parametros (109.486.854) coincide con el de BERT-base, es decir, 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con una cabeza de clasificacion anadida para la tarea de distorsiones cognitivas. Al ser un encoder, no genera texto de forma autorregresiva: produce representaciones contextuales y, con la cabeza de clasificacion, etiquetas o probabilidades sobre clases.

No hay informacion publicada sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, si se aplicaron tecnicas de RLHF/DPO (poco habituales en un encoder de clasificacion) ni sobre el procedimiento de ajuste fino (hiperparametros, epocas, congelacion de capas). Tampoco se documenta ninguna innovacion tecnica adicional. Todo ello debe considerarse no disponible.

## Capacidades

- Clasificacion de texto: el uso previsto, segun el nombre del repositorio, es la deteccion o categorizacion de distorsiones cognitivas en textos.
- Representaciones contextuales: al ser un encoder BERT, puede emplearse para extraer embeddings de frases para tareas downstream.
- Generacion de texto: no soportada de forma nativa (no es un modelo causal).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de investigacion en psicologia clinica computacional: usar el modelo como punto de partida para clasificar fragmentos de texto segun categorias de distorsion cognitiva, validando antes su comportamiento con un conjunto de test propio.
- Etiquetado asistido de corpus terapeuticos: preanotar conversaciones o diarios de pacientes para su revision posterior por un profesional, reduciendo el coste de anotacion manual.
- Filtrado y triaje en plataformas de salud mental: detectar mensajes que contengan patrones linguisticos asociados a distorsiones cognitivas para derivarlos a revision humana.
- Linea base en experimentos de clasificacion: comparar un ajuste fino de BERT frente a modelos mayores (LLM) en tareas de clasificacion de texto corto, dado su bajo coste de inferencia.
- Extraccion de embeddings para clustering: generar representaciones de textos y agruparlos para explorar temas o patrones en un corpus clinico.
- Educacion y demostraciones: ilustrar en un curso o taller como adaptar BERT-base a un dominio especifico mediante ajuste fino supervisado.

En todos los casos debe tenerse en cuenta que el modelo no cuenta con evaluacion publicada ni documentacion de entrenamiento, por lo que cualquier uso requiere validacion empirica previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,44 GB solo para los pesos (109,5 M de parametros); en fp16, unos 0,22 GB. Con activaciones y overhead, un entorno de inferencia por lotes pequenos cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch) es la via natural; tambien es posible exportar a ONNX o cuantizar a int8 para CPU. No se documenta compatibilidad con vLLM, llama.cpp u Ollama (herramientas orientadas a modelos generativos).
- Latencia y throughput: no disponibles; al tratarse de un encoder BERT-base, la inferencia es del orden de milisegundos por muestra en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| awaiskhan4039/bert-cognitive-distortions | 109,5 M | no disponible | Clasificacion de distorsiones cognitivas | Apache 2.0 | Hugging Face (54 descargas) |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base generalista (encoder) | Apache 2.0 | Hugging Face (ampliamente usado) |
| roberta-base | 125 M | 512 tokens | Modelo base generalista (encoder) | MIT | Hugging Face |
| MentalBERT | ~110 M | 512 tokens | Dominio de salud mental (encoder) | MIT (verificar en el repositorio) | Hugging Face |

La comparacion es estructural: este modelo es un ajuste fino de BERT-base, por lo que su tamano y coste son equivalentes a los de la familia BERT. La diferencia frente a MentalBERT u otros encoders de dominio es que no hay evidencia publicada de su rendimiento ni de la calidad de sus datos de entrenamiento.

## Limitaciones y advertencias

- Ausencia de evaluacion: no hay metricas, conjunto de test ni validacion publicada; no es posible afirmar su calidad.
- Documentacion minima: la model card solo declara la licencia; se desconoce el dataset, el procedimiento de entrenamiento y los idiomas.
- Riesgo de alucinacion y falsos positivos: en clasificacion de salud mental, los errores pueden tener consecuencias; no debe usarse como unico criterio en decisiones clinicas.
- Sesgos: al no documentarse el corpus, se desconocen los sesgos demograficos, linguisticos o culturales del ajuste fino.
- Ambito limitado: es un encoder de clasificacion, no un modelo conversacional ni generativo; no debe emplearse para generar respuestas terapeuticas.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la falta de garantias sobre el rendimiento y la procedencia de los datos exige una auditoria propia antes de integrarlo en produccion.
- Confidencialidad: cualquier uso con textos de pacientes requiere cumplimiento de normativa de proteccion de datos (RGPD) y revision etica.
- Baja adopcion: 54 descargas y cero "like" indican que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/awaiskhan4039/bert-cognitive-distortions
- Modelo base de referencia (BERT): https://huggingface.co/google-bert/bert-base-uncased
- Paper original de BERT: https://arxiv.org/abs/1810.04805

No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo concreto.
