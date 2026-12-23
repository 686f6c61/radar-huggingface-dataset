# jan1k/Qwen4-35B-A3B-Uncensored-Genesis-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis-NVFP4-Basalt es un empaquetado cuantizado en formato nativo NVFP4 `.basalt` del modelo Qwen4-35B-A3B-Uncensored-Genesis, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, derivado de la familia Qwen4. El autor del paquete es `jan1k` y el checkpoint fuente en BF16 es obra de `LuffyTheFox`. El modelo original es una variante "uncensored" (sin las capas de rechazo tipicas de los modelos alineados) del Qwen4-35B-A3B, con soporte multimodal (image-text-to-text) y con la torre de vision y el modulo MTP (multi-token prediction) intactos.

La relevancia de esta publicacion es doble: por un lado, ofrece una version sin filtros de contenido orientada a investigadores que necesitan evaluar comportamientos sin restricciones de rechazo; por otro, demuestra el formato de cuantizacion NVFP4 nativo de Basalt (4 bits floating point de NVIDIA), pensado para maximizar el throughput en GPUs Blackwell manteniendo una degradacion de calidad acotada (el autor declara un presupuesto `δF% ≤ 1%`). El repo ocupa 45,4 GB en disco, lo que refleja que se han conservado pesos no cuantizados o de mayor precision (torre de vision, tablas ngram, cabezas MTP) junto a los expertos en NVFP4.

La licencia es `apache-2.0-with-hauhaucs-attribution`, una variante de Apache 2.0 con requisito de atribucion adicional, lo que condiciona el uso comercial. El modelo se distribuye bajo la libreria `basalt`, no bajo transformers o vLLM estandar, lo que implica que su despliegue depende del runtime oficial de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, con cabezas MTP (multi-token prediction) y torre de vision |
| Parametros totales | ~35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B, segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo (formato `.basalt`); checkpoint fuente en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-with-hauhaucs-attribution |
| Formato de pesos | `.basalt` (NVFP4 nativo); checkpoint fuente en safetensors BF16 |
| Tamano del repo | 45,4 GB |
| Pipeline | image-text-to-text |
| Libreria | basalt |
| SHA-256 del archivo | d49e134259bfbd7c2a792edff7f8a1ac016e3d40b08dee6790cd34191495fa59 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE: un transformer con capas de mezcla de expertos en las que, de los 35B parametros totales, solo se activan aproximadamente 3B por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Incluye una torre de vision para procesar entradas de imagen junto a texto (pipeline `image-text-to-text`) y cabezas de multi-token prediction (MTP), una tecnica que predice varios tokens futuros simultaneamente para acelerar la decodificacion y mejorar la calidad del muestreo. El checkpoint fuente se describe como "Genesis-stabilized" (estabilizado con el procedimiento Genesis) y conserva las tablas ngram sin modificar.

La cuantizacion NVFP4 se realiza con el conversor oficial de `jesdga95/basalt` (`tools/convert/convert.py --checkpoint ... --expert-device cuda`), aplicando cuantizacion MSE en los expertos enrutados (routed experts) en CUDA. La torre de vision y los modulos MTP se conservan en el paquete, aunque la model card no detalla su precision exacta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; el autor solo indica que es una variante "uncensored" del Qwen4-35B-A3B, lo que sugiere que se retiraron o neutralizaron los comportamientos de rechazo del modelo original.

## Capacidades

- Generacion de texto conversacional y de proposito general, con arquitectura MoE de activacion dispersa.
- Razonamiento en varios pasos y cadenas de pensamiento, con soporte de modo "thinking" segun la familia Qwen4 (no confirmado explicitamente en la model card).
- Generacion de codigo y matematicas, capacidades heredadas del modelo base Qwen4-35B-A3B.
- Comprension de imagenes y texto (image-text-to-text) mediante la torre de vision incluida en el paquete.
- Decodificacion acelerada por multi-token prediction (MTP).
- Comportamiento "uncensored": ausencia de las capas de rechazo tipicas del modelo alineado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, comparando sus respuestas con las del Qwen4-35B-A3B alineado para medir el efecto de las tecnicas de safety tuning.
- Evaluacion de cuantizacion NVFP4: sirve como banco de pruebas para medir la degradacion de calidad (perplejidad, benchmarks) de la cuantizacion NVFP4 frente al checkpoint BF16 fuente, dado que el autor declara un presupuesto `δF% ≤ 1%`.
- Inferencia multimodal en produccion con GPUs Blackwell: el formato `.basalt` NVFP4 esta disenado para aprovechar los tensor cores FP4 de las GPUs NVIDIA de nueva generacion, reduciendo el coste por token en tareas de image-text-to-text.
- Generacion de codigo y asistencia tecnica sin restricciones de contenido: util en entornos internos de desarrollo donde se necesita que el modelo no rechace solicitudes tecnicas legitimas por falsos positivos de filtros.
- Despliegue en entornos con presupuesto de VRAM limitado: con 35B totales y 3B activos, el modelo MoE permite servir capacidades de un modelo grande con un coste computacional por token cercano al de un modelo de 3B, siempre que el runtime Basalt soporte el formato.
- Experimentos de decodificacion especulativa con MTP: las cabezas multi-token prediction incluidas permiten evaluar tecnicas de prediccion de varios tokens para reducir la latencia de generacion.
- Analisis de sesgos y contenido sensible: al carecer de filtros, el modelo es adecuado para auditar sesgos y riesgos de generacion de contenido danino en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones cuantitativas con el checkpoint BF16 fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 45,4 GB en disco, por lo que se necesita al menos ~45 GB de VRAM para cargar el paquete completo en memoria, mas overhead de activaciones y cache KV. Con cuantizacion NVFP4 de los expertos, el peso efectivo puede ser menor, pero no se detalla el desglose por componente.
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200) para aprovechar los tensor cores FP4 nativos; tambien previsiblemente H100/H200 y A100 con emulacion o de-cuantizacion a BF16/FP16, aunque el rendimiento NVFP4 nativo depende de hardware Blackwell.
- GPU de consumo: no es probable que quepa en una RTX 4090 (24 GB) sin cuantizacion adicional o descarga parcial a CPU; no hay datos de soporte para consumer GPUs en la informacion disponible.
- Opciones de despliegue: runtime `basalt` (libreria oficial del formato); no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Genesis-NVFP4-Basalt (este) | 35B / 3B | no disponible | apache-2.0-with-hauhaucs-attribution | `.basalt` NVFP4 | Hugging Face, libreria basalt |
| LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors | 35B / 3B | no disponible | no disponible | safetensors BF16 | Hugging Face |
| Qwen4-35B-A3B (modelo base alineado) | 35B / 3B | no disponible | no disponible | safetensors | Hugging Face |

La comparativa se limita al checkpoint fuente y al modelo base de la familia Qwen4-35B-A3B, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas equivalentes en la informacion proporcionada. La diferencia principal frente al BF16 es el formato NVFP4 y el tamano de archivo (45,37 GB frente al checkpoint BF16, cuyo tamano no se indica); frente al modelo base alineado, la diferencia es la ausencia de capas de rechazo.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o sensible. Su uso en produccion requiere salvaguardas externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; al ser un modelo sin alineacion, la tendencia a inventar informacion puede ser mayor.
- Licencia `apache-2.0-with-hauhaucs-attribution`: incluye un requisito de atribucion adicional que debe revisarse antes de cualquier uso comercial; no es una Apache 2.0 estandar.
- Dependencia del runtime `basalt`: el formato `.basalt` NVFP4 no es compatible con los runtimes habituales (transformers, vLLM, llama.cpp), lo que limita la portabilidad y el soporte de la comunidad.
- Hardware restringido: el rendimiento NVFP4 nativo requiere GPUs Blackwell; en hardware anterior la cuantizacion puede no aprovecharse o requerir de-cuantizacion.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue sin evaluacion previa.
- Longitud de contexto no documentada: no se conoce la ventana maxima, lo que impide planificar casos de uso con contexto largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente del paquete.
- El paquete conserva tablas ngram y cabezas MTP sin cuantizar, lo que explica el tamano de 45,4 GB; no se detalla el impacto en memoria de cada componente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Uncensored-Genesis-NVFP4-Basalt
- Checkpoint fuente BF16: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
