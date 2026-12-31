# CastIronMind/UncensoredOpenModel-0.5b-GGUF-Qwen4Max-Claude-Roleplay-NSFW

## Resumen

UncensoredOpenModel-0.5b es un modelo de lenguaje causal de 485.013.120 parámetros entrenado desde cero por CastIronMind sobre 50.400 millones de tokens en inglés y ruso. Se distribuye en formato GGUF como cuantizaciones del modelo base `CastIronMind/UncensoredOpenModel-0.5b`, pensadas para su ejecución en llama.cpp, Ollama y LM Studio sin dependencias de Python.

El modelo se presenta como una alternativa de tamaño reducido (clase 0.5B) para generación de texto en continuaciones sin plantilla de chat, orientado a escritura creativa y roleplay en el ámbito del fanfiction. Su rasgo diferencial declarado por el autor es que no ha recibido ajuste de seguridad, RLHF, DPO ni filtrado de contenido en ninguna fase: el corpus de preentrenamiento es texto bruto (fanfiction, foros, imageboards, libros, código y wikis) y el modelo reproduce el registro de ese corpus, incluido contenido adulto explícito.

Es relevante porque cubre un nicho poco habitual: modelos densos de menos de 500 millones de parámetros entrenados desde cero (no destilados ni podados) y publicados con cuantizaciones individuales acompañadas de mediciones de perplejidad frente al original en f16, lo que permite elegir el nivel de cuantización con datos objetivos. La ventana de contexto es de 1024 tokens y no existe plantilla de chat; para diálogo el autor remite a la variante instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, denso |
| Parametros totales | 485.013.120 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF: IQ2_XS, IQ2_M, Q2_K, IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles y ruso (mas codigo y otro texto en alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 5,1 GB con 16 ficheros); el modelo base original en transformers se publica por separado en `CastIronMind/UncensoredOpenModel-0.5b` |

Capas de detalle de la arquitectura, segun la model card: 21 capas, hidden size 1024, FFN de 6144 con SwiGLU, 16 cabezas de atencion, 4 cabezas KV con GQA, head dim 64, RoPE con theta 10000, RMSNorm con epsilon 1e-6, QK-norm, embeddings atados (tied) y sin terminos de sesgo. Vocabulario de 32.768 tokens con BPE a nivel de byte.

## Arquitectura y entrenamiento

Modelo transformer causal denso, decoder-only, entrenado desde cero (no es un ajuste fino ni una destilacion de otro modelo) con 485 millones de parámetros y 50.400 millones de tokens de entrenamiento. La arquitectura incorpora GQA (4 cabezas KV para 16 cabezas de consulta) y QK-norm, dos elementos que reducen el coste de la caché KV y estabilizan el entrenamiento en modelos pequeños. Los embeddings están atados y el bloque no usa términos de sesgo.

El corpus de preentrenamiento es texto bruto sin filtrado de contenido: fanfiction, foros, imageboards, libros, código y wikis, con cobertura en inglés y ruso. Segun el autor, no se aplicó RLHF, DPO, constitución ni conformado de prompt de seguridad en ninguna etapa: no hay datos de rechazo ni clasificadores. No se indica el reparto por idioma ni la composición porcentual del corpus.

El autor declara que el modelo supera a todos los modelos de 1–1,7B encontrados y a OLMo-7B-0724 (6,9B) en su propio banco de evaluación, BenchText. Los datos concretos de esas comparaciones no se proporcionan en la información disponible, salvo BPC en gráficas no legibles en el texto.

Las cuantizaciones IQ (IQ3_XS, IQ3_M, IQ4_XS) se generaron con una matriz de importancia recogida con `llama-imatrix` sobre 24 relatos nuevos de ponyfiction (100 chunks). La perplejidad se midió con `llama-perplexity` sobre texto en prosa rusa reservado (13 KB, 3 chunks de 1024 tokens), con PPL 17,032 como referencia en f16.

## Capacidades

- Generación de texto en modo continuación: es un modelo base, sin plantilla de chat y sin entrenamiento de instrucciones.
- Escritura narrativa y de ficción: es el uso declarado, dado que el corpus incluye fanfiction y foros.
- Generación de texto en inglés y ruso, con soporte de código y texto en alfabeto latino por la composición del corpus.
- Reproducción de registros conversacionales y de ficción, con ausencia declarada de rechazos.
- Capacidades de código no cuantificadas en la información disponible.
- No dispone de plantilla de chat; el diálogo requiere la variante instruct (`CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Investigación sobre modelos sin alineación: permite estudiar cómo se comporta un modelo base pequeño cuando el corpus contiene texto sin filtrar, sin costes de GPU de gran tamaño (286 MB con Q4_K_M).
- Generación de ficción y continuaciones narrativas en ruso: el modelo está entrenado con corpus en prosa rusa y se midió perplejidad específicamente sobre prosa en ese idioma.
- Escritura creativa asistida sin restricciones de plantilla: al carecer de plantilla de chat, encaja en flujos donde se construye el prompt manualmente con prefijos de texto en lugar de mensajes estructurados.
- Despliegue en el borde o integrado en aplicaciones de escritorio: el fichero Q4_K_M de 286 MB cabe en CPU y en GPUs integradas, sin necesidad de Python si se usa llama.cpp, Ollama o LM Studio.
- Experimentos de cuantización reproducible: el repo publica 16 ficheros con perplejidad y delta frente a f16, útil para comparar estrategias de cuantización (K-quants frente a IQ-quants) sobre un mismo modelo.
- Generación de datos sintéticos de dominio narrativo: útil como modelo generador barato en pipelines de aumento de datos para narrativa o diálogo, siempre con revisión posterior.
- Estudio de degradación en contexto corto: con 1024 tokens de ventana y 21 capas, es un caso de laboratorio económico para medir cómo un modelo pequeño pierde coherencia por encima de su ventana.

## Benchmarks y rendimiento

Perplejidad de las cuantizaciones GGUF medidas con `llama-perplexity` sobre 13 KB de prosa rusa reservada (3 chunks de 1024 tokens). Referencia f16: PPL 17,032.

| Fichero | Tamano | PPL | Delta vs f16 | Valoracion declarada |
|---|---:|---:|---:|---|
| IQ2_XS | 150,0 MB | 30,278 | +77,8 % | calidad no garantizada |
| IQ2_M | 166,4 MB | 21,610 | +26,9 % | calidad no garantizada |
| Q2_K | 185,3 MB | 27,324 | +60,4 % | calidad no garantizada |
| IQ3_XS | 203,3 MB | 18,573 | +9,0 % | calidad no garantizada |
| Q3_K_S | 212,9 MB | 23,315 | +36,9 % | calidad no garantizada |
| IQ3_M | 218,0 MB | 18,221 | +7,0 % | bajo propia responsabilidad |
| Q3_K_M | 233,9 MB | 18,899 | +11,0 % | calidad no garantizada |
| Q3_K_L | 252,1 MB | 18,399 | +8,0 % | calidad no garantizada |
| IQ4_XS | 257,4 MB | 17,410 | +2,2 % | recomendado (imatrix) |
| Q4_K_S | 271,7 MB | 17,834 | +4,7 % | bajo propia responsabilidad |
| Q4_K_M | 286,2 MB | 17,495 | +2,7 % | recomendado |
| Q5_K_S | 323,9 MB | 17,215 | +1,1 % | bueno |
| Q5_K_M | 332,2 MB | 17,165 | +0,8 % | bueno |
| Q6_K | 381,0 MB | 17,122 | +0,5 % | bueno |
| Q8_0 | 493,1 MB | 17,071 | +0,2 % | referencia |
| f16 | 926,7 MB | 17,032 | +0,0 % | referencia |

El autor afirma que el modelo supera a todos los modelos de 1–1,7B localizados y a OLMo-7B-0724 (6,9B) en su banco propio BenchText, medido en BPC (bits por byte UTF-8). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, HellaSwag) en la información disponible, ni se ha detallado el repositorio BenchText.

Ajustes de muestreo indicados por el autor: temperatura 0,8, top_p 0,9, repetition_penalty 1,1, contexto de 1024 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el rango va de unos 150 MB (IQ2_XS) a 927 MB (f16), a los que se suma la caché KV para 1024 tokens, pequeña por el uso de GQA con 4 cabezas KV y head dim 64.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente. El modelo no requiere A100 ni H100; se ejecuta igualmente en CPU.
- Cabe en GPU de consumo: sí, en todas las RTX (incluso 3050/4060 y modelos anteriores), y también en GPU integradas y en Raspberry Pi/ARM, gracias al tamaño a partir de los 286 MB de Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y LM Studio, sin Python. No se documenta soporte de vLLM ni TGI; el pipeline declarado es llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Recomendación práctica: Q4_K_M (286 MB, +2,7 % de PPL frente a f16) como opción equilibrada; por debajo de Q4 la calidad no está garantizada según el propio autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UncensoredOpenModel-0.5b (este) | 485M | 1024 | Apache-2.0 | GGUF en llama.cpp/Ollama/LM Studio y transformers (modelo base) | Entrenado desde cero, inglés y ruso, sin RLHF |
| Modelos de 1–1,7B no identificados | 1–1,7B | no disponible | no disponible | no disponible | El autor afirma superarlos en BenchText (BPC), sin cifras públicas |
| OLMo-7B-0724 | 6,9B | no disponible | no disponible | no disponible | El autor afirma superarlo en BenchText (BPC); sin cifras públicas |

No se dispone de otros modelos comparables de la misma clase (dense <1B entrenados desde cero, sin alineación) en la información proporcionada.

## Limitaciones y advertencias

- Contenido explicito: el propio autor advierte que el modelo reproduce el registro de su corpus, incluido contenido adulto explícito y potencialmente ilegal u ofensivo según el contexto de uso; no ha habido filtrado en preentrenamiento.
- Sin alineación: no hay rechazos, ni RLHF, ni DPO, ni constitución; usar sin supervisión humana en producción es inviable.
- Es un modelo base: sin plantilla de chat, sin entrenamiento de instrucciones y sin soporte de roles; no responde preguntas ni sigue órdenes. Para diálogo debe usarse la variante instruct.
- Contexto de 1024 tokens: limita el uso a continuaciones cortas y descarta tareas que requieran memoria de conversación larga, RAG extenso o documentos completos.
- Riesgo de alucinación alto: 485M parámetros y 50,4B tokens implican poca memorización factual; no debe usarse como fuente de datos.
- Idiomas: solo inglés y ruso declarados. El español no está cubierto de forma documentada; esperar degradación en texto en castellano.
- Cuantizaciones por debajo de Q4 no garantizadas: el autor las califica de calidad no garantizada y señala que Q2 e IQ2 se publican únicamente como experimentos de tamaño. La perplejidad se midió solo sobre prosa rusa, no sobre inglés ni código.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con aviso de copyright y licencia y sin garantía, pero la licencia no exime de las obligaciones legales aplicables al contenido generado.
- Contenido sensible del corpus: incluye fanfiction y texto de imageboards; los sesgos y la calidad del corpus se trasladan al modelo sin contrapeso de ajuste posterior.
- Metadatos regenerados: el tag de Hugging Face marca el modelo como no apto para todos los públicos (`not-for-all-audiences`); el repo de 5,1 GB incluye 16 cuantizaciones empaquetadas conjuntamente.

## Enlaces

- Repositorio Hugging Face (este modelo, GGUF): https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Modelo base en transformers: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b
- Variante instruct en GGUF: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Graficas de benchmark citadas en la model card: `benchmark.svg` y `benchmark_bars.svg` (rutas relativas del repositorio; no se proporcionan URL directas)
