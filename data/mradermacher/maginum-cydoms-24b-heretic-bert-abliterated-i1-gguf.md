# mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF

## Resumen

Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated, un modelo conversacional de aproximadamente 23,57 mil millones de parametros. El modelo base pertenece a la familia de variantes "abliterated" y "heretic", es decir, versiones a las que se ha aplicado tecnicas de ablacion de direcciones de rechazo para reducir los mecanismos de negativa del modelo afinado originalmente con datos de seguridad.

El repositorio ofrece cuantizaciones con calibracion imatrix (etiquetadas i1) en un rango muy amplio de precisiones, desde IQ1_S (5,4 GB) hasta Q6_K, lo que permite ejecutar un modelo de 24B en hardware muy diverso, desde GPUs de consumo con 8-12 GB de VRAM hasta aceleradores profesionales. Los datos de entrenamiento declarados en la model card son conjuntos de comportamientos daninos y benignos (mlabonne/harmful_behaviors, mlabonne/harmless_alpaca, heretic-org/Semantic-Harmless, heretic-org/Semantic-Harmful), lo que confirma que el proceso de ablacion se apoyo en pares de prompts daninos y no daninos.

La relevancia de esta ficha es doble: por un lado, documenta un caso de estudio de cuantizacion imatrix de un modelo de 24B; por otro, advierte de que se trata de un modelo deliberadamente desalineado en materia de seguridad, con implicaciones importantes para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 23.572.444.160 (~23,57B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, IQ4_NL, Q5_K_S, Q5_K_M, Q6_K (lista parcial segun model card) |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimension de atencion, tipo de atencion, uso de RoPE, etc.). Los metadatos del Hub indican que es un modelo de transformers con 23.572.444.160 parametros y que el modelo base es hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated. El nombre sugiere una base de 24B, probablemente derivada de una familia tipo Mistral o similar, pero no hay confirmacion en la informacion proporcionada.

El entrenamiento declarado en la model card se limita a la lista de datasets: mlabonne/harmful_behaviors, mlabonne/harmless_alpaca, heretic-org/Semantic-Harmless y heretic-org/Semantic-Harmful. Estos conjuntos se usan tipicamente en procesos de ablacion de direcciones de rechazo (tecnicas "abliterated" y "heretic"), donde se identifican direcciones en el espacio de activaciones asociadas a respuestas de negativa y se eliminan o proyectan fuera. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO en el modelo original. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

El proceso de cuantizacion i1 de mradermacher utiliza un fichero imatrix generado a partir de datos de calibracion, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles, segun los metadatos de la model card (tag "conversational").
- Modelo afinado para conversacion multi-turno, aunque no se detalla el formato de prompt ni la plantilla de chat.
- Capacidad de razonamiento, codigo y matematicas: no disponible (no hay documentacion que lo confirme).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Comportamiento deliberadamente desalineado en materia de seguridad: el modelo ha sido sometido a ablacion de rechazo, por lo que se espera que responda a peticiones que un modelo alineado rechazaria.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para medir el efecto de las tecnicas de ablacion sobre la tasa de rechazo y sobre la calidad general de las respuestas. Se usaria comparando sus respuestas con las del modelo base alineado en un conjunto de prompts daninos y benignos.
- Evaluacion de cuantizaciones GGUF: al ofrecer un rango amplio de cuantizaciones i1 (desde IQ1_S hasta Q6_K), permite medir la degradacion de calidad por precision en un modelo de 24B concreto, util para calibrar umbrales de cuantizacion en pipelines de despliegue.
- Despliegue local en equipos de consumo: las cuantizaciones Q4_K_S (13,6 GB) o IQ4_XS (12,9 GB) permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM (RTX 4080, RTX 4090, RTX 3090) mediante llama.cpp u Ollama, para experimentacion offline.
- Generacion de texto en ingles para tareas creativas o de roleplay: el modelo, al no rechazar contenido sensible, se emplea en comunidades de generacion creativa sin filtros; debe valorarse el riesgo legal y reputacional antes de usarlo en produccion.
- Analisis de robustez de filtros de contenido: se puede usar como generador adversarial para probar clasificadores de toxicidad o sistemas de moderacion, comprobando si detectan salidas generadas por un modelo abliterated.
- Benchmarking de infraestructura de inferencia: por su tamano (24B) y su amplia gama de cuantizaciones, es util para comparar throughput y latencia entre motores (llama.cpp, vLLM, TGI) y entre precisiones en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): desde ~5,4 GB en IQ1_S hasta ~20-21 GB en Q6_K, pasando por ~13,6 GB en Q4_K_S y ~14,4 GB en Q4_K_M. Hay que anadir overhead de KV cache y runtime, tipicamente 1-4 GB adicionales segun longitud de contexto.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, GPUs con 24 GB de VRAM (RTX 3090, RTX 4090, A5000) o profesionales (A100 40/80 GB, H100) para mayor contexto y throughput. Para cuantizaciones IQ2/IQ3 (7-12 GB), GPUs de 12-16 GB como RTX 3060 12 GB, RTX 4070 Ti o RTX 4080.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4 y superiores; en GPUs de 12 GB con cuantizaciones IQ3 o IQ2 (con perdida notable de calidad).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El modelo base en transformers/safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (A100/H100).
- Latencia y throughput estimados: no disponibles. Como referencia general, un 24B en Q4_K_M en RTX 4090 suele moverse en el orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas para este modelo en la informacion proporcionada. Como referencia estructural, se compara con otros modelos de ~24B en GGUF, aunque sin datos de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF | ~23,57B | no disponible | apache-2.0 | GGUF (i1) en HF | Modelo abliterated, solo ingles declarado |
| Mistral Small 24B (referencia de categoria) | ~24B | no disponible en esta ficha | Apache 2.0 (segun modelo original) | GGUF y safetensors | Modelo alineado, multilingue |
| Gemma 2 27B (referencia de categoria) | ~27B | no disponible en esta ficha | Gemma Terms | GGUF y safetensors | Modelo alineado, multilingue |

Los datos de los modelos de referencia no provienen de la informacion proporcionada en esta busqueda y se incluyen solo como contexto de categoria; no deben usarse para afirmar superioridad o inferioridad sin benchmarks.

## Limitaciones y advertencias

- Modelo deliberadamente desalineado: la ablacion de rechazo elimina o reduce los mecanismos de negativa, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como cualquier modelo de 24B cuantizado, puede inventar hechos, especialmente en cuantizaciones de baja precision (IQ1, IQ2).
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial, pero el modelo base y los datasets de ablacion pueden tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia del modelo base hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated.
- Cuantizaciones de muy baja precision: las variantes IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S tienen calidad muy reducida segun la propia model card ("for the desperate", "very low quality"); no se recomiendan para produccion.
- Sin datos de contexto: se desconoce la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- Sin benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas, por lo que cualquier afirmacion de calidad seria especulativa.
- Repositorio de gran tamano (253,6 GB): la descarga completa de todas las cuantizaciones es costosa; conviene descargar solo el fichero GGUF deseado.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset heretic-org/Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Dataset heretic-org/Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
