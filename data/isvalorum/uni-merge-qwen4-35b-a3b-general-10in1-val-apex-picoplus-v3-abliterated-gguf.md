# IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-Abliterated-GGUF

## Resumen

Repositorio GGUF publicado por IsValorum (usuario independiente) que contiene una cuantizacion del modelo base `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`, una variante supuestamente derivada de la familia Qwen4 con arquitectura Mixture of Experts (35B parametros totales, A3B) y capacidad multimodal image-text-to-text. El nombre del repositorio indica que la cuantizacion se ha realizado con el metodo imatrix y que el modelo ha sido sometido a una modificacion de tipo "abliterated" (eliminacion de direcciones de rechazo) junto a varios marcadores propietarios del autor (VAL-APEX, PicoPlus, V3).

El modelo esta orientado a inferencia local con llama.cpp y presentado como una mezcla ("Uni-Merge", descrito en el nombre como "10in1" y "frankenstein"), lo que sugiere una fusion de diez checkpoints. La ficha publica no incluye model card detallada, datos de entrenamiento, resultados de benchmarks ni informacion de licencia mas alla del tag `apache-2.0` en los metadatos de Hugging Face. En el momento de la consulta el repositorio tenia 0 descargas y 0 likes y se habia creado el 30 de diciembre de 2026.

Es relevante para desarrolladores que quieran ejecutar en local un modelo multimodal MoE de ~35B con cuantizacion GGUF, pero debe tratarse con cautela: al proceder de un autor independiente, sin verificacion externa ni resultados publicados, y con una modificacion de alineamiento ("abliterated"), no es apto para produccion sin evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4; tags adicionales indican PLE, ngram, MTP, strata y multimodal (mmproj) |
| Parametros totales | 35B (segun el identificador "35B-A3B") |
| Parametros activos | 3B (segun el identificador "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | Tag `apache-2.0` en metadatos de Hugging Face; el campo de licencia de la ficha aparece como "no disponible" |
| Formato de pesos | GGUF (llama.cpp) para el modelo textual; mmproj para el proyector multimodal |

## Arquitectura y entrenamiento

El identificador del modelo base (`Uni-Merge-Qwen4-35B-A3B-General-10in1`) y los tags apuntan a una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, heredada de la familia Qwen4. El nombre "Uni-Merge" y la etiqueta "10in1" sugieren una fusion de diez checkpoints, probablemente mediante tecnicas de model merging, aunque no se detalla el metodo (por ejemplo, SLERP, TIES, DARE o task arithmetic). Los tags "PLE", "ngram" y "MTP" indican posiblemente la inclusion de embeddings posicionales aprendidos, mecanismos de n-gramas y multi-token prediction, pero no hay documentacion disponible que lo confirme.

La cuantizacion se ha realizado en formato GGUF con el metodo imatrix, que calibra la importancia de los tensores antes de redondearlos a baja precision. Los tags "abliterated" indican que se han aplicado tecnicas de ablacion de direcciones de rechazo (refusal directions) sobre el modelo base, un procedimiento que suele reducir la tasa de rechazos a costa de degradar el alineamiento de seguridad. El repositorio tambien incluye los elementos necesarios para el procesamiento de imagenes (tag "mmproj" y pipeline "image-text-to-text"). No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en un modelo de tipo MoE con 3B parametros activos por token.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada, con soporte de proyector mmproj para llama.cpp.
- Capacidad de inferencia local en llama.cpp y entornos derivados (Ollama si se adapta, LM Studio y similares).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4 (no verificados en este repositorio).
- La etiqueta "abliterated" sugiere una politica de rechazo reducida, pero esto no constituye una capacidad verificada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Mcanismo multi-token prediction (MTP) y n-gramas, sugeridos por los tags, sin documentacion que confirme su uso en inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en estacion de trabajo: el modelo, al ser un MoE con 3B parametros activos, permite ejecutar un modelo de 35B totales en equipos con GPU de consumo si la cuantizacion reduce el peso total a un tamano manejable, procesando imagenes y texto en paralelo mediante mmproj en llama.cpp.
- Analisis de documentos escaneados o capturas: el pipeline image-text-to-text permite preguntar sobre el contenido de una imagen sin depender de una API externa, util en entornos con requisitos de privacidad.
- Prototipado rapido de asistentes conversacionales: al ser un GGUF compatible con llama.cpp, se puede integrar en scripts de Python o servidores locales con la libreria `llama-cpp-python` sin infraestructura adicional.
- Evaluacion de fusiones de modelos ("model merging"): el repositorio sirve como referencia para quienes investigan la fusion de diez checkpoints en un MoE y quieren comparar el resultado con el modelo base original.
- Experimentos de ablacion de alineamiento: el tag "abliterated" lo hace interesante para investigacion sobre refusal directions, siempre que se asuma la perdida de garantias de seguridad.
- Clasificacion o descripcion de imagenes en lotes: con una cuantizacion baja y un MoE de 3B activos, se pueden procesar lotes de imagenes en CPU o en una unica GPU en escenarios de etiquetado interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de benchmarks multimodales, y el modelo base `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1` tampoco dispone de datos en la ficha proporcionada.

## Requisitos de hardware

- El repositorio contiene pesos GGUF cuantizados de un modelo de 35B totales; el peso en disco y la VRAM necesaria dependen del nivel de cuantizacion (Q4_K_M, Q5_K_M, Q8_0, etc.), que no se detalla en la informacion proporcionada.
- Estimacion orientativa para un modelo de 35B en GGUF: ~18-20 GB en Q4_K_M, ~22-24 GB en Q5_K_M y ~35 GB en Q8_0 (valores aproximados, no confirmados para este repositorio).
- Al ser MoE con 3B activos, la velocidad de generacion es notablemente superior a la de un modelo denso de 35B con el mismo hardware, pero la memoria necesaria se debe al total de parametros.
- En consumer GPU: un modelo de 35B en Q4 probablemente necesita dos RTX 4090 (24 GB cada una) o una GPU con 24-48 GB; no se confirma en la informacion disponible.
- GPU recomendadas para inferencia comoda: A100 40/80 GB, H100, o configuraciones multi-GPU en consumer.
- Opciones de despliegue: llama.cpp (nativo para este formato), llama-cpp-python, servidores basados en llama.cpp (llama-server), Ollama si el modelo se adapta, LM Studio; vLLM y TGI no soportan GGUF de forma directa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-Abliterated-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 (tag) | GGUF | Hugging Face, autor independiente |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 (modelo base) | 35B totales / 3B activos | no disponible | no disponible | safetensors (probable) | Hugging Face, como base declarada |
| Qwen4-35B-A3B (familia Qwen4, referencia) | 35B totales / 3B activos | no disponible | no disponible | safetensors / GGUF | Repositorio oficial de Qwen (no verificado en esta consulta) |
| Otros GGUF multimodales abliterated | no disponible | no disponible | no disponible | GGUF | no disponible |

No hay datos de rendimiento publicados para realizar una comparativa cuantitativa. La comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso ni de verificacion por parte de la comunidad.
- Model card inexistente o no detallada: no se documentan el proceso de fusion, la cuantizacion, los prompts recomendados ni los parametros de muestreo.
- La modificacion "abliterated" reduce la alineamiento de seguridad; el modelo puede producir contenido que un modelo base rechazaria. No es apto para aplicaciones de cara al usuario sin filtros adicionales.
- La licencia efectiva del modelo fusionado no esta clara: el tag Apache-2.0 aplica al repositorio pero las licencias de los diez checkpoints fusionados no se declaran.
- No hay resultados de benchmarks; cualquier afirmacion de rendimiento del autor no puede verificarse.
- El modelo base Qwen4 y su identificador pueden no estar alineados con la familia oficial Qwen; no se confirma en la informacion que exista un Qwen4-35B-A3B oficial.
- Riesgo de alucinacion: no evaluado; el mecanismo n-gramas, si esta activo, podria mitigarlo en algunos casos pero no hay datos.
- La longitud de contexto no esta disponible, lo que impide planificar usos con ventanas largas.
- Los idiomas soportados no estan documentados; se asume multilingue por herencia de Qwen4, pero no se confirma.
- Uso en produccion: no recomendado sin una evaluacion propria de calidad, seguridad y estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Uni-Merge-Qwen4-35B-A3B-General-10in1-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Modelo base declarado: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web.
