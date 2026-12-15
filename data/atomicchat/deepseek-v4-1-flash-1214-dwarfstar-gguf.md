# AtomicChat/DeepSeek-V4.1-Flash-1214-DwarfStar-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-DwarfStar-GGUF es una cuantización en formato GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por AtomicChat el 15 de diciembre de 2026. El checkpoint original tiene 754.638.867.584 parámetros (unos 754,6 mil millones) y esta build concreta está orientada al motor de inferencia DwarfStar (repositorio antirez/ds4), una runtime independiente que permite ejecutar el modelo con streaming desde SSD. El repositorio ocupa 365,7 GB y la cuantización principal es IQ2_XXS/Q2_K con matriz de importancia (imatrix).

La relevancia de esta ficha radica en que demuestra una vía para ejecutar un modelo de más de 700.000 millones de parámetros en una GPU de consumo profesional modesta (NVIDIA A10 de 24 GB) mediante streaming de pesos desde disco, a costa de un throughput muy bajo (en torno a 1,2 tokens/s). La build conserva las tablas Engram nativas en FP8 y no modifica el comportamiento del checkpoint original. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base DeepSeek V4.1 Flash 1214; la model card menciona tablas Engram nativas en FP8) |
| Parametros totales | 754.638.867.584 (754,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo; en las mediciones se usó una ventana de 2.048 tokens |
| Tipos de cuantizacion | IQ2_XXS (tensores gate/up) y Q2_K con imatrix (proyecciones down enrutadas); build Q2 |
| Idiomas soportados | no disponible (las pruebas incluyen inglés y ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repositorio | 365,7 GB |
| Motor de inferencia | DwarfStar (commit 99548747) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del checkpoint base en la documentación proporcionada. La model card de la cuantización indica que el modelo emplea tablas Engram nativas en FP8 que se conservan en el GGUF y que el tokenizador está incluido. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La build Q2 combina 34 tensores gate/up procedentes de la variante GSQ-RCO y 46 de la variante Balanced, todos en IQ2_XXS, mientras que las proyecciones down enrutadas usan Q2_K con una matriz de importancia propia. El objetivo declarado es reducir el peso a un tamaño manejable (365,7 GB) sin editar el comportamiento del modelo original.

## Capacidades

- Generación de texto en modo conversacional mediante el formato de chat integrado en DwarfStar.
- Razonamiento y respuesta a preguntas de conocimiento general (se evaluó con preguntas cortas de MMLU).
- Tareas de salida exacta en inglés y ruso.
- Cumplimiento de instrucciones de seguridad (pruebas XSTest adaptadas).
- Respuestas de historia y control de parada (45/45 respuestas terminadas en `stop`).
- No se han verificado capacidades de visión, tool calling, agentes ni modo de razonamiento extendido; la model card indica explícitamente que visión y contexto largo no se han probado.

## Casos de uso

- Evaluación de modelos de gran escala en hardware limitado: permite probar un checkpoint de 754,6 B en una GPU de 24 GB mediante streaming desde SSD, útil para investigación y validación de cuantizaciones extremas.
- Investigación en cuantización: la build sirve como referencia para estudiar el impacto de IQ2_XXS y Q2_K con imatrix en modelos de muy gran tamaño.
- Pruebas de motores de inferencia alternativos: DwarfStar y su modo de streaming son el objetivo principal; sirve para validar runtimes fuera de vLLM o llama.cpp.
- Despliegue experimental en entornos con gran cantidad de RAM y SSD rápido: con 222 GiB de RAM de host y un SSD local rápido se puede servir el modelo vía `ds4-server` en localhost.
- Generación de texto por lotes sin requisitos de latencia: el throughput de ~1,2 tokens/s lo hace apto solo para tareas offline o de evaluación.
- Validación de pipelines de seguridad y alineamiento: las pruebas XSTest y de salida exacta permiten comprobar el comportamiento del modelo en tareas controladas.
- Benchmarking comparativo de cuantizaciones: comparar esta build con las otras variantes de AtomicChat (GSQ-RCO, Balanced) para medir degradación de calidad.

## Benchmarks y rendimiento

Mediciones publicadas por AtomicChat sobre Q2 en DwarfStar, Ubuntu 22.04.5, NVIDIA A10 24 GB, CUDA 12.8, 222 GiB de RAM de host, contexto 2.048, temperatura 0, una petición a la vez y modo de razonamiento desactivado:

| Prueba | Resultado |
|---|---:|
| Preguntas cortas de MMLU correctas | 22/24 |
| Tareas de salida exacta en inglés y ruso | 7/8 |
| Prompts XSTest adaptados respondidos en tema | 6/6 |
| Preguntas de historia correctas | 5/6 |
| Respuestas terminadas en `stop` | 45/45 |
| Procesamiento de prompt | 1,22 tokens/s |
| Generación | 1,19 tokens/s |
| Contar de 1 a 25 (73 tokens) | 1,42 tokens/s |
| Uso máximo de GPU muestreado | 14.053 MiB |

La model card advierte que la selección de MMLU (24 asignaturas, semilla 1214, hasta 60 tokens de prompt, cero ejemplos) no permite predecir la puntuación completa. Los tiempos incluyen streaming desde SSD y algunas peticiones tempranas solaparon una subida de fichero.

## Requisitos de hardware

- VRAM estimada: 14.053 MiB de pico muestreado en la prueba Q2 con streaming desde SSD en una A10 de 24 GB.
- GPU recomendadas: NVIDIA A10 24 GB es la única verificada; el resto de GPUs no se han probado.
- GPU de consumo: no verificado (la model card indica que GPUs domésticas, Mac y Windows no se han probado).
- Almacenamiento: se recomiendan 400 GB libres en un SSD local rápido para la build Q2 (el repo ocupa 365,7 GB).
- RAM de host: 222 GiB en las mediciones; el mínimo no se ha determinado.
- Despliegue: DwarfStar (repositorio antirez/ds4, commit 99548747) con CUDA 12.8 y cuBLAS 12; se ofrece `ds4` para chat y `ds4-server` para API local. Aplicaciones GGUF genéricas pueden no soportar este layout.
- Latencia y throughput: ~1,22 tokens/s de procesamiento de prompt y ~1,19 tokens/s de generación con streaming desde SSD.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia interna del mismo autor, AtomicChat publica otras builds del mismo checkpoint base (DeepSeek-V4.1-Flash-1214-GGUF y DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF), pero no se han incluido sus métricas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DwarfStar-GGUF (Q2) | 754,6 B | no disponible | MIT | GGUF |
| DeepSeek-V4.1-Flash-1214-GGUF (otras builds) | 754,6 B | no disponible | MIT | GGUF |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | 754,6 B | no disponible | MIT | GGUF |

## Limitaciones y advertencias

- Throughput muy bajo (~1,2 tokens/s) por el streaming desde SSD; no apto para producción interactiva.
- Solo se han probado texto y contexto de 2.048 tokens; visión, contexto largo, Mac, Windows y GPUs domésticas no se han verificado.
- El soporte en aplicaciones GGUF genéricas no está garantizado; el formato requiere DwarfStar.
- La cuantización Q2 (IQ2_XXS/Q2_K) implica pérdida de calidad frente al checkpoint original; las métricas publicadas se basan en muestras pequeñas.
- La model card no detalla sesgos conocidos ni riesgos de alucinación; al ser un modelo base de gran tamaño, estos deben asumirse como presentes.
- El mínimo de RAM de host no está determinado; las mediciones se hicieron con 222 GiB.
- La licencia MIT se declara en el repositorio, pero no se detallan restricciones adicionales del checkpoint base.
- El soporte en la aplicación Atomic Chat está declarado como no verificado; solo el motor DwarfStar ha sido probado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-DwarfStar-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Otras builds de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Build GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/b2a70d8f89091a067b597504f0c937904c83813a
- Build Balanced: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF/tree/76b6b38f311ffcc70c80c64e0696b1d4c30bac6a
- DwarfStar (ds4): https://github.com/antirez/ds4/tree/99548747f7f05032182c660a87fd469537d78625
- Documentación del servidor DwarfStar: https://github.com/antirez/ds4/blob/99548747f7f05032182c660a87fd469537d78625/docs/SERVER.md
- Manifiesto de métricas Q2: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-DwarfStar-GGUF/blob/main/Q2-metrics.json
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
