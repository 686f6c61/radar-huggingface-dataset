# mradermacher/Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF es una cuantización GGUF con calibración imatrix del modelo akumaburn/Swift-Qwen4-35B-A3B-LiberShift, publicada por mradermacher. El modelo base es una variante "abliterated" (sin censura, con las direcciones de rechazo suprimidas) de un modelo de la familia Qwen4 con arquitectura MoE, orientada a investigación y a la generación de contenido sin los filtros habituales de alineamiento. El nombre indica 35B de parámetros totales con 3B activos por token, aunque el recuento real de safetensors del repositorio base asciende a 56.376.690.560 parámetros.

Esta ficha describe exclusivamente la versión cuantizada en GGUF, que es un artefacto de inferencia y no un modelo entrenado desde cero: reproduce el comportamiento del modelo base comprimido en distintos formatos de cuantización. La relevancia es práctica: permite ejecutar un MoE de gran tamaño con activación reducida en hardware de consumo y en servidores sin GPU de gama alta, empleando llama.cpp u otros motores compatibles con GGUF.

La información disponible sobre el modelo base es limitada: la model card se centra en la lista de cuantizaciones y no documenta el dataset de entrenamiento, los benchmarks ni la longitud de contexto. Por ello, muchos campos de esta ficha se marcan como "no disponible" en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, segun etiquetas `qwen4_moe` y `moe`; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | 3B por token (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (25,7 GB), i1-IQ3_M (28,2 GB), entre otras variantes i1/imatrix listadas en la model card |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 3B de parámetros activos por token sobre un total nominal de 35B. La etiqueta `mtp` sugiere soporte de multi-token prediction, una técnica de decodificación que predice varios tokens por paso para acelerar la inferencia. La variante "LiberShift" es una versión abliterated: se han modificado los pesos para eliminar la dirección de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a responder a peticiones que el modelo original filtraría. La etiqueta `research-only` indica que el autor la destina a investigación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. Esta versión concreta es una cuantización con calibración imatrix (importance matrix), un proceso que estima la importancia de cada peso para minimizar la pérdida de calidad en cuantizaciones agresivas de 2 a 4 bits. El repositorio incluye también el fichero imatrix (0,5 GB) para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno segun la etiqueta `conversational`.
- Razonamiento y generación de contenido sin los filtros de rechazo del modelo original (variante abliterated/uncensored).
- Capacidad multimodal: la model card indica que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático.
- Soporte de decodificación multi-token (etiqueta `mtp`), que puede acelerar la generación.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema transformers/llama.cpp.
- Capacidades de tool calling y agentes: no disponible en la información proporcionada.
- Cobertura multilingüe: limitada al inglés segun la model card.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se comporta un MoE abliterated frente al original en tareas de rechazo, sesgo y jailbreak, en un entorno controlado y con la licencia apache-2.0.
- Generación creativa sin filtros: escritura de ficción, guiones o contenido narrativo con temáticas que los modelos alineados rechazan, ejecutando las cuantizaciones i1-Q2_K o i1-IQ3_M en una sola GPU de consumo.
- Evaluación de cuantizaciones: el fichero imatrix incluido permite a investigadores generar sus propias cuantizaciones y comparar la degradación de perplejidad entre formatos de 2 a 4 bits.
- Despliegue local en estaciones de trabajo: con 25-28 GB en disco para las cuantizaciones bajas, el modelo cabe en GPUs de 24-32 GB de VRAM o en configuraciones con offload parcial a CPU mediante llama.cpp.
- Experimentación con arquitecturas MoE: sirve para medir el rendimiento real de un MoE con 3B activos frente a modelos densos de tamaño similar en tareas de razonamiento y generación.
- Pruebas de pipelines de inferencia: al ser compatible con endpoints y con llama.cpp/Ollama, permite validar infraestructura de serving antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones de perplejidad entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 26-29 GB para las cuantizaciones i1-Q2_K e i1-IQ3_M, más el overhead de contexto; las cuantizaciones de mayor tamaño del repositorio estático requieren más memoria.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) o RTX 4090 (24 GB) para las cuantizaciones más bajas, posiblemente con offload parcial.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) solo con las cuantizaciones más agresivas y contexto reducido; en GPUs de 16 GB requerirá offload a CPU.
- Despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF; el repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponible. Al ser un MoE con 3B activos, el throughput debería ser superior al de un denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF (este) | 56,4B reales (35B nominales) | 3B | no disponible | apache-2.0 | GGUF | Abliterated, solo inglés, research-only |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B nominales | 3B | no disponible | no disponible | GGUF | Variante abliterated de Qwen3, misma familia de cuantización |
| Qwen3-30B-A3B (original) | 30B nominales | 3B | no disponible en la información | apache-2.0 | safetensors, GGUF | Modelo alineado de referencia de la familia |

La comparación cuantitativa de rendimiento no está disponible al no haberse publicado benchmarks de este artefacto.

## Limitaciones y advertencias

- Modelo abliterated: la supresión de la dirección de rechazo elimina las salvaguardas del modelo original, por lo que puede generar contenido dañino, ilegal o sexual sin filtros; no es apto para producción orientada al público general.
- Etiqueta `research-only`: el autor restringe su uso a investigación; conviene verificar las implicaciones legales antes de cualquier uso comercial, pese a la licencia apache-2.0.
- Riesgo de alucinación: no hay evaluaciones publicadas de fidelidad factual; un modelo sin alineamiento puede además presentar una confianza excesiva en respuestas incorrectas.
- Idioma: solo inglés segun la model card; el rendimiento en castellano no está garantizado.
- Cuantización agresiva: las variantes i1-Q2_K e i1-IQ3_M degradan la calidad respecto a los pesos originales; para tareas sensibles conviene usar cuantizaciones mayores del repositorio estático.
- Contexto y arquitectura: se desconoce la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- Sesgos: no se han documentado evaluaciones de sesgo para esta variante; la eliminación del rechazo puede amplificar sesgos presentes en los datos de entrenamiento originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF
- Modelo base: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-LiberShift-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-LiberShift-i1-GGUF
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
