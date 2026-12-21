# Hooshaai/qwen-2.5-0.5b-spectron-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-spectron-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que los bloques de atencion del decodificador han sido sustituidos quirurgicamente por el operador `SpectronAttention` del registro `ATTENTION_REGISTRY` de la libreria NeuralOps. El autor es Hooshaai (Mohammad Taha Majlesi) y el modelo se distribuye bajo licencia MIT. El objetivo no es tanto ofrecer un asistente conversacional de proposito general como validar una arquitectura de atencion subcuadratica (low-rank + sparse, sensible a activaciones) sobre un backbone pequeno y conocido.

La sustitucion sigue el patron `hybrid_3_1`: 18 de las 24 capas del transformer usan atencion Spectron y 6 capas conservan atencion cuadratica completa como anclas en los indices `[3, 7, 11, 15, 19, 23]`. El adaptador `QwenAttentionAdapter` mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansion automatica 7x de las cabezas KV y un contrato de `o_proj` unico.

Tras la cirugia, el modelo se recupera mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), pasando de una perplejidad causal de 428089.31 en zero-shot a 192.50 en validacion. Es relevante ahora porque documenta de forma reproducible el coste de recuperacion (258 pasos, 180.6 s) de un cambio arquitectonico agresivo en atencion, un dato util para quien investiga atencion eficiente y destilacion de representaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida: 18/24 capas `SpectronAttention` + 6/24 capas de atencion cuadratica completa |
| Parametros totales | 0.5B (heredados de Qwen2.5-0.5B; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `seq_len=512`; la ventana nativa de Qwen2.5-0.5B no se declara en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, entrenamiento en FP16 con master FP32) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (64.25 MB), `config.json`, `tokenizer.json`; requiere cargar el backbone `Qwen/Qwen2.5-0.5B` y aplicar la cirugia |

## Arquitectura y entrenamiento

El backbone es `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (GQA), con `head_dim=64`. Sobre esa base se aplica una cirugia de atencion: 18 capas se sustituyen por `SpectronAttention`, un operador de atencion de bajo rango mas dispersa y sensible a activaciones, mientras que las capas `[3, 7, 11, 15, 19, 23]` se mantienen con atencion cuadratica completa para actuar como anclas. El modulo declara soporte de causalidad, bidireccionalidad, cross-attention y GQA nativo, y se marca como operador de atencion personalizado (`is_custom_attention`). El adaptador `QwenAttentionAdapter` realiza una expansion 7x de las cabezas KV cuando es necesario y respeta el contrato de `o_proj` unico.

El entrenamiento es una destilacion de conocimiento en dos etapas con el backbone congelado en la primera. La etapa 1 (alineamiento con backbone congelado) ejecuta 90 pasos en 54.3 s con `lm_head` puenteado y una perdida de MSE y coseno por capa con peso 0.25. La etapa 2 (destilacion de representaciones multicapa) ejecuta 168 pasos en 125.9 s con peso 0.50. En total, 258 pasos y 180.6 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 17729 MB en autocast FP16 y parametros maestro en FP32. El dataset de entrenamiento y evaluacion es `Salesforce/wikitext`, configuracion `wikitext-2-raw-v1`, split de validacion.

## Capacidades

- Generacion de texto autoregresiva en ingles (causal language modeling).
- Razonamiento y comprension del lenguaje heredados del backbone Qwen2.5-0.5B, aunque degradados por la sustitucion de atencion y la destilacion limitada a WikiText-2.
- Soporte de atencion causal, bidireccional y cross-attention a nivel de modulo `SpectronAttention`.
- Soporte nativo de GQA en el adaptador de atencion.
- Capacidad conversacional declarada por el pipeline `text-generation` y el tag `conversational`, sin garantia de calidad tras el proceso de cirugia.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como banco de pruebas reproducible para medir la degradacion y recuperacion de perplejidad al sustituir atencion cuadratica por un operador low-rank + sparse en un modelo de 0.5B.
- Validacion de pipelines de cirugia de atencion: permite comprobar que `apply_qwen_attention_surgery` con patron `hybrid_3_1` y `QwenAttentionAdapter` produce un modelo cargable y funcional antes de escalar a backbones mayores.
- Experimentos de destilacion de conocimiento por capas: las metricas de las dos etapas (MSE y coseno por capa, con pesos 0.25 y 0.50) sirven de referencia para comparar estrategias de recuperacion tras modificar la arquitectura.
- Evaluacion comparativa de operadores en `ATTENTION_REGISTRY`: al compartir backbone y dataset con otros checkpoints de NeuralOps, permite aislar el efecto de cada operador de atencion sobre WikiText-2.
- Prototipado de inferencia en entornos con recursos limitados: con 0.5B de parametros y pesos de atencion de 64.25 MB, es viable ejecutarlo en GPU consumer para pruebas de generacion de texto en ingles.
- Docencia y divulgacion tecnica: ilustra de forma concreta el coste de reemplazar atencion cuadratica por atencion eficiente y el papel de las capas ancla en un esquema hibrido 3:1.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`):

| Metrica | Valor |
|---|---|
| WikiText-2 Validation Perplexity (post-KD) | 192.50 |
| Pre-KD Causal PPL (Stage 0, zero-shot post-cirugia) | 428089.31 |
| Delta de perplejidad | -427896.81 |
| Pasos totales / tiempo | 258 pasos / 180.6 s |
| Pico de VRAM en entrenamiento | 17729 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1.5 GB en FP16 para el backbone de 0.5B mas los 64.25 MB de pesos de atencion; menos de 1 GB con cuantizacion de 4 bits (no se proporcionan pesos cuantizados en el repo).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado uso 17729 MB de pico, por lo que la fase de destilacion requiere una GPU de gama alta (A100, H100 o similar) o un ajuste de batch y `seq_len`.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que se cargue el backbone y se aplique la cirugia correctamente.
- Opciones de despliegue: la via documentada es `neuralops.hub.load_surgeried_model` o la carga manual con `transformers` + `apply_qwen_attention_surgery` + `load_file`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el operador `SpectronAttention` es personalizado y no forma parte de esas pilas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-spectron-wikitext2` | 0.5B | No disponible | 192.50 (validacion) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (base) | 0.5B | No disponible en la informacion | No disponible | Apache 2.0 (segun el modelo base) | Hugging Face, `transformers` |
| Otros checkpoints de NeuralOps Attention Zoo | 0.5B | No disponible | No disponible | MIT (libreria NeuralOps) | Hugging Face, `neuralops` |

La comparativa con el backbone original no es directa porque la ficha no incluye la perplejidad de `Qwen/Qwen2.5-0.5B` en WikiText-2; el dato de 192.50 solo es interpretable frente al baseline post-cirugia de 428089.31 declarado por el autor.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles y sobre WikiText-2; el dominio y el idioma estan muy acotados.
- La perplejidad de 192.50 es alta en terminos absolutos para un modelo de 0.5B y sugiere una recuperacion parcial tras la cirugia, no una equivalencia con el backbone original.
- El benchmark esta marcado como `verified: false`; los numeros proceden del autor y no han sido replicados de forma independiente.
- Riesgo de alucinacion y de generacion incoherente elevado por el proceso de sustitucion de atencion y la destilacion limitada en pasos (258).
- Requiere cargar el backbone `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de cargar los pesos; no es un checkpoint autonomo en `transformers` sin codigo adicional de NeuralOps.
- No se documenta soporte de tool calling, agentes ni contextos largos; el entrenamiento uso `seq_len=512`.
- La licencia MIT del repositorio no exime de revisar la licencia del modelo base Qwen2.5-0.5B para uso comercial.
- El repo ocupa 0.1 GB y solo contiene pesos de atencion, no el modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-spectron-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
