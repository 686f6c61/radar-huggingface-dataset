# Arko007/Zenyx-Mini-Base

## Resumen

Zenyx-Mini-Base es un modelo de lenguaje de tipo decoder-only con 151,0 millones de parametros entrenado desde cero por el autor independiente Arko007 sobre 48.000 millones de tokens, principalmente en dos NVIDIA Tesla T4 y con etapas mas cortas en NVIDIA B200 y B300. Se distribuye con el layout estandar de `Qwen3ForCausalLM`, de modo que puede cargarse con `transformers` sin codigo personalizado, y su licencia Apache-2.0 lo habilita para uso comercial sin restricciones especiales.

Es un modelo base, no un modelo conversacional: su funcion es continuar texto. Para uso de chat el autor remite a la variante ajustada Zenyx-Mini. Su relevancia radica en el ejercicio de eficiencia: 151M de parametros, ventana nativa de 2.048 tokens y una memoria de segmento experimental que alcanza 32.768 tokens, con un tokenizador BPE propio de 49.105 entradas que consigue 4,56 bytes por token sobre el texto de entrenamiento.

No obstante, las puntuaciones publicadas muestran los limites propios de esta escala: 25,5% en MMLU (5-shot), 29,5% en HellaSwag y 52,8% en WinoGrande, cerca del azar en tareas de conocimiento y sentido comun. Su interes es fundamentalmente de investigacion en preentrenamiento a pequena escala y como modelo de experimentacion reproducible, no como base para producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (layout `Qwen3ForCausalLM`): 18 capas, ancho 768, 12 cabezas de consulta y 4 de clave-valor de 64 dimensiones, SwiGLU 2048, RoPE con theta 500.000, RMSNorm, QK-norm, embeddings atados |
| Parametros totales | 151,0 M (mas 1,2 M para la memoria de segmento opcional) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens nativos; la memoria de segmento experimental alcanza 32.768 |
| Tipos de cuantizacion | No disponible (solo se documentan pesos fp32 en safetensors; no se publican pesos GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (safetensors), sin codigo remoto requerido |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer denormalizada de 18 bloques con ancho de 768 y atencion con agrupacion de cabezas clave-valor (12 cabezas de consulta frente a 4 de clave-valor), SwiGLU de dimension intermedia 2048, RMSNorm, normalizacion de claves y consultas (QK-norm), embeddings atados y codificacion posicional rotatoria con theta de 500.000. El tokenizador es propio: BPE a nivel de byte con una segunda etapa de fusiones entre palabras, 49.105 tokens y 4,56 bytes por token medidos sobre el texto de entrenamiento. Incorpora ademas un modulo opcional de memoria de segmento de 1,2 M de parametros que extiende el contexto efectivo hasta 32.768 tokens.

El preentrenamiento consumio 48.000 millones de tokens y se ejecuto mayoritariamente sobre dos NVIDIA Tesla T4, con ejecuciones mas breves en NVIDIA B200 y B300. Los pesos publicados corresponden al paso 89.818. El modelo ha visto texto plano, formato ChatML con etiquetas think opcionales y llamadas a herramientas serializadas como `<tool_call>[{"name": ..., "arguments": {...}}]</tool_call>`. No se documentan etapas de RLHF, DPO ni ajuste por instrucciones; las puntuaciones de evaluacion indican que los conjuntos de test de ARC y SciQ entraron en la mezcla de entrenamiento durante la ejecucion, por lo que solo las particiones de validacion son realmente fuera de muestra.

## Capacidades

- Continuacion de texto autoregresiva en ingles sobre texto plano y sobre formato ChatML.
- Razonamiento de cadena mediante etiquetas think en el formato de entrada, aunque sin ajuste especifico de razonamiento.
- Emision de llamadas a herramientas en un formato JSON delimitado por etiquetas tool_call, aprendido durante el preentrenamiento (medido en el paso 45.600).
- Aritmetica basica y compuestas: 38,8% en ArithMark-3 y 64,3% en ArithMark-2 en el conjunto evaluado.
- Memoria de segmento experimental para documentos de hasta 32.768 tokens mediante `long_context.py`.
- Conocimiento factual limitado: 77,6% en Fact1000 sin items aritmeticos (azar 25%).
- Multilingue: no; solo ingles.
- Vision, audio y generacion de imagenes: no.

## Casos de uso

- Investigacion en preentrenamiento a pequena escala: sirve como referencia reproducible porque documenta la curva de bits por byte en 22 dominios de The Pile en los pasos 89.818, 45.600 y 29.510, lo que permite comparar recetas de entrenamiento con modelos de tamano similar.
- Linea base en agregacion de documentos: con 2.048 tokens nativos y memoria de segmento de hasta 32.768, puede usarse para resumir o responder preguntas sobre documentos largos mediante `long_context.py`, aunque con calidad limitada por el tamano.
- Evaluacion de tokenizadores: su BPE de dos etapas con 49.105 entradas y 4,56 bytes por token es un caso de estudio util para medir eficiencia de compresion frente a tokenizadores de modelos de 1B o mas.
- Generacion de continuaciones de codigo a nivel de linea o fragmento: obtiene 0,613 bits por byte en el dominio Github de The Pile, un dato competitivo frente a modelos de su rango, adecuado para prototipos de autocompletado de bajo coste.
- Docencia y experimentacion de despliegue: al usar el layout `Qwen3ForCausalLM` sin codigo personalizado, puede cargarse en notebooks o en GPU de consumo para aprender tecnicas de decodificacion, penalizacion de repeticion y evaluacion de modelos.
- Referencia comparativa para modelos pequenos: sus cifras en PIQA (62,5%), BoolQ (59,9%) y COPA (60) permiten usarlo como suelo de comparacion en pruebas de destilacion o en estudios de escalado.
- Investigacion del formato de herramientas: el modelo ha visto ejemplos de llamadas a herramientas y chat, lo que lo hace util para estudiar como un modelo muy pequeno puede aprender la sintaxis de function calling sin ajuste supervisado.

## Benchmarks y rendimiento

Resultados publicados sobre los pesos finales (paso 89.818), en modo zero-shot salvo indicacion; documentos con prefijo EOS, excepto LAMBADA (EOS + `<|im_start|>`) y ARC-Challenge (sin prefijo). "acc / norm" es precision y precision normalizada por longitud. El error estandar indicado es de unos 1,4 puntos sobre 1.000 items.

| Benchmark | Puntuacion |
|---|---|
| Fact1000 (sin items aritmeticos) | 77,6% (75,3%) |
| SciQ, validacion (acc / norm) | 81,2 / 77,9 |
| SciQ, test (acc / norm) | 81,5 / 75,8 |
| ARC-Easy, validacion | 51,1 / 42,8 |
| ARC-Easy, test | 52,7 / 47,4 |
| ARC-Challenge, validacion | 21,7 / 27,1 |
| ARC-Challenge, test | 25,4 / 28,6 |
| LAMBADA (precision; perplejidad) | 43,1; 6,95 |
| Pile bits per byte (22 dominios, media ponderada por bytes) | 1,022 |
| Pile bits per byte (media de dominios) | 1,169 |
| WikiText bits per byte | 1,030 |
| HellaSwag (acc / norm) | 29,5 / 32,4 |
| PIQA | 62,5 / 63,4 |
| WinoGrande | 52,8 |
| OpenBookQA | 17,4 / 26,0 |
| BoolQ | 59,9 / 61,6 |
| COPA (100 items) | 60 |
| MMLU 5-shot (14.042 preguntas) | 25,5 ± 0,7 |
| RACE (acc / norm) | 29,8 / 33,5 |
| CommonsenseQA (acc / norm) | 28,3 / 31,1 |
| LogiQA (acc / norm) | 21,8 / 27,8 |
| WSC273 | 56,0 |
| TruthfulQA (mc1; mc2) | 21,4; 37,4 |
| ArithMark-3 (acc / norm) | 38,8 / 38,4 |
| ArithMark-2 (acc / norm) | 64,3 / 63,9 |

Comparativa de bits por byte en The Pile (22 dominios, media ponderada por bytes) publicada por el autor:

| Modelo | Pile bits per byte |
|---|---|
| Zenyx-Mini-Base (paso 89.818) | 1,022 |
| Zenyx-Mini-Base (paso 45.600) | 1,041 |
| Zenyx-Mini-Base (paso 29.510) | 1,056 |
| BetterGPT-150M | 1,066 |
| Muse2-230M | 1,193 |
| Zenyx-V3 | 0,999 |

Las comparativas por dominio incluidas en la model card (ArXiv, Books3, FreeLaw, Github, PubMed Central, Wikipedia y otros) estan disponibles en el repositorio en la seccion detallada de The Pile. Las metricas de aritmetica, uso de herramientas y memoria de segmento se midieron en el paso 45.600 y no se repitieron sobre los pesos finales.

## Requisitos de hardware

- VRAM estimada: con 151 M de parametros en fp32 los pesos ocupan unos 604 MB; en fp16 unos 302 MB. En la practica, la decodificacion puede consumirse con muy poca memoria adicional de activaciones; el autor recomienda pesos fp32 con `torch.autocast("cuda", dtype=torch.float16)`.
- GPU recomendadas: ninguna GPU de datacenter es necesaria. El autor entreno sobre dos NVIDIA Tesla T4 (16 GB) y ejecuto etapas cortas en B200 y B300. Cualquier GPU con 2 GB o mas de VRAM de sobra, incluidas GTX 1650 o superiores.
- GPU de consumo: cabe holgadamente en cualquier tarjeta de consumo moderna (RTX 3060, RTX 4090, etc.) y, dado su tamano, tambien en CPU con `transformers` para inferencia puntual.
- Opciones de despliegue: la model card solo documenta `transformers` y scripts propios (`inference.py`, `long_context.py`) mas descarga via `huggingface_hub`. No se publican pesos GGUF, por lo que no hay instrucciones oficiales para `llama.cpp` u Ollama; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints del Hub, aunque sin guia verificada.
- Latencia y throughput: no disponible.
- Notas de inferencia: usar penalizacion de repeticion de aproximadamente 1,1 (configurada en `generation_config.json`); la decodificacion voraz entra en bucles con texto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento de referencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenyx-Mini-Base | 151,0 M (+1,2 M de memoria de segmento) | 2.048 tokens (32.768 con memoria de segmento) | Apache-2.0 | Pile bits per byte 1,022; MMLU 25,5; HellaSwag 29,5 | Hugging Face (repo `Arko007/Zenyx-Mini-Base`) |
| BetterGPT-150M | ~150 M | No disponible | No disponible | Pile bits per byte 1,066 | No disponible |
| Muse2-230M | ~230 M | No disponible | No disponible | Pile bits per byte 1,193 | No disponible |
| Zenyx-V3 | No disponible | No disponible | No disponible | Pile bits per byte 0,999 | No disponible |

Los tres comparadores proceden de la tabla de bits por byte de la propia model card. No se dispone de datos de licencia, contexto ni disponibilidad para ellos.

## Limitaciones y advertencias

- Modelo base: no esta ajustado a instrucciones; produce continuaciones de texto y no sigue ordenes de forma fiable. Para conversacion el autor recomienda Zenyx-Mini.
- Know-how limitado por escala: MMLU 25,5%, HellaSwag 29,5%, WinoGrande 52,8% y OpenBookQA 17,4% indican conocimiento y sentido comun muy por debajo de modelos de 1B o mas.
- Riesgo de alucinacion alto: al ser un modelo de 151 M con datos limitados, generara afirmaciones factuales incorrectas con frecuencia (TruthfulQA mc1 21,4%).
- Sesgos: no disponible; no se publican analisis de sesgo ni de contaminacion, salvo la observacion del autor de que ARC y SciQ de test entraron en la mezcla de entrenamiento.
- Contexto: el nativo de 2.048 tokens es corto; la extension a 32.768 depende de un modulo de memoria de segmento experimental de 1,2 M de parametros y su calidad no esta cuantificada en los pesos finales.
- Idioma: solo ingles; no hay garantia de comportamiento en castellano ni en otros idiomas.
- Decodificacion: la generacion voraz produce bucles con textos largos; se recomienda penalizacion de repeticion de ~1,1.
- Licencia Apache-2.0: permite uso comercial y modificacion sin restricciones practicas; no obstante, la calidad del modelo lo hace inadecuado para tareas de produccion sensibles.
- Tamano del repositorio: el metadato del Hub indica 1.581,9 GB de tamano de repo, lo que obliga a descargar archivos concretos (`model.safetensors`, `inference.py`, `long_context.py`) en lugar de clonar el repositorio completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arko007/Zenyx-Mini-Base
- Variante conversacional Zenyx-Mini: https://huggingface.co/Arko007/Zenyx-Mini
- Otros enlaces (articulo, paper, demo): no disponible
