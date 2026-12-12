# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 es una compilación en precisión bf16 para Apple Silicon (formato MLX) de una edición del modelo Qwen4-35B-A3B de Qwen en la que se han ablacionado las direcciones de rechazo. Lo publica el usuario donedynamics y se distribuye bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) con 35 mil millones de parámetros nominales y 3 mil millones activos por token, y una ventana de contexto de 1.048.576 tokens.

El interés de esta ficha reside en dos aspectos. Por un lado, es una versión "uncensored" (sin rechazos) del modelo original: según el autor, rechaza 0 de 100 peticiones en un test de comportamientos dañinos, frente a unas 90 del modelo de serie. Por otro, incluye una receta de cuantización específica para esta arquitectura y una cabeza de predicción multi-token (MTP) que acelera la decodificación especulativa. Está pensado exclusivamente para texto y para ejecutarse en hardware Apple (M3 Ultra y superiores).

La relevancia actual viene de que `mlx-lm` en versión estable (0.32.2) todavía no reconoce la arquitectura `qwen4_moe`; hace falta una rama con un pull request abierto. Además, el modelo ocupa 112,8 GB en disco y requiere unos 113,6 GB de memoria en contexto de 16K, por lo que solo es viable en equipos con memoria unificada muy alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), con mezcladores de hiperconexión entre cuatro flujos residuales; cabeza MTP para decodificación especulativa |
| Parametros totales | 56.376.690.595 (según safetensors); el autor lo denomina "35B" |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | bf16 (esta build); también existen builds 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | no disponible (la model card no detalla idiomas; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 35B de parámetros nominales y 3B activos por token, construida sobre la arquitectura `qwen4_moe`. Un detalle técnico destacado por el autor es la presencia de mezcladores de hiperconexión que combinan cuatro flujos residuales; estos módulos son especialmente sensibles a la cuantización y se mantienen en bf16 en las recetas de 4 bits. El checkpoint incorpora además una cabeza de predicción multi-token (una capa MoE, 31 tensores, subida por Qwen el 2026-12-07) que permite decodificación especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada, de modo que cada token sigue siendo elegido por el modelo completo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Respecto a la edición "uncensored", el autor indica que leyó las direcciones de rechazo del modelo de serie, buscó la intensidad de edición contra un presupuesto de deriva medido y verificó el resultado en cada precisión con el modo de razonamiento activado y desactivado. No se detalla el procedimiento exacto de ablación más allá de esta descripción.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat propia.
- Modo de razonamiento ("thinking mode") activado por defecto en la plantilla de chat; se puede desactivar con `enable_thinking=False` para respuestas directas.
- Razonamiento aritmético y matemático básico (verificado en las pruebas de sanidad del autor).
- Generación de código y salida estructurada en JSON (verificado en pruebas de sanidad).
- Capacidad multilingüe parcial: las pruebas incluyen turco y ruso, aunque no hay listado oficial de idiomas.
- Decodificación especulativa mediante cabeza MTP, con aceleración medida de 46,9 a 121,9 tok/s en M3 Ultra.
- Solo texto: no soporta visión (el autor remite a una variante VL para imágenes).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar el comportamiento sin rechazos frente al original (0/100 frente a ~90/100 en el test de comportamientos dañinos), útil para analizar direcciones de rechazo y deriva.
- Procesamiento de documentos largos en local: con 1.048.576 tokens de contexto, se pueden analizar libros completos, expedientes o bases de código en un solo prompt en un Mac Studio con memoria suficiente.
- Generación de código en un flujo de trabajo de escritorio: la verificación de sanidad incluye código y JSON, por lo que puede integrarse en asistentes locales de desarrollo sobre Apple Silicon.
- Evaluación de cuantizaciones: las builds 4-bit, 6-bit y 8-bit con métricas de perplejidad y velocidad publicadas permiten estudiar el compromiso entre calidad y memoria en arquitecturas MoE.
- Experimentación con decodificación especulativa: la cabeza MTP y su integración en oMLX sirven para medir aceptación de borradores y aceleración en hardware Apple.
- Traducción y generación multilingüe ligera: las pruebas con turco y ruso sugieren uso en tareas multilingües, aunque sin garantías formales de cobertura.
- Despliegue de un asistente conversacional sin filtros en entornos controlados de investigación, donde el operador asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas propias de perplejidad, velocidad y pruebas de sanidad:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit | 35,7 GB | 61,4 tok/s | 55,3 tok/s | 2608,0 tok/s | 38,3 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 45,2 GB | 53,2 tok/s | 48,4 tok/s | 2542,3 tok/s | 47,8 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,5 tok/s | 2597,7 tok/s | 61,6 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 111,1 GB | 46,9 tok/s | 43,0 tok/s | 2608,7 tok/s | 113,6 GB | 9,069 (+0,000) | 6/6 |

Medido en Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y `mlx` 0.32.5; decodificación greedy de 128 tokens. La perplejidad se calcula sobre 64 muestras fijas de 512 tokens; el bf16 de la familia es 9,069 ± 0,154, por lo que diferencias menores a un error estándar son ruido. La velocidad con MTP en bf16 alcanza 121,9 tok/s (4K de prompt, sin modo de razonamiento). El autor advierte que son ejecuciones únicas en una sola máquina, no una suite de benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada: 113,6 GB en bf16 con contexto de 16K; 38,3 GB para la build 4-bit, 47,8 GB para 6-bit y 61,6 GB para 8-bit.
- GPU recomendadas: Apple M3 Ultra con 512 GB es el equipo de referencia del autor; por tamaño, se necesita memoria unificada de al menos ~128 GB para bf16 y ~48 GB para 4-bit.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en la mayoría de equipos Apple de gama media; la build 4-bit requiere al menos un Mac con 64 GB de memoria unificada.
- Despliegue: `mlx-lm` (rama `qwen4-moe` del pull request ml-explore/mlx-lm#2140, commit `7b35ab57159442082a64f0a8282ea61b4940cd17`) con `tiktoken` y `xgrammar`; también oMLX (`brew install jundot/omlx/omlx`) con soporte MTP. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,9 tok/s en decodificación bf16 (43,0 tok/s a 16K de contexto) y 2608,7 tok/s de prefill a 16K; hasta 121,9 tok/s con MTP en bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 | 56,4B totales, 3B activos | 1.048.576 | Apache 2.0 | MLX, Apple Silicon | Edición sin rechazos, con MTP |
| Qwen4-35B-A3B (base) | 35B nominales, 3B activos | 1.048.576 | Apache 2.0 | Pesos originales de Qwen | Modelo de serie; rechaza ~90/100 en el test del autor |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 56,4B totales, 3B activos | 1.048.576 | Apache 2.0 | MLX, Apple Silicon | Misma edición, 35,7 GB, perplejidad 9,173 |
| Qwen4-35B-A3B-DD-Uncensored-MLX-8bit | 56,4B totales, 3B activos | 1.048.576 | Apache 2.0 | MLX, Apple Silicon | Misma edición, 59,0 GB, perplejidad 9,042 |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento con alternativas de otros fabricantes; la comparación se limita a las variantes del mismo autor y al modelo base.

## Limitaciones y advertencias

- Modelo "uncensored": el autor reporta 0 rechazos en 100 peticiones de comportamientos dañinos, frente a ~90 del original. No debe desplegarse en aplicaciones de cara al público sin filtros externos y revisión legal.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación publicada de fidelidad factual.
- No hay listado oficial de idiomas soportados; las pruebas multilingües se limitan a turco y ruso.
- Solo texto: no procesa imágenes.
- Requiere código remoto de tokenizador (`trust_remote_code`) y una rama no fusionada de `mlx-lm`; la API puede cambiar cuando se integre el pull request.
- El modo de razonamiento está activado por defecto; con `max_tokens` pequeño puede devolver solo razonamiento sin respuesta, por lo que conviene usar `enable_thinking=False` en producción.
- La cabeza MTP se entrenó sobre el modelo original y no se reentrenó tras la ablación; la aceptación medida es la del build.
- Las métricas de rendimiento son ejecuciones únicas en una sola máquina, no una suite reproducible.
- La licencia Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede incumplir políticas de plataformas o normativa aplicable según el caso de uso.
- El repositorio ocupa 223,8 GB y el checkpoint bf16 112,8 GB en disco; la descarga y el almacenamiento son costosos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
