# Animateus/gemma-4-E2B-de-fr-it-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-de-fr-it-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus. No se trata de una versión oficial de Google, sino de una redistribución comunitaria con una modificación sustancial: el vocabulario original de 262.144 tokens se ha recortado a 105.320 entradas, conservando únicamente los tokens relevantes para alemán, francés, italiano e inglés americano, además de los tokens de control, byte y ASCII imprimible. El objetivo declarado es el uso en el motor de sugerencias de texto en dispositivo TypeSeer.

El modelo base tiene 3.001.425.443 parámetros (aproximadamente 3.000 millones) y, según la model card, cerca de la mitad de esos parámetros corresponden a tablas de embeddings con una fila por token. Al eliminar las filas no utilizadas de `token_embd` y `per_layer_token_embd`, el archivo resultante pasa de 3,85 GB a 2,49 GB en cuantización Q6_K, manteniendo intactas las capas y los pesos del transformer. Los codificadores de audio y visión no se incluyen en esta conversión.

La relevancia de esta ficha es doble: por un lado, documenta una técnica poco habitual de poda de vocabulario aplicada a un modelo Gemma 4; por otro, sirve como ejemplo de redistribución de pesos bajo licencia Apache 2.0 con las restricciones adicionales de uso de la familia Gemma de Google, que siguen aplicándose independientemente de la etiqueta de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), checkpoint base no instruction-tuned |
| Parametros totales | 3.001.425.443 (aprox. 3,0 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); único archivo publicado |
| Idiomas soportados | Alemán, francés, italiano e inglés americano (vocabulario recortado); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, sujeta además a Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement |
| Formato de pesos | GGUF (llama.cpp); conversión intermedia a bf16 con `convert_hf_to_gguf.py` build b11115 |
| Vocabulario | 105.320 tokens (recortado desde 262.144) |
| Tamaño del archivo | 2,49 GB (Q6_K) |
| Codificadores multimodales | No incluidos (audio y visión ausentes) |

## Arquitectura y entrenamiento

El modelo es un transformer Gemma 4 de aproximadamente 3.000 millones de parámetros en su variante base, es decir, sin ajuste por instrucciones ni RLHF/DPO. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni innovaciones de atención o decodificación del checkpoint original; esa información correspondería a la documentación de `google/gemma-4-E2B`, que no se incluye en la información proporcionada.

La modificación realizada por Animateus consiste en un recorte de vocabulario guiado por frecuencia: se conservan los tokens que aparecen al menos 3 veces en aproximadamente 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para las fusiones del tokenizer, y todos los tokens de control, byte y ASCII imprimible. Se eliminan las filas correspondientes de las tablas de embeddings y las entradas y fusiones del tokenizer, renumberedo los ids y remapeando los ids de tokens especiales. La conversión se hizo a bf16, se recortó y se cuantizó a Q6_K con la misma importance matrix que el repositorio `Animateus/gemma-4-E2B-GGUF`.

## Capacidades

- Generación de texto por continuación de texto sin formato, al ser un checkpoint base y no instruction-tuned.
- Sugerencia de texto y autocompletado en dispositivo, caso de uso declarado (TypeSeer).
- Soporte multilingüe limitado a alemán, francés, italiano e inglés americano con calidad preservada; otros idiomas siguen funcionando pero con degradación medible.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No incluye capacidades de visión ni audio en esta conversión.
- No se documentan capacidades de código o matemáticas específicas del checkpoint base.

## Casos de uso

- Autocompletado y sugerencias de texto en dispositivo: el modelo está pensado para continuar texto con pocas pulsaciones; sus métricas de "caracteres ahorrados" (2,25 a 2,37 por posición en de/fr/it/en) y su huella de 270 MB de pico en CPU lo hacen apto para ejecutarse localmente en un portátil.
- Correctores ortográficos y de estilo para alemán, francés, italiano e inglés: al conservar el vocabulario completo de esos idiomas, la tasa de "mismos tokens" es del 100% en de/fr/it y 97,6% en inglés, lo que permite mantener la coherencia léxica en herramientas de escritura.
- Aplicaciones de escritorio con requisitos de memoria estrictos: el archivo Q6_K de 2,49 GB y los 270 MB de pico medidos en 120 pulsaciones permiten integrarlo en editores o procesadores de texto sin GPU dedicada.
- Prototipado de generación de texto base en llama.cpp: sirve para experimentar con el checkpoint Gemma 4 E2B sin descargar la versión completa de 3,85 GB.
- Investigación sobre poda de vocabulario: el repositorio documenta el método y las métricas de degradación por idioma, útil para estudiar el impacto del recorte en modelos multilingües.
- Filtrado y clasificación de texto ligero: al ser un modelo base, puede usarse para puntuar continuaciones o detectar texto anómalo en los cuatro idiomas soportados, aunque sin garantías de calidad fuera de ellos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones propias de la prueba de continuación de texto de TypeSeer, que se reproducen a continuación:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| de | sí | 100,0% | 88,5% | 2,25 → 2,26 | 52,0% → 52,1% |
| fr | sí | 100,0% | 95,1% | 1,95 → 1,96 | 48,2% → 48,2% |
| it | sí | 100,0% | 95,2% | 2,21 → 2,21 | 49,3% → 49,9% |
| en | sí | 97,6% | 72,4% | 2,36 → 2,37 | 56,0% → 55,9% |
| pl | no | 0,0% | 14,9% | 1,75 → 0,48 | 40,4% → 15,8% |

Mediciones de rendimiento en 120 pulsaciones: versión completa 2,4 s, 0,9 s de CPU, 373 MB de pico; versión recortada 2,1 s, 0,6 s de CPU, 270 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa 2,49 GB; con overhead de contexto y caché KV, se recomienda al menos 3-4 GB de memoria disponible.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.). Para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM; también funciona en CPU.
- Opciones de despliegue: llama.cpp (probado con `llama-cli` y descarga directa vía `-hf`), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio.
- Latencia y throughput estimados: la model card reporta 2,1 s y 0,6 s de CPU para 120 pulsaciones en su prueba de continuación, con 270 MB de pico; no se ofrecen tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-de-fr-it-en-GGUF | 3,0 mil M | no disponible | 105.320 | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 2,49 GB |
| Animateus/gemma-4-E2B-GGUF | 3,0 mil M | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | GGUF, 3,85 GB |
| google/gemma-4-E2B | 3,0 mil M | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | Pesos originales de Google |

La comparación principal es con el checkpoint completo del mismo autor y con el modelo original de Google: la versión recortada reduce el tamaño un 35% y el pico de memoria un 28% a costa de una degradación medible en idiomas no incluidos (polaco: de 1,75 a 0,48 caracteres ahorrados y de 40,4% a 15,8% en primera palabra correcta). No se dispone de datos para comparar con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni con instrucciones; hay que alimentarlo con texto sin formato para continuar.
- El recorte de vocabulario degrada severamente el rendimiento en idiomas no incluidos; el propio autor documenta la caída en polaco.
- El inglés americano conserva solo el 97,6% de los tokens y la tasa de "misma sugerencia" baja al 72,4%, por debajo de los otros tres idiomas.
- No incluye codificadores de visión ni audio, por lo que no puede realizar tareas multimodales.
- Riesgo de alucinación inherente a un modelo base de 3.000 millones de parámetros; no se han publicado evaluaciones de seguridad ni de sesgo.
- La licencia Apache 2.0 no exime de las Gemma Terms of Use, la Prohibited Use Policy ni la Intended Use Statement de Google, que siguen aplicándose a estos pesos.
- No es una versión oficial de Google; "Gemma" es marca registrada de Google LLC y el repositorio no está afiliado ni patrocinado por la compañía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- No se dispone de información sobre la longitud de contexto del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-de-fr-it-en-GGUF
- Repositorio GGUF completo del mismo autor: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
