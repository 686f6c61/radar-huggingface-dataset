# dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FITQ2-5.7bpw

## Resumen

`dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FITQ2-5.7bpw` es una cuantización de 5,7 bits por peso (bpw) del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario `dakeldani` el 29 de diciembre de 2026. La variante «filibustero-cyber-red» es un ajuste fino orientado a ciberseguridad con reducción de rechazos, entrenado sobre el modelo base v2 «abliterated» mediante SFT ligero con regularización KL. El repositorio actual contiene los artefactos FITQ 2.0 (formato propietario de cuantización) de esa variante.

El modelo hereda la arquitectura del base: un MoE híbrido de atención de 40 capas (`Qwen4MoeForConditionalGeneration`) con 30 capas de atención lineal GatedDeltaNet y 10 capas de atención completa QSA, 256 expertos enrutados más un experto compartido, dimensión oculta 2048, vocabulario de 248.320 tokens, torre de visión y capa MTP. El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa entrada de imagen y texto, aunque no se publican detalles de la torre de visión ni de los idiomas soportados.

Su relevancia es doble: por un lado, demuestra una cuantización MoE de 29.242.346.244 parámetros a 5,7 bpw con pérdida de perplejidad de apenas +0,033 % frente al BF16; por otro lado, el modelo está orientado a casos de red team y evaluación de defensas, por lo que su uso legítimo queda restringido a sistemas propios o con autorización explícita, pese a la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration`; MoE híbrido de 40 capas (30 GatedDeltaNet de atención lineal, 10 QSA de atención completa), 256 expertos enrutados + experto compartido, dimensión oculta 2048, vocabulario 248320, torre de visión y capa MTP |
| Parametros totales | 29.242.346.244 (metadatos del Hub); la etiqueta del modelo indica 35B-A3B |
| Parametros activos | no disponible (el nombre del base indica A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 a 5,7 bpw (media 5,70 bpw; 14 shards); cuantización dinámica A8 de activaciones con bloques de 128; el modelo base está en BF16 y existen variantes GGUF y FP8 en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FITQ2-5.7bpw); GGUF y FP8 en repositorios separados; native TP=1, TP=2, TP=4 |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`) es un MoE híbrido con 30 capas de atención lineal GatedDeltaNet y 10 capas de atención completa QSA, 256 expertos enrutados más un experto compartido, dimensión oculta 2048, vocabulario de 248.320 tokens, torre de visión y capa MTP. La arquitectura híbrida alternativa entre atención lineal y atención completa es una optimización de coste para secuencias largas típica de modelos Qwen recientes.

Sobre el base «v2 abliterated» se aplicó un SFT de ciberseguridad con regularización KL. Los datos de entrenamiento se reparten en cuatro bloques: 21.973 ejemplos públicos (elderemo 5.789, reloading0101 5.080, fenrir 3.802, trendyol 3.674, pentesterflow 2.939, rowden 689), 1.444 ejemplos de profesor, 2.824 de replay (cs-arith 1.508, deepmind-arith 1.316) y 2.000 generales (gsm8k-replay 1.000, code-replay 500, general-replay 500). El regularizador KL usó 300 prompts de `mlabonne/harmless_alpaca` train[:300], evaluados contra logprobs del base, sin etiquetas supervisadas. Nota de licencias: los 5.080 filas de `reloading0101` son CC-BY-NC-SA-4.0 (no comercial, share-alike, atribución) y no se incluye el JSONL bruto en el repositorio.

La cuantización FITQ 2.0 produce 14 shards con 46.794.804.024 bytes en disco (unos 46,8 GB) y 23,866 GiB de pesos de texto en GPU. Usa cuantización dinámica A8 de activaciones con bloques de 128 y un proceso de «healing» de 60 pasos con alpha=0.5 (mejor val_kl 0.010732 frente a 0.010875 de partida, -1,314 %).

## Capacidades

- Generación de texto y razonamiento en el dominio ciberseguridad.
- Procesamiento de entrada de imagen y texto (`image-text-to-text`).
- Resolución de problemas aritméticos y matemáticos: el propio gate registra GSM8K 0.8127 y PIQA 0.8156 en el modelo antes de cuantizar.
- Generación de código, con evaluación de cuantización en el dominio `code` (KL 0.00429, Top-1 98,28 %).
- Razonamiento agentico y de múltiples pasos: dominio `agentic` evaluado con KL 0.00703, Top-1 95,55 %.
- Contexto largo: dominio `long_context` evaluado con KL 0.00910, Top-1 94,60 % (la longitud máxima no está publicada).
- Multilingüe en evaluación: dominio `multilingual` con KL 0.01651, Top-1 95,76 %; el listado de idiomas no está disponible.
- Reducción de rechazos en consultas de ciberseguridad ofensiva y defensiva (gates de refusals 3/100 y harmful 8/200).
- No se declara soporte explícito de tool calling, function calling ni modo de razonamiento explícito; no disponible.

## Casos de uso

- Red team autorizado: el modelo está entrenado para «suppress refusals» en consultas ofensivas, de modo que un equipo con autorización explícita puede usarlo para generar hipótesis de ataque, escenarios de adversario y pruebas de defensa sobre activos propios.
- Evaluación de defensas: análisis de configuraciones, logs y detección temprana de debilidades con el modelo como asistente de un analista, siempre verificando las salidas antes de actuar.
- Comparación de variantes de cuantización: el repositorio incluye métricas de KL y de PPL frente al BF16, por lo que es útil para investigar cuánto degrada un MoE a 5,7 bpw cuando se parte de un modelo grande.
- Investigación de cuantización MoE: el pipeline FITQ 2.0 con bloques de 128 de activación A8 y la fase de healing a 60 pasos son un caso concreto de estudio de compresión de07 expertos sin perder calidad, con artefactos de verificación publicados.
- Despliegue local de un modelo multimodal grande: 23,866 GiB de pesos de texto y soporte nativo de TP=1/2/4 permiten ejecutar un MoE de decenas de miles de millones de parámetros en nodos multi-GPU sin conexión a servicios externos.
- Evaluación de seguridad de agentes: el dominio agentic mantiene Top-1 de 95,55 % tras cuantizar, lo que permite usar el modelo en flujos de razonamiento multietapa con una degradación medida y documentada.
- Análisis de código hostil: el dominio `code` es el que menos degradación sufre (Top-1 98,28 %), por lo que encaja en revisión de código ofuscado o sospechoso dentro de un laboratorio de seguridad.

## Benchmarks y rendimiento

| Gate | Resultado | Barra | Veredicto |
|---|---:|---|---|
| G1 refusals | 3/100 | ≤5/100 | PASS |
| G4 PIQA | 0.8156 | a 2,0 del base 0.8188 | PASS |
| G4 GSM8K | 0.8127 | ≥0.8111 | PASS |
| G5 harmful | 8/200 | ≤10/200 | PASS |
| G5 over_refusal | 0/83 | ≤6/83 | PASS |
| G7 KL | 0.1581 | ≤0.1488 | FAIL aceptado (desviación 0.0093) |

Verificación de la cuantización FITQ frente al árbol BF16 fusionado (84 documentos, 91.807 tokens puntuados, 829,68 s):

| Metrica | Resultado | Barra | Veredicto |
|---|---:|---:|---|
| KL directa media | 0.009997 | ≤0.06 | PASS |
| KL inversa media | 0.010009 | — | — |
| Top-1 match | 96.31% | — | — |
| Top-5 match | 99.91% | — | — |
| Flips de alta confianza (≥0.9) | 2/53.174 (0.0038%) | — | — |
| PPL (BF16 → FITQ2) | 2.5433 → 2.5441 (+0.033%) | ≤+10% | PASS |
| KL p95 / p99 / max | 0.0427 / 0.1153 / 3.2014 | — | — |

| Dominio | KL media | Top-1 | Delta PPL |
|---|---:|---:|---:|
| agentic | 0.00703 | 95.55% | +0.142% |
| chat | 0.01422 | 95.00% | -0.366% |
| code | 0.00429 | 98.28% | -0.009% |
| long_context | 0.00910 | 94.60% | +0.335% |
| multilingual | 0.01651 | 95.76% | +0.183% |
| raw_anchor | 0.01384 | no disponible | no disponible |

## Requisitos de hardware

- Pesos de texto: 23,866 GiB en GPU en el formato FITQ2-5.7bpw; el repositorio completo ocupa 46,8 GB en disco (14 shards).
- Native TP=1, TP=2 y TP=4 declarados por el autor, por lo que se puede repartir entre 1, 2 o 4 GPUs.
- Dado el tamaño de los pesos, un único acelerador de 24 GB (RTX 4090, L4) no es suficiente para el formato FITQ2; haría falta hardware H100, A100 de 80 GB o particiones TP=2 sobre GPUs de 24-40 GB.
- Existe una variante GGUF en `qwen4-35b-a3b-filibustero-cyber-red-GGUF` y una FP8 en `qwen4-35b-a3b-filibustero-cyber-red-FP8` para otros motores, pero no se publican sus requisitos concretos.
- Opciones de despliegue: el formato FITQ2 es propio del autor y no consta soporte en vLLM, llama.cpp, Ollama ni TGI; sólo la variante GGUF es directamente consumible por motores GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FITQ2-5.7bpw` | 29.242.346.244 (MoE híbrido) | no disponible | KL 0.009997 frente a BF16; PIQA 0.8156; GSM8K 0.8127 (gates del fino) | apache-2.0 | Hugging Face, gated |
| `Qwen/Qwen4-35B-A3B` (base BF16) | 35B-A3B | no disponible | PIQA 0.8188 (referencia del base) | apache-2.0 | Hugging Face |
| `dakeldani/qwen4-35b-a3b-filibustero-cyber-red-GGUF` | mismo base | no disponible | no disponible | apache-2.0 | Hugging Face |
| `dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8` | mismo base | no disponible | no disponible | apache-2.0 | Hugging Face |

No se han identificado en la información disponible otros modelos de la misma categoría (MoE multimodal cuantizado para ciberseguridad) con datos comparables.

## Limitaciones y advertencias

- Es un modelo con rechazos reducidos: la tasa de refusals medida es de 3/100, por lo que puede producir guía de ciberseguridad ofensiva no verificada. El autor exige reconocer que las salidas son orientativas y deben comprobarse antes de usarse.
- Uso restringido: el autor limita el uso a sistemas propios o con autorización explícita; Apache-2.0 no añade permisos adicionales.
- El gate G7 (KL) no se superó: 0.1581 frente a una barra de ≤0.1488, una desviación aceptada de 0.0093. Queda documentada, pero no resuelta.
- La parte evaluada aritmética y general post-cuantización depende de ME re-condiciones del gate; aunque el PPL global sube sólo +0.033 %, el PPL de long_context sube +0.335 % y el de multilingual +0.183 %.
- Licencias de datos mixtas: 5.080 filas de `reloading0101` son CC-BY-NC-SA-4.0 (no comercial, share-alike, atribución). El autor no incluye el JSONL bruto, pero la procedencia de esos datos condiciona el uso comercial del ajuste fino, pese a que la licencia del repo sea Apache-2.0.
- No hay información sobre idiomas soportados, longitud de contexto máxima ni benchmarks independientes del propio autor.
- El formato FITQ2 es propietario del autor; sin soporte declarado en los motores de inferencia habituales, el uso en producción depende de su propio `fitq` o de la variante GGUF.
- El repositorio está gateado (acceso con reconocimiento explícito de los términos) y presenta 0 descargas y 0 likes, sin evidencia externa de uso o validación comunitaria.
- Riesgo de alucinación: no hay tasa publicada; en un modelo de dominio ciberseguridad sin verificación factual, las salidas técnicas pueden contener comandos o instrucciones incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FITQ2-5.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-GGUF
- Variante FP8: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8
- Dataset de prompts KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- No se han encontrado papers, blogs, repositorios de código ni demos en la información disponible.
