# hsilvosa/Alza-1B-A300M

## Resumen

Alza-1B-A300M es un modelo de lenguaje base de tipo Mixture-of-Experts (MoE) de grano fino, desarrollado por hsilvosa y entrenado desde cero con enfoque "Spanish-first". Cuenta con 996,13 millones de parámetros totales en el backbone y 269,47 millones activos por token, y se ha entrenado sobre 13,50B tokens (50,1 veces los parámetros activos) con un presupuesto aproximado de 50 euros en una única GPU NVIDIA H100 Spot.

El modelo emplea un tokenizador SuperBPE propio de 32.768 tokens disenado especificamente para espanol, con un diseno de 24 capas que combina 2 capas densas iniciales con 22 capas MoE de grano fino (32 expertos enrutados, top-4, mas 1 experto compartido siempre activo). Su relevancia radica en que demuestra que es posible entrenar un modelo MoE competitivo para espanol con recursos muy limitados, publicando pesos, tokenizador, codigo de arquitectura y pipeline de entrenamiento bajo licencia Apache-2.0 y sin datos derivados de Llama.

Se distribuye como modelo de completado base (no de instrucciones); para conversacion se recomienda la variante Alza-1B-A300M-Chat del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino (fine-grained MoE): 2 capas densas + 22 capas MoE, Gated GQA con QK-Norm, RoPE/NoPE hibrido 3:1 |
| Parametros totales | 996.134.912 (996,13M) en inferencia; incluye cabeza MTP solo de entrenamiento de +14,42M retirada en la exportacion |
| Parametros activos | 269.471.744 (269,47M) por token |
| Longitud de contexto | 2.048 tokens (max_position_embeddings) |
| Tipos de cuantizacion | No se documentan formatos de cuantizacion (pesos publicados en BF16 safetensors) |
| Idiomas soportados | Espanol (principal), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 1,99 GB) con codigo propio configuration_alza.py y modeling_alza.py |

Otros detalles de configuracion: hidden size de 1.024; 16 cabezas Q y 4 cabezas KV con head_dim 64; FFN denso SwiGLU con intermediate_size 2.816; expertos MoE de d_ff 384; embeddings atados de entrada y LM head (32.768 x 1.024 = 33,55M); ventana de contexto de 2.048 tokens.

## Arquitectura y entrenamiento

La arquitectura sigue resultados abiertos recientes: expertos de grano fino con dos capas densas de calentamiento (estilo DeepSeekMoE / DeepSeek-V3, arXiv:2412.19437), enrutamiento con gating sigmoid en FP32 y sesgo dinamico de expertos sin perdida auxiliar (Auxiliary-Loss-Free, arXiv:2408.15664), atencion con puerta y QK-Norm (arXiv:2505.06708), codificacion posicional hibrida RoPE/NoPE en proporcion 3:1 (NoPE en las capas 3, 7, 11, 15, 19 y 23; rope_theta = 1.000.000), Zero-Centered RMSNorm con escalado de profundidad CompleteP (factor 0,5), y una cabeza de Multi-Token Prediction de profundidad 1 solo durante el entrenamiento. El modelo enrutador activa 4 de 32 expertos por token en las 22 capas MoE, con un experto compartido siempre activo.

El entrenamiento se realizo sobre 13,50B tokens empaquetados (50,1x los parametros activos) a partir de seis datasets: epfml/FineWeb2-HQ, HuggingFaceFW/fineweb-edu, PleIAs/Spanish-PD-Books, HuggingFaceFW/finepdfs-edu, HuggingFaceTB/finemath y bigcode/starcoderdata. Se uso el optimizador Muon y un tokenizador SuperBPE propio de dos fases y 32.768 tokens: la fase 1 aplica BPE con digitos aislados (los numeros se dividen en digitos individuales para aritmetica), y la fase 2 elimina los limites de pre-tokenizacion de espacios para aprender expresiones multipalabra en espanol. Los IDs 0..10 estan reservados para tokens atomicos de ChatML, razonamiento y llamadas a herramientas. La fertlidad del tokenizador en espanol general es de 1,026 tokens/palabra (7,18 bytes/token), frente a 2,429 en STEM en ingles y 3,846 en codigo Python.

En el paso 25.749 (checkpoint final) se reporta val_ce = 2,7394 nats, val_bpb = 0,6814 bits/byte y val_ppl = 15,48, con 0 expertos muertos de los 704 expertos enrutados.

## Capacidades

- Generacion de texto en espanol e ingles como modelo de completado base (no sigue instrucciones).
- Razonamiento basico y modelado de secuencias de contexto (2.048 tokens).
- Capacidad de codigo y matematicas presente en el corpus (bigcode/starcoderdata, finemath), aunque limitada por el tamano y la distribucion de datos.
- Inspeccion de enrutamiento MoE por token mediante `output_router_logits=True` (indices y pesos top-4 por capa).
- Tokenizador con digitos aislados para manejo de aritmetica numerica.
- Tokens atomicos reservados (IDs 0..10) para formatos de chat, razonamiento y llamadas a herramientas, si bien el modelo base no ha sido instruido para usarlos de forma fiable.
- Soporte multi-turno y de agentes: no garantizado en este checkpoint base; segun la model card corresponde a la variante Chat.

## Casos de uso

- Fine-tuning sobre dominio espanol: el modelo base puede adaptarse con SFT/LoRA para clasificacion, resumen o generacion especializada en textos legales o administrativos, aprovechando su baja fertlidad en espanol (1,120 tokens/palabra en corpus BOE).
- Investigacion de arquitecturas MoE: es un caso de estudio reproducible por su codigo, pipeline, tokenizador y pesos abiertos, util para analizar enrutamiento, expertos muertos y estrategias de balanceo sin perdida auxiliar.
- Generacion de texto en entornos con pocos recursos: con 269M parametros activos y 2,0 GB en BF16, puede ejecutarse en GPUs de consumo, lo que lo hace viable para prototipado de aplicaciones de autocompletado en espanol.
- Educacion e investigacion academica: el coste de entrenamiento reportado (~50 EUR en H100 Spot) y los dataset publicos permiten replicar experimentos con presupuesto minimo.
- Experimentos de tokenizacion SuperBPE: util para medir el impacto de vocabularios especificos de dominio en la compresion y en el rendimiento downstream.
- Base para la variante Chat: el autor recomienda usar Alza-1B-A300M-Chat para atencion conversacional, Q&A y rechazos calibrados; el base sirve como comparativa de referencia sin SFT.
- Evaluacion de eficiencia MoE: su arquitectura con 4 de 32 expertos activos y un experto compartido permite medir latencia, throughput y acierto de enrutamiento en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de perdida en validacion del checkpoint final:

| Metrica (validacion) | Valor |
|---|---|
| val_ce | 2,7394 nats |
| val_bpb | 0,6814 bits/byte |
| val_ppl | 15,48 |
| Expertos muertos | 0 de 704 enrutados |

Ademas, la model card incluye la fertlidad y compresion del tokenizador por dominio (espanol general: 1,026 tokens/palabra, 7,18 bytes/token; BOE: 1,120, 6,68; STEM en ingles: 2,429, 3,73; Python: 3,846, 1,94).

## Requisitos de hardware

- VRAM estimada: ~2 GB en BF16 para los pesos (1,99 GB safetensors), mas memoria del KV-cache y activaciones; en cuantizacion a 8 bits o 4 bits el peso efectivo puede reducirse a la mitad o menos, aunque no se documentan formatos de cuantizacion.
- GPU recomendadas: entrenamiento reportado en una NVIDIA H100 Spot; inferencia viable en RTX 3090, RTX 4090, L4 o incluso GPUs de 8 GB en BF16/FP16 con margen, y en GPUs de 4-6 GB si se cuantiza.
- Cabe en GPU de consumo: si, con 2 GB de pesos BF16 y contexto de 2.048 tokens es apto para tarjetas consumer de 6-8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan integraciones en vLLM, llama.cpp, Ollama o TGI, y al usar codigo personalizado (`alza_moe`) la compatibilidad con esos motores no esta confirmada.
- Latencia y throughput: no se reportan datos. Los 269M parametros activos por token sugieren coste computacional equivalente a un modelo denso de ~0,3B en inferencia, pero sin mediciones publicadas no se puede garantizar una cifra concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alza-1B-A300M | 996M totales / 269M activos | 2.048 | Apache-2.0 | Hugging Face |
| Alza-1B-A300M-Chat | 996M totales / 269M activos | 2.048 | Apache-2.0 | Hugging Face |
| Alternativas comparables de espanol de ~1B | no disponible en la informacion | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de tamano o tarea equivalentes; la comparativa cuantitativa queda pendiente de evaluaciones independientes.

## Limitaciones y advertencias

- Es un modelo de completado base, no un asistente instruido: puede no responder correctamente a preguntas, seguir instrucciones ni mantener formatos de chat sin fine-tuning adicional.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Alucinacion probable por el tamano (269M activos) y el volumen de entrenamiento (13,50B tokens), especialmente en temas de baja frecuencia.
- Sesgos del corpus web y de libros: los dataset utilizados (FineWeb2-HQ, fineweb-edu, Spanish-PD-Books, etc.) pueden introducir sesgos socioculturales y de dominios sobre-representados.
- Cobertura lingüistica limitada: el tokenizador esta optimizado para espanol (fertlidad 1,026); en ingles STEM y Python la fertlidad es notablemente peor (2,429 y 3,846), por lo que el rendimiento fuera de espanol puede estar penalizado.
- Rendimiento MoE sin validar en produccion: no se reportan latencia, throughput ni pruebas de enrutamiento en entornos reales; el uso de codigo personalizado requiere `trust_remote_code=True` y descarga de ejecucion remota de Python.
- Licencia permisiva: Apache-2.0 permite uso comercial y modificacion con atribucion; no se identifican restricciones documentadas adicionales, pero conviene revisar los terminos de los dataset originales si se redistribuyen derivados.
- No se documenta ninguna cuantizacion oficial; las cuantizaciones GGUF/puntuadas deberan generarse externamente y validar su calidad.

## Enlaces

- Hugging Face (base): https://huggingface.co/hsilvosa/Alza-1B-A300M
- Hugging Face (Chat): https://huggingface.co/hsilvosa/Alza-1B-A300M-Chat
- Write-up del proyecto: https://hsilvosa.com/projects/alza-1b-a300m/
- Papers de referencia citados en la model card: arXiv:2412.19437 (DeepSeek-V3), arXiv:2408.15664 (Auxiliary-Loss-Free), arXiv:2505.06708 (Gated Attention), arXiv:2505.01618 (CompleteP), arXiv:2404.19737 (Multi-Token Prediction), arXiv:2502.16982
- Datasets: https://huggingface.co/datasets/epfml/FineWeb2-HQ, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/PleIAs/Spanish-PD-Books, https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/bigcode/starcoderdata
