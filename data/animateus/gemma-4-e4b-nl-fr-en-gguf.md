# Animateus/gemma-4-E4B-nl-fr-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-nl-fr-en-GGUF` es una derivación comunitaria del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus. Se distribuye en formato GGUF con cuantización Q6_K e importancia ponderada (imatrix), pensada para su uso con llama.cpp en entornos de inferencia local. El modelo no es una versión oficial de Google y conserva la licencia Apache 2.0 del checkpoint original.

La modificación principal respecto al modelo base es un recorte del vocabulario: de los 262.144 tokens originales se conservan 96.602, seleccionados por su frecuencia en neerlandés, francés e inglés estadounidense sobre corpus web (FineWeb y FineWeb-2). Esto reduce el tamaño del archivo de 6,22 GB a 4,40 GB, a costa de degradar la calidad en idiomas no contemplados. El modelo está orientado a la generación de sugerencias de texto en dispositivo para la aplicación TypeSeer.

El checkpoint es de tipo base, sin ajuste por instrucciones ni alineamiento por RLHF/DPO, por lo que debe utilizarse con texto sin formato como continuación, no con plantillas de chat. Cuenta con 5.314.374.186 parámetros totales y el repositorio ocupa 4,4 GB. No incluye los codificadores de audio ni de visión del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4; detalles no disponibles) |
| Parámetros totales | 5.314.374.186 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importancia ponderada (imatrix); único archivo publicado |
| Idiomas soportados | neerlandés, francés, inglés estadounidense (vocabulario recortado para estos); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma que Google mantiene |
| Formato de pesos | GGUF (llama.cpp, build b11115 para la conversión) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint base `google/gemma-4-E4B`, del que no se detallan en la información disponible ni la composición del dataset de entrenamiento, ni el número de tokens, ni si hubo fases de RLHF o DPO. Al tratarse de un checkpoint base, se asume que no ha pasado por ajuste por instrucciones. La arquitectura es de tipo transformer con tablas de embedding por token (`token_embd` y `per_layer_token_embd`) que concentran una parte importante de los parámetros.

La innovación técnica de esta ficha es el recorte del vocabulario. Se conservaron los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de las tablas de embedding y las entradas correspondientes del tokenizador, con renumeración de IDs y remapeo de tokens especiales. El resto de capas y pesos permanece intacto. La conversión se hizo a bf16 con `convert_hf_to_gguf.py` y después se cuantizó a Q6_K con la misma matriz de importancia que `Animateus/gemma-4-E4B-GGUF`.

## Capacidades

- Generación de texto por continuación de secuencia (modelo base, sin formato de chat).
- Sugerencia de texto y autocompletado en dispositivo, caso de uso principal declarado.
- Predicción de siguiente token con buena fidelidad en neerlandés, francés e inglés estadounidense.
- Manejo de otros idiomas mediante tokens más cortos o bytes, con calidad notablemente inferior.
- No incluye tool calling ni function calling (checkpoint base).
- No incluye modo de razonamiento explícito ni etiquetas think.
- No incluye visión ni audio: los codificadores correspondientes se excluyeron de la conversión.
- Multilingüismo limitado al vocabulario recortado.

## Casos de uso

- Autocompletado en teclados móviles y de escritorio: el modelo está diseñado para predecir continuaciones cortas de texto en neerlandés, francés e inglés, con un consumo medido de 427 MB de pico de memoria y 0,6 s de CPU por 120 pulsaciones en el test del autor.
- Sugerencias de texto en aplicaciones de escritura: la ventana de contexto y el tamaño reducido permiten integrarlo en editores que necesitan latencia baja y ejecución local sin conexión.
- Procesamiento de texto en dispositivo para privacidad: al ejecutarse con llama.cpp en local, los datos no salen del equipo, lo que encaja en aplicaciones con requisitos de confidencialidad.
- Generación de borradores en neerlandés y francés: para flujos de redacción donde el vocabulario recortado cubre la mayor parte del texto cotidiano.
- Filtrado y clasificación ligera de texto: como modelo base puede usarse para puntuar continuaciones o detectar texto plausible en pipelines de preprocesado.
- Prototipado e investigación sobre vocabularios reducidos: sirve para estudiar el impacto del recorte de vocabulario en la calidad de la predicción, con métricas publicadas por idioma.
- Inferencia en hardware modesto: el archivo de 4,40 GB permite desplegarlo en equipos de consumo con suficiente RAM, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente al GGUF completo (`Animateus/gemma-4-E4B-GGUF`) en su test de continuación de texto (longitud media, temperatura 0). No hay resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| nl | sí | 100,0 % | 90,2 % | 2,16 → 2,16 | 53,9 % → 53,8 % |
| fr | sí | 100,0 % | 94,4 % | 2,07 → 2,08 | 49,7 % → 49,9 % |
| en | sí | 97,6 % | 72,2 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 16,9 % | 1,84 → 0,62 | 42,8 % → 21,6 % |

Medición de rendimiento con 120 pulsaciones: versión completa 3,7 s, 1,0 s de CPU, 537 MB de pico; versión recortada 3,0 s, 0,6 s de CPU, 427 MB de pico.

## Requisitos de hardware

- VRAM estimada: el archivo Q6_K ocupa 4,40 GB; en GPU se necesita al menos esa cantidad más overhead de contexto.
- GPU recomendadas: no disponible en la información; por tamaño, una GPU con 8 GB o más de VRAM puede alojar el modelo cuantizado.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli` y descarga directa desde Hugging Face con `-hf`); otros motores compatibles con GGUF no están documentados.
- Latencia y throughput: el autor reporta 3,0 s y 0,6 s de CPU para 120 pulsaciones en su test de continuación; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Animateus/gemma-4-E4B-nl-fr-en-GGUF` | 5.314.374.186 | no disponible | Apache 2.0 con restricciones Gemma | GGUF Q6_K, 4,40 GB |
| `Animateus/gemma-4-E4B-GGUF` | no disponible (mismo checkpoint base) | no disponible | Apache 2.0 con restricciones Gemma | GGUF completo, 6,22 GB |
| `google/gemma-4-E4B` | 5.314.374.186 (según el derivado) | no disponible | Apache 2.0 con restricciones Gemma | pesos originales en Hugging Face |

La comparativa se limita a las variantes del mismo checkpoint base, ya que la información disponible no incluye otros modelos de referencia. Los datos de contexto y de rendimiento de los tres no están publicados en la documentación consultada.

## Limitaciones y advertencias

- El recorte del vocabulario degrada gravemente la calidad en idiomas no contemplados: en polaco la tasa de misma sugerencia cae al 16,9 % y la primera palabra correcta del 42,8 % al 21,6 %.
- En inglés, aunque el vocabulario está recortado para ese idioma, la coincidencia de tokens baja al 97,6 % y la misma sugerencia al 72,2 %.
- Es un checkpoint base: no responde bien a instrucciones ni a formatos de chat; debe usarse para continuación de texto.
- No incluye visión ni audio, pese a que el modelo original dispone de esos codificadores.
- Riesgo de alucinación y sesgos: no hay documentación específica en la información disponible; al derivar de un modelo base sin alineamiento, no se han aplicado salvaguardas adicionales.
- La licencia Apache 2.0 no anula las restricciones de uso de la familia Gemma (Terms of Use, Prohibited Use Policy e Intended Use Statement), que siguen aplicándose a estos pesos.
- El repositorio no es una publicación oficial de Google y no está afiliado ni respaldado por la compañía.
- No se dispone de información sobre la longitud de contexto soportada tras el recorte.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-nl-fr-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
