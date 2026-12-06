# mradermacher/TechniqueRAG-Reflection-Ministral-8B-GGUF

## Resumen

TechniqueRAG-Reflection-Ministral-8B-GGUF es la distribucion en formato GGUF del modelo QCRI/TechniqueRAG-Reflection-Ministral-8B, publicada por el usuario mradermacher. El modelo original lo desarrolla el QCRI (Qatar Computing Research Institute) y esta especializado en la anotacion de tecnicas adversarias segun el marco MITRE ATT&CK, una tarea central en el ambito de la ciberseguridad y la inteligencia de amenazas. La version GGUF permite ejecutar el modelo en entornos con llama.cpp y herramientas compatibles, sin necesidad de GPU de datacenter.

El modelo parte de una base Ministral-8B (arquitectura transformer densa de aproximadamente 8.019 millones de parametros) y ha sido entrenado con el dataset qcri-cs/TechniqueRAG-Datasets. Incorpora un enfoque de "reflection" (reflexion) orientado a mejorar la precision en la identificacion de tecnicas ATT&CK a partir de descripciones textuales de comportamiento adversario, combinando recuperacion aumentada (RAG) con razonamiento reflexivo.

La relevancia actual radica en que automatiza una tarea que tradicionalmente requiere analistas humanos especializados: mapear informes de amenazas, alertas o descripciones de incidentes a las tecnicas concretas de MITRE ATT&CK. Al estar disponible en cuantizaciones que van de 3,3 GB a 16,1 GB, el modelo puede desplegarse en estaciones de trabajo de analistas y en pipelines de seguridad sin infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Ministral-8B) |
| Parametros totales | 8.019.808.256 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en Ministral-8B, un transformer denso de 8.000 millones de parametros. Sobre esa base, QCRI ha realizado un ajuste fino especializado utilizando el dataset qcri-cs/TechniqueRAG-Datasets, orientado a la anotacion de tecnicas adversarias del marco MITRE ATT&CK. El nombre "Reflection" sugiere un proceso de entrenamiento que incorpora mecanismos de reflexion o auto-revision en la generacion de la respuesta, aunque la model card no detalla la metodologia exacta de RLHF, DPO ni el numero de tokens de entrenamiento.

La informacion disponible no especifica la composicion exacta del dataset, el numero de tokens utilizados ni si se emplearon tecnicas de decodificacion especulativa u otras optimizaciones. La model card del repositorio GGUF se limita a describir el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) realizado por mradermacher a partir de los pesos originales en safetensors.

## Capacidades

- Anotacion de tecnicas adversarias: identificacion de tecnicas MITRE ATT&CK a partir de descripciones textuales de comportamiento de adversarios.
- Inteligencia de amenazas: procesamiento de informes y alertas de seguridad para extraer tecnicas relevantes.
- Generacion de texto conversacional en ingles.
- Razonamiento reflexivo orientado a tareas de clasificacion y anotacion en el dominio de ciberseguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Anotacion automatizada de informes de amenazas: el modelo puede procesar informes CTI (Cyber Threat Intelligence) y mapear las descripciones de comportamiento a las tecnicas ATT&CK correspondientes, reduciendo el trabajo manual de los analistas.
- Enriquecimiento de alertas SIEM: integrado en un pipeline de seguridad, el modelo puede anotar alertas con las tecnicas ATT&CK implicadas, facilitando la correlacion y la priorizacion.
- Construccion de bases de conocimiento de adversarios: uso del modelo para etiquetar grandes volumenes de texto (articulos, blogs de seguridad, informes de incidentes) y alimentar un grafo de tecnicas y tacticas.
- Apoyo a la evaluacion de cobertura defensiva: al identificar que tecnicas aparecen en las amenazas observadas, los equipos pueden contrastarlas con su matriz de cobertura y detectar gaps.
- Formacion y simulacion de analistas: el modelo puede generar explicaciones sobre por que una descripcion corresponde a una tecnica concreta, sirviendo como herramienta de apoyo en entrenamiento.
- Investigacion academica en NLP para seguridad: como modelo de referencia para experimentos de anotacion de tecnicas adversarias y evaluacion de enfoques RAG en dominios especializados.
- Despliegue en estaciones de analista: gracias a las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,8 GB), puede ejecutarse en equipos con GPU de consumo, permitiendo uso local sin enviar datos sensibles a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: aproximadamente 3,3 GB
  - Q4_K_M: aproximadamente 5,0 GB
  - Q5_K_M: aproximadamente 5,8 GB
  - Q6_K: aproximadamente 6,7 GB
  - Q8_0: aproximadamente 8,6 GB
  - f16: aproximadamente 16,1 GB
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4 y Q5 caben en GPU de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070). Las cuantizaciones Q8_0 y f16 requieren GPU con 12-24 GB (RTX 3090, RTX 4090, A100).
- Cabe en GPU de consumo: si, en las cuantizaciones Q2 a Q5 con 6-8 GB de VRAM; Q6 y Q8 en GPU de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El modelo base admite transformers. No se confirma soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Formato |
|---|---|---|---|---|---|
| TechniqueRAG-Reflection-Ministral-8B-GGUF | 8B | no disponible | apache-2.0 | MITRE ATT&CK / CTI | GGUF |
| Mistral 7B Instruct (GGUF) | 7B | 32k (aprox., segun version) | apache-2.0 | Generalista | GGUF |
| Llama 3.1 8B Instruct (GGUF) | 8B | 128k | Llama 3.1 Community | Generalista | GGUF |
| QCRI/TechniqueRAG-Reflection-Ministral-8B | 8B | no disponible | apache-2.0 | MITRE ATT&CK / CTI | safetensors |

La comparativa con modelos generalistas como Mistral 7B o Llama 3.1 8B es relevante porque, para tareas de anotacion ATT&CK, un modelo especializado como este deberia superar a los generalistas en precision de mapeo, aunque no se dispone de datos de benchmarks que lo confirmen. Frente al modelo base en safetensors, la version GGUF ofrece el mismo conocimiento con menor requisito de hardware a costa de una posible perdida de calidad en cuantizaciones bajas (Q2, Q3).

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y etiquetado unicamente para ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Dominio estrecho: especializado en anotacion de tecnicas MITRE ATT&CK; su utilidad fuera de tareas de ciberseguridad es limitada.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar identificadores de tecnicas (TXXXX) o mapear incorrectamente comportamientos; se recomienda validacion humana en produccion.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre un dataset concreto puede heredar los sesgos de composicion de dicho dataset.
- Cuantizaciones bajas: Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Licencia: apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Ministral y del dataset utilizado.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar su uso con documentos largos.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento comparativo, lo que impide garantizar su superioridad frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/TechniqueRAG-Reflection-Ministral-8B-GGUF
- Modelo base: https://huggingface.co/QCRI/TechniqueRAG-Reflection-Ministral-8B
- Dataset: https://huggingface.co/datasets/qcri-cs/TechniqueRAG-Datasets
- Pagina de descargas del autor: https://hf.tst.eu/model#TechniqueRAG-Reflection-Ministral-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
