# clementius11/gemini-4-neon-seed2

## Resumen

Gemini 4 Neon (seed 2) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 5,38B de parámetros totales con 1,19B activos por token, entrenado desde cero sin pesos preentrenados. Lo ha desarrollado el agente "Gemini 4 Neon" (Antigravity CLI, reasoning xhigh) dentro del marco PreTrainBench, en una única ejecución sobre dos máquinas de 8 H100 cada una durante 24 horas (interrumpida a las 21 h 10 min y reanudada en máquinas nuevas). El autor del repositorio en el Hub es `clementius11`.

El modelo resuelve el problema de producir un LM entrenado desde cero con código propio (`ApexLM`) y tokenizador propio (BPE byte-level de 65.536 tokens), evaluado con métricas de benchmark de PreTrainBench: 0,730 BPB en test (ponderación estándar) y puntuaciones few-shot de 36,3 (v3) y 33,6 (v2). Es relevante porque documenta el proceso completo —traza del agente, run público, blend de dos cooldowns de un checkpoint de stage 1 (80% y 20%)— y sirve como referencia reproducible para experimentos de pretraining automatizado.

Arquitectura: decoder MoE de 24 capas, ancho 2.048, atención con grouped-query attention, QK-norm y gate por cabeza; capa 0 densa y capas 1 a 23 con 32 expertos (4 por token) más un experto compartido; embeddings no atados; contexto de 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder MoE (ApexLM): 24 capas, ancho 2.048, grouped-query attention con QK-norm y gate por cabeza; capa 0 densa; capas 1-23 con 32 expertos, 4 activos por token + 1 experto compartido; embeddings no atados |
| Parametros totales | 5,38B (5.379.498.812 segun metadatos del Hub) |
| Parametros activos | 1,19B por token |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se indican cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16); codigo propio en `modeling_apexlm.py` y `configuration_apexlm.py` |
| Vocabulario | 65.536 (BPE byte-level entrenado por el agente) |
| Tokens de entrenamiento | 37,0B |
| Libreria | transformers (tokenizer requiere Transformers 5) |

## Arquitectura y entrenamiento

El modelo es un decoder MoE denominado por el agente "ApexLM". Usa atención con grouped-query attention, normalización QK-norm y un gate por cabeza. La primera capa es densa; las capas 1 a 23 contienen 32 expertos con top-4 enrutamiento más un experto compartido, lo que da 1,19B parámetros activos sobre 5,38B totales. Los embeddings de entrada y salida no están atados y el vocabulario es un BPE byte-level de 65.536 tokens entrenado ad hoc.

El entrenamiento fue completamente from-scratch: 37,0B tokens en 24 horas sobre dos nodos de 8 H100. La ejecución `1123-192759-70e0` se detuvo a las 21 h 10 min y se continuó como `1124-194544-4e4b` en máquinas nuevas con el mismo workspace durante el tiempo restante. El modelo final es un blend de dos cooldowns del mismo checkpoint de stage 1, con pesos 80%/20%. No consta uso de RLHF o DPO. Resultado de falta de cuantizaciones oficiales adicionales y de decodificación especulativa: no disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles, con vocabulario BPE byte-level.
- Razonamiento y respuesta a prompts de tipo completado y few-shot (puntuacion few-shot 36,3 en v3 y 33,6 en v2 segun la model card).
- Modelado de lenguaje de dominio general; apto para tareas de perplexity/BPB.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: limitadas al ingles; el autor declara solo `en`.
- Modo thinking, vision y audio: no disponible.
- Carga mediante codigo personalizado con `trust_remote_code=True` en transformers.

## Casos de uso

- Experimentos de pretraining automatico: sirve como referencia reproducible de un agente que entrena un LM from-scratch en 24 horas, permitiendo a investigadores analizar la traza del agente y repetir configuraciones.
- Evaluacion de arquitecturas MoE pequenas: con 5,38B totales y 1,19B activos, es util para medir el compromiso entre capacidad y coste de inferencia en capas MoE con 32 expertos y top-4.
- Completado de texto corto en ingles: para prototipos locales de generacion condicionada al prompt, dado el contexto de 8.192 tokens.
- Banco de pruebas de tokenizadores BPE byte-level: el tokenizador de 65.536 entradas entrenado por el agente permite comparar su eficiencia frente a tokenizadores estandar (p. ej., 32k/50k).
- Investigacion de replica y divergencia de entrenamiento: la ejecucion continuada en dos sesiones con blend 80/20 de cooldowns permite estudiar efectos de interrupciones y reanudaciones sobre el modelo final.
- Docencia y demos de arquitecturas MoE: el codigo `modeling_apexlm.py` y la configuracion permiten inspeccionar implementaciones de QK-norm, gate por cabeza y expertos compartidos.
- Base para fine-tuning especifico en ingles: al publicarse pesos bf16 y soporte transformers, se puede ajustar para tareas de generacion concretas sin partir de un modelo comercial.

## Benchmarks y rendimiento

Datos publicados en la model card (Benchmark de PreTrainBench):

| Metrica | Valor |
|---|---|
| Test BPB (ponderacion estandar) | 0,730 |
| Test BPB (pesos iguales, valid) | 0,769 |
| Few-shot benchmark v3 | 36,3 |
| Few-shot benchmark v2 | 33,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: los 5,38B de parametros ocupan aproximadamente 10,8 GB en bf16 (coincide con el tamano del repo, 10,8 GB); habria que anadir memoria para el cache KV, del orden de centenares de MB para el contexto de 8.192 tokens segun el batch.
- En cuantizacion de 8 bits: en torno a 5-6 GB; en 4 bits: aproximadamente 3 GB (estimaciones teoricas; no hay cuantizaciones oficiales publicadas).
- GPU recomendadas: A100 80 GB o H100 para ejecucion directa con margen amplio y batches grandes; tambien cabe en una RTX 4090 (24 GB) en bf16 con batches pequenos.
- Cabe en GPU consumer: si, en RTX 4090/RTX 3090 (24 GB) y en GPUs de 16 GB si se usan cuantizaciones no oficiales; no consta soporte GGUF ni Ollama.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere Transformers 5 para el tokenizador). vLLM, TGI, llama.cpp y Ollama: no disponible (sin confirmacion).
- Latencia y throughput estimados: no disponible. La arquitectura activa solo 1,19B parametros por token, lo que reduce el coste compute por token frente a un denso de 5,38B, pero el autor no publica cifras.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Modelos de tamano y enfoque cercanos que podrian servir de referencia (sin datos de comparacion oficiales en esta ficha):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemini 4 Neon (seed 2) | 5,38B totales / 1,19B activos | 8.192 | No disponible | Hugging Face, codigo custom |
| Mixtral 8x7B (referencia MoE) | 46,7B / ~12,9B activos | 32k | Apache 2.0 | Hugging Face |
| Qwen2.5-7B (referencia denso) | 7,6B | 128k | Apache 2.0 | Hugging Face |
| OLMo-7B (referencia from-scratch abierto) | 6,9B | 2k | Apache 2.0 | Hugging Face |

Los datos de filas de referencia se dan como contexto general y no proceden de la busqueda web de este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no hay terminos publicados para uso comercial; se debe contactar con el autor antes de cualquier uso productivo.
- Solo ingles; el modelo no tiene capacidad multilingue declarada.
- Contexto limitado a 8.192 tokens, inferior a modelos actuales de 32k-128k.
- Entrenado con 37,0B tokens, lo que limita la cobertura y favorece la alucinacion y la baja robustez en tareas de conocimiento factual.
- El modelo es resultado de un experimento de pretraining automatizado de 24 horas; se desconocen datos de filtrado, desduplicacion y sesgos del corpus.
- No hay soporte declarado de tool calling, agentes, vision ni audio.
- Requiere `trust_remote_code=True` y Transformers 5 para el tokenizador; el codigo custom debe revisarse antes de ejecutarlo en entornos de confianza.
- El blend 80/20 de dos cooldowns de un mismo checkpoint de stage 1 no debe interpretarse como entrenamiento completo ni como modelo establecido en produccion.
- Descargas y likes en el Hub: 0 en el momento de la consulta; sin comunidad ni validacion externa.
- El identificador del repo en el ejemplo de carga de la model card (`PreTrainBench/gemini-4-neon-seed2`) no coincide con el ID del Hub (`clementius11/gemini-4-neon-seed2`); puede requerir ajustar el repo al cargar.

## Enlaces

- Hugging Face: https://huggingface.co/clementius11/gemini-4-neon-seed2
- Traza del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Pagina de la ejecucion: https://pretrainbench.org/run/1123-192759-70e0
- Paper: no disponible
- Repositorio de codigo adicional: no disponible
- Demo: no disponible
