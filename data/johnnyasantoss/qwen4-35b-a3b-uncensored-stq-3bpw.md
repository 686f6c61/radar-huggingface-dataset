# johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw

## Resumen

Qwen4-35B-A3B-uncensored (Sushi STQ 3bpw) es una cuantizacion del modelo `benthecarman/Qwen4-35B-A3B-uncensored`, a su vez un finetune sin censura del `Qwen/Qwen4-35B-A3B` de Alibaba. El modelo base es un transformer MoE de 35B parametros totales con aproximadamente 3B activos por token, 40 capas, 256 expertos enrutados mas uno compartido con top-8, ventana de contexto nativa de 1M tokens, encoder de vision, tabla n-gram PLE y cabeza MTP para decodificacion especulativa. La cuantizacion la firma `johnnyasantoss` con el formato propietario Sushi STQ (Sushi Trellis Quant) y esta pensada para el motor de inferencia `sushi` sobre Apple Silicon.

El pack reduce los expertos enrutados a 3.0 bits por peso mediante un codebook trellis `spec1` con ventana 16, mientras que el tronco denso (atencion, hyper-connections, experto compartido, gates, embedding y lm_head) se redondea a 8 bits con GPTQ y grupo de 64. Los pesos resultantes ocupan 15,4 GB, aunque el directorio completo pesa 54 GB porque la tabla PLE n-gram de 36 GB se conserva intacta desde el checkpoint original. El modelo conserva la cabeza MTP y la torre de vision.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de cuantizacion agresiva (3 bpw en expertos) sobre un MoE de ultima generacion con contexto de 1M; por otro, ilustra el ecosistema de variantes "uncensored" derivadas de modelos Qwen, con las implicaciones tecnicas y de licencia que ello conlleva. El modelo tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy temprana y escasa validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con encoder de vision, tabla PLE n-gram y cabeza MTP |
| Parametros totales | 30.077.102.739 (segun safetensors; la model card declara 35B nominales) |
| Parametros activos | Aproximadamente 3B por token (256 expertos enrutados + 1 compartido, top-8) |
| Longitud de contexto | 1M tokens nativa (heredada del base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Expertos enrutados a 3.0 bpw (STQ trellis, codebook spec1, ventana 16); tronco denso a 8 bits GPTQ grupo 64; cabeza MTP y torre de vision a su precision almacenada; tabla PLE intacta |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (40 bancos de expertos `layer-*.safetensors`, tronco `trunk-L*.safetensors`, `model-trunk-*`, `mtp-0.safetensors`, tabla PLE en 11 shards) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 256 expertos enrutados por capa mas un experto compartido, enrutamiento top-8, hyper-connections y un encoder de vision que lo habilita para tareas image-text-to-text. Incorpora una tabla PLE (probablemente "positional language embedding" o n-gram lookup) de 160.003.584 filas por 128 dimensiones, almacenada en 11 shards que suman 36,1 GB, y una cabeza MTP (multi-token prediction) que actua como drafter para decodificacion especulativa. El finetune sin censura de `benthecarman` modifico unicamente 100 de los 1.466 tensores del modelo original (proyecciones lineales de atencion) en un unico redondeo fp64, con un `mean_rel_delta` del 0,86%; los 1.366 tensores restantes, incluidos todos los expertos enrutados, routers, hyper-connections, embeddings PLE, encoder de vision y cabeza MTP, son identicos byte a byte al upstream y estan verificados por SHA-256 en `MANIFEST.json`. El upstream reporta una divergencia KL de 0,156 respecto al base.

La cuantizacion Sushi STQ aplica un esquema trellis con codebook `spec1` y ventana 16 sobre los expertos enrutados, con K=3,0 bpw, usando un Hessian rotado LDLQ construido a partir de un corpus de calibracion de 64k tokens (mezcla de prosa y codigo). El tronco denso se redondea capa a capa con GPTQ a 8 bits y grupo 64 sobre la misma calibracion. La tabla PLE se preserva byte a byte desde el checkpoint fuente, lo que explica que el directorio del pack ocupe 54 GB pese a que los pesos cuantizados sumen 15,4 GB. El `config.json` incluye los sellos `expert_quant` y `quantization` con los parametros exactos de la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modos de esfuerzo (`low`, `high`, `xhigh`, `off`) heredados del base Qwen4.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de vision incluida.
- Generacion de codigo y matemáticas, segun las capacidades del base Qwen4-35B-A3B.
- Tool calling y function calling (el base reporta BFCL 75,68% frente a 75,85% del base sin uncensoring).
- Razonamiento agente multi-paso.
- Decodificacion especulativa mediante la cabeza MTP incluida y activada por defecto.
- Modo sin censura: se han eliminado rechazos, pivotes de safe-completion y rechazos por copyright en todos los niveles de esfuerzo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE de 35B sin mecanismos de rechazo, util para analizar sesgos, jailbreaks y dinámicas de safe-completion en entornos controlados.
- Despliegue en Apple Silicon: al estar empaquetado para el motor `sushi` con pesos de 15,4 GB, es viable ejecutarlo en un Mac con 48 GB de memoria unificada (probado en M3 Max), lo que facilita prototipado local sin GPU dedicada.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar contratos, expedientes o bases de codigo completas en una sola pasada, con el matiz de que la tabla PLE de 36 GB debe residir en disco o memoria.
- Asistente conversacional sin filtros para entornos de escritura creativa: util en generacion de ficcion, guiones o contenido donde los rechazos del modelo base resultan obstructivos, siempre con revision humana.
- Analisis de imagenes con contexto textual extenso: la torre de vision combinada con 1M de contexto permite tareas de document understanding, captioning detallado o QA sobre capturas y diagramas.
- Evaluacion de cuantizacion extrema: sirve como banco de pruebas para medir la degradacion de un MoE a 3 bpw en expertos frente al profesor BF16, con metricas KLD y top-1 publicadas.
- Generacion de codigo en pipelines internos: con tool calling y contexto largo, puede integrarse en asistentes de codigo o revision de PRs, aunque la licencia Apache-2.0 y la ausencia de censura exigen controles de salida.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta. Si incluye metricas de calidad de cuantizacion (KLD y top-1) frente al profesor BF16 del que se cuantizo, medidas con `sushi kld` sobre el set `standard4` (2 prompts de codigo + 2 de prosa, 512 tokens, top-k 10) en un Apple M3 Max de 48 GB:

| Pack | KV | KLD medio | KLD medio hasta EOS | top-1 | top-1 hasta EOS |
|---|---|---:|---:|---:|---:|
| Este pack | bf16 (off) | 0,06963 | 0,07941 | 92,68% | 91,81% |
| Este pack | affine-8 (ancho de servicio) | 0,07125 | 0,08196 | 92,38% | 91,51% |
| `beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw` (rev 1.1) | bf16 (off) | 0,06427 | 0,07418 | 93,65% | 92,89% |

Notas: el pack de `beamster` corresponde al modelo *censurado* y su numero incluye la divergencia censurado-vs-uncensurado (~0,156 KL) ademas del error de cuantizacion, por lo que no es una comparacion equivalente. El delta entre KV bf16 y affine-8 es de aproximadamente 0,0026 KLD y 0,3 puntos de top-1. El profesor BF16 tenia un NLL estricto medio de 0,212. Las evaluaciones del upstream (HarmBench-320 non-copy ASR 94,2% / 93,8% / 89,6% en `low` / `high` / `off`; MMLU 68,39% frente a 68,79% del base; BFCL 75,68% frente a 75,85%) se ejecutaron sobre BF16/FP8/NVFP4, no sobre esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: 15,4 GB para los pesos cuantizados (expertos + tronco + MTP + vision), mas la tabla PLE de 36,1 GB si se carga completa, lo que eleva el requisito real a ~54 GB de almacenamiento y memoria de trabajo.
- GPU recomendadas: el pack esta empaquetado para el motor `sushi` sobre Apple Silicon; probado en Apple M3 Max con 48 GB de memoria unificada. Para GPU NVIDIA no hay soporte documentado de este formato STQ en la informacion disponible.
- Cabe en consumer GPU: no de forma directa con la tabla PLE completa; los pesos cuantizados de 15,4 GB caben en GPUs de 24 GB o mas, pero el formato STQ requiere el motor `sushi`.
- Opciones de despliegue: `sushi` (motor oficial del pack, repositorio `ddalcu/mlx-serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/ecosistema | Notas |
|---|---|---|---|---|---|---|
| Este pack (Sushi STQ 3bpw) | 30,08B (nominal 35B) | ~3B | 1M | Apache-2.0 | safetensors + sushi (Apple Silicon) | Sin censura, incluye vision, MTP y PLE |
| `benthecarman/Qwen4-35B-A3B-uncensored` | 35B | ~3B | 1M | Apache-2.0 | BF16 safetensors | Fuente del pack, sin cuantizar |
| `beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw` | 35B | ~3B | 1M | Apache-2.0 | safetensors + sushi | Version cuantizada del modelo censurado, KLD ligeramente mejor |
| `Qwen/Qwen4-35B-A3B` | 35B | ~3B | 1M | Apache-2.0 | BF16/FP8/NVFP4 | Modelo base original con censura |

## Limitaciones y advertencias

- La uncensura implica la eliminacion de rechazos y pivotes de seguridad: el modelo puede generar contenido danino, ofensivo o ilegal sin filtros, lo que exige supervision humana y politicas de uso en cualquier despliegue.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad para esta cuantizacion; el base Qwen4 ya presenta alucinaciones tipicas de modelos de su clase.
- La cuantizacion a 3 bpw en expertos introduce degradacion medible: KLD de 0,06963 frente al profesor BF16, con top-1 del 92,68%. El delta de KV affine-8 anade ~0,0026 KLD adicional.
- El pack ocupa 54 GB por la tabla PLE intacta de 36 GB, lo que limita su despliegue a maquinas con almacenamiento y memoria abundantes.
- El formato STQ solo es compatible con el motor `sushi` en Apple Silicon; no hay soporte documentado para NVIDIA, vLLM, llama.cpp u otros.
- Idiomas soportados no documentados; el comportamiento multilingue hereda del base pero no esta verificado en esta cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de censura traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Adopcion muy temprana (42 descargas, 0 likes, creado el 2026-12-10): no hay validacion independiente de la calidad del pack.
- El modelo declara 35B en el nombre pero safetensors reporta 30,08B parametros totales; la discrepancia no se explica en la model card.

## Enlaces

- Hugging Face del pack: https://huggingface.co/johnnyasantoss/qwen4-35b-a3b-uncensored-STQ-3bpw
- Modelo base sin censura: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia de la misma familia: https://huggingface.co/beamster/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Motor de inferencia sushi: https://github.com/ddalcu/mlx-serve
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
