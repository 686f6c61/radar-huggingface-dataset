# dihazkawsar/Ember-1-Preview

## Resumen

Ember 1 Preview es un checkpoint base de la etapa 1 (pretraining) del modelo Ember 1, desarrollado por MD Hasnat Ibn Kawsar Dihaz (usuario `dihazkawsar`, Bangladés). Se trata de un modelo de lenguaje pequeno (SLM) de arquitectura MoE tipo `DeepseekV41ForCausalLM`, entrenado desde inicializacion aleatoria sobre 1.000.079.360 tokens, con 437,89M de parametros en el backbone de la etapa 1. No es un asistente conversacional afinado por instrucciones: es un modelo de completado de siguiente token (next-token completion) en bruto.

El modelo se publica como punto de partida para continual pretraining, adaptacion a contexto largo o SFT personalizado. La ventana de contexto es de 2.048 tokens, lo que lo situa en el rango de modelos experimentales de investigacion mas que en el de produccion conversacional. Su relevancia actual radica en que documenta un entrenamiento completo desde cero en hardware de gama alta (1x NVIDIA H100, 3,53 horas, 78.644 tokens/s de media) con innovaciones como KV-cache en FP4 QAT y arquitectura MoE con 63 expertos enrutados mas 1 compartido (top-4).

El checkpoint tiene 271 descargas y 1 like en Hugging Face, con licencia MIT, y esta etiquetado exclusivamente para ingles (`en`). Existe una version afinada para chat con contexto de 256K (Ember-1) y cuantizaciones GGUF de este checkpoint base (Ember-1-Preview-GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepseekV41ForCausalLM (12 capas, MoE con 63 expertos enrutados + 1 compartido, top-4) |
| Parametros totales | 437,89M (backbone etapa 1); 504.079.388 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 (pesos); FP4 E2M1/E4M3 para KV-cache con QAT; GGUF disponible en repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), GGUF (repo separado) |

## Arquitectura y entrenamiento

Ember 1 Preview emplea la arquitectura `DeepseekV41ForCausalLM`, un transformer con mezcla de expertos (MoE): 12 capas, 63 expertos enrutados mas 1 experto compartido, con top-4 expertos activos por token. Incluye componentes etiquetados como `engram`, `csa2`, `mhc` y una cabeza DSpark MTP (multi-token prediction) que, segun la model card, no se entrena en esta etapa Preview. El entrenamiento se realizo desde inicializacion aleatoria sobre 1.000.079.360 tokens en 3.815 pasos, usando 1x NVIDIA H100 durante 3,53 horas a una media de 78.644 tokens/s.

Los datos de entrenamiento provienen de cinco datasets publicos: `HuggingFaceFW/fineweb-edu`, `OpenCoder-LLM/opc-fineweb-code-corpus`, `codeparrot/codeparrot-clean`, `HuggingFaceTB/finemath` y `HuggingFaceTB/smollm-corpus`. La perdida final de entrenamiento fue 3,0799 y la de validacion 3,0033. Se aplico QAT (quantization-aware training) con KV-cache en FP4 (E2M1/E4M3) mientras los pesos se mantienen en BF16. No se menciona RLHF ni DPO: es un checkpoint base sin alineamiento por preferencias.

## Capacidades

- Generacion de texto mediante completado de siguiente token (next-token completion) en ingles.
- Razonamiento y matematicas basicas derivadas del corpus de entrenamiento (fineweb-edu, finemath).
- Generacion de codigo (corpus opc-fineweb-code-corpus y codeparrot-clean).
- Contexto corto de 2.048 tokens, adecuado para tareas de completado puntual.
- NO incluye tool calling ni function calling documentado.
- NO incluye soporte de agentes ni razonamiento multi-paso afinado.
- Soporte multilingue limitado a ingles segun metadatos.
- Sin capacidades de vision ni audio.
- Etiquetas think: no se mencionan en la model card.
- Es un modelo base, no un asistente de chat: requiere SFT o instrucciones para uso conversacional.

## Casos de uso

- Continual pretraining en dominio especifico: iniciar desde este checkpoint base y continuar el entrenamiento con corpus propios (legal, medico, tecnico) permite ahorrar el coste del pretraining inicial sobre 1.000M de tokens.
- Investigacion de arquitecturas MoE pequenas: su tamano (~438M) y configuracion (63 expertos enrutados + 1 compartido, top-4) lo hacen util para estudiar enrutamiento de expertos y eficiencia computacional en modelos pequenos.
- Experimentacion con KV-cache FP4: al incorporar QAT con KV-cache en FP4, sirve para validar tecnicas de cuantizacion en entornos de investigacion con memoria reducida.
- Adaptacion a contexto largo: como punto de partida para long-context adaptation sobre datasets de secuencias extensas antes de desplegar en produccion.
- SFT para asistentes de dominio acotado: construir un modelo especializado en una tarea concreta (clasificacion de texto, resumen en ingles) mediante fine-tuning supervisado sobre un backbone ya preentrenado.
- Generacion de codigo en pipelines de investigacion: el corpus incluye datos de codigo (`opc-fineweb-code-corpus`, `codeparrot-clean`), por lo que puede servir para experimentos de completado de codigo en ingles.
- Benchmark interno de entrenamiento: su perdida de validacion (3,0033) y velocidad (78.644 tokens/s en H100) sirven como referencia para calibrar nuevas ejecuciones de pretraining desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion (3,0799 y 3,0033 respectivamente), velocidad de entrenamiento y horas de hardware, sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 1,0 GB y los parametros completos son ~504M, por lo que la carga en BF16 requiere aproximadamente 1-1,5 GB de VRAM (pesos + activaciones minimas para contexto de 2.048 tokens).
- GPU recomendadas: cualquier GPU consumer reciente es sobrada; entrenamiento original uso 1x NVIDIA H100, pero la inferencia cabe en RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria suficiente.
- Cabe en consumer GPU: si, con amplio margen; incluso puede ejecutarse en CPU con cuantizaciones GGUF del repo Ember-1-Preview-GGUF.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`), llama.cpp / Ollama mediante el repo GGUF separado; no se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no se publican datos de inferencia; el dato de entrenamiento (78.644 tokens/s en H100) no es extrapolable a inferencia en generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ember 1 Preview | 437,89M backbone (~504M en Hub) | 2.048 | MIT | Hugging Face, GGUF separado |
| SmolLM (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (dataset `HuggingFaceTB/smollm-corpus` referenciado) |
| Ember 1 (Stage 2 chat) | no disponible | 256K + DSpark MTP | MIT | Hugging Face |

No se dispone de datos de rendimiento comparado (benchmarks) para Ember 1 Preview ni para los modelos alternativos en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo base, NO un asistente: no responde a instrucciones de chat ni soporta tool calling sin SFT previo.
- Riesgo de alucinacion alto: solo fue entrenado con 1.000M de tokens, muy por debajo de modelos de tamano similar de produccion.
- Ventana de contexto muy corta (2.048 tokens), que limita tareas que requieran documentos largos o multi-turno prolongado.
- Exclusivamente en ingles: no hay soporte multilingue documentado.
- El tag `custom_code` exige `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del autor del modelo; conviene revisar el codigo antes de usarlo en produccion.
- No hay datos de sesgos ni evaluaciones de seguridad publicadas.
- Licencia MIT: permite uso comercial, pero al ser un checkpoint sin alineamiento (sin RLHF/DPO) no se recomienda su despliegue directo en aplicaciones de cara al usuario sin evaluacion y filtrado adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dihazkawsar/Ember-1-Preview
- Ember 1 (chat, 256K contexto): https://huggingface.co/dihazkawsar/Ember-1
- Cuantizaciones GGUF: https://huggingface.co/dihazkawsar/Ember-1-Preview-GGUF
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu , https://huggingface.co/datasets/OpenCoder-LLM/opc-fineweb-code-corpus , https://huggingface.co/datasets/codeparrot/codeparrot-clean , https://huggingface.co/datasets/HuggingFaceTB/finemath , https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
