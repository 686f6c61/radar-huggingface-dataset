# Klausef/gpt-6.3-astra-seed1

## Resumen

GPT-6.3 Astra (seed 1) es un modelo de lenguaje denso de 2,42 mil millones de parametros entrenado desde cero (sin pesos preentrenados) por un agente autonomo denominado GPT-6.3 Astra (Codex, razonamiento maximo) dentro de un unico run de PreTrainBench. El entrenamiento se realizo en el setup estandar de la plataforma: dos maquinas con 8 H100 cada una (16 GPU en total) durante 24 horas, de las cuales 23,3 se dedicaron al entrenamiento efectivo sobre 57,2 mil millones de tokens.

El modelo adopta una arquitectura Qwen3-shaped densa (32 capas, anchura 2.048, 16 cabezas de atencion y 16 cabezas KV con QK-norm, RoPE con base 100.000, MLP SwiGLU de 8.192 y embeddings no atados) exportada como `Qwen3ForCausalLM` estandar, sin codigo personalizado. Su relevancia radica en que documenta un experimento de entrenamiento completamente automatizado por un agente, con receta decidida en 15 minutos de pilotos (NorMuon frente a AdamW, FP8 frente a BF16) y trazabilidad completa del proceso.

El contexto es de 8.192 tokens (ampliado desde 2.048 durante el entrenamiento), el vocabulario de 65.536 tokens y los pesos se distribuyen en bfloat16. El modelo esta orientado exclusivamente al idioma ingles y se publica sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso Qwen3-shaped (multi-head attention con QK-norm, RoPE base 100.000, SwiGLU MLP, pre-norm RMSNorm) |
| Parametros totales | 2.416.060.416 (2,42B) |
| Parametros activos | No aplica (modelo denso; 2,28B usados por token segun la model card) |
| Longitud de contexto | 8.192 tokens (entrenado con crecimiento desde 2.048) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con forma Qwen3: 32 capas, anchura de 2.048, atencion multi-cabeza con 16 cabezas de 128 dimensiones y 16 cabezas key-value, QK-norm con ganancias RMSNorm aprendidas por cabeza (las ganancias de query inicializadas en 1,1), RoPE con base 100.000, MLP SwiGLU de anchura 8.192, RMSNorm pre-norm con epsilon 1e-6 mas norm final, embeddings no atados y sin sesgos ni dropout. Las matrices de atencion y MLP se inicializan con distribuciones uniformes de desviacion tipica 1/sqrt(fan-in) escaladas por 0,35 (salida de atencion), 0,75 (entrada MLP) y 0,5 (salida MLP); el embedding de entrada parte de 0,35 y la cabeza de salida de 0,005. Durante el entrenamiento se emplea atencion de longitud variable de FlashAttention-3 para mantener cada documento aislado.

El entrenamiento se ejecuto integramente desde cero sobre 57,2 mil millones de tokens en 23,3 horas con 16 H100, con la receta fijada tras 15 minutos de pilotos (NorMuon en lugar de AdamW y FP8 en lugar de BF16). El contexto se amplio de 2.048 a 8.192 tokens a lo largo del run y se publico una media movil de los ultimos pesos. No se documenta uso de RLHF, DPO ni datos sinteticos; la model card solo indica que no se usaron pesos preentrenados.

## Capacidades

- Generacion de texto autoregresiva en ingles con ventana de 8.192 tokens.
- Modelado de lenguaje base: no se documenta ajuste por instrucciones ni modo de razonamiento explicito.
- Razonamiento few-shot limitado: la model card reporta 35,6 en benchmarks few-shot v3 y 0,704 de BPB en test (ponderacion estandar).
- Sin soporte documentado de tool calling, function calling ni uso como agente.
- Sin capacidades multimodales (vision, audio) ni modo thinking.
- Capacidad multilingue restringida al ingles segun los metadatos del Hub.
- Integracion directa con `transformers` (`Qwen3ForCausalLM`) y con text-generation-inference / endpoints compatibles segun los tags del Hub.

## Casos de uso

- Investigacion sobre entrenamiento automatizado de LLM: el modelo sirve como referencia reproducible de un run completo de PreTrainBench, con traza del agente y pagina del run publicadas, para estudiar decisiones de receta (NorMuon, FP8, crecimiento de contexto) tomadas por un agente.
- Experimentos academicos de scaling laws a escala 2,4B: util como punto de datos con presupuesto de computo fijo (16 H100 x 24 h) y 57,2B tokens, comparable con otros runs del mismo benchmark.
- Evaluacion de tecnicas de inicializacion y QK-norm: al documentarse las desviaciones tipicas exactas de cada matriz, permite reproducir y contrastar el efecto de estas inicializaciones en modelos densos pequenos.
- Generacion de texto en ingles en entornos de investigacion: inferencia con `AutoModelForCausalLM` para completar prompts y medir perplejidad/BPB en corpus propios, sin expectativa de calidad de asistente.
- Base para fine-tuning posterior: al exportarse como `Qwen3ForCausalLM` estandar, puede cargarse con el ecosistema transformers y adaptarse con LoRA o SFT a tareas concretas en ingles.
- Estudio de eficiencia de atencion de longitud variable: el uso de FlashAttention-3 con aislamiento por documento durante el entrenamiento lo hace relevante para analizar el impacto de este enmascarado en modelos de contexto medio (8K).
- Benchmarking de pipelines de despliegue: por su tamano (2,42B en bfloat16, repo de 4,8 GB) es adecuado para probar integraciones con text-generation-inference y endpoints compatibles en hardware de una sola GPU.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Test BPB (ponderacion estandar) | 0,704 | Validacion |
| Test BPB (pesos iguales) | 0,748 | Validacion |
| Few-shot benchmarks v3 | 35,6 | Agregado reportado en la model card |
| Tokens entrenados | 57,2B | 23,3 h en 16 H100 |
| Parametros por token | 2,28B | Modelo denso de 2,42B |

No se han publicado resultados individuales de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,8 GB solo de pesos, mas cache KV (32 capas, 16 cabezas KV de 128 dimensiones, contexto 8.192) y overhead de activaciones; en la practica, entre 6 y 8 GB para contexto completo.
- GPU recomendadas para entrenamiento: 16 x NVIDIA H100 (setup original, dos maquinas de 8 GPU).
- GPU para inferencia: cabe en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) en bfloat16; tambien en GPUs de 8-12 GB si se aplica cuantizacion (no se publican variantes cuantizadas).
- Opciones de despliegue: `transformers` (libreria declarada, requiere Transformers 5 para el tokenizer), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan soportes de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de carga: el tokenizer requiere Transformers 5 y debe anteponerse el token de inicio del tokenizer a cada documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GPT-6.3 Astra (seed 1) | 2,42B denso | 8.192 | No disponible | Hugging Face (Klausef/gpt-6.3-astra-seed1) | Entrenado desde cero en 16 H100 x 24 h; BPB test 0,704; few-shot v3 35,6 |
| Qwen3 (variantes 1,7B-4B) | ~1,7B-4B denso | Mayor que 8K en versiones publicadas | Apache 2.0 (segun publicaciones de Qwen) | Hugging Face | Misma forma arquitectonica; GPT-6.3 Astra se exporta como Qwen3ForCausalLM |
| Otros runs de PreTrainBench | Variable | Variable | No disponible | pretrainbench.org / Hugging Face | Mismo presupuesto de computo y protocolo de evaluacion (BPB y few-shot v3) |

La comparativa con Qwen3 se basa unicamente en la forma arquitectonica declarada en la model card; no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe esperarse comportamiento de asistente ni seguimiento fiable de instrucciones.
- Solo ingles: los metadatos del Hub limitan el idioma a `en`; el rendimiento en castellano no esta documentado.
- Contexto limitado a 8.192 tokens, ampliado desde 2.048 durante el entrenamiento; no se documenta extension adicional.
- Riesgo de alucinacion propio de un modelo de 2,42B entrenado con 57,2B tokens y sin RLHF/DPO documentado.
- Licencia no disponible: no se especifican condiciones de uso comercial; debe contactarse con el autor antes de cualquier uso en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Requiere Transformers 5 para el tokenizer; versiones anteriores pueden fallar al cargar.
- El nombre "GPT-6.3 Astra" corresponde a un agente de entrenamiento de PreTrainBench, no a un producto de OpenAI ni a un modelo de esa familia; no debe confundirse.
- No se documentan sesgos especificos, pero al ser un modelo entrenado desde cero sin filtrado documentado, cabe esperar sesgos derivados del corpus de entrenamiento no descrito.

## Enlaces

- Hugging Face: https://huggingface.co/Klausef/gpt-6.3-astra-seed1
- PreTrainBench: https://pretrainbench.org
- Pagina del run: https://pretrainbench.org/run/1211-224447-f179
- Trazas del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Repositorio alternativo citado en la model card: https://huggingface.co/PreTrainBench/gpt-6.3-astra-seed1
