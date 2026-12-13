# Animateus/gemma-4-E4B-nl-GGUF

## Resumen

`Animateus/gemma-4-E4B-nl-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus y optimizada para el motor de inferencia llama.cpp. No se trata de un modelo entrenado desde cero, sino de una derivación del modelo original en la que se ha recortado el vocabulario para conservar únicamente los tokens relevantes para el neerlandés, reduciendo el tamaño del archivo de 6,22 GB a 3,89 GB. El modelo está pensado para el motor de sugerencias de texto en dispositivo de TypeSeer.

El checkpoint base cuenta con 4.698.561.066 parámetros totales y un vocabulario original de 262.144 tokens, una parte importante de los cuales corresponde a las tablas de embeddings. La conversión conserva 50.342 tokens tras el filtrado, mantiene todas las capas y pesos intactos y elimina los codificadores de audio y visión, por lo que se trata de un modelo estrictamente de texto. Se distribuye en cuantización Q6_K con matriz de importancia (imatrix).

La relevancia de esta ficha radica en que ilustra una técnica poco habitual: la poda de vocabulario como estrategia de compresión para despliegue en dispositivos con recursos limitados. El modelo es un checkpoint base (no ajustado a instrucciones), lo que condiciona su uso a tareas de continuación de texto y no a diálogo formateado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base) |
| Parametros totales | 4.698.561.066 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con matriz de importancia (imatrix) |
| Idiomas soportados | Neerlandés (optimizado); otros idiomas funcionan con degradación notable |
| Licencia | Apache 2.0, con restricciones de uso adicionales de la familia Gemma |
| Formato de pesos | GGUF |
| Vocabulario | 50.342 tokens (frente a 262.144 del original) |
| Tamaño del archivo | 3,89 GB |
| Codificadores multimodales | No incluidos (audio y visión eliminados) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint base `google/gemma-4-E4B`, un transformer de la familia Gemma 4 con 4.698.561.066 parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que la model card del derivado no los detalla y se remite al checkpoint original de Google.

La innovación técnica de esta publicación no reside en el entrenamiento, sino en el proceso de conversión y poda. El autor convirtió el checkpoint a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recortó el vocabulario conservando los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para reconstruir esos tokens y todos los tokens de control, byte y ASCII imprimible. Se eliminaron las filas sobrantes de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes del tokenizador y sus merges, renumerando los ids de token y remapeando los ids de tokens especiales. Posteriormente se cuantizó a Q6_K con la misma matriz de importancia que `Animateus/gemma-4-E4B-GGUF`. El resto de la arquitectura (capas y pesos) permanece inalterado.

## Capacidades

- Generación de texto y continuación de texto sin formato, propia de un checkpoint base.
- Sugerencia de texto en dispositivo (text continuation) para teclados y motores predictivos, caso de uso principal declarado por el autor.
- Procesamiento de neerlandés con vocabulario optimizado: el 100,0 % de las líneas de prueba se tokenizan igual que con el modelo completo.
- Capacidad residual multilingüe: el texto en otros idiomas sigue funcionando, pero se tokeniza con tokens más cortos o bytes y el modelo lo predice notablemente peor.
- No incluye soporte de visión ni audio (codificadores eliminados).
- No es un modelo ajustado a instrucciones: no está pensado para formato de chat ni para seguir instrucciones.
- No se dispone de información sobre soporte de tool calling, function calling ni razonamiento multi-paso en la documentación proporcionada.

## Casos de uso

- Sugerencia de texto en teclados móviles y de escritorio en neerlandés: el modelo está diseñado específicamente para el motor TypeSeer, que predice la continuación de texto mientras el usuario escribe; su tamaño de 3,89 GB y su bajo consumo de CPU (0,6 s de CPU y 397 MB de pico para 120 pulsaciones) lo hacen viable en dispositivo.
- Autocompletado en editores de texto y correo electrónico en neerlandés: al ser un checkpoint base, se le pasa el texto previo como prompt y se solicita la continuación, aprovechando la tokenización óptima del idioma.
- Predicción de siguiente palabra en aplicaciones de accesibilidad: el bajo uso de memoria (397 MB de pico) permite integrarlo en software de asistencia que se ejecuta en hardware modesto.
- Generación de texto offline en aplicaciones de escritorio: al distribuirse en GGUF para llama.cpp, puede ejecutarse sin conexión en equipos sin GPU dedicada.
- Filtrado y completado de formularios en neerlandés: continuación de campos de texto libre con latencia baja (3,8 s para 120 pulsaciones en la prueba del autor).
- Prototipado de investigación sobre poda de vocabulario: sirve como referencia reproducible para estudiar el impacto del recorte de vocabulario en la calidad de la predicción por idioma, con métricas comparativas publicadas frente al modelo completo.
- Inferencia en entornos con restricciones de almacenamiento: el archivo de 3,89 GB frente a los 6,22 GB del GGUF completo facilita su distribución en aplicaciones con límites de tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones propias de su prueba de continuación de texto (longitud media, temperatura 0) comparando el modelo recortado con el GGUF completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
| --- | --- | --- | --- | --- | --- |
| nl | sí | 100,0 % | 89,7 % | 2,16 → 2,19 | 53,9 % → 54,1 % |
| en | no | 53,0 % | 59,7 % | 2,36 → 2,29 | 56,6 % → 54,9 % |

Mediciones de rendimiento con 120 pulsaciones: modelo completo 3,3 s y 536 MB de pico; modelo recortado 3,8 s, 1,0 s de CPU y 397 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser una cuantización Q6_K de 3,89 GB, se requiere espacio para los pesos más la caché KV; no se dispone de cifra oficial de VRAM, pero el uso de memoria medido por el autor es de 397 MB de pico en CPU para la prueba de 120 pulsaciones.
- GPU recomendadas: no disponible. El modelo está orientado a inferencia en CPU mediante llama.cpp.
- Cabe en GPU de consumo: no confirmado; por tamaño de archivo (3,89 GB) cabría en GPUs con 6 GB o más de VRAM, aunque no hay datos oficiales.
- Opciones de despliegue: llama.cpp (probado, con `llama-cli`), y por extensión cualquier frontend compatible con GGUF como Ollama o servidores compatibles con la API de llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: 3,8 s para 120 pulsaciones, 1,0 s de CPU y 397 MB de pico en la prueba del autor; no se dispone de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
| --- | --- | --- | --- | --- | --- |
| Animateus/gemma-4-E4B-nl-GGUF | 4.698.561.066 | no disponible | 50.342 | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E4B-GGUF | 4.698.561.066 | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E4B | 4.698.561.066 | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | safetensors |

La comparación relevante es con el GGUF completo del mismo autor: el modelo recortado ocupa 3,89 GB frente a 6,22 GB, mantiene el 100 % de coincidencia de tokenización en neerlandés y pierde aproximadamente un 10 % de sugerencias idénticas en ese idioma, mientras que en inglés la coincidencia de tokens cae al 53,0 %. No se dispone de datos de benchmarks frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint base, no ajustado a instrucciones: no debe usarse con formato de chat ni esperar que siga instrucciones; hay que alimentarlo con texto sin formato para continuación.
- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del neerlandés: en inglés solo el 53,0 % de las líneas se tokenizan igual y la primera palabra correcta baja del 56,6 % al 54,9 %.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponible en la información proporcionada; al derivar de un modelo entrenado con texto web, es probable que herede sesgos del corpus original.
- Limitaciones de contexto: no se dispone de la longitud de contexto soportada.
- Restricciones de licencia: aunque la licencia es Apache 2.0, Google aplica restricciones de uso adicionales a la familia Gemma (Gemma Terms of Use, Gemma Prohibited Use Policy y Gemma Intended Use Statement) que no quedan anuladas por la etiqueta Apache y siguen aplicando a estos pesos.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y este repositorio no está afiliado ni respaldado por Google.
- Los codificadores de audio y visión han sido eliminados, por lo que no hay capacidades multimodales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-nl-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- GGUF completo de referencia: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
