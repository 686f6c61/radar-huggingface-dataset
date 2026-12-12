# Animateus/gemma-4-E4B-da-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-da-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus para su uso con llama.cpp. Se trata de una variante especializada: el vocabulario original de 262.144 tokens se ha recortado a 87.966, conservando únicamente los tokens relevantes para danés e inglés americano, además de los tokens de control, byte y ASCII imprimible. El resultado es un archivo Q6_K de 4,31 GB frente a los 6,22 GB de la conversión GGUF completa del mismo autor.

El modelo conserva la arquitectura, las capas y los pesos del checkpoint original de Google; solo se han eliminado filas de las tablas de embeddings (`token_embd` y `per_layer_token_embd`) y las entradas correspondientes del tokenizador, con renumeración de IDs. No se incluyen los codificadores de audio ni de visión del modelo multimodal original.

La relevancia de esta ficha es acotada: es un artefacto de nicho orientado a sugerencias de texto en dispositivo para la aplicación TypeSeer, no una release oficial. Con cero descargas y cero likes en el momento de la consulta, y con la advertencia explícita de que no es una publicación de Google, debe evaluarse como un experimento de compresión de vocabulario más que como un modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), checkpoint base; codificadores de audio y visión excluidos en este GGUF |
| Parametros totales | 5.199.411.754 (5,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (único archivo publicado) |
| Idiomas soportados | Danés e inglés americano (vocabulario recortado para ellos); otros idiomas funcionan con degradación notable |
| Licencia | Apache 2.0, con restricciones adicionales de uso de la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E4B`, un transformer de la familia Gemma 4 con aproximadamente 5,2 mil millones de parámetros. Este repositorio no entrena ni afina el modelo: parte del checkpoint base, lo convierte a bf16 con `convert_hf_to_gguf.py` (build b11115 de llama.cpp), recorta el vocabulario y cuantiza a Q6_K usando la misma importance matrix que la conversión GGUF completa del mismo autor. Por tanto, no hay datos propios sobre tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO en la información disponible.

La innovación técnica de esta variante es la poda de vocabulario. Se conservan los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construirlos y todos los tokens de control, byte y ASCII imprimible. Se eliminan el resto de filas de embeddings y las entradas y merges correspondientes del tokenizador, con renumeración de IDs y remapeo de tokens especiales. Según las mediciones del autor, el recorte reduce el tamaño de 6,22 GB a 4,31 GB y baja el uso de CPU y memoria pico en una prueba de continuación de texto (de 1,0 s y 535 MB a 0,6 s y 423 MB en 120 pulsaciones de tecla).

## Capacidades

- Generación de texto autoregresiva como modelo base: está pensado para continuación de texto, no para instrucciones con formato de chat.
- Sugerencia de texto en dispositivo: el caso de uso declarado es TypeSeer, con pruebas de continuación de texto a temperatura 0.
- Cobertura lingüística fuerte en danés e inglés americano gracias al vocabulario recortado; el resto de idiomas sigue funcionando pero con peor predicción.
- Compatible con llama.cpp y, por etiqueta, con endpoints compatibles.
- No incluye capacidades de visión ni audio en este archivo, aunque el modelo base las tuviera.
- No hay información disponible sobre tool calling, function calling, razonamiento multi-paso o modo thinking en este checkpoint.

## Casos de uso

- Sugerencias de texto en dispositivo: es el escenario para el que se creó; el modelo predice la continuación de una línea de texto con latencia baja en CPU y un pico de memoria de 423 MB, adecuado para integrarse en teclados o editores.
- Autocompletado en aplicaciones de escritorio: al ser un GGUF Q6_K de 4,31 GB, puede ejecutarse con llama.cpp en equipos sin GPU dedicada, ofreciendo continuaciones de texto con un consumo de CPU contenido.
- Prototipado de funciones de escritura asistida en danés: el vocabulario recortado mantiene el 100 % de tokens idénticos en danés y el 86,9 % de sugerencias idénticas frente al modelo completo, lo que permite validar producto sin cargar el checkpoint completo.
- Generación de texto en inglés americano para borradores cortos: conserva el 97,6 % de tokens idénticos y el 72,0 % de sugerencias idénticas, suficiente para tareas de continuación de texto no crítica.
- Investigación sobre poda de vocabulario: sirve como caso de estudio reproducible de compresión de embeddings en modelos multilingües, con métricas de degradación por idioma publicadas por el autor.
- Pruebas de integración con llama.cpp: útil para verificar pipelines de despliegue con `llama-cli` y el flag `-hf`, sin necesidad de descargar el GGUF completo.
- No es adecuado para atención al cliente, agentes o generación de código en producción: es un modelo base sin ajuste por instrucciones y con vocabulario limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas propias de su prueba de continuación de texto:

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados, completo → recortado | Primera palabra correcta, completo → recortado |
|---|---|---|---|---|---|
| da | sí | 100,0 % | 86,9 % | 1,88 → 1,88 | 45,6 % → 45,6 % |
| en | sí | 97,6 % | 72,0 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 14,6 % | 1,84 → 0,41 | 42,8 % → 16,9 % |

Medición de rendimiento en 120 pulsaciones de tecla: modelo completo 3,2 s, 1,0 s de CPU, 535 MB de pico; modelo recortado 2,7 s, 0,6 s de CPU, 423 MB de pico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q6_K ocupa 4,31 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) más overhead de contexto.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM, aunque el autor no lo especifica.
- Cabe en GPU consumer: probablemente sí en modelos con 8 GB o más, pero no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-cli`), y por etiqueta, endpoints compatibles.
- Latencia y throughput: solo se publican las mediciones de CPU de la prueba de continuación (0,6 s de CPU y 423 MB de pico en 120 pulsaciones); no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-da-en-GGUF | 5,2 mil millones | no disponible | 87.966 tokens (danés e inglés) | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 4,31 GB |
| Animateus/gemma-4-E4B-GGUF | 5,2 mil millones | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF, 6,22 GB |
| google/gemma-4-E4B | 5,2 mil millones | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | Checkpoint original |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es una release oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- El recorte de vocabulario degrada gravemente idiomas no contemplados: en polaco, los caracteres ahorrados caen de 1,84 a 0,41 y la primera palabra correcta del 42,8 % al 16,9 %.
- Es un checkpoint base, no ajustado por instrucciones: no debe usarse con formato de chat ni como asistente conversacional.
- No incluye codificadores de audio ni visión, por lo que no puede procesar imágenes o audio aunque el modelo base original sí pudiera.
- Riesgo de alucinación inherente a un modelo base de 5,2 mil millones de parámetros; no hay evaluaciones publicadas de sesgos.
- La licencia Apache 2.0 no anula las restricciones de uso adicionales de la familia Gemma (Terms of Use, Prohibited Use Policy, Intended Use Statement), que siguen aplicando a estos pesos.
- Con cero descargas y cero likes, no hay evidencia de uso en producción ni validación externa del recorte.
- No hay información sobre longitud de contexto soportada en este archivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-da-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Conversión GGUF completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
