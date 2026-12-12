# Animateus/gemma-4-E2B-tr-GGUF

## Resumen

Animateus/gemma-4-E2B-tr-GGUF es una conversión a GGUF del checkpoint base google/gemma-4-E2B de Google, publicada por el usuario Animateus. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución cuantizada del modelo original con una modificación sustancial: el vocabulario ha sido recortado de 262.144 tokens a 33.367, conservando únicamente los tokens relevantes para el turco. El objetivo declarado es el uso en TypeSeer, un sistema de sugerencias de texto en dispositivo (on-device).

El modelo conserva los 2.246.206.755 parámetros del checkpoint base, pero al eliminar filas de las tablas de embeddings (token_embd y per_layer_token_embd) el tamaño del fichero baja de 3,85 GB a 1,86 GB en cuantización Q6_K. Es relevante para desarrolladores que necesiten un modelo pequeño, ejecutable en CPU y con licencia Apache 2.0, especializado en generación de texto en turco y con un footprint de memoria reducido.

Al ser un checkpoint base (no instruction-tuned) y con el vocabulario recortado, su uso está claramente orientado a la continuación de texto y a tareas de autocompletado en turco, no a conversación con formato chat ni a instrucciones. Los codificadores de audio y visión no están incluidos en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base); detalles de capas y atención no disponibles en la información proporcionada |
| Parametros totales | 2.246.206.755 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (con importance matrix / imatrix) |
| Idiomas soportados | Turco (optimizado); otros idiomas funcionan con peor rendimiento al haber sido recortado el vocabulario |
| Licencia | Apache 2.0 (con restricciones de uso adicionales de la familia Gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base google/gemma-4-E2B, que según la model card tiene 262.144 tokens de vocabulario y aproximadamente la mitad de sus parámetros en tablas con una fila por token. La conversión se realizó con convert_hf_to_gguf.py de llama.cpp (build b11115) a bf16, seguida de un recorte del vocabulario y una cuantización a Q6_K usando la misma importance matrix que Animateus/gemma-4-E2B-GGUF.

El recorte del vocabulario conserva 33.367 tokens: todos los que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para las merges del tokenizador y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas restantes de token_embd y per_layer_token_embd, junto con las entradas y merges correspondientes del tokenizador; los ids de token se renumeran y los ids de tokens especiales se remapean. El resto de capas y pesos permanece sin cambios. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y continuación de texto en turco, orientada a sugerencias de escritura en dispositivo.
- Predicción del siguiente token con vocabulario reducido, lo que reduce el coste computacional de la capa de salida.
- Funcionamiento en CPU con un consumo de memoria contenido (222 MB de pico en la prueba de 120 pulsaciones reportada).
- Soporte de otros idiomas de forma degradada: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes, con peor predicción.
- No incluye codificadores de visión ni de audio.
- No es un modelo instruction-tuned: no está pensado para formato chat ni para seguir instrucciones.
- Soporte de tool calling / function calling: no disponible (checkpoint base).
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Autocompletado y sugerencias de texto en turco en aplicaciones de escritorio o móvil: el modelo está diseñado para TypeSeer y funciona en CPU con poca memoria, lo que permite integrarlo en un cliente ligero sin GPU.
- Predicción de siguiente palabra en teclados virtuales: el vocabulario recortado a tokens turcos reduce el coste de la capa de salida y acelera la inferencia en dispositivos con recursos limitados.
- Generación de texto asistida en editores para usuarios turcoparlantes: al ser un modelo base, se usa para continuar texto existente más que para responder instrucciones.
- Prototipado rápido de funcionalidades de NLP en turco con llama.cpp: el formato GGUF y la instalación vía brew permiten probar el modelo con un solo comando.
- Sistemas empotrados o de bajo consumo que necesiten generación de texto sin conexión: el pico de 222 MB de memoria y el uso de CPU lo hacen viable en hardware modesto.
- Filtrado o completado de formularios y campos de texto en turco: la continuación de texto base puede usarse para sugerir valores frecuentes en campos estructurados.
- Investigación sobre recorte de vocabulario y su impacto en el rendimiento multilingüe: el repositorio incluye mediciones comparativas entre el modelo completo y el recortado que sirven como referencia experimental.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0) comparando el modelo completo con el recortado:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| tr | sí | 97,6% | 86,0% | 1,00 → 1,01 | 30,9% → 31,2% |
| en | no | 2,4% | 41,6% | 2,36 → 1,92 | 56,0% → 48,9% |

Medición de rendimiento con 120 pulsaciones: modelo completo 2,1 s (0,9 s de CPU, 373 MB de pico); modelo recortado 2,5 s (0,5 s de CPU, 222 MB de pico).

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el modelo está pensado para CPU. El fichero Q6_K ocupa 1,86 GB en disco y el pico de memoria medido en la prueba de referencia es de 222 MB.
- GPU recomendadas: no disponibles; el modelo se distribuye para llama.cpp y su uso declarado es en CPU.
- ¿Cabe en GPU consumer? Sí, por tamaño (1,86 GB), aunque no se documenta soporte GPU específico.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con descarga directa vía `-hf Animateus/gemma-4-E2B-tr-GGUF:Q6_K`. Otras herramientas compatibles con GGUF (Ollama, etc.) no se mencionan en la documentación.
- Latencia y throughput: 120 pulsaciones en 2,5 s con 0,5 s de CPU y 222 MB de pico en la prueba reportada por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-tr-GGUF | 2.246.206.755 | no disponible | 33.367 tokens (turco) | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E2B-GGUF | 2.246.206.755 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E2B (base) | 2.246.206.755 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors |

La comparativa se limita a las variantes del mismo checkpoint base, ya que la información proporcionada no incluye otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El vocabulario recortado degrada notablemente el rendimiento en idiomas distintos del turco: en inglés solo el 2,4% de las líneas se tokenizan igual y la primera palabra correcta cae del 56,0% al 48,9%.
- Es un checkpoint base, no instruction-tuned: no debe usarse con formato chat ni para seguir instrucciones.
- No incluye codificadores de visión ni de audio.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni longitud de contexto.
- La licencia Apache 2.0 no elimina las restricciones de uso de la familia Gemma (Gemma Terms of Use, Gemma Prohibited Use Policy, Gemma Intended Use Statement), que siguen aplicando a estos pesos.
- No es una release oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- Los ids de token han sido renumerados y los ids de tokens especiales remapeados, lo que puede romper compatibilidad con herramientas que asuman el vocabulario original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-tr-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Versión completa en GGUF: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
