# Animateus/gemma-4-E4B-pl-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-pl-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B`, publicada por el usuario Animateus para su uso con llama.cpp. No es una versión oficial de Google: se trata de una redistribución derivada que mantiene las mismas capas y pesos del modelo original, pero con el vocabulario recortado a los tokens que realmente se usan en polaco e inglés (británico y americano). El objetivo declarado es el motor de sugerencias de texto en dispositivo de TypeSeer, por lo que la ficha está orientada a un caso de uso muy concreto: autocompletado local con huella de memoria reducida.

El modelo base tiene 5.278.551.594 parámetros totales según los safetensors del repositorio original, y la conversión aquí presentada ocupa 4,37 GB en cuantización Q6_K. El recorte de vocabulario reduce el tamaño de 6,22 GB (versión completa) a 4,37 GB, manteniendo 93.911 de los 262.144 tokens originales. Al ser un checkpoint base, no está ajustado para instrucciones ni para formato de chat: se le pasa texto en bruto y continúa la secuencia.

La relevancia de esta ficha es doble: por un lado, documenta una técnica poco habitual (poda de vocabulario ponderada por frecuencia sobre FineWeb y FineWeb-2) aplicada a un modelo Gemma de cuarta generación; por otro, advierte de que el recorte tiene un coste medible en idiomas no contemplados, como el alemán, donde la calidad de continuación cae de forma notable. La licencia es Apache 2.0, aunque con las restricciones de uso adicionales que Google impone a la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), checkpoint base; sin encoders de audio ni visión en este GGUF |
| Parametros totales | 5.278.551.594 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (imatrix); único archivo publicado |
| Idiomas soportados | Polaco e inglés (británico y americano) de forma nativa tras el recorte; otros idiomas funcionan peor (ver mediciones) |
| Licencia | Apache 2.0, con Gemma Terms of Use, Prohibited Use Policy e Intended Use Statement adicionales |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 4,4 GB |
| Tamano del archivo | 4,37 GB (`gemma-4-E4B-pl-en.Q6_K.gguf`) |
| SHA-256 | `3dd13dca03340a40c3def80d9afee9391e7dfdee0e29567ceefbeffbbf17ad26` |
| Vocabulario | 93.911 tokens (de 262.144 originales) |
| Herramienta de conversion | `convert_hf_to_gguf.py` build b11115, bf16, poda posterior y cuantizacion Q6_K |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B` es un transformer de la familia Gemma 4, con 5.278.551.594 parámetros totales. Esta conversión no reentrena ni modifica los pesos de las capas: parte del checkpoint en bf16, lo convierte a GGUF con `convert_hf_to_gguf.py` (build b11115), recorta las tablas de embeddings y la tokenizer, y finalmente cuantiza a Q6_K usando la misma importance matrix que la versión completa de Animateus. No se incluyen los encoders de audio ni de visión.

La innovación técnica de esta ficha es la poda de vocabulario. Se conservan los tokens que aparecen al menos 3 veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), todos los tokens necesarios para construirlos con la tokenizer, y todos los tokens de control, byte y ASCII imprimibles. Se eliminan el resto de filas de `token_embd` y `per_layer_token_embd`, junto con las entradas correspondientes de la tokenizer y sus merges. Los identificadores de token se renumeran y los identificadores de tokens especiales se remapean. No se dispone de información sobre el dataset de preentrenamiento original, el número de tokens vistos, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto por continuación de secuencia en bruto (modelo base, no instruction-tuned).
- Autocompletado y sugerencia de texto en dispositivo, el caso de uso para el que fue podado.
- Generación en polaco e inglés (británico y americano) con vocabulario nativo completo.
- Generación en otros idiomas mediante tokens más cortos o bytes, con calidad degradada.
- No soporta tool calling ni function calling de forma nativa (no es un modelo ajustado para ello).
- No soporta agentes ni razonamiento multi-paso estructurado.
- No incluye visión ni audio en este GGUF, aunque el modelo base los tuviera.
- No dispone de modo thinking ni etiquetas think en esta conversión.

## Casos de uso

- Autocompletado en dispositivo para teclados y editores: el modelo está pensado para continuar texto con latencia baja; en la prueba de 120 pulsaciones reportada tarda 3,2 s con 0,7 s de CPU y 426 MB de pico de memoria, lo que lo hace viable en equipos sin GPU dedicada.
- Sugerencias de texto en aplicaciones de escritorio: con 4,37 GB en disco y cuantización Q6_K, se puede empaquetar junto a una app de escritura o correo para generar continuaciones locales sin enviar datos a la nube.
- Procesamiento de texto en polaco e inglés en local: al conservar el vocabulario nativo de ambos idiomas, es adecuado para pipelines de generación o reescritura en estos idiomas sin depender de servicios externos.
- Prototipado de modelos Gemma 4 en llama.cpp: sirve para probar la familia Gemma 4 en hardware modesto antes de invertir en la versión completa o en GPUs mayores.
- Investigación sobre poda de vocabulario: el repositorio incluye mediciones comparativas (tokens idénticos, caracteres ahorrados, primera palabra correcta) que permiten reproducir y evaluar la técnica en otros idiomas.
- Generación de texto en entornos con restricciones de memoria: el recorte de 6,22 GB a 4,37 GB facilita el despliegue en máquinas con 8 GB de RAM o VRAM, siempre que el idioma sea polaco o inglés.
- Fine-tuning ligero sobre un vocabulario reducido: al tener menos filas en las tablas de embeddings, el ajuste posterior en dominios concretos en polaco o inglés requiere menos memoria que sobre el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí incluye mediciones propias de su prueba de continuación de texto (longitud media, temperatura 0), comparando la versión completa con la podada:

| Idioma | Podado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → podado) | Primera palabra correcta (completo → podado) |
|---|---|---|---|---|---|
| pl | sí | 100,0% | 91,3% | 1,84 → 1,82 | 42,8% → 42,8% |
| en | sí | 100,0% | 72,4% | 2,36 → 2,38 | 56,6% → 56,4% |
| de | no | 0,0% | 20,0% | 2,26 → 1,22 | 53,2% → 38,0% |

Medición de rendimiento en 120 pulsaciones: versión completa 3,3 s (1,1 s de CPU, 535 MB de pico); versión podada 3,2 s (0,7 s de CPU, 426 MB de pico).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q6_K ocupa 4,37 GB, por lo que se necesita al menos ese espacio más el overhead de llama.cpp; en la prueba del autor el pico fue de 426 MB adicionales sobre el modelo cargado en un escenario de autocompletado.
- GPU recomendadas: no se especifican; por tamaño, cabe en GPUs consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; el repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput: en la prueba del autor, 120 pulsaciones en 3,2 s con 0,7 s de CPU y 426 MB de pico; no se publican tokens por segundo ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-pl-en-GGUF | 5.278.551.594 | no disponible | 93.911 tokens | Apache 2.0 + restricciones Gemma | GGUF Q6_K, 4,37 GB |
| Animateus/gemma-4-E4B-GGUF | 5.278.551.594 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | GGUF, 6,22 GB |
| google/gemma-4-E4B | 5.278.551.594 | no disponible | 262.144 tokens | Apache 2.0 + restricciones Gemma | safetensors (checkpoint original) |

La comparación relevante es frente a la versión completa de Animateus y al checkpoint original de Google: mismos parámetros y mismas capas, con diferencias en tamaño (4,37 GB frente a 6,22 GB) y en cobertura de vocabulario. No se dispone de datos de benchmarks estándar para comparar el rendimiento bruto frente a otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- El recorte de vocabulario degrada la calidad en idiomas no contemplados: en alemán, la primera palabra correcta cae del 53,2% al 38,0% y los caracteres ahorrados de 2,26 a 1,22.
- Es un checkpoint base, no instruction-tuned: no debe usarse con formato de chat ni con instrucciones; hay que alimentarlo con texto en bruto para continuar.
- No incluye los encoders de audio ni de visión del modelo base, por lo que no puede procesar imágenes ni audio.
- No se dispone de información sobre sesgos del modelo base ni sobre riesgos específicos de alucinación en esta conversión.
- La licencia Apache 2.0 convive con las Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement de Google, que siguen aplicando a los pesos aunque los redistribuya un tercero.
- El repositorio no es una publicación oficial de Google y no está afiliado ni respaldado por la compañía; "Gemma" es una marca de Google LLC.
- No se dispone de información sobre la longitud de contexto soportada en esta conversión.
- El uso comercial está permitido por Apache 2.0, pero sujeto a las restricciones de uso de Gemma; conviene revisar la Prohibited Use Policy antes de desplegarlo en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-pl-en-GGUF
- Versión completa de referencia: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
