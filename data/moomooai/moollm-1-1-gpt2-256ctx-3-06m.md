# moomooai/moollm-1.1-gpt2-256ctx-3.06m

## Resumen

MooLLM-1.1-gpt2-256ctx-3.06M es un modelo de lenguaje causal compacto de 3,06 millones de parametros, desarrollado por moomooai, entrenado desde cero con arquitectura GPT-2 decoder-only. Su proposito es servir como modelo pequeno, entrenable y ejecutable en local, con exportacion tanto a HuggingFace Transformers como a llama.cpp en formato GGUF. El modelo se ha entrenado sobre un corpus parquet local ("Common Pile") con un tokenizador BPE a nivel de byte entrenado por el propio autor, con un vocabulario de 8192 tokens.

La relevancia de este modelo es principalmente experimental y educativa: con un presupuesto de entrenamiento de 20 tokens por parametro (61,28 millones de tokens procesados en 59.850 pasos de optimizador y 1,58 horas de entrenamiento), sirve como referencia de lo que produce un entrenamiento de escala muy reducida en un transformer GPT-2 de 10 capas y ancho 128. La longitud de contexto es de 256 tokens y el modelo solo soporta ingles.

No es un modelo pensado para produccion ni para tareas complejas: sus generaciones de ejemplo muestran texto incoherente y fragmentado, lo que refleja la limitacion de escala y de datos. Su interes radica en ser un caso reproducible de pipeline completo (tokenizador, entrenamiento, exportacion a Transformers y GGUF) bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only transformer (`GPT2LMHeadModel`) |
| Parametros totales | 3.064.320 (3,06 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F32 (GGUF); no se documentan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp F32), tokenizer.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica de solo decodificador: 10 capas, ancho de modelo (`n_embd`) de 128, tamano interno de FFN de 512 con activacion GELU (`gelu_new`), 2 cabezas de atencion con dimension de cabeza 64, embeddings de entrada y salida atados (tied) mas embeddings posicionales aprendidos, normalizacion LayerNorm con sesgo (epsilon 1e-5) y vocabulario de 8192 tokens. La tabla `wpe` y la clave `gpt2.context_length` del GGUF confirman el contexto de 256 tokens.

El entrenamiento se realizo sobre un corpus parquet local con 64.000 documentos y 61.286.400 tokens unicos, lo que equivale a 20 tokens por parametro (presupuesto Chinchilla). Se usaron 59.850 pasos de optimizador con AdamW (weight decay 0,0001, gradient-norm clip 1), learning rate pico de 0,0003 con warmup de 100 pasos y decaimiento coseno hasta 0,1x del pico, batch de 4 y contexto de 256. El entrenamiento duro 1,5782 horas (5681,68 s) con un throughput de 10.787 tokens/s sobre una maquina con CPU Intel Xeon X5650, 31,4 GiB de RAM y Burn sobre Vulkan. La perdida final fue de 1,6563 (minima registrada 0,3027). No se menciona RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto autoregresiva token a token en ingles.
- Soporte de decodificacion greedy y sampling estandar (top-k/top-p segun configuracion del runtime).
- Exportacion a HuggingFace Transformers (`GPT2LMHeadModel`) y a llama.cpp GGUF.
- Tokenizador BPE a nivel de byte con vocabulario de 8192 tokens, entrenado por el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (solo ingles).
- No se documenta vision, audio, modo thinking ni capacidades especiales.

## Casos de uso

- Experimentacion educativa con transformers: el modelo permite reproducir de principio a fin un pipeline de entrenamiento desde cero (tokenizador BPE, entrenamiento GPT-2, exportacion a Transformers y GGUF) en menos de dos horas, lo que lo hace util para cursos y talleres.
- Pruebas de integracion con llama.cpp y GGUF: al incluir un `model.gguf` en F32, sirve para validar pipelines de carga, tokenizacion y generacion en llama.cpp sin depender de modelos grandes.
- Benchmarking de infraestructura de entrenamiento: con 3,06 M de parametros y 61,28 M de tokens, es un banco de pruebas ligero para medir throughput (10.787 tokens/s en el host de referencia) y comparar frameworks como Burn, PyTorch o Vulkan.
- Validacion de tokenizadores BPE a nivel de byte: el `tokenizer.json` y el vocabulario de 8192 tokens permiten estudiar el comportamiento de un tokenizador entrenado sobre un corpus concreto.
- Generacion de texto de baja latencia en entornos sin GPU: al ser un modelo de 3 M de parametros, puede ejecutarse en CPU con requisitos minimos, util para demos o tests de humo de APIs de text-generation.
- Estudio de curvas de perdida y escalado: la model card publica `loss.svg` y metricas por paso, lo que permite analizar el comportamiento de un entrenamiento de escala minima con presupuesto Chinchilla de 20 tokens/parametro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida final de 1,6563, perdida minima registrada de 0,3027, 59.850 pasos de optimizador, 61.286.400 tokens procesados, throughput de 10.787 tokens/s y 1,5782 horas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 (3,06 M de parametros x 4 bytes ~ 12 MB de pesos, mas activaciones y KV cache para contexto de 256 tokens).
- GPU recomendadas: cualquier GPU consumer es sobrada; no se requiere GPU dedicada, el modelo cabe en CPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: HuggingFace Transformers, llama.cpp (GGUF F32), text-generation-inference (tag `text-generation-inference`), endpoints compatibles.
- Latencia y throughput estimados: no disponible para inferencia; el unico dato de throughput es de entrenamiento (10.787 tokens/s en el host de referencia con Burn sobre Vulkan).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MooLLM-1.1-gpt2-256ctx-3.06M | 3,06 M | 256 | en | MIT | HuggingFace, GGUF |
| GPT-2 small (referencia) | 124 M | 1024 | en | MIT | HuggingFace, GGUF |
| TinyStories (modelos de ~1-10 M) | ~1-10 M | variable | en | variable | HuggingFace |

No se dispone de datos de rendimiento comparativos publicados para este modelo. Frente a GPT-2 small, MooLLM-1.1 es aproximadamente 40 veces menor en parametros y 4 veces menor en contexto, lo que lo situa en una categoria de modelos de juguete o experimentales. Los modelos de la familia TinyStories, entrenados sobre corpus sinteticos de cuentos, suelen producir texto mas coherente a escalas similares, pero no se dispone de una comparacion directa en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de generacion muy baja: los ejemplos de la model card muestran texto incoherente, fragmentado y con caracteres corruptos, esperable para 3,06 M de parametros y 61,28 M de tokens de entrenamiento.
- Contexto muy limitado: 256 tokens restringen severamente cualquier tarea que requiera memoria conversacional o documentos largos.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo alto de alucinacion y repeticion: con perdida final de 1,6563 y ejemplos que repiten frases, no es adecuado para tareas factuales.
- Sesgos: el corpus de entrenamiento ("Common Pile") no esta descrito en detalle, por lo que no se pueden evaluar sesgos conocidos; los ejemplos muestran contenido de noticias y referencias geograficas diversas.
- Restricciones de licencia: MIT permite uso comercial sin restricciones, pero la calidad del modelo lo desaconseja para produccion.
- Caveat de produccion: no se documenta soporte de tool calling, agentes ni alineacion (RLHF/DPO); no usar en aplicaciones orientadas a usuarios finales sin validacion exhaustiva.
- El tamano del repo en el Hub figura como 0.0 GB, lo que puede indicar que los artefactos no estan subidos o que el calculo de metadatos no los refleja.

## Enlaces

- HuggingFace: https://huggingface.co/moomooai/moollm-1.1-gpt2-256ctx-3.06m
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
