# nbKPS/Inkling-2-Mini-Lean-GGUF

## Resumen

Inkling 2 Mini Lean es una derivación cuantizada y ligeramente ajustada del modelo base thinkingmachines/Inkling-2-Mini, desarrollada por Kith Precision Services (publicada bajo el identificador nbKPS). Se trata de un modelo de mezcla de expertos (MoE) de 24 capas con 128 expertos por capa y 8 activos por token, entrenado originalmente para una ventana de contexto de hasta 1 millón de tokens. Su propósito es permitir la ejecución completa del modelo en una única GPU de 24 GB mediante cuantización agresiva a aproximadamente 3,3 bits por peso, conservando todos los expertos del original sin poda.

La relevancia de esta ficha radica en que demuestra una estrategia de compresión que combina cuantización mixta (IQ2_S, IQ3_S, Q8_0 y F32 selectivo) con un ajuste fino LoRA de bajo rango sobre las proyecciones de salida de atención de las capas 20-23. El resultado es un modelo de 10.748.822.880 bytes que mantiene la arquitectura MoE íntegra y un contexto entrenado de 1M de tokens, orientado a tareas de código, ingeniería de software, uso agéntico de herramientas y razonamiento. Es texto puro: la torre de visión del original no está incluida.

El modelo se distribuye en formato GGUF y requiere un parche específico para llama.cpp (versión b12800) que gestione el ancho de experto rellenado con ceros. Está pensado para desarrolladores que quieran desplegar localmente un MoE de contexto largo en hardware de consumo profesional (RTX 3090) con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), 24 capas (capas 6-17 repetidas tres veces), 128 expertos por capa, 8 activos por token |
| Parámetros totales | no disponible (pesos de 10.748.822.880 bytes a 3,30 bits por peso) |
| Parámetros activos | 8 expertos por token (recuento de parámetros activos no disponible) |
| Longitud de contexto | entrenado hasta 1.000.000 tokens |
| Tipos de cuantización | IQ2_S / IQ3_S en expertos, Q8_0 en atención, embeddings y salida, F32 en cuatro salidas de atención ajustadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con Model Acceptable Use Policy de Thinking Machines Lab para versiones modificadas) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Inkling 2 Mini original: 24 capas con las capas 6 a 17 repetidas tres veces (looping), 128 expertos por capa y 8 expertos activos por token. El ajuste fino consistió en un LoRA de rango 8 aplicado sobre la proyección de salida de atención de las capas 20-23, entrenado con 73 prompts de código, ingeniería de software, uso agéntico de herramientas, razonamiento y formato de respuesta. Las respuestas se generaron con el propio modelo y se conservaron solo las correctas y completas, incluyendo el razonamiento y la respuesta final sin editar; el LoRA se fusionó a precisión completa.

La cuantización emplea una matriz de importancia calculada sobre texto general y sobre texto generado por el propio modelo. Los expertos usan IQ2_S para las proyecciones gate y up de las capas 0-19 e IQ3_S para las capas 20-23; las proyecciones down usan IQ3_S en las capas 0-5 y 20-23, e IQ2_S en las capas 6-19. Atención, embeddings y salida se cuantizan a Q8_0, mientras que las cuatro salidas de atención ajustadas permanecen en F32. Una innovación destacable es el relleno con ceros del ancho de experto: los expertos tienen 1152 de ancho y los bloques IQ2_S/IQ3_S son de 256, por lo que cada proyección down se rellena con columnas de ceros hasta 1280 y la activación de entrada se rellena en tiempo de ejecución, preservando el producto exacto sin relleno. Esto exige un parche específico para llama.cpp.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable ("reasoning effort low" recomendado).
- Generación de código y tareas de ingeniería de software, uno de los focos del ajuste fino.
- Uso agéntico de herramientas y function calling, incluido en los prompts de entrenamiento del LoRA.
- Formato de respuesta estructurado y controlado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad de visión: no incluida (el modelo es solo texto; la torre de visión del original se ha eliminado).
- No se mencionan capacidades de audio ni otras modalidades.

## Casos de uso

- Asistencia de código en local: el modelo puede integrarse en un servidor llama.cpp con `--jinja` para autocompletado y generación de funciones en un flujo de desarrollo, aprovechando su enfoque en código y su ventana de contexto larga para incluir varios ficheros de referencia.
- Agentes autónomos con tool calling: al haber sido ajustado con prompts de uso agéntico de herramientas, puede gestionar bucles de razonamiento y llamadas a funciones en pipelines de automatización, con tres carriles concurrentes de 131.072 tokens cada uno en una RTX 3090.
- Análisis de repositorios completos: con contexto entrenado de 1M de tokens y carriles de 131k tokens, permite revisar documentación extensa, especificaciones o bases de código sin truncar, útil para auditorías y revisiones de código.
- Chat multi-turno de contexto largo: el servidor configurado con `--no-kv-unified` y caché KV en q8_0 permite mantener conversaciones prolongadas con historial extenso en una sola GPU de 24 GB.
- Prototipado de investigación en MoE: al conservar todos los expertos y publicar el parche de llama.cpp, sirve para estudiar el comportamiento de MoE cuantizados a baja precisión y validar estrategias de relleno de experto.
- Despliegue en hardware de consumo profesional: con aproximadamente 71 tokens/s para un usuario y 40 tokens/s con tres usuarios concurrentes en RTX 3090, es adecuado para entornos de desarrollo individuales o pequeños equipos que no dispongan de clústeres de GPU.
- Generación de documentación técnica y respuestas estructuradas: el ajuste sobre formato de respuesta y la temperatura recomendada de 0,85 permiten producir salidas consistentes para herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento publicado es la perplejidad:

| Métrica | Valor |
|---|---|
| Perplejidad en texto general (ventanas de 2048 tokens, 69 fragmentos) | 6,128 ± 0,057 |
| Perplejidad de los mismos pesos antes de cuantizar | 5,959 |
| Incremento de perplejidad por cuantización | +2,8% |

Rendimiento medido en una NVIDIA RTX 3090 (24 GB):

| Escenario | Valor |
|---|---|
| Generación, un usuario | ~71 tokens/s |
| Generación, tres usuarios concurrentes | ~40 tokens/s cada uno |
| Prefill en prompt de 32k tokens | ~471 tokens/s |

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 10.748.822.880 bytes (~10,75 GB) en disco; con caché KV en q8_0 y tres carriles de 131.072 tokens cabe en una GPU de 24 GB.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) es la tarjeta de referencia medida; se espera funcionamiento en tarjetas de 24 GB o más (RTX 4090, A100, H100), aunque no se han publicado medidas en estas.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB según las mediciones del autor; no se confirma para tarjetas de 16 GB o menos.
- Opciones de despliegue: llama.cpp con el parche `patches/inkling2-expert-pad-b12800.patch` aplicado sobre la etiqueta de release b12800; el binario `llama-server` con `-ngl 999 -fa on -np 3 -c 393216 --no-kv-unified -ctk q8_0 -ctv q8_0 -ub 128 --jinja`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ~71 tokens/s con un usuario, ~40 tokens/s con tres usuarios concurrentes y ~471 tokens/s de prefill en un prompt de 32k tokens, medidos en RTX 3090.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de referencia es el modelo base del que deriva:

| Modelo | Relación | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| thinkingmachines/Inkling-2-Mini | Modelo base | 1M tokens | Apache-2.0 | no disponible | Incluye torre de visión; sin cuantizar |
| nbKPS/Inkling-2-Mini-Lean-GGUF | Derivado cuantizado | 1M tokens (entrenado) | Apache-2.0 | GGUF | Solo texto; ~3,3 bits por peso; +2,8% de perplejidad |

No se dispone de datos para comparar con alternativas de la misma categoría (otros MoE cuantizados o modelos de código de tamaño similar).

## Limitaciones y advertencias

- Al ser un modelo cuantizado, puede fallar donde el original acierta, especialmente en tareas alejadas de código y razonamiento; el autor recomienda verificar los resultados críticos.
- El ajuste fino se realizó sobre respuestas generadas por el propio modelo, lo que puede introducir sesgos hacia sus propios patrones de respuesta.
- No incluye la torre de visión del original: no admite entradas de imagen.
- Los idiomas soportados no están documentados.
- Requiere un parche específico de llama.cpp (b12800); el código estándar no lee el ancho de experto rellenado, lo que limita el despliegue en herramientas que no admitan el parche.
- La licencia Apache-2.0 se acompaña de la Model Acceptable Use Policy de Thinking Machines Lab, aplicable a versiones modificadas; debe revisarse antes de uso comercial o despliegue público.
- Si se despliega a terceros, debe informarse a los usuarios de que interactúan con una IA.
- No se han publicado benchmarks estándar, por lo que la evaluación de capacidades debe basarse en pruebas propias.
- El uso de tres carriles concurrentes y ventanas de 131k tokens requiere ajustar `-ub`, `-c` y la caché KV para no exceder la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Mini-Lean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Thinking Machines Lab: https://thinkingmachines.ai
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
