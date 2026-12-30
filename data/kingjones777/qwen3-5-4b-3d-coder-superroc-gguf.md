# kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-3D-Coder-SuperRoc-GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario kingjones777 a partir de ccore/Qwen3.5-4B-3D-Coder, un ajuste fino independiente de Qwen/Qwen3.5-4B orientado a programación general con énfasis en escenas 3D interactivas. CCORE desarrolla el modelo base; kingjones777 produce los archivos cuantizados optimizados para GPUs AMD y el motor Super Roc que los ejecuta. El modelo base no es una versión oficial de Qwen, según declara su autor.

La relevancia del repositorio está en el rendimiento medido sobre Strix Halo (Ryzen AI Max+ 395, gfx1151): con el archivo FAST y decodificación especulativa mediante el drafter DFlash2 de oneiron-dev, se alcanzan hasta 3.724 tok/s de procesamiento de prompt y 210 tok/s de generación, con una tasa del 93,8 % de coincidencia de siguiente palabra respecto al modelo en precisión completa. Los tamaños se sitúan entre 2,4 y 2,9 GB por archivo, lo que permite ejecutar un modelo de 4,2 mil millones de parámetros con 131.072 tokens de contexto en un chip integrado de memoria unificada.

El repositorio acumula 712 descargas y se actualizó el 30 de diciembre de 2026 con tres archivos nuevos (LEAN, FAST y COHERENT), cada uno acompañado de su archivo .recipe.json con los parámetros de inferencia medidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes; modelo base derivado de Qwen3.5-4B; cuantización GGUF con tensores ROCmFP4 y ROCmFP5 |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de despliegue) |
| Tipos de cuantización | ROCmFP4 (4,25 bits/peso), ROCmFP5, mezcla 4 y 6 bits a 4,61 bits/peso de media (ROCmFP4 + Q6_K + Q8_0 + FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivos .recipe.json asociados) |
| Tamaño de archivos | LEAN 2,4 GB; FAST 2,7 GB; COHERENT 2,9 GB; repositorio total 10,5 GB |
| Librería | gguf |
| Modelo base | ccore/Qwen3.5-4B-3D-Coder |
| Motor de inferencia | Super Roc (desde 0.28.1) |
| Decodificación especulativa | DFlash2 drafter de oneiron-dev (qwen3.5-4b-dflash2-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-4B realizado por CCORE, orientado a código con foco en escenas 3D interactivas. La cuantización publicada aquí conserva atención y capas feed-forward en ROCmFP4 (4,25 bits/peso, un factor de escala por cada 32 pesos), embeddings de entrada en Q6_K (6,56 bits/peso), capas recurrentes en Q8_0 y (para normas y escalas) en FP32. El promedio resultante es de 4,61 bits por peso, con 2,42 GB de tamaño.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni otras técnicas de alineamiento del modelo base. La innovación técnica destacable está en la capa de inferencia: el repositorio está diseñado para ejecutarse en Super Roc, un motor de inferencia nativo para Strix Halo (gfx1151), con soporte experimental en RDNA 3 (gfx1100 a gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). La decodificación especulativa se delega en el drafter DFlash2 de oneiron-dev.

## Capacidades

- Generación de texto y código, con foco declarado en programación interactiva y escenas 3D.
- Modo razonamiento («thinking») configurable por petición mediante chat_template_kwargs.enable_thinking; en los comandos de ejemplo aparece desactivado con --think off.
- Conversación multi-turno con etiqueta «conversational» en el Hub.
- Compatibilidad con endpoints HTTP (tag endpoints_compatible) al servirse con Super Roc.
- Contexto largo de hasta 131.072 tokens, con ajuste automático al contexto máximo que quepa en memoria si no se especifica --context.
- Decodificación especulativa integrada en el motor Super Roc.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Programación asistida con contexto largo: el modelo acepta hasta 131.072 tokens de contexto, lo que permite pasar repositorios completos o ficheros extensos junto con la instrucción. Adecuado para tareas de refactorización y revisión de código en una sola petición.
- Generación de escenas 3D interactivas: el modelo base está específicamente ajustado para programación orientada a escenas 3D, por lo que encaja en flujos de generación de código para motores 3D, scripts de animación o descripciones de escena procedurales.
- Chat de programación en local sobre hardware AMD: con 2,4 a 2,9 GB por archivo cabe en equipos con memoria unificada de 16 GB o más, lo que permite ejecutar asistencia de código sin salida a red externa.
- Procesamiento de documentos técnicos largos: el modelo se midió con documentos de hasta 46.000 tokens; su uso típico incluiría resumen, extracción estructurada y preguntas sobre manuales técnicos extensos.
- Desarrollo de aplicaciones con API local: Super Roc expone un servidor HTTP (superroc serve) con nombres de modelo configurables, lo que permite integrar el modelo en aplicaciones propias mediante peticiones a 127.0.0.1:8080.
- Evaluación de cuantizaciones en GPUs AMD: el repositorio incluye los archivos .recipe.json con las configuraciones exactas medidas, lo que permite reproducir los resultados y comparar calidades entre LEAN (91,7 % de coincidencia con el modelo en precisión completa), FAST (93,8 %) y COHERENT (95,6 %).
- Pruebas de rendimiento en RDNA 3, RDNA 3.5 y RDNA 4: la versión de previsualización de Super Roc (amd-preview-1) permite validar el modelo en otras GPUs AMD. El autor solicita reportes de compatibilidad en el número de issue 4 del repositorio.

## Benchmarks y rendimiento

Rendimiento medido sobre Ryzen AI Max+ 395 (gfx1151), 128 GB de memoria, perfil de energía «performance» (aproximadamente 140 W en carga), modo thinking desactivado, temperatura 0, una petición simultánea y caché de prompt vacía:

| Archivo | Tamaño | Procesamiento de prompt (máx.) | Generación (máx.) | Coincidencia con el modelo original |
|---|---:|---:|---:|---:|
| LEAN (ROCmFP4, w3) | 2,4 GB | 4.183 tok/s | 245 tok/s | 91,7 % |
| FAST (ROCmFP5, w3) | 2,7 GB | 3.724 tok/s | 210 tok/s | 93,8 % |
| COHERENT (ROCmFP5, w3) | 2,9 GB | 3.674 tok/s | 207 tok/s | 95,6 % |

Detalle por tipo de texto (prompt/generación en tok/s):

| Archivo | Prosa 4K | Código 4K | Prosa 32K | Código 32K |
|---|---:|---:|---:|---:|
| LEAN | 4.149 / 76,0 | 4.183 / 130,0 | 3.255 / 77,7 | 2.949 / 111,7 |
| FAST | 3.724 / 80,3 | 3.697 / 121,3 | 2.921 / 67,4 | 2.687 / 93,5 |
| COHERENT | 3.674 / 85,5 | 3.645 / 111,5 | 2.873 / 67,3 | 2.656 / 90,1 |

Otras métricas publicadas:

| Métrica | Valor |
|---|---|
| Perplejidad en documento técnico inglés de 11K tokens (contexto 4096) | 10,80 (Q4_K_M estándar del mismo modelo: 10,78) |
| Procesamiento de prompt (Super Roc 0.20.0, archivo anterior) | 3.311,6 tok/s (p1k), 3.387,5 tok/s (p8k) |
| Generación (Super Roc 0.20.0, archivo anterior) | 67,2 tok/s (68,2 tok/s en código) |
| Tiempo de carga (archivo anterior) | 4 s |

La métrica de «coincidencia con el modelo original» se comparó sobre 10.341 posiciones de prosa en inglés, código y conversaciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 2,4 y 2,9 GB para los pesos según el archivo. Con contexto de 131.072 tokens se requiere memoria adicional para la caché KV; las cifras exactas no están disponibles.
- Hardware principal de destino: Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria unificada, perfil «performance» y aproximadamente 140 W en carga.
- GPUs AMD soportadas en previsualización: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estos chips.
- GPUs NVIDIA: no disponible; el repositorio y el motor Super Roc están orientados a AMD.
- Si cabe en GPU de consumo: cabe en cualquier GPU AMD con al menos 4 GB de memoria libre para el archivo LEAN, aunque el rendimiento no está publicado en esas configuraciones. En GPUs con menos memoria que el modelo se pueden mantener capas en memoria del sistema a costa de velocidad.
- Opciones de despliegue: Super Roc (superroc serve), versión 0.28.1 o posterior para los archivos nuevos. No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Decodificación especulativa: requiere descargar además qwen3.5-4b-dflash2-Q4_K_M.gguf de oneiron-dev/Qwen3.5-4B-DFlash2-GGUF.
- Latencia y throughput: medidos en Strix Halo. Generación de 67 a 245 tok/s según archivo y tipo de texto; procesamiento de prompt de 2.656 a 4.183 tok/s. No hay mediciones en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento / notas |
|---|---|---|---:|---|---|
| kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF | 4,2 B | 131.072 | Apache-2.0 | GGUF (ROCmFP4/FP5) | Hasta 4.183 tok/s prompt y 245 tok/s generación en Strix Halo; coincidencia 91,7-95,6 % con el original |
| ccore/Qwen3.5-4B-3D-Coder | 4,2 B (precisión completa) | no disponible | no disponible | safetensors (precisión completa) | Es el modelo base; no se publican cifras de rendimiento en la información disponible |
| Qwen/Qwen3.5-4B | 4 B | no disponible | no disponible | no disponible | Modelo original de Qwen; el ajuste de CCORE no es oficial |
| Stock Q4_K_M del mismo modelo | 4,2 B | 4.096 (medición de perplejidad) | Apache-2.0 | GGUF | Perplejidad 10,78 frente a 10,80 del archivo ROCmFP4 |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento publicado corresponde exclusivamente a Strix Halo (gfx1151). No hay cifras para RDNA 3, RDNA 3.5 ni RDNA 4; el soporte en esas arquitecturas es de previsualización.
- Existe pérdida de fidelidad respecto al modelo en precisión completa: LEAN conserva aproximadamente el 91,7 % de las predicciones de siguiente palabra del modelo original; FAST, el 93,8 %; COHERENT, el 95,6 %. Para usos sensibles a la calidad conviene preferir COHERENT.
- El tag «3D-Coder» indica un ajuste orientado a programación y escenas 3D; no se documenta su cobertura en otras tareas.
- No hay datos publicados sobre idiomas soportados, sesgos, tasas de alucinación ni uso de datos de entrenamiento.
- La licencia Apache-2.0 se aplica al repositorio de cuantizaciones; la licencia del modelo base y del modelo Qwen subyacente no se especifica en la información disponible. En producción conviene verificar las condiciones del modelo base antes de redistribuir.
- El repositorio requiere un motor propio, Super Roc, y un drafter externo para la decodificación especulativa; no se indica compatibilidad con los motores de inferencia GGUF más extendidos (llama.cpp, Ollama).
- En GPUs con memoria inferior al modelo se delegan capas a memoria del sistema, con reducción de velocidad.
- Los archivos .recipe.json contienen la configuración con la que se midió cada archivo; usar parámetros distintos de los medidos puede alterar tanto el rendimiento como la calidad.
- El autor advierte de que los archivos deben usarse con Super Roc 0.28.1 o posterior para los nuevos; versiones anteriores no son compatibles con los archivos LEAN, FAST y COHERENT.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-3D-Coder-SuperRoc-GGUF
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Drafter DFlash2: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Motor Super Roc (release 0.28.1): https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Motor Super Roc (repositorio): https://github.com/kingjones30/superroc
- Build de previsualización para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Repositorio de benchmarks Strix: https://github.com/JohannesBertens/strix-benchmarks
- Issues del motor Super Roc (reporte de compatibilidad): https://github.com/kingjones30/superroc/issues/4
