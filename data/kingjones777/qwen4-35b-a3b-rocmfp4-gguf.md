# kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos, publicado por el usuario kingjones777. Incluye visión y tool calling, y está optimizado específicamente para hardware AMD "Strix Halo", en concreto el Ryzen AI Max+ 395 (gfx1151) con memoria unificada de 128 GB.

El autor distribuye tres variantes de pesos cuantizados con ROCmFP4/ROCmFP5 y matriz de importancia (imatrix): LEAN (34,7 GB), FAST (35,0 GB) y COHERENT (35,7 GB). Todas se miden con el motor Super Roc (versiones 0.27.3 o superiores) y comparten un archivo de cabecera MTP (multi-token prediction) y un proyector de visión en BF16.

Su relevancia radica en que demuestra que un MoE de 35B puede ejecutarse localmente en un único chip AMD con memoria unificada a velocidades de lectura de prompt superiores a 4.600 tok/s y de generación cercanas a 200 tok/s, con una coincidencia de ~90-92 % en la siguiente palabra respecto al modelo en precisión completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer, con MTP (multi-token prediction) y visión |
| Parámetros totales | 35B |
| Parámetros activos | ~3B (MoE) |
| Longitud de contexto | Hasta 131.072 tokens (configurable con `--context`) |
| Tipos de cuantización | ROCmFP4 (Q4_0), ROCmFP5, imatrix, Q8_0 (cabecera MTP), BF16 (proyector visión) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una arquitectura MoE con 35B parámetros totales y ~3B activos por token, e incorpora visión y tool calling. Esta ficha distribuye cuantizaciones GGUF construidas a partir del GGUF BF16 y la matriz de importancia (imatrix) del repositorio oficial, en formatos propietarios ROCmFP4 y ROCmFP5 orientados al runtime ROCm de AMD.

El autor añade artefactos específicos para acelerar la inferencia: una cabecera MTP (`mtp-Qwen4-35B-A3B-Q8_0-ROCmFP4-w2-head-compact512.gguf`) usada para decodificación especulativa, y un proyector multimodal (`mmproj-Qwen4-35B-A3B-BF16.gguf`). Cada archivo GGUF incluye su propio `.recipe.json` con los parámetros de ejecución medidos. No se proporciona información sobre composición del dataset de entrenamiento, número de tokens ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto con soporte de contexto largo (hasta 131.072 tokens).
- Razonamiento y generación de código (medido a ~4.688 tok/s de lectura y hasta 203 tok/s de escritura).
- Tool calling / function calling (etiquetado en los tags del modelo).
- Capacidades de visión mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Modo de pensamiento (thinking) configurable ("thinking off" en los benchmarks).
- Decodificación especulativa mediante cabecera MTP.

## Casos de uso

- Asistencia de código en local: un desarrollador con un Ryzen AI Max+ 395 puede ejecutar el modelo a ~190 tok/s de generación en tareas de código, integrándolo en un IDE o CLI sin depender de la nube.
- Chat multi-turno con contexto de 128K: gracias a la ventana de 131.072 tokens, es viable rellenar prompts extensos (los benchmarks usan textos de 3.200 a 46.000 tokens).
- Análisis de documentos con visión: el proyector BF16 permite procesar imágenes locales junto con texto en flujos de OCR o extracción de datos.
- Agentes con tool calling: soporta function calling para construir agentes multi-paso que llamen a APIs o ejecuten herramientas desde el servidor local de Super Roc.
- Despliegue offline en estaciones de trabajo AMD: con memoria unificada de 128 GB no hay que descargar pesos a GPU dedicada; ideal para entornos aislados.
- Evaluación de cuantizaciones: el autor publica métricas de "same next word" (89,9 % LEAN, 90,2 % FAST, 92,4 % COHERENT) para elegir el equilibrio calidad/velocidad según la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica medidas de velocidad de inferencia en hardware específico (Ryzen AI Max+ 395, gfx1151, 128 GB, perfil "performance", ~140 W):

| Variante | Tamaño | Lectura de prompt (máx.) | Generación (máx.) | "Same next word" |
|---|---|---|---|---|
| LEAN (Q4_0-ROCmFP4) | 34,7 GB | 4.688 tok/s | 195,8 tok/s | 89,9 % |
| FAST (ROCmFP4, w3) | 35,0 GB | 4.657 tok/s | 203 tok/s | 90,2 % |
| COHERENT (ROCmFP5, w3) | 35,7 GB | 4.543 tok/s | 181,0 tok/s | 92,4 % |

Por texto (FAST): prosa 4K 4.600 / 98,1 tok/s; código 4K 4.657 / 165,8; prosa 32K 4.513 / 95,3; código 32K 4.357 / 167,6. En runtime HRX experimental a ~140 W: 4.367 tok/s lectura y 136 tok/s escritura.

## Requisitos de hardware

- Memoria unificada: los pesos ocupan ~35 GB, por lo que requieren una máquina con suficiente memoria unificada o VRAM; el autor usa un Ryzen AI Max+ 395 con 128 GB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151). El autor no informa de compatibilidad con GPUs NVIDIA o Apple.
- Runtime obligatorio: Super Roc 0.27.3 o superior para las variantes actuales (0.28.0 o superior para el runtime HRX).
- Opciones de despliegue: `superroc serve` en local (puerto HTTP configurable); no se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Contexto: `--context` reduce la memoria reservada; sin él se reserva el máximo soportado.
- Latencia/throughput: lectura de prompt hasta ~4.688 tok/s y generación hasta ~203 tok/s en hardware de referencia; a 85 W ambos modos bajan a ~3.950 tok/s de lectura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B / ~3B activos | 131.072 | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Esta cuantización ROCmFP4-GGUF | 35B / ~3B activos | 131.072 | Apache-2.0 | Hugging Face (kingjones777) |
| Otras cuantizaciones GGUF de terceros | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables medidos bajo las mismas condiciones.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos están optimizados para AMD Strix Halo (gfx1151) y requieren el motor Super Roc; no se garantiza su funcionamiento en otros runtimes.
- Pérdida de calidad por cuantización: la coincidencia con la siguiente palabra del modelo BF16 es del 89,9-92,4 %, lo que implica divergencias acumuladas.
- El modelo base no documenta aquí su dataset, sesgos ni evaluación de seguridad; no disponible.
- Riesgo de alucinación propio de modelos de lenguaje; no se aportan evaluaciones de fidelidad.
- Idiomas soportados no disponibles.
- El repo pesa 146,7 GB en total (incluye todas las variantes, cabeceras y proyector), aunque cada archivo individual ronda 35 GB.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los runtimes empleados.
- El runtime HRX se describe como experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Super Roc (v0.27.3): https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Motor Super Roc (v0.28.0, runtime HRX): https://github.com/kingjones30/superroc/releases/tag/v0.28.0
- Documentación HRX: https://github.com/kingjones30/superroc/blob/v0.28.0/docs/HRX.md
- Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
