# Arko007/Zenyx-Mini-Base

## Resumen

Zenyx-Mini-Base es un modelo de lenguaje decoder-only de 151 millones de parametros, desarrollado por Arko007 y entrenado desde cero sobre 48.000 millones de tokens, principalmente en dos GPU NVIDIA Tesla T4 con ejecuciones mas cortas en B200 y B300. Se trata de un modelo base (no instruido): su funcion es continuar texto, no mantener conversaciones; para uso conversacional el autor remite a Zenyx-Mini.

El modelo emplea una arquitectura tipo transformer con 18 capas, anchura 768, atencion agrupada (GQA) con 12 cabezas de consulta y 4 de clave-valor de 64 dimensiones, SwiGLU de 2048, RoPE con theta 500.000, RMSNorm, QK-norm y embeddings atados. Su relevancia radica en ser un ejemplo reproducible de entrenamiento from-scratch a escala pequena, con tokenizer propio (BPE a nivel de bytes con una segunda etapa de fusion entre palabras, 49.105 tokens) y resultados de perplejidad por dominio publicados frente a modelos de tamano comparable.

La longitud de contexto nominal es de 2.048 tokens, ampliable experimentalmente hasta 32.768 mediante una memoria de segmentos opcional de 1,2 millones de parametros. Los pesos se exportan en `model.safetensors` con el layout estandar de `Qwen3ForCausalLM`, por lo que no requiere codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (layout `Qwen3ForCausalLM`): 18 capas, width 768, GQA 12 query / 4 KV heads de 64, SwiGLU 2048, RoPE theta 500.000, RMSNorm, QK-norm, embeddings atados |
| Parametros totales | 151,0 M (mas 1,2 M de la memoria de segmentos opcional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens; 32.768 con memoria de segmentos experimental |
| Tipos de cuantizacion | No disponible (el autor no publica cuantizaciones; el repo solo incluye safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 18 capas con anchura 768 y atencion agrupada (GQA) de 12 cabezas de consulta y 4 de clave-valor de 64 dimensiones, con SwiGLU de 2048, RoPE con theta 500.000, RMSNorm y QK-norm. Los embeddings de entrada y salida estan atados. El tokenizer es propio, BPE a nivel de bytes con una segunda etapa de fusion entre palabras, de 49.105 tokens, con una media de 4,56 bytes por token sobre el texto de entrenamiento.

El entrenamiento se realizo desde cero sobre 48.000 millones de tokens, mayoritariamente en dos NVIDIA Tesla T4 y con ejecuciones mas cortas en NVIDIA B200 y B300. Los pesos finales corresponden al paso 89.818. El modelo ha visto texto plano, formato ChatML con etiquetas think opcionales y llamadas a herramientas con el formato `<tool_call>[{"name": ..., "arguments": {...}}]</tool_call>`. No se indica en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La innovacion tecnica destacable es la memoria de segmentos opcional, que anade 1,2 millones de parametros y permite alcanzar 32.768 tokens de contexto de forma experimental, frente a los 2.048 tokens nominales. Tambien se recomienda en la model card generar con penalizacion de repeticion de aproximadamente 1,1 (configurada en `generation_config.json`), ya que la decodificacion voraz entra en bucles en textos largos.

## Capacidades

- Generacion de texto en ingles (modelo base: continua texto, no sigue instrucciones).
- Razonamiento y conocimiento factual limitados por el tamano: 77,6 % en Fact1000 y 25,5 % en MMLU 5-shot.
- Aritmetica basica: 50,4 % de acierto exacto en 16.000 problemas fuera del conjunto de entrenamiento (medido en el paso 45.600, no repetido con los pesos finales).
- Soporte de tool calling mediante el formato `<tool_call>` visto en el entrenamiento.
- Soporte de formato ChatML con etiquetas think opcionales.
- Procesamiento de documentos largos (mas de 2.048 tokens) mediante la memoria de segmentos experimental, con el script `long_context.py`.
- Capacidades multilingues: solo ingles.
- No dispone de vision, audio ni modo de pensamiento nativo mas alla de las etiquetas think vistas en los datos.

## Casos de uso

- Generacion de texto de continuacion y autocompletado en ingles: el modelo esta disenado para continuar texto y puede usarse en tareas de redaccion asistida o generacion de borradores donde no se requiera seguir instrucciones complejas.
- Clasificacion y puntuacion de texto por perplejidad: sus resultados de bits por byte por dominio (Pile, WikiText) permiten usarlo como modelo de referencia para evaluar la calidad de corpus o detectar dominios fuera de distribucion.
- Investigacion sobre entrenamiento from-scratch: es un caso reproducible de entrenamiento de un LM de 151 M en GPU consumer/prosumer (Tesla T4), util para estudiar tokenizers propios, GQA o memoria de segmentos.
- Prototipado de agentes con tool calling en entornos controlados: aunque es un modelo base, ha visto el formato `<tool_call>` y puede servir para validar pipelines de llamadas a herramientas antes de pasar a modelos mayores.
- Resumen de documentos largos de forma experimental: con la memoria de segmentos y el script `long_context.py` puede procesar documentos de hasta 32.768 tokens, adecuado para pruebas de concepto de contexto extendido en modelos pequenos.
- Evaluacion comparativa de arquitecturas pequenas: sus tablas de bits por byte frente a BetterGPT-150M, Muse2-230M y Zenyx-V3 lo convierten en un punto de comparacion para experimentos de escalado a 150 M de parametros.
- Generacion de codigo y texto tecnico como continuacion: el dominio Github obtiene 0,613 bits por byte, el mejor de su tabla, por lo que puede usarse para autocompletado de codigo en ingles dentro de un IDE o pipeline de pruebas.

## Benchmarks y rendimiento

Resultados con los pesos finales (paso 89.818), zero-shot salvo indicacion. Documentos con prefijo EOS, excepto LAMBADA (EOS + `<|im_start|>`) y ARC-Challenge (sin prefijo). "acc / norm" es exactitud y exactitud normalizada por longitud. Un error estandar es de aproximadamente 1,4 puntos sobre 1.000 items. Las divisiones test de ARC y SciQ entraron en la mezcla de entrenamiento, por lo que solo las filas de validacion son realmente held-out.

| Benchmark | Resultado |
|---|---|
| Fact1000 (sin items aritmeticos) | 77,6 % (75,3 %) |
| SciQ, validacion (acc / norm) | 81,2 / 77,9 |
| SciQ, test (acc / norm) | 81,5 / 75,8 |
| ARC-Easy, validacion | 51,1 / 42,8 |
| ARC-Easy, test | 52,7 / 47,4 |
| ARC-Challenge, validacion | 21,7 / 27,1 |
| ARC-Challenge, test | 25,4 / 28,6 |
| LAMBADA (exactitud; perplejidad) | 43,1; 6,95 |
| Pile bits per byte (22 dominios; media de dominios) | 1,022; 1,169 |
| WikiText bits per byte | 1,030 |
| HellaSwag (acc / norm) | 29,5 / 32,4 |
| PIQA | 62,5 / 63,4 |
| WinoGrande | 52,8 |
| OpenBookQA | 17,4 / 26,0 |
| BoolQ | 59,9 / 61,6 |
| COPA (100 items) | 60 |
| MMLU, 5-shot (14.042 preguntas) | 25,5 ± 0,7 |
| RACE (acc / norm) | 29,8 / 33,5 |
| CommonsenseQA (acc / norm) | 28,3 / 31,1 |
| LogiQA (acc / norm) | 21,8 / 27,8 |
| WSC273 | 56,0 |
| TruthfulQA (mc1; mc2) | 21,4; 37,4 |
| ArithMark-3 (acc / norm) | 38,8 / 38,4 |
| ArithMark-2 (acc / norm) | 64,3 / 63,9 |

Comparativa de bits por byte en el Pile (menor es mejor), pesos finales frente a modelos similares:

| Dominio | Zenyx-Mini-Base (paso 89.818) | BetterGPT-150M | Muse2-230M | Zenyx-V3 |
|---|---|---|---|---|
| ArXiv | 0,896 | 0,911 | 1,131 | 0,855 |
| BookCorpus2 | 1,122 | 1,155 | 1,205 | 1,142 |
| Books3 | 1,343 | 1,398 | 1,495 | 1,330 |
| Enron Emails | 1,206 | 1,249 | 1,416 | 1,222 |
| EuroParl | 1,928 | 2,155 | 2,444 | 1,964 |
| FreeLaw | 0,981 | 1,040 | 1,129 | 0,958 |
| Github | 0,613 | 0,722 | 0,846 | 0,576 |
| Gutenberg (PG-19) | 1,202 | 1,298 | 1,430 | 1,268 |
| HackerNews | 1,299 | 1,305 | 1,448 | 1,278 |
| NIH ExPorter | 0,916 | 0,906 | 1,018 | 0,861 |
| OpenSubtitles | 1,328 | 1,358 | 1,399 | 1,333 |
| OpenWebText2 | 1,142 | 1,188 | 1,281 | 1,126 |
| PhilPapers | 1,343 | 1,415 | 1,667 | 1,332 |
| Pile-CC | 1,114 | 1,124 | 1,199 | 1,098 |
| PubMed Abstracts | 0,926 | 0,932 | 1,072 | 0,873 |
| PubMed Central | 0,778 | 0,797 | 0,922 | 0,741 |
| StackExchange | 0,967 | 1,025 | 1,207 | 0,917 |
| USPTO Backgrounds | 0,834 | 0,828 | 0,938 | 0,779 |
| Ubuntu IRC | 1,712 | 1,852 | 2,121 | 1,714 |
| Wikipedia (en) | 0,984 | 1,080 | 1,123 | 0,987 |
| 22 dominios, ponderado por bytes | 1,022 | 1,066 | 1,193 | 0,999 |
| Media de dominios | 1,169 | 1,232 | 1,387 | 1,159 |

Las cifras de 22 dominios en el paso 89.818 incluyen tambien DM Mathematics (1,314) y YoutubeSubtitles (1,777), que no se muestran como filas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 151 M de parametros, en fp32 los pesos ocupan aproximadamente 604 MB; en fp16/bf16 unos 302 MB. El autor recomienda generar bajo `torch.autocast("cuda", dtype=torch.float16)` con pesos en fp32.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente. El modelo se entreno en NVIDIA Tesla T4 (16 GB) y hay ejecuciones en B200 y B300, pero para inferencia no necesita hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier RTX (por ejemplo RTX 3060, 4060, 4090) e incluso en GPU integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (libreria declarada en el Hub), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de referencia |
|---|---|---|---|---|
| Zenyx-Mini-Base | 151 M (+1,2 M memoria de segmentos) | 2.048 (32.768 experimental) | Apache-2.0 | Pile 22 dominios: 1,022 bits/byte; MMLU 25,5 |
| BetterGPT-150M | 150 M | No disponible | No disponible | Pile 22 dominios: 1,066 bits/byte |
| Muse2-230M | 230 M | No disponible | No disponible | Pile 22 dominios: 1,193 bits/byte |
| Zenyx-V3 | No disponible | No disponible | No disponible | Pile 22 dominios: 0,999 bits/byte |

Zenyx-Mini-Base supera a BetterGPT-150M y Muse2-230M en la metrica agregada de bits por byte del Pile, y queda ligeramente por detras de Zenyx-V3, un modelo de la misma familia del autor. No se dispone de datos de contexto, licencia ni parametros de Zenyx-V3 en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; para chat hay que usar Zenyx-Mini.
- Solo ingles: no hay soporte multilingue.
- Contexto nominal de 2.048 tokens; la extension a 32.768 depende de una memoria de segmentos experimental de 1,2 M de parametros y no esta validada en los pesos finales.
- Riesgo alto de alucinacion y conocimiento factual limitado: MMLU 25,5 %, HellaSwag 29,5 %, WinoGrande 52,8 %, valores cercanos al azar que reflejan la capacidad de almacenamiento de un modelo de 151 M.
- La decodificacion voraz entra en bucles en textos largos; se recomienda penalizacion de repeticion de aproximadamente 1,1.
- Las divisiones test de ARC y SciQ estuvieron en la mezcla de entrenamiento, por lo que sus resultados no son held-out; solo las filas de validacion son fiables.
- Los resultados de aritmetica, tool calling y memoria de segmentos se midieron en el paso 45.600 y no se repitieron con los pesos finales.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y aviso de cambios.
- El tamano del repositorio en el Hub es de 1.581,9 GB, muy superior a lo que corresponderia a los 151 M de parametros; conviene revisar el contenido del repo antes de descargarlo.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ) ni resultados de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-Mini-Base
- Version conversacional Zenyx-Mini: https://huggingface.co/Arko007/Zenyx-Mini
