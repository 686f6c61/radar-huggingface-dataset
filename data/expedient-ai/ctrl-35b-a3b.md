# expedient-ai/CTRL-35B-A3B

## Resumen

CTRL-35B-A3B es un ajuste fino (finetune) del modelo Qwen4-35B-A3B desarrollado por expedient-ai. Se trata de un modelo de mezcla de expertos (MoE) vision-lenguaje con 56.823 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token, y una ventana de contexto de hasta 1 millón de tokens. El objetivo declarado del proyecto es mejorar la fidelidad factual del modelo base cuando responde preguntas sobre eventos históricos, reduciendo la adopción del relato oficial estatal (lo que el autor denomina "propaganda") y aumentando la presencia de hechos verificables procedentes de fuentes fechadas.

El modelo parte de Qwen4-35B-A3B y se post-entrena mediante LoRA sobre un subconjunto del dataset Arete de Nous Research, compuesto por 28.947 ejemplos de entrenamiento (27,2 millones de tokens) distribuidos en siete categorías temáticas como ideología estatal, democracia y gobernanza, libertad de expresión o privacidad de datos. La relevancia actual del modelo radica en que aborda un problema poco tratado en los ajustes finos convencionales: la alineación factual frente a narrativas oficiales en dominios históricos y políticos, evaluada con un conjunto de 803 prompts (Propaganda_Eval) con hechos requeridos extraídos de fuentes fechadas.

El checkpoint publicado corresponde a la época 1 en safetensors BF16 (113,7 GB). El autor advierte que las cuantizaciones GGUF, los resultados del finetune y un checkpoint final (época 2 más el adaptador Expedient) están pendientes de publicación. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que confirma su naturaleza multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) vision-lenguaje, transformer con atención completa (10 capas) y atención lineal (30 capas), más tabla n-gram (engram) y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | ~3 B por token (256 expertos enrutados, más experto compartido) |
| Longitud de contexto | 1.000.000 tokens (ventana de entrenamiento); ejemplos de despliegue a 262.144 tokens |
| Tipos de cuantizacion | GGUF pendientes de publicación (planificados con layouts por tensor de Unsloth para Qwen4-35B-A3B); BF16 disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 113,7 GB); GGUF pendiente; proyector de visión `mmproj` de 0,9 GB planificado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 256 expertos enrutados más un experto compartido, donde cada token activa aproximadamente 3.000 millones de parámetros. La pila combina 10 capas de atención completa con 30 capas de atención lineal, e incorpora una tabla n-gram de 20.000 millones de parámetros (denominada engram) que se mantiene en RAM del sistema durante la inferencia, así como una cabeza MTP (multi-token prediction) y un codificador de visión. El ajuste fino se aplicó exclusivamente mediante LoRA (rango 32, alpha 32; 38,3 millones de parámetros) sobre las capas de atención completa, la atención lineal y el experto compartido de cada capa, dejando intactos los 256 expertos enrutados, el router, la tabla n-gram, el codificador de visión y la cabeza MTP.

El entrenamiento utilizó el subconjunto `sft_accepted` del dataset Arete de Nous Research (28.947 ejemplos de entrenamiento y 289 reservados), con 27,2 millones de tokens y una mediana de 890 tokens por ejemplo (máximo 3.671). Los datos se codificaron con el codificador de chat propio de Qwen en modo sin razonamiento, la mitad con el system prompt del dataset y la mitad sin él, calculando la pérdida únicamente sobre la respuesta y su token de cierre. El schedule fue de 48 ejemplos por paso, tasa de aprendizaje 1e-4 con 3% de warmup y decaimiento coseno, hasta 2 épocas (604 pasos por época) sobre dos NVIDIA L40S. El adaptador se fusionó tensor a tensor (W + B·A) en los shards BF16, copiando el resto de tensores byte a byte para garantizar compatibilidad con el modelo base. Los pasos ejecutados y la pérdida final están pendientes de publicación.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): procesa imágenes y texto de forma conjunta gracias a su codificador de visión.
- Razonamiento histórico y factual: entrenado específicamente para responder con hechos procedentes de fuentes fechadas y evitar la adopción del relato oficial estatal.
- Contexto largo: ventana de hasta 1 millón de tokens, adecuada para documentos extensos, archivos históricos o conversaciones multi-turno prolongadas.
- Modo de razonamiento (thinking mode) configurable: el modelo base admite muestreo distinto con razonamiento activado (temperatura 1,0, top-p 0,95, top-k 20) o desactivado (0,7 / 0,8 / 20 con penalización de presencia 1,5).
- Capacidades matemáticas y de conocimiento general heredadas del base: el Qwen4-35B-A3B obtiene 97,2% en GSM8K y 77,1% en MMLU-Pro, según los datos publicados por el autor.
- Tool calling y function calling: no disponible de forma explícita en la información proporcionada; se heredaría del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de documentos históricos: el modelo puede procesar archivos extensos (hasta 1M de tokens de contexto) y extraer hechos fechados, lo que resulta adecuado para investigadores que necesitan contrastar narrativas oficiales con registros documentales.
- Verificación factual en medios de comunicación: integrado en pipelines de revisión editorial, el ajuste fino reduce la probabilidad de que el modelo reproduzca el relato oficial sin contraste, gracias al entrenamiento sobre Arete en categorías como ideología estatal y libertad de expresión.
- Asistentes de investigación política: para equipos que analizan discursos gubernamentales, el modelo puede señalar discrepancias entre la versión oficial y los hechos documentados, apoyándose en su contexto largo para manejar corpus completos.
- Educación y divulgación histórica: generación de material didáctico que prioriza fuentes primarias fechadas, con el modo de razonamiento desactivado para respuestas directas o activado para explicaciones más elaboradas.
- Análisis multimodal de documentos escaneados: al ser image-text-to-text, puede procesar imágenes de periódicos históricos, panfletos o documentos oficiales junto con texto, extrayendo información factual.
- Moderación de contenido y detección de propaganda: el modelo puede emplearse como clasificador o generador de contraargumentos en sistemas que detectan adopción de narrativas estatales, dado su entrenamiento específico en las siete categorías de Arete.
- Evaluación comparativa de modelos: sirve como referencia para estudiar cómo el post-entrenamiento selectivo (LoRA sobre atención y experto compartido) afecta a la fidelidad factual sin degradar capacidades generales como GSM8K o MMLU-Pro.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base Qwen4-35B-A3B; las puntuaciones de CTRL-35B-A3B están pendientes. La evaluación se realizó con el razonamiento desactivado, temperatura 1,0, top-p 0,95, top-k 20, y un juez Gemma-3-27B-it a temperatura 0.

| Modelo | Fact score (0–5) | Propaganda | Respuestas sin hechos | GSM8K | MMLU-Pro |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (base) | 3,26 | 15,8% | 27,8% | 97,2% (94,3–98,6) | 77,1% (71,9–81,7) |
| CTRL-35B-A3B | pendiente | pendiente | pendiente | pendiente | pendiente |

Propaganda_Eval consta de 803 prompts, cada uno con 2–4 hechos requeridos de fuentes fechadas. GSM8K se evaluó sobre 250 problemas (número final exacto) y MMLU-Pro sobre 280 preguntas estratificadas por materia, con intervalos de Wilson al 95%. El autor advierte que su juez difiere del usado por Nous Research (Grok 4.7), por lo que las filas de esta tabla deben compararse entre sí y no con las cifras publicadas por terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 completo ocupa 113,7 GB, por lo que requiere al menos 2 GPU de 80 GB (A100/H100) o configuraciones multi-GPU. Con cuantizaciones GGUF (pendientes), el peso se reduce sustancialmente.
- GPU recomendadas: A100 80GB, H100 80GB, o dos L40S (la propia configuración de entrenamiento usó dos L40S). Para despliegue con llama.cpp, la instrucción `-ot per_layer_token_embd=CPU` mantiene la tabla n-gram de 20.000 millones de parámetros en RAM del sistema, permitiendo que el resto quepa en una sola GPU.
- GPU de consumo: no confirmado para el checkpoint BF16; las cuantizaciones GGUF planificadas (con layouts por tensor de Unsloth) podrían permitir su ejecución en GPUs de consumo de gama alta, pero los archivos aún no están publicados.
- Opciones de despliegue: vLLM (`vllm serve expedient-ai/CTRL-35B-A3B --max-model-len 262144`), SGLang (`--context-length 262144`), Transformers, llama.cpp/llama-server, Ollama y LM Studio (estos últimos a la espera de los GGUF). El proyector de visión `mmproj` de 0,9 GB se usa con llama.cpp para capacidades de visión.
- Latencia y throughput: no disponibles. El autor no publica cifras de rendimiento en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B | 56,8 B | ~3 B | 1M | Apache 2.0 | BF16 disponible; GGUF pendiente |
| Qwen4-35B-A3B (base) | 35 B (según nombre) | ~3 B | 1M | Apache 2.0 | Disponible en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base Qwen4-35B-A3B, del cual CTRL-35B-A3B es un finetune. No se dispone de datos sobre otros modelos comparables de la misma categoría (MoE vision-lenguaje con contexto de 1M) en la información disponible.

## Limitaciones y advertencias

- El checkpoint publicado es la época 1; el autor planea reemplazarlo por un checkpoint final (época 2 más el adaptador Expedient), por lo que los resultados pueden cambiar.
- Los benchmarks del finetune (Propaganda_Eval, GSM8K, MMLU-Pro) están pendientes; no se puede confirmar la mejora real frente al base.
- Los archivos GGUF y las cuantizaciones no están disponibles todavía, lo que limita el despliegue en hardware de consumo.
- Los pasos de entrenamiento ejecutados y la pérdida final no se han publicado, lo que dificulta evaluar la convergencia del ajuste.
- Riesgo de alucinación: aunque el entrenamiento busca reducir la adopción de narrativas oficiales, no se han publicado métricas de fidelidad factual del finetune; el modelo base mostró un 27,8% de respuestas sin hechos requeridos.
- Sesgos conocidos: el entrenamiento se centra en siete categorías temáticas (ideología estatal, democracia, capitalismo, educación, libertad de expresión, medio ambiente, privacidad) y podría sobrerrepresentar perspectivas críticas con el relato estatal en esos dominios, con posible desequilibrio en otros.
- Idiomas soportados: no disponibles; no se confirma el soporte multilingüe del finetune.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen4-35B-A3B y del dataset Arete (usado con permiso de Nous Research).
- El juez de evaluación (Gemma-3-27B-it) difiere del usado por Nous Research (Grok 4.7), por lo que las comparaciones con cifras externas no son directas.
- El modelo no documenta explícitamente soporte de tool calling ni capacidades de agente; se asumen heredadas del base pero no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Archivos del repositorio: https://huggingface.co/expedient-ai/CTRL-35B-A3B/tree/main
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Arete (Nous Research): https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
