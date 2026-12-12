# Losersock/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Losersock (identificado en la model card como SC117). Se trata de una variante "abliterated": se han modificado quirurgicamente las proyecciones de escritura del flujo residual en las capas intermedias L8-L33 para eliminar el comportamiento de rechazo (refusal) del modelo original, manteniendo el resto de pesos intactos. El resultado es un modelo sin los filtros de seguridad habituales, orientado a red-teaming, investigacion de alineamiento y generacion sin restricciones.

El modelo base es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. Incorpora ademas una capa de embeddings n-gram PLE (per-layer embeddings) de 20.500 millones de parametros, vision (pipeline image-text-to-text) y decodificacion especulativa MTP (multi-token prediction). La cuantizacion sigue el esquema Unsloth Dynamic, con 9 niveles de cuantizacion y una LoRA de rango 2.

La relevancia de esta ficha radica en que documenta una practica creciente en la comunidad open source: la publicacion de variantes "uncensored" de modelos frontier abiertos mediante tecnicas de abliteration. Es importante advertir que el autor reporta cero descargas y cero likes en el momento de la consulta, y que la model card esta mayoritariamente en HTML con afirmaciones de integridad criptografica (blake2b) que no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, MTP y embeddings PLE por capa |
| Parametros totales | 34.531.328 (dato de safetensors; la model card indica 35B MoE + 20,5B PLE) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF dinamico Unsloth, 9 niveles (tipos GGML por capa preservados) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y unos 3.000 millones activos por token, complementado con una capa de embeddings n-gram por capa (PLE) de 20.500 millones de parametros y un modulo de prediccion multi-token (MTP) para decodificacion especulativa. El pipeline declarado es image-text-to-text, lo que indica soporte de vision. La model card menciona tambien una LoRA de rango 2 integrada en la publicacion.

El proceso de abliteration afecta exactamente a 78 proyecciones de escritura del flujo residual en las capas L8-L33 (26 capas por 3 escritores), partiendo de pesos BF16 sin perdida y recuantizando con la imatrix oficial de Unsloth a los tipos GGML originales por capa. Los otros 834 de 912 tensores se declaran byte-identicos al modelo oficial. El autor reporta una sincronizacion con la actualizacion oficial de pesos MTP de Qwen4 (commit e45bb952) mediante injerto in-place de blk.40.*, con 30 de 30 tensores MTP coincidentes y delta de tamano de 0 bytes. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento, con etiquetas think segun la model card (modo de razonamiento).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidad de vision.
- Soporte de contexto largo (mencionado en los tags como "long-context", sin cifra concreta).
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa mediante MTP (multi-token prediction) para acelerar la inferencia.
- Comportamiento sin rechazo (abliterated) orientado a red-teaming y generacion sin restricciones.
- Integracion con llama.cpp por el formato GGUF.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el modelo base rechazaria, lo que facilita la construccion de conjuntos de pruebas adversarios y la evaluacion de clasificadores de contenido.
- Investigacion de alineamiento: comparar el comportamiento del modelo abliterated frente al original permite estudiar que direcciones del espacio de activaciones codifican el rechazo y como afecta a otras capacidades.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o dialogos con tematicas sensibles donde los filtros del modelo base resultan limitantes, siempre con revision humana.
- Analisis de documentos con imagenes: gracias al pipeline image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en ingles y chino.
- Despliegue local en llama.cpp: al ser GGUF con 9 niveles de cuantizacion, permite ejecutar un MoE de 35B en hardware de consumo seleccionando el nivel adecuado a la VRAM disponible.
- Experimentacion con decodificacion especulativa: el modulo MTP permite medir ganancias de throughput en pipelines de inferencia propios.
- Traduccion y procesamiento bilingue en/zh en entornos donde no se requiere cumplimiento estricto de politicas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; al tratarse de un MoE de 35B con ~3B activos y 9 niveles de cuantizacion, el nivel mas bajo podria caber en GPUs de consumo de 12-16 GB, mientras que los niveles altos requeriran 24 GB o mas. Estas cifras son estimaciones por tamano y no estan confirmadas en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar RTX 4090 (24 GB) para niveles medios y A100/H100 para niveles altos o contexto largo.
- Cabe en GPU de consumo: probablemente en RTX 4090 y posiblemente en GPUs de 16 GB con el nivel de cuantizacion mas agresivo, sin confirmacion oficial.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Losersock/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B MoE (~3B activos) + 20,5B PLE | no disponible | apache-2.0 | GGUF | Abliterated, vision, MTP |
| unsloth/Qwen4-35B-A3B-GGUF (base de cuantizacion) | 35B MoE | no disponible | apache-2.0 | GGUF | Version oficial cuantizada, con filtros |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B MoE | no disponible | apache-2.0 | safetensors | Modelo oficial de referencia |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma no selectiva: puede degradar la coherencia en tareas que dependen de matices de seguridad y aumentar la probabilidad de contenido danino, sesgado o ilegal.
- Riesgo elevado de alucinacion, especialmente fuera de los idiomas en y zh.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta garantizado.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones con requisitos de moderacion.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, y las afirmaciones de integridad (blake2b, delta de 0 bytes) no han sido verificadas de forma independiente.
- El tamano del repositorio (272,4 GB) implica que la descarga completa de los 9 niveles es costosa; conviene descargar solo el shard necesario.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad, por lo que su calidad real frente al modelo base es desconocida.
- El uso en produccion de un modelo sin filtros requiere capas adicionales de moderacion y revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Losersock/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base de cuantizacion: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata v1.2: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
