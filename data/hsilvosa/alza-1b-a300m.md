# hsilvosa/Alza-1B-A300M

## Resumen

Alza-1B-A300M es un modelo de lenguaje base de tipo Mixture-of-Experts (MoE) de grano fino, orientado prioritariamente al espanol y entrenado desde cero por el autor hsilvosa. Cuenta con 996,13 millones de parametros totales en el backbone y 269,47 millones activos por token, con una longitud de contexto de 2048 tokens. Emplea una arquitectura de 24 capas (2 densas y 22 MoE) con atencion GQA con puerta (gated attention) y QK-Norm, codificacion posicional hibrida RoPE/NoPE en proporcion 3:1 y normalizacion RMSNorm centrada en cero.

El modelo se entreno sobre 13,50 mil millones de tokens con un tokenizador SuperBPE propio de 32.768 tokens disenado especificamente para espanol, dentro de un presupuesto aproximado de 50 euros en una unica GPU NVIDIA H100 Spot. Su relevancia radica en ser un ejemplo reproducible de entrenamiento MoE desde cero con licencia Apache-2.0, sin datos derivados de Llama, y con codigo de arquitectura y pipeline de entrenamiento publicados. Es un modelo de completado base, no un asistente instruccional; para conversacion en espanol existe una variante Chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE de grano fino (24 capas: 2 densas + 22 MoE) |
| Parametros totales | 996.134.912 (996,13 M) |
| Parametros activos | 269.471.744 (269,47 M) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,99 GB en BF16) |

## Arquitectura y entrenamiento

La arquitectura sigue un diseno MoE de grano fino con dos capas densas de calentamiento (L0-L1, SwiGLU con `intermediate_size_dense = 2816`) seguidas de 22 capas MoE (L2-L23). Cada capa MoE contiene 32 expertos SwiGLU enrutados (`d_ff = 384`, top-4) mas un experto compartido siempre activo (`d_ff = 384`), lo que da un total de 704 expertos enrutados sin ninguno muerto. El enrutamiento usa gating sigmoide en FP32 con `expert_bias` dinamico sin perdida auxiliar, centrado en media cero, y `router_z_loss` L2 centrada en cero. La atencion es GQA con puerta (16 cabezas Q / 4 cabezas KV, `head_dim = 64`) con QK-Norm. La codificacion posicional es RoPE/NoPE hibrida 3:1 (`rope_theta = 1.000.000`, NoPE en capas 3, 7, 11, 15, 19 y 23). Usa Zero-Centered RMSNorm y escalado de profundidad CompleteP con factor 0,5. Los embeddings de entrada y la cabeza LM estan atados (32.768 x 1.024 = 33,55 M de parametros).

El entrenamiento se realizo desde cero sobre 13,50 mil millones de tokens (15,05 B empaquetados en 152 shards `uint16`, 28,0 GiB) con el optimizador Muon. Las fuentes de datos incluyen FineWeb2-HQ, fineweb-edu, Spanish-PD-Books, finepdfs-edu, finemath y starcoderdata. Se incluyo una cabeza MTP (Multi-Token Prediction) de profundidad 1 (`t+2`, 14,42 M de parametros) que se elimina en la exportacion a Hugging Face. El tokenizador SuperBPE propio de 32.768 tokens se entreno en dos fases: BPE con limites de palabra y digitos aislados, y una segunda fase que elimina fronteras de espacios para aprender expresiones multi-palabra en espanol. Los IDs 0..10 estan reservados para tokens atomicos de ChatML, etiquetas think y llamadas a herramientas. La fertilidad en espanol general es de 1,026 tokens/palabra con compresion de 7,18 bytes/token.

## Capacidades

- Generacion de texto autoregresiva en espanol e ingles (modelo base de completado, no instruccional).
- Razonamiento y matematicas basicas, favorecidas por el tokenizador que aisla digitos individualmente.
- Generacion de codigo, con datos de starcoderdata en el entrenamiento.
- Inspeccion de enrutamiento MoE por token mediante `output_router_logits=True` (indices, pesos y logits de los 4 expertos activos de 32 en las 22 capas MoE).
- Soporte de tokens especiales atomicos para ChatML, etiquetas think y llamadas a herramientas (IDs reservados 0..10).
- Capacidad multilingue limitada a espanol e ingles.
- No dispone de vision, audio ni modo de razonamiento activado por defecto en esta variante base.

## Casos de uso

- Investigacion sobre arquitecturas MoE de grano fino: permite reproducir y analizar el enrutamiento de expertos por token con `output_router_logits=True`, util para estudiar equilibrio de carga y especializacion de expertos en un modelo entrenado desde cero con presupuesto reducido.
- Generacion de texto en espanol con eficiencia de tokens: su tokenizador SuperBPE (fertilidad 1,026 en espanol general, 6,68 bytes/token en texto legal) reduce el numero de tokens necesarios frente a tokenizadores multilingues grandes, lo que abarata la inferencia en tareas de completado de documentos legales o administrativos.
- Punto de partida para fine-tuning en dominio: al ser un modelo base Apache-2.0 de 996 M de parametros totales y 269 M activos, es viable ajustarlo con SFT para tareas especificas de espanol (clasificacion, extraccion, resumen) en una sola GPU consumer.
- Prototipado de pipelines de completado de codigo: los datos de starcoderdata y el aislamiento de digitos facilitan experimentos de autocompletado y generacion de fragmentos Python, aunque la fertilidad en codigo (3,846 tokens/palabra) limita su eficiencia frente a modelos especializados.
- Educacion e investigacion academica: al publicarse codigo de arquitectura, tokenizador y pipeline de entrenamiento con licencia Apache-2.0 y sin datos derivados de Llama, sirve como referencia docente para estudiar MoE, RoPE/NoPE hibrido y tecnicas de balanceo sin perdida auxiliar.
- Evaluacion comparativa de tecnicas de entrenamiento: incorpora Muon, CompleteP, Zero-Centered RMSNorm, Gated Attention y MTP, lo que permite aislar el efecto de cada tecnica en un modelo de escala 1B entrenado con 13,5 B de tokens.
- Despliegue en entornos con recursos limitados: con 269 M de parametros activos por token, la inferencia es mas ligera que la de un modelo denso de 1B equivalente, adecuado para servicios de completado de baja latencia en espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion proporcionados son de validacion held-out en el checkpoint final (paso 25.749):

| Metrica | Valor |
|---|---|
| val_ce | 2,7394 nats |
| val_bpb | 0,6814 bits/byte |
| val_ppl | 15,48 |
| Expertos muertos | 0 de 704 |

| Dominio de evaluacion (tokenizador) | Fertilidad (tokens/palabra) | Compresion (bytes/token) |
|---|---:|---:|
| Espanol general | 1,026 | 7,18 |
| Espanol legal/administrativo (BOE) | 1,120 | 6,68 |
| Ingles STEM | 2,429 | 3,73 |
| Codigo Python | 3,846 | 1,94 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB para los pesos (1,99 GB) mas overhead de activaciones y cache KV; en la practica cabe en GPUs con 4-8 GB.
- GPU recomendadas: el modelo se entreno en una NVIDIA H100 Spot; para inferencia basta una GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM en BF16 o menos en cuantizacion de 8/4 bits (no se publican pesos cuantizados oficiales).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (codigo `configuration_alza.py` y `modeling_alza.py` incluidos); no se mencionan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura MoE personalizada es probable que requieran portar el codigo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Alza-1B-A300M | 996 M / 269 M | 2048 | Apache-2.0 | MoE de grano fino, espanol-first, entrenado desde cero |
| SmolLM3 (referencia de diseno) | no disponible en la informacion | no disponible | no disponible | Inspira el RoPE/NoPE hibrido 3:1 |
| DeepSeek-V3 (referencia de diseno) | no disponible en la informacion | no disponible | no disponible | Inspira el MoE de grano fino con capas densas de calentamiento |
| Qwen3.5 (referencia de diseno) | no disponible en la informacion | no disponible | no disponible | Inspira la Zero-Centered RMSNorm |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base de completado: no sigue instrucciones ni mantiene conversacion; para chat en espanol debe usarse la variante `hsilvosa/Alza-1B-A300M-Chat`.
- Longitud de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion inherente a un modelo entrenado con solo 13,5 B de tokens (50,1x parametros activos), por debajo de las ratios habituales de modelos de escala similar.
- Cobertura multilingue restringida a espanol e ingles; rendimiento en otros idiomas no disponible.
- Tokenizador especializado en espanol con baja eficiencia en codigo (3,846 tokens/palabra) e ingles STEM (2,429 tokens/palabra).
- Requiere `trust_remote_code=True` por usar arquitectura MoE personalizada (`alza_moe`), lo que implica ejecutar codigo del autor.
- Licencia Apache-2.0 permite uso comercial, pero no se han publicado evaluaciones de seguridad, sesgos ni alineacion para esta variante base.
- El checkpoint se publico sin la cabeza MTP de entrenamiento, por lo que no se puede usar decodificacion especulativa con esa cabeza sin reentrenarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/Alza-1B-A300M
- Variante Chat: https://huggingface.co/hsilvosa/Alza-1B-A300M-Chat
- DeepSeek-V3 (referencia MoE de grano fino): https://arxiv.org/abs/2412.19437
- Auxiliary-Loss-Free Load Balancing: https://arxiv.org/abs/2408.15664
- Gated Attention con QK-Norm: https://arxiv.org/abs/2505.06708
- CompleteP depth scaling: https://arxiv.org/abs/2505.01618
- Multi-Token Prediction: https://arxiv.org/abs/2404.19737
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Spanish-PD-Books: https://huggingface.co/datasets/PleIAs/Spanish-PD-Books
- Dataset finepdfs-edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset starcoderdata: https://huggingface.co/datasets/bigcode/starcoderdata
