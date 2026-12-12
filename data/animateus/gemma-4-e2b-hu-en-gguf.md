# Animateus/gemma-4-E2B-hu-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-hu-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución cuantizada y modificada del modelo original, orientada a la generación de texto en dispositivo (on-device) para el producto TypeSeer, un sistema de sugerencias de texto predictivo.

La modificación principal consiste en un recorte drástico del vocabulario: de los 262.144 tokens del modelo original se conservan 84.623, seleccionados por frecuencia en corpus web (FineWeb y FineWeb-2) para húngaro e inglés estadounidense. Esto reduce el tamaño del archivo de 3,85 GB a 2,31 GB, a costa de degradar notablemente el rendimiento en otros idiomas. El resto de la arquitectura y los pesos permanece idéntico al modelo base.

El modelo cuenta con 2.784.189.731 parámetros totales y se distribuye bajo licencia Apache 2.0, aunque con las restricciones de uso adicionales que Google impone a la familia Gemma. Es relevante para desarrolladores que necesiten un modelo de continuación de texto ligero, ejecutable en CPU, con vocabulario optimizado para húngaro e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, checkpoint base); codificadores de audio y visión no incluidos |
| Parametros totales | 2.784.189.731 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia ponderada, imatrix) |
| Idiomas soportados | Húngaro e inglés estadounidense (optimizado); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con restricciones adicionales de Gemma Terms of Use y Prohibited Use Policy |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un transformer de la familia Gemma 4. El nombre "E2B" sugiere una variante eficiente de aproximadamente 2.000 millones de parámetros efectivos, aunque la cifra real de parámetros totales reportada en safetensors es de 2.784.189.731. Una particularidad destacable es que aproximadamente la mitad de los parámetros corresponden a tablas de embeddings con una fila por token (`token_embd` y `per_layer_token_embd`), lo que hace que el tamaño del vocabulario tenga un impacto enorme en el peso del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo original de Google y no se detallan en la información proporcionada. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` (build b11115) en bf16, seguida del recorte del vocabulario y la cuantización a Q6_K usando la misma matriz de importancia que `Animateus/gemma-4-E2B-GGUF`. El recorte conserva todos los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma, los tokens necesarios para las fusiones del tokenizador, y todos los tokens de control, byte y ASCII imprimibles. Los identificadores de token se renumeran y los identificadores especiales se remapean.

## Capacidades

- Generación de texto por continuación: es un checkpoint base (no instruction-tuned), por lo que se debe alimentar con texto sin formato para continuar, no con instrucciones formateadas como chat.
- Sugerencia de texto predictivo en dispositivo: caso de uso principal declarado, orientado a la continuación de texto tras pulsaciones de teclado.
- Soporte de húngaro e inglés estadounidense con vocabulario optimizado.
- Capacidad multilingüe degradada: otros idiomas siguen funcionando mediante tokens más cortos o bytes, pero con peor predicción.
- No incluye capacidades de visión ni audio: los codificadores correspondientes fueron excluidos de esta conversión.
- Soporte de tool calling / function calling: no disponible (checkpoint base sin ajuste para instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Sugerencia de texto en teclados móviles y de escritorio: el modelo está específicamente recortado y medido para continuación de texto tras pulsaciones, con un rendimiento de 120 pulsaciones en 2,0 s y 0,5 s de CPU con un pico de 251 MB, lo que lo hace viable en dispositivos con recursos limitados.
- Autocompletado en editores de texto para húngaro e inglés: la preservación del 100 % de tokens en húngaro y el 97,6 % en inglés permite mantener la coherencia de tokenización en estos idiomas.
- Aplicaciones de accesibilidad: predicción de palabras para usuarios con dificultades motoras, donde la latencia baja y el consumo de memoria contenido son críticos.
- Procesamiento de texto en el borde (edge computing): al caber en 2,31 GB y ejecutarse en CPU con llama.cpp, puede desplegarse en portátiles, Raspberry Pi o entornos sin GPU.
- Filtrado y clasificación ligera de texto en húngaro e inglés: como modelo base puede adaptarse mediante fine-tuning para tareas de clasificación o etiquetado con vocabulario reducido.
- Prototipado rápido de pipelines de generación de texto: la instalación con `brew install llama.cpp` y la ejecución con `llama-cli -hf` permiten probar el modelo en minutos sin infraestructura adicional.
- Investigación sobre compresión de vocabularios: el repositorio documenta métricas de impacto del recorte (tokens idénticos, sugerencias idénticas, caracteres ahorrados), útil para estudiar el equilibrio entre tamaño y calidad en modelos con embeddings grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor proporciona métricas propias de su test de continuación de texto:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| hu | sí | 100,0 % | 87,2 % | 1,33 → 1,33 | 32,3 % → 32,9 % |
| en | sí | 97,6 % | 72,0 % | 2,36 → 2,38 | 56,0 % → 55,9 % |
| pl | no | 0,0 % | 13,8 % | 1,75 → 0,49 | 40,4 % → 16,5 % |

Mediciones de rendimiento con 120 pulsaciones: versión completa 2,4 s, 0,9 s de CPU, pico de 372 MB; versión recortada 2,0 s, 0,5 s de CPU, pico de 251 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q6_K ocupa 2,31 GB en disco y el pico de memoria medido en CPU es de 251 MB durante la prueba de continuación.
- GPU recomendadas: no aplica para el caso de uso principal (CPU). Cualquier GPU con al menos 3 GB de VRAM podría cargar el modelo completo, pero no se han publicado mediciones en GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con 3 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050 en adelante), aunque el diseño está orientado a CPU.
- Opciones de despliegue: llama.cpp (probado con build b11115), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: 120 pulsaciones procesadas en 2,0 s con 0,5 s de CPU y pico de 251 MB en la versión recortada; no se dispone de datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-hu-en-GGUF | 2.784.189.731 | no disponible | 84.623 tokens | Apache 2.0 + restricciones Gemma | Hugging Face (GGUF Q6_K) |
| Animateus/gemma-4-E2B-GGUF | 2.784.189.731 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Hugging Face (GGUF, 3,85 GB) |
| google/gemma-4-E2B | 2.784.189.731 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Hugging Face (safetensors) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de información sobre modelos alternativos de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado para instrucciones: no debe usarse con formato de chat ni para seguir instrucciones directas.
- El recorte de vocabulario degrada gravemente el rendimiento en idiomas distintos del húngaro y el inglés: en polaco, la coincidencia de tokens cae al 0,0 % y los caracteres ahorrados bajan de 1,75 a 0,49.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos del corpus de entrenamiento original de Google.
- Restricciones de licencia: aunque el repositorio se distribuye como Apache 2.0, se aplican las Gemma Terms of Use, la Gemma Prohibited Use Policy y la Gemma Intended Use Statement, que no quedan anuladas por la etiqueta Apache.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni respaldado por Google.
- Los codificadores de audio y visión no están incluidos, por lo que no puede procesar entradas multimodales.
- La longitud de contexto no se documenta en la información disponible, lo que impide planificar su uso en tareas que requieran ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento reportado.

## Enlaces

- [Hugging Face: Animateus/gemma-4-E2B-hu-en-GGUF](https://huggingface.co/Animateus/gemma-4-E2B-hu-en-GGUF)
- [Modelo base: google/gemma-4-E2B](https://huggingface.co/google/gemma-4-E2B)
- [Variante completa: Animateus/gemma-4-E2B-GGUF](https://huggingface.co/Animateus/gemma-4-E2B-GGUF)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [TypeSeer](https://typeseer.com)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
- [Gemma Prohibited Use Policy](https://ai.google.dev/gemma/prohibited_use_policy)
- [Gemma Intended Use Statement](https://ai.google.dev/gemma/intended_use_statement)
