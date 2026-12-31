# mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT

## Resumen

MiniCPM5-15B-A2.5B-GPU-LiteRT es una cuantización a 4 bits del modelo open source MiniCPM5-15B-A2.5B de OpenBMB, empaquetada en un único archivo LiteRT-LM para ejecutarse sobre la GPU de Macs con Apple Silicon. El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 15.000 millones de parámetros totales, de los cuales unos 2.500 millones se activan por token, lo que permite una inferencia notablemente más económica que un modelo denso de tamaño equivalente.

Es relevante porque muestra una vía práctica de despliegue local de modelos MoE grandes en hardware de consumo: el archivo `MiniCPM5-15B-A2.5B_int4_gpu_8k.litertlm` ocupa 7,63 GB y ofrece una ventana de contexto de 8.192 tokens (prompt más respuesta). El autor ha medido velocidad y precisión en hardware real (M4 Max, M5 Max y A100), publicando tanto los aciertos como los fallos, incluida la tendencia de las cuantizaciones a 4 bits a no detener el modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, según la doctrina base de MiniCPM5 |
| Parametros totales | 15B (15.000 millones) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 8.192 tokens en el archivo principal (`_int4_gpu_8k.litertlm`); 16.384 tokens en el repositorio hermano MiniCPM5-15B-A2.5B-16k-LiteRT; 2.048 tokens en los tres archivos antiguos |
| Tipos de cuantizacion | int4 (archivo principal, 7,63 GB); fp32 (archivos anteriores, 8,29 GB) |
| Idiomas soportados | No disponible (no especificado en la model card ni en las etiquetas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); repositorio de 40,8 GB |

## Arquitectura y entrenamiento

El modelo base, MiniCPM5-15B-A2.5B de OpenBMB, sigue una arquitectura Mixture-of-Experts: de los 15B de parámetros totales solo se activan aproximadamente 2,5B por cada token generado, lo que reduce el coste de inferencia respecto a un denso de 15B. Esta ficha corresponde a una cuantización a int4 de esos pesos, preparada por `mlboydaisuke` para el runtime LiteRT-LM de Google AI Edge, específicamente para ejecución en GPU de Apple Silicon (backend `Backend.GPU()`).

La model card no documenta los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo fases de RLHF, DPO u otras técnicas de ajuste. Sí se describe el comportamiento del modo de razonamiento: el modelo genera etiquetas think antes de responder, y ese razonamiento puede desactivarse con `--thinking false` o `ThinkingConfig(enable_thinking=False, thinking_token_budget=0)`. No se detallan innovaciones técnicas adicionales como decodificación especulativa o attention lineal.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo de pensamiento activado de forma predeterminada, controlable mediante `ThinkingConfig` o el flag `--thinking false`.
- Aritmética y cálculo: 999 de 1.000 sumas cortas correctas con pensamiento desactivado, y 1.000/1.000 cuando se pide solo el número.
- Resolución de problemas de palabras: 289 de 300 correctos en GSM8K test 0-299 (pensamiento desactivado, límite de 1.500 tokens).
- Recuperación de información dentro de prompts largos: 30/30 respuestas correctas sobre listas de 3.647 tokens y 25/30 sobre listas de 7.487 tokens.
- Generación de código: la model card incluye ejemplos de escritura de funciones Python mediante la API conversacional.
- Conversación multiturno con gestión explícita de ventana compartida entre prompt y respuesta (8.192 tokens totales).
- Ejecución en GPU de Apple Silicon mediante el runtime LiteRT-LM y API de Python (`litert_lm.Engine`, `create_conversation`, `send_message_stream`).
- No hay evidencia documentada de soporte de tool calling, agentes, visión, audio ni capacidades multilingües en la información disponible.

## Casos de uso

- Despliegue local en Mac para desarrolladores: el archivo `.litertlm` de 7,63 GB permite ejecutar un MoE de 15B con inferencia en GPU (147,57 tokens/s de escritura en M5 Max), sin depender de la nube ni de infraestructura de servidores.
- Asistentes de cálculo y razonamiento aritmético: el modelo acierta 999-1.000 de 1.000 operaciones simples con pensamiento desactivado, por lo que es adecuado para herramientas de cálculo auditable donde la latencia importa (0,383 s hasta el primer token con el archivo ya cargado).
- Análisis de documentos de longitud moderada: con contexto de 8.192 tokens (o 16.384 en el repositorio hermano) y 25-30 aciertos en listas de hasta 7.487 tokens, sirve para resumen y extracción sobre contratos, informes o registros cortos introducidos en el prompt.
- Prototipado rápido con API Python: `litert_lm` expone un `Engine` con conversación en streaming, útil para integrar generación de código (por ejemplo, funciones Python) en scripts de pruebas o notebooks.
- Evaluación comparativa de cuantizaciones: usuarios que quieran medir el coste de la cuantización int4 frente a fp32 o a los pesos 16 bits de OpenBMB pueden reproducir los experimentos publicados (GSM8K, sumas) con los mismos comandos.
- Entornos con requisitos de licencia permisivos: al estar bajo Apache 2.0, puede incorporarse a productos comerciales propietarios siempre que se respeten las condiciones de atribución.
- Formación y demos sobre MoE: permite observar el comportamiento de un MoE de 15B/2,5B activos en hardware de consumo, ilustrando el trade-off memoria/latencia frente a modelos densos.

## Benchmarks y rendimiento

| Test | Este archivo (int4) | Archivo anterior (fp32) |
|---|---|---|
| 1.000 sumas cortas, "Answer briefly." (pensamiento desactivado) | 999 correctas | 959 correctas |
| Las mismas 1.000, solo número | 1.000 correctas | 971 correctas |
| GSM8K test 0-299, máximo 1.500 tokens | 289 correctas | 284 correctas |
| Respuestas GSM8K sin terminar | 5 | 3 |
| GSM8K test 0-99 con pensamiento activo (máx. 3.700-4.096 tokens) | 94 correctas, 2 erróneas, 4 sin respuesta | Pendiente de comparación detallada (el original 16 bits obtiene 94/2/4 con máximo 3.700 tokens) |

Muestreo con valores de `generation_config.json` (temperatura 1.0, top-p 0.95, top-k 40) sobre 40 preguntas: este archivo obtuvo 35 correctas y 3 sin respuesta, frente a 37 correctas y 2 sin respuesta de los pesos originales. En una misma pregunta repetida diez veces, este archivo no terminó dentro de 3.700 tokens en 8 de 10 intentos, frente a 4 de 10 con los pesos originales. El autor advierte que la muestra es pequeña y no permite concluir diferencias significativas (p = 0,33 en la comparación de GSM8K).

Rendimiento en M5 Max (litert-lm-api 0.21.0, contexto 2.048, 1.024 de entrada, 128 de salida, dos ejecuciones, se muestran los peores valores):

| Métrica | Este archivo (int4) | Archivo anterior (fp32) |
|---|---|---|
| Lectura de prompt (tokens/s) | 2.722 | 1.999 |
| Escritura de respuesta (tokens/s) | 147,57 | 118,82 |
| Primer token tras carga del archivo (s) | 0,383 | 0,521 |

## Requisitos de hardware

- GPU de Apple Silicon obligatoria: el archivo está compilado para el backend GPU de LiteRT-LM. No funciona en CPU; para CPU el autor recomienda el LiteRT-LM oficial de OpenBMB.
- Memoria: macOS llegó a contar hasta 8,5 GB de memoria del proceso (M4 Max, `/usr/bin/time -l`). La Mac probada con menos memoria tiene 64 GB.
- Disco: 15,2 GB libres (7,63 GB del archivo más 7,55 GB de caché generada en el primer arranque).
- Hardware probado: Mac Studio con M4 Max (128 GB, macOS 27.0) con litert-lm 0.20.0, 0.20.1, 0.21.0 y nightly de 2026-12-27; Mac con M5 Max (64 GB, macOS 27.3.1).
- No probado en otras Macs, teléfonos, Windows ni PC con Linux.
- Para las mediciones de precisión se usó también una NVIDIA A100 con litert-lm 0.21.0, pero el archivo está diseñado para GPU de Apple Silicon.
- Despliegue: instalación con `uv tool install litert-lm==0.21.0` o `python3 -m pip install litert-lm==0.21.0` (Python 3.11 o superior), importación con `litert-lm import --from-huggingface-repo` y ejecución con `litert-lm run` o la API Python `litert_lm`.
- Latencia y throughput: 147,57 tokens/s de escritura y 0,383 s hasta el primer token en M5 Max con contexto de 2.048; no hay mediciones a la longitud completa de 8.192 tokens.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-GPU-LiteRT (este) | 15B totales / 2,5B activos | 8.192 (16.384 en el hermano) | Apache 2.0 | Hugging Face, 261 descargas | Solo GPU Apple Silicon, cuantización int4 |
| MiniCPM5-15B-A2.5B-LiteRT (OpenBMB) | 15B totales / 2,5B activos | No disponible | Apache 2.0 | Hugging Face | Versión oficial de LiteRT-LM, incluye CPU |
| MiniCPM5-15B-A2.5B (pesos originales 16 bits) | 15B totales / 2,5B activos | No disponible | Apache 2.0 | Hugging Face | Referencia de precisión; en GSM8K con pensamiento activo obtiene 94/2/4 igual que esta ficha |
| MiniCPM5-15B-A2.5B-16k-LiteRT | 15B totales / 2,5B activos | 16.384 | Apache 2.0 | Hugging Face | Contexto ampliado; el autor indica 39 fallos en 500 sumas |
| Archivos anteriores fp32 (este repositorio) | 15B totales / 2,5B activos | 2.048 | Apache 2.0 | Hugging Face | 8,29 GB cada uno, derivados del LiteRT-LM de OpenBMB; menores en las pruebas de sumas |

## Limitaciones y advertencias

- Las cuantizaciones a 4 bits pueden fallar más al terminar el razonamiento: en GSM8K con pensamiento activo, 4 de 100 respuestas quedaron pensando en el límite; con muestreo, 8 de 10 repeticiones de una misma pregunta superaron 3.700 tokens frente a 4 de 10 con pesos originales. La muestra es pequeña y el autor no afirma significación estadística.
- Incluso con pensamiento desactivado, 5 de 300 respuestas GSM8K no terminaron en esta ficha (3 de 300 en el archivo fp32).
- Limitar el presupuesto de pensamiento no es suficiente: con `--thinking-budget 64`, el modelo continuó razonando dentro de la respuesta en 1 de 3 preguntas.
- Solo GPU y solo texto: no hay soporte documentado de CPU, visión, audio, tool calling ni agentes.
- Contexto compartido: prompt y respuesta comparten los 8.192 tokens; si un mensaje no cabe en lo restante, hay que iniciar una conversación nueva.
- Idiomas soportados no disponibles en la información: no se garantiza calidad multilingüe.
- Riesgo de alucinación no medido específicamente; los benchmarks se centran en aritmética y GSM8K, no en tareas abiertas.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso de cambios; los pesos base proceden de OpenBMB, bajo la misma licencia.
- Comportamiento no verificado en otras Macs, Windows, Linux ni dispositivos móviles.
- El repositorio pesa 40,8 GB por incluir tres archivos antiguos de 8,29 GB además del archivo principal; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-GPU-LiteRT
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Versión oficial LiteRT-LM de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-LiteRT
- Repositorio de contexto ampliado: https://huggingface.co/mlboydaisuke/MiniCPM5-15B-A2.5B-16k-LiteRT
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
