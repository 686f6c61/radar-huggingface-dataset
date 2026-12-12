# Animateus/gemma-4-E4B-de-en-GGUF

## Resumen

Animateus/gemma-4-E4B-de-en-GGUF es una conversión a GGUF del checkpoint base google/gemma-4-E4B, publicada por el usuario Animateus para su uso con llama.cpp. El cambio principal respecto al modelo original no es la cuantización, sino el recorte del vocabulario: de los 262.144 tokens del vocabulario original se conservan 88.786, seleccionados por frecuencia de aparición en texto web en alemán e inglés estadounidense. El resultado es un fichero de 4,31 GB en Q6_K frente a los 6,22 GB de la conversión GGUF completa del mismo autor.

El modelo está pensado para sugerencias de texto en dispositivo (on-device) dentro del producto TypeSeer, de ahí la reducción de tamaño y de uso de CPU. No es una versión oficial de Google y no está afinado para instrucciones: es un checkpoint base que debe usarse para continuación de texto en crudo.

Los pesos conservan la arquitectura, las capas y los valores del modelo original; solo se han eliminado filas de las tablas de embeddings (token_embd y per_layer_token_embd) y las entradas correspondientes del tokenizador, con renumeración de ids. Los codificadores de audio y visión no están incluidos en este fichero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, checkpoint base); detalles de atención y capas no disponibles |
| Parámetros totales | 5.210.327.594 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K con importance matrix (imatrix); único fichero publicado |
| Idiomas soportados | Alemán e inglés estadounidense (vocabulario recortado para estos idiomas); otros idiomas funcionan con peor calidad |
| Licencia | Apache 2.0, con las restricciones de uso de la familia Gemma de Google que siguen aplicando |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 88.786 tokens (frente a 262.144 del original) |
| Tamaño del fichero | 4,31 GB |
| SHA-256 | 8ec2a6b2123803ed59b187e8d9b48307c7f114baccfae643892a947188f85bc1 |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E4B, un checkpoint base de la familia Gemma 4 de Google con 5.210.327.594 parámetros. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO; al ser un checkpoint base, no se ha aplicado ajuste por instrucciones en esta versión.

La innovación de esta publicación es el recorte de vocabulario. Se conservaron los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminaron el resto de filas de token_embd y per_layer_token_embd y las entradas y merges correspondientes del tokenizador, con renumeración de ids y remapeo de tokens especiales. El flujo fue: conversión a bf16 con convert_hf_to_gguf.py (build b11115 de llama.cpp), recorte con scripts propios de TypeSeer y cuantización a Q6_K con la misma importance matrix que Animateus/gemma-4-E4B-GGUF. Las capas y los pesos restantes no se modificaron.

## Capacidades

- Generación de texto por continuación: al ser un checkpoint base, funciona mejor con texto en crudo que con instrucciones formateadas para chat.
- Sugerencia de texto predictiva en alemán e inglés estadounidense, que es el caso de uso declarado (TypeSeer).
- Manejo de otros idiomas con degradación notable: las palabras fuera del vocabulario se escriben con tokens más cortos o bytes, y la predicción empeora de forma medible.
- No incluye codificadores de audio ni de visión en este fichero.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.
- Capacidades multilingües limitadas al recorte de vocabulario; el resto de idiomas no están optimizados.

## Casos de uso

- Sugerencia de texto en dispositivo para teclados y editores: el modelo está diseñado para continuar texto en alemán e inglés con una huella de memoria reducida (422 MB de pico en la prueba de 120 pulsaciones), lo que permite ejecutarlo en local sin GPU.
- Autocompletado en aplicaciones de escritorio o móviles con llama.cpp: el fichero Q6_K de 4,31 GB y el uso de CPU (0,7 s en la prueba de 120 pulsaciones) lo hacen viable en equipos sin acelerador dedicado.
- Prototipado de funciones de continuación de texto en alemán: útil para validar ideas de producto antes de invertir en un modelo mayor o en servicios en la nube.
- Filtrado y generación de texto en inglés estadounidense en pipelines ligeros: al conservar el 97,6 % de tokens idénticos en inglés, la calidad de tokenización es prácticamente la del modelo completo.
- Investigación sobre recorte de vocabulario: sirve como referencia para estudiar el impacto de reducir el vocabulario en la calidad de predicción por idioma, con métricas comparativas publicadas.
- Base para experimentos de cuantización con imatrix: el fichero permite reproducir y comparar el efecto de Q6_K con importance matrix frente a otras configuraciones.
- Despliegue en entornos con restricciones de memoria: el recorte reduce el peso de 6,22 GB a 4,31 GB, lo que facilita su uso en dispositivos con RAM limitada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye mediciones propias de la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0):

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| de | sí | 100,0 % | 82,3 % | 2,26 → 2,27 | 53,2 % → 52,8 % |
| en | sí | 97,6 % | 72,0 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 14,1 % | 1,84 → 0,41 | 42,8 % → 15,6 % |

Medición de rendimiento con 120 pulsaciones: versión completa 4,1 s (1,2 s de CPU, 535 MB de pico); versión recortada 4,2 s (0,7 s de CPU, 422 MB de pico).

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q6_K ocupa 4,31 GB; para inferencia conviene disponer de al menos 5-6 GB de memoria libre, aunque la prueba del autor se ejecutó en CPU con un pico de 422 MB.
- GPU recomendadas: no se especifican; al ser un modelo de 5,2 mil millones de parámetros en Q6_K, cabe en GPUs de consumo con 8 GB o más, como RTX 3060 Ti, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, en modelos con 8 GB de VRAM o más; también funciona en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión Ollama u otros frontends compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: en la prueba del autor, 120 pulsaciones en 4,2 s con 0,7 s de CPU y 422 MB de pico; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-de-en-GGUF | 5.210.327.594 | no disponible | 88.786 | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 4,31 GB |
| Animateus/gemma-4-E4B-GGUF | 5.210.327.594 | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | GGUF, 6,22 GB |
| google/gemma-4-E4B | 5.210.327.594 | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | Pesos originales en Hugging Face |

La comparación se limita a variantes del mismo modelo base, ya que la información disponible no incluye otros modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El recorte de vocabulario degrada la calidad en idiomas distintos del alemán y el inglés estadounidense; en polaco, por ejemplo, los caracteres ahorrados caen de 1,84 a 0,41 y la primera palabra correcta del 42,8 % al 15,6 %.
- Es un checkpoint base, no afinado para instrucciones: no debe usarse con formato de chat ni esperar respuestas a preguntas.
- No incluye codificadores de audio ni de visión, por lo que no puede procesar esos modalidades.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Restricciones de licencia: aunque la licencia es Apache 2.0, siguen aplicando los Términos de uso de Gemma, la Política de usos prohibidos y la Declaración de uso previsto de Google, que no quedan anulados por la etiqueta Apache.
- No es una publicación oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- La longitud de contexto no está documentada en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-de-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Conversión GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Declaración de uso previsto de Gemma: https://ai.google.dev/gemma/intended_use_statement
