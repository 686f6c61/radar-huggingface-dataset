# Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Hooshaai) ha sustituido quirúrgicamente los bloques de atencion del decodificador por un operador denominado `primal_attention`, perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El objetivo no es ofrecer un modelo de produccion, sino servir de banco de pruebas reproducible para tecnicas de atencion subcuadratica: la atencion de Primal Attention se formula como un operador neuronal basado en SVD asimetrica de kernel en representacion primal.

El checkpoint se ha recuperado mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 139,84 tras la cirugia y alcanzando 26,12 tras 414 pasos de optimizacion (180,1 s de entrenamiento). Solo se publican los pesos de atencion (`attention_weights.safetensors`, 123,89 MB); el resto del modelo debe cargarse desde el Qwen2.5-0.5B original y parchearse con el adaptador `QwenAttentionAdapter`.

Su relevancia es metodologica: documenta de forma detallada la topologia de sustitucion (`hybrid_3_1`), la telemetria de entrenamiento y el contrato de adaptacion, lo que permite a investigadores reproducir y comparar operadores de atencion alternativos sobre una base pequena y asequible en una unica GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B, con 18 de 24 capas sustituidas por `primal_attention` (patron `hybrid_3_1`) y 6 capas con atencion cuadratica original en los indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | Aproximadamente 0,5 mil millones (heredados de Qwen2.5-0.5B; no se declara un recuento exacto tras la cirugia) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (123,89 MB) mas `config.json`, `tokenizer.json` y `training_metrics.json`; requiere cargar la base Qwen2.5-0.5B y aplicar la cirugia |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer causal con 24 capas, `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA) y `head_dim=64`. Sobre esa base se aplica una sustitucion quirurgica con patron `hybrid_3_1`: 18 capas se reemplazan por `primal_attention` y se conservan 6 capas de atencion cuadratica como anclas en los indices [3, 7, 11, 15, 19, 23]. El adaptador `QwenAttentionAdapter` gestiona las proyecciones de Qwen2 y aplica una expansion automatica de cabezas KV de 7x cuando es necesario, respetando el contrato de proyeccion unica de salida (`o_proj`). Primal Attention soporta atencion causal, bidireccional y cruzada, pero no soporta GQA nativo ni RoPE nativo segun la tabla de capacidades del modulo.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2. La etapa 0 (post-cirugia, sin ajuste) parte de una perplejidad causal de 139,84. La etapa 1 (alineamiento con backbone congelado) ejecuta 126 pasos en 54,5 s con `lm_head` omitido y perdida MSE y coseno por capa (peso 0,25). La etapa 2 (destilacion de representaciones multicapa) ejecuta 288 pasos en 125,4 s con MSE y coseno por capa (peso 0,50). En total, 414 pasos y 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando 26,12 de perplejidad final (delta de -113,71). El pico de VRAM fue de 15.638 MB en autocast FP16 con parametros maestros en FP32. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada de Qwen2.5-0.5B.
- El modulo `primal_attention` soporta atencion causal, bidireccional y cruzada a nivel de operador.
- No soporta GQA nativo en el operador (se compensa con expansion 7x en el adaptador) ni RoPE nativo.
- Capacidad conversacional declarada por el pipeline (`text-generation`, `conversational`), aunque el ajuste se ha realizado exclusivamente sobre WikiText-2.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite comparar `primal_attention` frente a atencion cuadratica estandar en un mismo backbone, gracias a la topologia `hybrid_3_1` con capas ancla que aislan el efecto del operador.
- Reproduccion de experimentos de destilacion: la telemetria publicada (perplejidad pre y post KD, pasos, tiempos, VRAM) permite validar pipelines de knowledge distillation capa a capa con MSE y coseno.
- Banco de pruebas de adaptadores de atencion: el contrato `QwenAttentionAdapter` y la expansion 7x de cabezas KV sirven como referencia para implementar adaptadores de otros operadores en modelos Qwen2.
- Evaluacion de perplejidad en lenguaje: con 26,12 de PPL en WikiText-2 validation, es util como linea base para medir el coste de recuperacion de operadores alternativos frente al modelo original.
- Docencia y formacion: el modelo es lo bastante pequeno para ejecutarse en una GPU de consumo y mostrar de forma practica el efecto de sustituir atencion cuadratica por un operador SVD asimetrico.
- Prototipado de modelos ligeros en ingles: al derivar de Qwen2.5-0.5B, puede emplearse como punto de partida para experimentos de generacion de texto en entornos con recursos limitados, siempre que se asuma la perdida de calidad respecto a la base.

## Benchmarks y rendimiento

| Modelo | Dataset / metrica | Valor |
|---|---|---|
| qwen-2.5-0.5b-primal-attention-wikitext2 | WikiText-2 validation, perplejidad | 26,12 (no verificado) |
| qwen-2.5-0.5b-primal-attention-wikitext2 (Stage 0, post-cirugia) | WikiText-2 validation, perplejidad | 139,84 |
| Qwen/Qwen2.5-0.5B (base) | WikiText-2 validation, perplejidad | No disponible en la informacion proporcionada |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. El unico resultado declarado por el autor es la perplejidad en WikiText-2 validation, marcada como no verificada en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano (aproximadamente 0,5 mil millones de parametros) cabria esperar del orden de 1-2 GB en FP16, pero no se documenta.
- VRAM de entrenamiento documentada: pico de 15.638 MB en FP16 autocast con parametros maestros en FP32 durante la destilacion.
- GPU recomendadas: no se especifican; el entrenamiento documentado cabe en una GPU de 16 GB o superior (por ejemplo, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, por tamano del modelo, aunque no se confirma con mediciones publicadas.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o mediante `transformers` (`AutoModelForCausalLM`) mas `apply_qwen_attention_surgery` y carga de `attention_weights.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-primal-attention-wikitext2 | ~0,5B | No disponible | PPL 26,12 en WikiText-2 validation | MIT | Hugging Face (pesos de atencion) |
| Qwen/Qwen2.5-0.5B | ~0,5B | No disponible en esta ficha | No disponible en la informacion proporcionada | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de atencion subcuadratica (por ejemplo, variantes lineales o de estado espacial) sobre el mismo backbone.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el ajuste se limita a WikiText-2 y no se ha validado en tareas conversacionales, de codigo o de razonamiento, pese a la etiqueta `conversational`.
- Perdida de calidad respecto a la base: la perplejidad de 26,12 en WikiText-2 no viene acompanada de la perplejidad del Qwen2.5-0.5B original en la informacion disponible, por lo que no puede cuantificarse la degradacion.
- Solo ingles: el campo `language` declara unicamente `en`.
- Riesgo de alucinacion: no evaluado; al ser un modelo pequeno (0,5B) y destilado sobre un corpus enciclopedico, es esperable una tendencia alta a generar contenido incorrecto, pero no hay mediciones publicadas.
- Sesgos: no documentados por el autor.
- Dependencia de la base: los pesos publicados son solo de atencion; es obligatorio cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugia con el adaptador, lo que introduce dependencia de la version de `transformers` y del codigo de NeuralOps.
- Restricciones de licencia: MIT, por lo que el uso comercial esta permitido segun la licencia declarada, aunque el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse.
- Perplejidad no verificada: el resultado de 26,12 esta marcado como `verified: false` en el model-index.
- Soporte limitado del operador: `primal_attention` no soporta GQA ni RoPE nativos, lo que puede afectar a la eficiencia y a la fidelidad posicional en contextos largos.
- Contexto de entrenamiento corto (`seq_len=512`): no hay evidencia de generalizacion a ventanas mas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
