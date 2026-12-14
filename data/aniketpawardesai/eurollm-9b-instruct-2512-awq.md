# aniketpawardesai/EuroLLM-9B-Instruct-2512-AWQ

## Resumen

EuroLLM-9B-Instruct-2512-AWQ es una versión cuantizada a 4 bits (AWQ, esquema W4A16) del modelo instructivo EuroLLM-9B-Instruct-2512, desarrollado por el consorcio europeo UTTER Project. Se trata de un modelo de lenguaje de tipo decoder-only con arquitectura LlamaForCausalLM y aproximadamente 9.000 millones de parámetros, diseñado específicamente para cubrir las lenguas oficiales de la Unión Europea y otras lenguas europeas minoritarias.

El modelo base resuelve el problema de la escasa cobertura de lenguas europeas de bajos recursos en los grandes modelos multilingües, ofreciendo una alternativa entrenada con un reparto más equilibrado entre idiomas. Esta variante AWQ, publicada por el usuario aniketpawardesai, reduce el peso de los pesos de aproximadamente 18 GB en fp16 a unos 6,28 GB, lo que permite desplegarlo en GPUs de consumo y en entornos de alta concurrencia con vLLM.

La relevancia actual radica en que combina licencia Apache 2.0, soporte de 28 lenguas europeas y una huella de memoria reducida, lo que lo hace atractivo para proyectos de traducción, atención al cliente y procesamiento de documentos multilingües dentro del marco regulatorio europeo, sin depender de infraestructura de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM) |
| Parámetros totales | ~9B (no verificado) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de vLLM de la model card) |
| Tipos de cuantización | AWQ W4A16, grupo 128, int4 simétrico, lm_head sin cuantizar |
| Idiomas soportados | 28 lenguas europeas: en, fr, de, es, it, pt, nl, pl, uk, cs, ro, el, sv, hu, bg, da, fi, sk, hr, lt, sl, lv, et, ga, mt, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer decoder-only estándar de tipo Llama, con 9.000 millones de parámetros. Los detalles concretos de número de capas, dimensión oculta y número de cabezas de atención no se especifican en la información disponible. El modelo fue entrenado por el consorcio UTTER Project con un enfoque explícito en cobertura multilingüe europea, aunque la composición exacta del dataset de preentrenamiento y el número de tokens no están disponibles en la documentación consultada.

La versión cuantizada aplica AWQ (Activation-aware Weight Quantization) con cuantización de pesos a int4 simétrico en grupos de 128, manteniendo las activaciones en 16 bits (W4A16) y dejando la capa lm_head sin cuantizar para preservar la calidad de la distribución de salida. El proceso se realizó con la herramienta llm-compressor de vLLM, usando 256 muestras del dataset CohereLabs/aya_dataset filtradas entre las 28 lenguas europeas y con una longitud máxima de secuencia de 1024 tokens. La model card menciona el uso del dataset aya_dataset, aunque no detalla si el ajuste instructivo del modelo base incluyó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en 28 lenguas europeas, incluidas lenguas minoritarias como gaélico irlandés, maltés, euskera, catalán y gallego.
- Traducción entre lenguas europeas, tanto en pares mayoritarios (en-es, fr-de) como en combinaciones de bajos recursos.
- Comprensión y generación de instrucciones en formato ChatML nativo.
- Razonamiento básico y respuesta a preguntas factuales.
- Generación de código y matemáticas a nivel general (no es una capacidad destacada del modelo base).
- Capacidad multilingüe con cobertura equilibrada de las lenguas oficiales de la UE.
- Compatibilidad con text-generation-inference y endpoints compatibles con la API de OpenAI a través de vLLM.
- No se documenta soporte específico de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción automática intraeuropea: el modelo puede traducir entre cualquier par de las 28 lenguas soportadas, lo que resulta útil para administraciones públicas, editoriales y servicios de documentación que necesitan cubrir combinaciones poco frecuentes (por ejemplo, esloveno-griego o estonio-maltés) sin recurrir a varios modelos especializados.
- Atención al cliente multilingüe: con 16.384 tokens de contexto y pesos de 6,28 GB, se puede servir en una sola GPU para gestionar conversaciones multi-turno en las lenguas oficiales de la UE, manteniendo historial largo de interacción.
- Procesamiento de documentos administrativos europeos: resumen, extracción de información y respuesta a preguntas sobre textos legales o contractuales en varias lenguas, desplegado en infraestructura propia con vLLM para cumplir requisitos de soberanía de datos.
- Preservación de lenguas minoritarias: generación de contenido, corrección y asistencia editorial en gaélico, euskera, catalán, gallego o maltés, donde los modelos generalistas suelen tener un rendimiento pobre.
- Chatbots de soporte en pymes europeas: al caber en GPUs de consumo (RTX 4090, L4) y con licencia Apache 2.0, permite desplegar asistentes conversacionales en producción sin costes de API por token.
- Investigación en multilingüismo: evaluación y experimentación con modelos europeos en entornos académicos con recursos limitados, gracias a la cuantización W4A16 que reduce requisitos de VRAM.
- Moderación y clasificación de contenido multilingüe: generación de etiquetas y justificaciones en varias lenguas dentro de pipelines de revisión, aprovechando la cobertura lingüística amplia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de la versión cuantizada no incluye métricas de evaluación (MMLU, HumanEval, GSM8K, FLORES u otras) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,3 GB solo para pesos en AWQ int4; con caché KV y overhead de vLLM, se recomienda un mínimo de 10-12 GB de VRAM para contextos moderados.
- GPU recomendadas: A100, H100, L40S, L4 y RTX 4090 para producción; RTX 3090 y T4 (con `--dtype half`) para entornos de desarrollo.
- Cabe en GPUs de consumo: sí, en RTX 3090, RTX 4090 y modelos con 12 GB o más de VRAM, siempre ajustando `--max-model-len` y el uso de memoria de la caché KV.
- Opciones de despliegue: vLLM (recomendado, con `vllm serve` y API compatible con OpenAI), text-generation-inference; llama.cpp y Ollama no están garantizados para este formato compressed-tensors AWQ.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| EuroLLM-9B-Instruct-2512-AWQ | ~9B | 16.384 | 28 lenguas europeas | Apache 2.0 | safetensors AWQ, vLLM |
| EuroLLM-9B-Instruct-2512 (base) | ~9B | no disponible | 28 lenguas europeas | Apache 2.0 | safetensors fp16/bf16 |
| Salamandra-7B-Instruct (BSC) | 7B | no disponible | Lenguas ibéricas y europeas | Apache 2.0 | safetensors |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | Principalmente inglés y europeas mayoritarias | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a parámetros, contexto, cobertura lingüística y licencia, ya que no se dispone de datos de benchmarks para el modelo evaluado. Frente a Mistral-7B, EuroLLM ofrece una cobertura más amplia de lenguas minoritarias europeas, aunque con menor contexto documentado.

## Limitaciones y advertencias

- La cuantización AWQ int4 puede introducir degradación de calidad respecto al modelo base en tareas sensibles, especialmente en lenguas de bajos recursos donde el modelo ya parte de menos datos.
- Riesgo de alucinación inherente a los modelos de 9B; no se recomienda su uso en dominios de alta precisión (médico, legal) sin verificación humana.
- Cobertura de idiomas limitada a las 28 lenguas europeas listadas; el rendimiento en otras lenguas (asiáticas, africanas, árabe) no está garantizado y probablemente sea deficiente.
- La model card no documenta sesgos específicos ni evaluaciones de seguridad; se desconoce el comportamiento en contenido sensible.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización es un tercero (aniketpawardesai) y no el equipo original de UTTER Project; conviene verificar la integridad de los pesos antes de usarlos en producción.
- El contexto máximo documentado es de 16.384 tokens en el ejemplo de vLLM; no se confirma si el modelo base soporta ventanas mayores.
- No hay garantía de soporte en llama.cpp u Ollama para este formato compressed-tensors; el despliegue recomendado es vLLM.
- El número de descargas (26) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria de esta cuantización concreta.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/aniketpawardesai/EuroLLM-9B-Instruct-2512-AWQ
- Modelo base: https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512
- Organización UTTER Project: https://huggingface.co/utter-project
- Dataset de calibración: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- Repositorio de vLLM: https://github.com/vllm-project/vllm
