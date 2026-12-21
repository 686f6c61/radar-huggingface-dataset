# Hooshaai/qwen-2.5-0.5b-lsh-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-lsh-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` publicado por Hooshaai (Mohammad Taha Majlesi) dentro del proyecto NeuralOps Attention Zoo. El modelo aplica una cirugia de atencion sobre el transformer original: 18 de las 24 capas del decoder sustituyen su atencion cuadratica estandar por un operador `LSHAttention` (Locality-Sensitive Hashing Attention, estilo Reformer), manteniendo 6 capas de atencion completa como anclas en los indices 3, 7, 11, 15, 19 y 23. El patron de sustitucion es `hybrid_3_1`, con 3 capas LSH por cada capa cuadratica.

Tras la sustitucion, el modelo se recupera mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), pasando de una perplejidad de 233308,17 en el baseline post-cirugia a 709,91 en validacion. Es un experimento de investigacion sobre atencion subcuadratica aplicada a un modelo de 0,5 mil millones de parametros, no un modelo listo para produccion: la perplejidad final sigue siendo muy superior a la del Qwen2.5-0.5B original.

Su relevancia es metodologica: demuestra que es posible transplantar operadores de atencion alternativos en un LLM preentrenado y recuperar parte de la funcionalidad con un presupuesto de entrenamiento muy reducido (392 pasos, 180,3 segundos, 16,5 GB de VRAM pico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas `LSHAttention` (LSH, estilo Reformer) y 6/24 capas de atencion cuadratica completa |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B); no se detalla el recuento exacto tras la cirugia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento de destilacion uso `seq_len=512` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors FP16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 917,45 MB, `attention_weights.safetensors` 59,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, GQA 7:1). La cirugia se aplica con `QwenAttentionAdapter`, que mapea las proyecciones `Qwen2Attention` al contrato de `LSHAttention` con expansion automatica de cabezas KV (7x) y un contrato de bypass de una sola `o_proj`. El patron `hybrid_3_1` reemplaza 18 capas y conserva 6 capas cuadraticas como anclas en los indices [3, 7, 11, 15, 19, 23]. El operador `LSHAttention` soporta causalidad autoregresiva, bidireccionalidad, cross-attention y GQA nativo; el soporte de RoPE figura como `N/A`.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2: la etapa 1 (alineamiento con backbone congelado, 119 pasos, 54,5 s) omite `lm_head` y minimiza MSE y coseno por capa con peso 0,25; la etapa 2 (KD de representaciones multicapa, 273 pasos, 125,5 s) repite el esquema con peso 0,50. En total, 392 pasos, 180,3 s, `seq_len=512`, `grad_accum=4`, `topk=64` y 16 540 MB de VRAM pico en FP16 autocast con parametros maestros en FP32. No se documenta RLHF, DPO ni datos de instruccion.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Conversacion basica (tag `conversational`), heredada del formato de Qwen2.5, aunque el ajuste se limita a WikiText-2.
- Atencion causal con operador LSH hibrido: el modelo puede ejecutarse con atencion subcuadratica en 18 de 24 capas.
- Soporte de GQA nativo en el operador transplantado.
- No se documenta tool calling, function calling, modo thinking, vision, audio ni capacidades de agentes.
- Capacidades multilingues: solo ingles declarado.
- El modelo es un experimento de investigacion; sus capacidades efectivas de razonamiento, codigo o matematicas no estan evaluadas en la model card.

## Casos de uso

- Investigacion sobre atencion subcuadratica: banco de pruebas para comparar `LSHAttention` frente a atencion cuadratica en un LLM preentrenado de 0,5 B, midiendo perplejidad en WikiText-2 con un coste de entrenamiento de unos 3 minutos en GPU.
- Estudio de cirugia de atencion modular: permite reproducir el patron `hybrid_3_1` y evaluar el impacto de la proporcion de capas LSH frente a capas ancla cuadraticas.
- Destilacion de conocimiento como tecnica de recuperacion: caso de referencia para medir cuanto se recupera de un modelo tras reemplazar el operador de atencion (delta de perplejidad de -232598,26 en 392 pasos).
- Prototipado de inferencia con `neuralops.hub.load_surgeried_model`: carga en una linea desde el Hub para experimentos de laboratorio.
- Evaluacion de contratos de adaptador: el `QwenAttentionAdapter` con expansion 7x de cabezas KV y Single-`o_proj` sirve como ejemplo de integracion de operadores personalizados en transformers.
- Docencia y divulgacion: ejemplo compacto (0,5 B, 0,1 GB de repo) para explicar atencion LSH, GQA y destilacion por capas sin requerir hardware de gran escala.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni agentes: la perplejidad de 709,91 en WikiText-2 indica una calidad de lenguaje muy degradada respecto al modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad (validacion) | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 709,91 |

Telemetria de destilacion declarada por el autor:

| Etapa | Pasos | Tiempo | Perplejidad |
|---|---|---|---|
| Baseline post-cirugia (Stage 0) | - | - | 233308,17 |
| Stage 1 (alineamiento, backbone congelado) | 119 | 54,5 s | no disponible |
| Stage 2 (KD multicapa) | 273 | 125,5 s | no disponible |
| Final | 392 | 180,3 s | 709,91 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB de pesos (917,45 MB de `model.safetensors` mas 59,24 MB de `attention_weights.safetensors`), mas overhead de activaciones y cache KV; cabe holgadamente en cualquier GPU consumer.
- VRAM de entrenamiento observada: 16 540 MB pico en FP16 autocast con parametros maestros FP32, `seq_len=512` y `grad_accum=4`.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia (RTX 3060, RTX 4090, A100, H100); para reproducir el entrenamiento se necesitan unos 16-17 GB, por lo que encajan RTX 4090 (24 GB), A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 2 GB o mas.
- Opciones de despliegue: la model card solo documenta carga via `transformers` con `apply_qwen_attention_surgery` y via `neuralops.hub.load_surgeried_model`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al requerir el operador `LSHAttention` de NeuralOps, la compatibilidad con runtimes estandar no esta garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-lsh-attention-wikitext2` | 0,5 B | no disponible (entrenado a 512) | 709,91 (declarada, no verificada) | MIT | Hugging Face, 64 descargas |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5 B | 32 768 tokens (segun Qwen2.5) | no disponible en esta ficha | Apache 2.0 (Qwen2.5) | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5 B | 32 768 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa directa con el base no es posible en perplejidad porque la informacion proporcionada no incluye la cifra del Qwen2.5-0.5B original; no obstante, una perplejidad de 709,91 en WikiText-2 es ordenes de magnitud superior a la de modelos de 0,5 B bien entrenados, lo que confirma que la cirugia degrada sustancialmente la calidad del lenguaje.

## Limitaciones y advertencias

- Calidad degradada: la perplejidad final de 709,91 indica generacion de texto muy por debajo del modelo base; no debe usarse en produccion.
- Entrenamiento limitado: solo 392 pasos sobre WikiText-2, sin datos de instruccion, RLHF ni DPO; el tag `conversational` no refleja un ajuste conversacional real.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto: no se documenta la longitud de contexto soportada; el entrenamiento se hizo con `seq_len=512` y el operador LSH puede degradar la calidad en secuencias largas.
- Dependencia de NeuralOps: requiere el paquete `neuralops` y el adaptador `QwenAttentionAdapter` para cargar correctamente; no es un checkpoint estandar de `transformers` sin cirugia previa.
- Riesgo de alucinacion: no evaluado, pero previsiblemente alto dado el nivel de perplejidad.
- Sesgos: no documentados; el unico dataset de ajuste es WikiText-2 (texto enciclopedico en ingles).
- Licencia MIT permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0) que conviene revisar.
- Resultados de benchmarks no verificados (`verified: false` en el model-index).
- Repositorio con 0 likes y 64 descargas: no hay validacion comunitaria ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-lsh-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
