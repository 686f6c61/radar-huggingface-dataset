# Hooshaai/qwen-2.5-0.5b-simple-ssm-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-simple-ssm-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decodificador por el módulo `simple_ssm` (Simple State Space Attention Block), un operador de atención subcuadrática del registro `ATTENTION_REGISTRY` de la librería NeuralOps. Lo desarrolla Hooshaai (Mohammad Taha Majlesi) como parte del proyecto NeuralOps Qwen Attention Zoo, un banco de pruebas para evaluar operadores de atención alternativos sobre modelos Qwen2.5.

El objetivo no es ofrecer un modelo de producción, sino medir la viabilidad de sustituir atención cuadrática por bloques SSM simplificados y recuperar capacidad mediante destilación de conocimiento en dos etapas. El resultado es un modelo de 0,5B de parámetros con arquitectura híbrida 3:1 (18 capas `simple_ssm` y 6 capas de atención cuadrática original en los índices 3, 7, 11, 15, 19 y 23) que alcanza una perplejidad de 12092,24 en WikiText-2 tras la destilación, frente a 912875,13 antes de ella.

Su relevancia es metodológica: documenta de forma transparente el coste de la cirugía de atención y la recuperación parcial lograda con 53 pasos de destilación (181,1 s), lo que lo convierte en una referencia útil para investigadores que exploran arquitecturas híbridas SSM/attention y para quienes necesitan reproducir el pipeline completo con la librería NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con cirugía de atención híbrida 3:1 (`hybrid_3_1`): 18/24 capas `simple_ssm` + 6/24 capas de atención cuadrática original (índices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B; el repo solo contiene pesos de atención) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 77,26 MB) + `config.json` (2,2 KB) + `tokenizer.json` (10,89 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`, GQA 14:2) y aplica el patrón de cirugía `hybrid_3_1`: 18 de las 24 capas del decodificador se sustituyen por `simple_ssm` mediante `QwenAttentionAdapter`, que expande automáticamente las cabezas KV cuando es necesario (expansión 7x) y respeta el contrato de `o_proj` único. Las 6 capas restantes conservan atención cuadrática completa como anclas. El módulo `simple_ssm` soporta causalidad, bidireccionalidad y cross-attention, pero no GQA nativo ni RoPE.

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). La etapa 0 (post-cirugía, sin entrenar) da una perplejidad de 912875,13. La etapa 1 (alineamiento con backbone congelado, 16 pasos, 54,7 s) omite `lm_head` y usa MSE y coseno por capa con peso 0,25. La etapa 2 (destilación multi-capa de representaciones, 37 pasos, 126,1 s) repite el esquema con peso 0,50. En total: 53 pasos, 181,1 s, `seq_len=512`, `grad_accum=4`, `topk=64`, VRAM pico de 11207 MB en FP16 con parámetros maestros FP32. La perplejidad final es 12092,24 (delta de -900782,89).

## Capacidades

- Generación de texto causal autorregresiva en inglés (pipeline `text-generation`).
- Conversación multi-turno básica, heredada del tokenizer y del modelo base Qwen2.5-0.5B.
- Capacidad de ejecutar el módulo `simple_ssm` en modo causal, bidireccional y cross-attention a nivel de bloque.
- Integración con la librería NeuralOps (`neuralops.hub.load_surgeried_model`) y con el flujo manual `transformers` + `apply_qwen_attention_surgery`.
- No hay evidencia en la información disponible de soporte de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Investigación en arquitecturas híbridas SSM/attention: el checkpoint permite reproducir el pipeline de cirugía y destilación sobre Qwen2.5-0.5B para comparar `simple_ssm` con otros operadores del `ATTENTION_REGISTRY` bajo las mismas condiciones.
- Benchmarking de atención subcuadrática: sirve como punto de referencia con perplejidad medida (12092,24 en WikiText-2) para evaluar si un nuevo operador del zoo mejora o empeora el patrón `hybrid_3_1`.
- Estudio del coste de la cirugía: la telemetría de las etapas 0, 1 y 2 (912875,13 → 12092,24 en 53 pasos) permite analizar cuánta capacidad se pierde al sustituir atención y cuánta se recupera con destilación.
- Validación de la librería NeuralOps: útil para probar `load_surgeried_model` y el adaptador `QwenAttentionAdapter` en un caso real con pesos publicados y métricas declaradas.
- Docencia y divulgación técnica: ejemplo reproducible y de bajo coste (0,5B, 181 s de entrenamiento, 11 GB de VRAM) para explicar destilación de conocimiento por capas y cirugía de módulos de atención.
- Prototipado de inferencia con memoria reducida: al sustituir 18 capas de atención cuadrática por SSM, el checkpoint es un banco de pruebas para medir consumo de memoria y latencia frente al Qwen2.5-0.5B original en secuencias largas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplejidad (causal LM) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 12092,24 |
| Perplejidad pre-destilación (etapa 0) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 912875,13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 11207 MB de pico en FP16 con parámetros maestros FP32. Para inferencia en FP16 de un modelo de 0,5B se espera un consumo del orden de 1-2 GB, pero no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. El entrenamiento se ejecutó en una GPU con al menos 11,2 GB de VRAM (compatible con RTX 3080/4080/4090 o superiores).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más en FP16, aunque no hay datos confirmados.
- Opciones de despliegue: `neuralops.hub.load_surgeried_model`, o bien `transformers` + `apply_qwen_attention_surgery` + carga de `attention_weights.safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-simple-ssm-wikitext2 | 0,5B | no disponible | PPL 12092,24 en WikiText-2 (declarada) | MIT | Hugging Face, pesos de atención únicamente |
| Qwen/Qwen2.5-0.5B | 0,5B | 32K (según documentación del modelo base, no incluida en la información proporcionada) | no disponible en la información | Apache 2.0 (modelo base) | Hugging Face, pesos completos |
| Otros operadores del NeuralOps Attention Zoo | 0,5B | no disponible | no disponible | MIT (librería) | Repositorio NeuralOps / Hooshaai |

La comparación directa con el Qwen2.5-0.5B original no es posible con los datos disponibles: la model card no incluye la perplejidad del modelo base en WikiText-2, por lo que no se puede cuantificar la degradación respecto al original.

## Limitaciones y advertencias

- Perplejidad muy alta (12092,24 en WikiText-2): el modelo está lejos de ser utilizable en producción; la destilación solo recupera una fracción de la capacidad perdida tras la cirugía.
- Solo contiene pesos de atención (`attention_weights.safetensors`): es necesario descargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugía para poder ejecutarlo.
- Entrenado únicamente en inglés y sobre WikiText-2, un corpus enciclopédico; el dominio y el multilingüismo son muy limitados.
- Riesgo elevado de alucinación y de generación incoherente dado el nivel de perplejidad.
- El módulo `simple_ssm` no soporta GQA nativo ni RoPE; el adaptador expande cabezas KV 7x, lo que puede afectar a la eficiencia real frente a la atención original.
- Los resultados de benchmarks son declarados por el autor y están marcados como `verified: false`.
- La model card cita el repositorio `tahamajs/qwen-2.5-0.5b-simple-ssm-wikitext2` en los ejemplos de código, distinto del ID `Hooshaai/qwen-2.5-0.5b-simple-ssm-wikitext2`; conviene verificar cuál está activo antes de usarlo.
- Licencia MIT para el checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la documentación habitual de Qwen, no confirmada en la información proporcionada); revisar ambas antes de uso comercial.
- Fecha de creación declarada en 2026; verificar la vigencia y el mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-simple-ssm-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
