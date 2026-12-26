# lavishgupta21/small-llm-90m

## Resumen

Small-LLM (90M) es un modelo de lenguaje decoder-only de 88,8 millones de parametros preentrenado desde cero por lavishgupta21 sobre 4.000 millones de tokens. Su rasgo distintivo es que esta "loopado": los 10 bloques transformer se ejecutan dos veces, de modo que cada token atraviesa 20 capas mientras el modelo almacena los pesos de solo 10. La arquitectura sigue el esquema OLMo 2 con atencion grouped-query, SwiGLU, RoPE y QK-Norm, con un tamano oculto de 768 y una longitud de contexto de 2.048 tokens.

El modelo es un base model sin fine-tuning de instrucciones: continua texto, pero no responde preguntas ni mantiene conversaciones. Fue entrenado con fines de investigacion sobre modelos pequenos y arquitecturas con bucles, incluyendo trabajo de interpretabilidad, y el autor publica tambien checkpoints intermedios y activaciones internas. Emplea el tokenizador de GPT-NeoX-20B con un vocabulario de 50.304 tokens y se distribuye bajo licencia Apache 2.0 en formato safetensors (float32).

La relevancia radica en su experimento de parametros compartidos: duplicar el numero de pasos por los bloques sin aumentar el numero de pesos almacenados. La segunda pasada es obligatoria: ejecutado una sola vez, el modelo produce texto sin sentido (perdida media de 9,61 nats frente a 2,695 con dos pasadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con bloques en bucle (looped transformer), estilo OLMo 2 |
| Parametros totales | 88.794.240 (embedding de 38,6M contado una vez, atado a la capa de salida) |
| Parametros activos | No es MoE; los 88,8M se usan en cada pasada (10 bloques ejecutados 2 veces) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se mencionan versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), con codigo de modelo propio en `model.py` |

Detalles adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Tamano oculto | 768 |
| Atencion | Grouped-query: 12 cabezas query, 3 cabezas key/value, head size 64 |
| Feed-forward | SwiGLU, tamano intermedio 1.536 |
| Codificacion posicional | RoPE (theta 10.000) |
| Normalizacion | RMSNorm (eps 1e-5), QK-Norm en queries y keys antes de RoPE |
| Vocabulario | 50.304 (tokenizador GPT-NeoX-20B) |
| Embeddings | Entrada y salida atados |
| Terminos de sesgo | Ninguno |
| Bloques almacenados | 10, ejecutados 2 veces (`num_loops` = 2 en `config.json`) |

## Arquitectura y entrenamiento

Cada bloque sigue la disposicion de OLMo 2: la normalizacion va sobre la salida de cada subcapa, antes de la suma residual (`x = x + RMSNorm(attention(x))`; `x = x + RMSNorm(feed_forward(x))`). Tras los 10 bloques se aplica la RMSNorm final y el resultado vuelve a entrar en los mismos 10 bloques para una segunda pasada; despues se repite la RMSNorm final y se proyecta a la capa de salida. No hay cache KV, por lo que la generacion recalcula todo el prompt en cada token nuevo.

El entrenamiento uso un pool deduplicado de 8.660 millones de tokens de siete fuentes (fineweb_edu 51,9%, dclm 11,1%, code 10,6%, math 8,5%, cosmopedia 7,2%, wikipedia 5,4%, books 5,3%), tokenizado con GPT-NeoX-20B y empaquetado en bloques de 2.049 tokens. Se hicieron 7.630 pasos sobre 4.000.317.440 tokens (46% del pool) en orden aleatorio fijo (semilla 1234), con AdamW (betas 0,9/0,95, weight decay 0,1, grad clipping 1,0), learning rate maximo 1e-3 con schedule WSD (500 pasos de warm-up, constante hasta el paso 6.867, decaimiento coseno hasta 1e-4 en el 10% final), bf16 autocast, `torch.compile` y FlashAttention. Todo el pipeline es PyTorch propio, sin framework de entrenamiento. Se entreno en una sola NVIDIA A100 40GB con pico de 30,5 GB y un 44% de utilizacion de FLOPs.

Un detalle importante: los documentos se empaquetan en un flujo continuo y la atencion no esta enmascarada en las fronteras de documento, de modo que un token puede atender a texto del documento anterior del mismo bloque. No se menciona uso de RLHF ni DPO; es un base model preentrenado unicamente.

## Capacidades

- Generacion y continuacion de texto en ingles (modelo base, sin instrucciones).
- Codigo y matematicas basicas, gracias a la mezcla de datos (10,6% code, 8,5% math).
- Conocimiento general y enciclopedico limitado por volumen de entrenamiento (5,4% wikipedia, 5,3% books).
- No soporta tool calling ni function calling (no hay fine-tuning ni plantilla de chat).
- No soporta agentes ni razonamiento multi-paso: no fue entrenado para ello y no tiene modo de pensamiento (no hay etiquetas think en la model card).
- Sin capacidades de vision ni audio.
- Multilingue no: solo ingles.
- Arquitectura loopada con pesos compartidos, orientada a experimentos de interpretabilidad y estudio de modelos pequenos.

## Casos de uso

- Investigacion en interpretabilidad: los checkpoints intermedios y las activaciones internas publicadas permiten analizar como evolucionan las representaciones a lo largo del entrenamiento y comparar el efecto de la segunda pasada sobre los mismos pesos.
- Estudio de arquitecturas loopadas y weight sharing: sirve como referencia reproducible para medir cuanta "profundidad efectiva" gana un transformer al repetir bloques, y como control frente a un modelo de 20 bloques no compartidos.
- Generacion de texto de investigacion y pruebas de continuacion: completar frases o parrafos en ingles con muestreo (top-k 40, temperatura 0,8) para evaluar comportamientos linguisticos basicos de un modelo de ~90M.
- Perplejidad y evaluacion de tokenizadores: banco de pruebas para medir cross-entropy por fuente (code, math, wikipedia, etc.) en un entorno de bajo coste.
- Educacion y prototipado de LLMs: modelo pequeno y de codigo abierto con implementacion propia en `model.py`, util para ensenar el funcionamiento interno de un transformer decoder-only sin dependencias de `transformers`.
- Demos y experimentos en GPU de consumo: al tener 88,8M de parametros en float32 (unos 0,35 GB), se puede cargar y ejecutar en cualquier GPU moderna para experimentos rapidos, siempre que se use muestreo y no decodificacion voraz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta perdida de validacion (entropia cruzada en nats por token) sobre un conjunto de unos 14 millones de tokens con bloques de 2.048:

| Metrica | Valor |
|---|---|
| Perdida de validacion final ponderada por la mezcla de entrenamiento | 2,902 (perplejidad 18,2) |
| Media sobre las siete fuentes, pesos iguales | 2,695 (perplejidad 14,8) |
| Perdida con 1 pasada por los 10 bloques (media pesos iguales) | 9,61 (perplejidad ~15.000, salida sin sentido) |

Perdida por fuente en el paso final con las 2 pasadas por defecto:

| Fuente | Perdida |
|---|---|
| code | 1,42 |
| math | 2,33 |
| cosmopedia | 2,35 |
| wikipedia | 2,51 |
| fineweb_edu | 3,22 |
| dclm | 3,51 |
| books | 3,52 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 0,35 GB (88,8M x 4 bytes); en bf16 serian unos 0,18 GB. No se publican versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM puede ejecutarlo; el entrenamiento se hizo en una NVIDIA A100 40GB (pico de 30,5 GB), pero la inferencia es trivial en terminos de memoria.
- Cabe en GPU de consumo: si, en cualquier RTX o equivalente reciente, e incluso en CPU con paciencia.
- Opciones de despliegue: no es compatible con `transformers` (`AutoModel` no puede cargarlo); requiere ejecutar el `model.py` del repositorio con PyTorch y `safetensors`. No hay soporte conocido de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La ausencia de cache KV implica que la generacion recalcula el prompt completo en cada token, por lo que es lenta para salidas largas aunque el modelo sea pequeno.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas; la comparativa es estructural.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Small-LLM (90M) | 88,8M | 2.048 | Transformer decoder-only loopado (10 bloques x 2 pasadas) | Apache 2.0 | Hugging Face, codigo propio en el repo |
| GPT-2 small | 124M | 1.024 | Transformer decoder-only, 12 bloques | MIT (pesos publicados por OpenAI) | Hugging Face, integrado en `transformers` |
| Pythia-70M | 70M | 2.048 | Transformer decoder-only, 6 bloques | Apache 2.0 | Hugging Face, `transformers` |
| SmolLM-135M | 135M | 2.048 | Transformer decoder-only | Apache 2.0 | Hugging Face, `transformers` |

Los valores de contexto y licencia de los modelos comparados corresponden a sus versiones conocidas; no se dispone en esta informacion de datos de perdida comparables para Small-LLM frente a ellos.

## Limitaciones y advertencias

- Es un base model: no sigue instrucciones, no responde preguntas y no sirve para chat sin fine-tuning adicional.
- La segunda pasada es obligatoria; con una sola pasada la salida es incoherente (perdida 9,61 nats).
- La decodificacion voraz entra en bucles segun el autor; hay que usar muestreo (temperatura, top-k).
- Sin cache KV: generacion lenta para salidas largas.
- La atencion no esta enmascarada en fronteras de documento durante el entrenamiento; el modelo puede mezclar contexto de documentos anteriores dentro del mismo bloque.
- Solo ingles; no hay soporte multilingue.
- Contexto limitado a 2.048 tokens.
- Riesgo de alucinacion alto en conocimientos facticos dado el volumen de entrenamiento (4.000 millones de tokens) y el tamano del modelo.
- Sesgos desconocidos: no se ha publicado analisis de sesgos; proviene de fuentes web (fineweb_edu, dclm) con los sesgos tipicos de estos corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta disenado ni validado para aplicaciones en produccion.
- No es compatible con `transformers`, vLLM, llama.cpp ni Ollama; la integracion requiere codigo propio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lavishgupta21/small-llm-90m
- El repositorio incluye `model.py`, `config.json`, `tokenizer.json`, `model.safetensors` y un diagrama de arquitectura (`small_llm_90m_architecture.webp`); la model card menciona checkpoints intermedios y activaciones internas en repositorios relacionados, pero no se proporcionan sus URL.
- No se han encontrado papers, blogs, repositorios de codigo adicionales ni demos en la informacion disponible.
