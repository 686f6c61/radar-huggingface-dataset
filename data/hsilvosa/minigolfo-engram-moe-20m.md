# hsilvosa/minigolfo-engram-moe-20m

## Resumen

minigolfo-engram-moe-20m es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero por el autor hsilvosa dentro del marco experimental "parametro-golfo", un conjunto de reglas que limita el presupuesto de computo a 3 × 10^17 FLOPs. El modelo combina 334 millones de parametros totales con solo 19,9 millones activos por token gracias a un diseno MoE-48 con top-2, lo que permite inferencia muy barata pese al tamano del checkpoint.

Su rasgo distintivo es la inclusion de una memoria lexica causal multi-profundidad basada en DeepSeek Engram y PLE aplicada en las capas 1, 5 y 9 y en la posicion de pre-cabeza, orientada a memorizar patrones lexicos y de bajo nivel de forma eficiente. Esta disenado especificamente para las lenguas ibericas espanol, catalan, gallego y euskera, un nicho normalmente mal cubierto por los modelos multilinguaje generalistas.

Es relevante ahora porque demuestra que arquitecturas modernas (GQA, RoPE, MoE, Engram/PLE, optimizador NorMuon, Spline-KAN en expertos) pueden entrenarse a escala reducida con un presupuesto de FLOPs muy inferior al habitual, manteniendo metricas de perplejidad competitivas en lenguas minoritarias. Publica cinco checkpoints intermedios autocontenidos y una evaluacion completa en bits por byte sobre los cuatro idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con 12 capas de MoE-48 top-2, GQA 5/1, RoPE + QK-Norm, XSA, head-gate H², ValueRes v0, Canon-A/C (k=4), U-Net skips, ReadoutSkip, Engram/PLE |
| Parametros totales | 334.361.745 |
| Parametros activos | 19.870.254 |
| Longitud de contexto | 1000 tokens (`max_position_embeddings=1000`) |
| Tipos de cuantizacion | No especificados por el autor; los pesos se publican en safetensors, admitiendo cuantizacion posterior a FP16/BF16/INT8/INT4 mediante herramientas estandar |
| Idiomas soportados | Espanol (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo tiene 12 capas con dimension de modelo d=320 y atencion GQA con 5 cabezas de query por 1 de clave/valor (dh=64). Aplica RoPE y QK-Norm, mascara causal intra-documento delimitada por `<eos>`, una rama de atencion XSA, head-gate con proyeccion cuadratica H², ValueRes v0 y mecanismos Canon-A/C con k=4. Incluye conexiones de tipo U-Net skip y ReadoutSkip para mezclar informacion entre capas. Todas las 12 capas son MoE de 48 expertos con top-2, shared=448, expertos de 448 dimensiones y activacion Spline-KAN7. La memoria Engram aparece en las capas [1, 5, 9] y en pre-cabeza con edim=24 y PLE=32, ademas de los modulos lag+lag2+lex_v3+ROSA. La salida es adaptativa con 9 ramas.

El entrenamiento consumio 1.953,4 millones de tokens (19.534 pasos × 100 filas × 1.000 tokens) sobre el dataset rubenfb23/parametro-golfo-train en su version afaac338, con semilla 101 y prefijo secuencial de shards 0..3. El presupuesto estricto de computo es 2,98 × 10^17 FLOPs analiticos (2,959 × 10^17 medidos con FlopCounterMode causal, 6ND = 2,329 × 10^17). El optimizador es NorMuon V4 con lr=0,018 y Cautious Weight Decay 0,02, complementado con AdamW sin decay en tablas y parametros 1D, con schedule WSD 1-sqrt al 40 % y WeightEMA de 0,0025. Se aplica una rampa progresiva de ponderacion por idioma y fuente (0,55/0,45/1,45) normalizada globalmente.

## Capacidades

- Generacion de texto causal en espanol, catalan, gallego y euskera.
- Modelado de lenguaje en las cuatro lenguas mencionadas, optimizado para bits-per-byte en evaluacion comparativa.
- Memoria lexica y de superficie mediante el modulo Engram y PLE, disenada para capturar patrones de bajo nivel.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta comportamiento de agente ni razonamiento multi-pasos.
- No se documenta modo "thinking" ni etiquetas think.
- No se documenta vision, audio ni modalidades adicionales distintas del texto.

## Casos de uso

- Investigacion academica sobre arquitecturas MoE a pequena escala: el modelo es un caso reproducible (codigo, dataset, checkpoints y curvas de perplejidad publicados) para estudiar el efecto de moe top-2, Engram y PLE en regimen << 10^18 FLOPs.
- Modelado de lengua de bajo recurso iberico: sirve como base para evaluar perplejidad y bits-per-byte en catalan, gallego y euskera donde los modelos generalistas suelen tener cobertura pobre.
- Prototipado de sistemas de generacion sobre hardware modesto: con 19,9 M de parametros activos cada paso solo requiere cargar una fraccion del checkpoint, lo que permite ejecutar el modelo en GPUs de consumidor con VRAM limitada o en CPU con cuantizacion.
- Comparativa controlada de tecnicas de entrenamiento: el modelo es un punto de referencia reproducible para medir el impacto de NorMuon V4, Spline-KAN en expertos, XSA y canonizaciones frente a un baseline equivalente.
- Investigacion en memoria lexica: al combinar Engram en capas 1, 5 y 9 y pre-cabeza, permite trazar el efecto de la memoria lexica a distintas profundidades mediante ablaciones.
- Preentrenamiento base para downstream en lenguas minoritarias: puede usarse como punto de partida para fine-tuning de tareas especificas en es/ca/gl/eu cuando no se requiere un modelo de gran tamano.

## Benchmarks y rendimiento

El autor no publica MMLU, HumanEval ni GSM8K. La unica evaluacion reportada es `spanislm_bpb_heldout` v1.2 con `lm_eval` 0.4.13, ejecutada en FP32 y usando `prefix_token_id=1`.

| Corte | Tokens | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 195,3 M | 0,9975 | 1,1096 | 1,1634 | 1,2685 | 1,1073 |
| `ck_025` | 488,4 M | 0,9317 | 1,0290 | 1,0834 | 1,1745 | 1,0301 |
| `ck_050` | 976,7 M | 0,9015 | 0,9899 | 1,0447 | 1,1300 | 0,9935 |
| `ck_075` | 1465,1 M | 0,8786 | 0,9594 | 1,0128 | 1,0948 | 0,9648 |
| `ck_100` | 1953,4 M | 0,8602 | 0,9359 | 0,9905 | 1,0684 | 0,9430 |

No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: los 334,4 M de parametros totales ocupan aproximadamente 0,67 GB de pesos, mas overhead de activaciones y cache KV dado el contexto maximo de 1000 tokens.
- Con cuantizacion INT8 el checkpoint se reduce a ~0,34 GB; con INT4 a ~0,17 GB, valores manejables por cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para FP16 es suficiente. RTX 3060, RTX 4070, RTX 4090, A100 y H100 son todas sobredimensionadas para inferencia; tambien cabe en CPU con llama.cpp u Ollama tras conversion a GGUF.
- El repositorio ocupa 3,3 GB porque contiene cinco checkpoints intermedios ck_010..ck_100; para inferencia solo es necesario descargar uno de ellos.
- Opciones de despliegue: el modelo usa codigo remoto (`trust_remote_code=True`, `configuration_v8.py`, `modeling_v8.py`) y requiere `transformers>=4.57,<5`. No se confirma el soporte directo en vLLM, TGI u Ollama; para llama.cpp u Ollama seria necesario exportar a GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas oficiales frente a modelos comparables en la informacion disponible. Como referencias de categoria (pequenos modelos multilingual y MoE con codigo abierto) se pueden citar:

| Modelo | Parametros totales / activos | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| minigolfo-engram-moe-20m | 334,4 M / 19,9 M | 1000 tokens | es, ca, gl, eu | Apache 2.0 |
| Qwen1.5-MoE-A2.7B | ~14,3 B / ~2,7 B | 32 k tokens | multilingue amplio | Apache 2.0 |
| OLMoE-1B-7B | ~6,9 B / ~1,3 B | 4096 tokens | ingles principal | Apache 2.0 |
| BERTIN-GPT-J-6B | 6 B densos | 2048 tokens | es | Apache 2.0 |

Las filas de referencia anteriores no son datos publicados para este modelo y solo se indican como marco de comparacion; la informacion proporcionada no incluye benchmark cruzado contra ellos.

## Limitaciones y advertencias

- Contexto muy corto (1000 tokens): no es adecuado para tareas que requieran ventanas largas, resumenes extensos o conversaciones multi-turno largas.
- Modelo entrenado con 1,95 mil millones de tokens y 19,9 M de parametros activos: la capacidad de razonamiento y conocimiento factual es muy limitada; no debe usarse como modelo generalista de produccion.
- No se documenta alineacion (RLHF, DPO, instrucciones): el modelo es un preentrenamiento base, sin garantia de seguir instrucciones de forma fiable.
- Riesgo de alucinacion y de generacion de texto incoherente en prompts largos o fuera de las cuatro lenguas entrenadas.
- Sesgos posibles derivados del dataset `rubenfb23/parametro-golfo-train` cuya composicion no se detalla.
- Requiere ejecucion de codigo remoto (`trust_remote_code=True`) y version concreta de transformers, lo que implica una superficie adicional de mantenimiento y revision de seguridad.
- El repositorio contiene cinco checkpoints de ~600 MB cada uno; descargar el repo completo consume 3,3 GB.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia y los terminos del dataset de entrenamiento antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/minigolfo-engram-moe-20m
- Repositorio del autor (parametro-golfo): https://github.com/hsilvosa/parametro-golfo
- Commit de referencia del codigo de entrenamiento: https://github.com/hsilvosa/parametro-golfo/commit/760679bafc0845e3ec611d001283cc74b8079c4a
- Organizacion original de reglas Minigolfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train (revision afaac338583a34e7437504a26f2bfb12f7424285)
- Tokenizador oficial: spanislm-16k-baseline (no se proporciona URL directa en la informacion disponible)
