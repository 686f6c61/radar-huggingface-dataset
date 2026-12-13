# Animateus/gemma-4-E4B-vi-en-GGUF

## Resumen

`Animateus/gemma-4-E4B-vi-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, publicada por el usuario Animateus. No es una versión oficial de Google. El modelo conserva la arquitectura y los pesos del checkpoint original, pero el vocabulario se ha recortado de 262.144 tokens a 79.640, eliminando las filas de las tablas de embeddings correspondientes a tokens poco frecuentes en vietnamita e inglés americano. El resultado es un fichero Q6_K de 4,21 GB frente a los 6,22 GB de la conversión completa del mismo autor.

El objetivo declarado es el uso en el motor de sugerencias de texto en dispositivo de TypeSeer, de ahí que se priorice el tamaño reducido y el rendimiento en CPU. El recorte se hizo conservando todo token que aparezca al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), además de los tokens necesarios para construirlos y todos los de control, byte y ASCII imprimible. Los identificadores de token se renumeran y los tokens especiales se remapean.

Se trata de un checkpoint base, no ajustado por instrucciones, por lo que debe usarse con texto plano para continuación y no con formato de chat. Los codificadores de audio y visión no están incluidos: solo se distribuye la parte de texto. La licencia es Apache 2.0, aunque Google mantiene restricciones de uso adicionales para la familia Gemma que no quedan anuladas por dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-E4B`); codificadores de audio y visión excluidos |
| Parametros totales | 5.088.576.042 (según safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K con importance matrix (único fichero publicado) |
| Idiomas soportados | Vietnamita e inglés americano (vocabulario recortado para ellos); otros idiomas funcionan con peor predicción |
| Licencia | Apache 2.0, con las Gemma Terms of Use y la Prohibited Use Policy de Google aplicables |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `google/gemma-4-E4B` y mantiene sin cambios sus capas y pesos. La conversión se realizó a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), tras lo cual se recortó el vocabulario y se cuantizó a Q6_K usando la misma importance matrix que la conversión completa de Animateus. El recorte afecta únicamente a las filas de `token_embd` y `per_layer_token_embd` correspondientes a tokens eliminados, junto con las entradas y merges del tokenizador asociados, con renumeración de identificadores y remapeo de tokens especiales.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de Google y no se detallan en la model card. La innovación técnica destacable de esta publicación es el propio recorte de vocabulario guiado por frecuencia en corpus web por idioma, que reduce el tamaño del fichero un 32 % aproximadamente (de 6,22 GB a 4,21 GB) manteniendo el rendimiento en los idiomas objetivo.

## Capacidades

- Generación de texto por continuación de texto plano, al ser un checkpoint base sin ajuste por instrucciones.
- Sugerencia de texto en dispositivo orientada a vietnamita e inglés americano, con métricas de acierto medidas por el autor.
- Manejo de otros idiomas de forma degradada: las palabras fuera del vocabulario se representan con tokens más cortos o bytes.
- No incluye capacidades de visión ni de audio en este fichero, pese a que el modelo base las tenga.
- Soporte de tool calling / function calling: no disponible en un checkpoint base.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al vietnamita y al inglés americano en la práctica.

## Casos de uso

- Sugerencias de texto en dispositivo (autocompletado): es el caso para el que se creó el modelo, pensado para el motor de TypeSeer, con consumo medido de 416 MB de pico y 0,6 s de CPU en 120 pulsaciones.
- Aplicaciones móviles o de escritorio con recursos limitados: el fichero Q6_K de 4,21 GB y su ejecución en CPU mediante llama.cpp permiten integrarlo en entornos sin GPU dedicada.
- Procesamiento de texto en vietnamita: el vocabulario conserva el 100 % de los tokens de prueba en ese idioma y mantiene el mismo rendimiento que la versión completa (1,91 → 1,92 caracteres ahorrados por posición).
- Procesamiento de texto en inglés americano: conserva el 97,6 % de tokens idénticos y un rendimiento prácticamente igual al completo (2,36 → 2,38 caracteres ahorrados).
- Prototipado e investigación sobre recorte de vocabulario: sirve como referencia para estudiar el impacto del pruning de embeddings en la calidad de predicción por idioma.
- Inferencia local con llama.cpp: se puede lanzar directamente con `llama-cli -hf Animateus/gemma-4-E4B-vi-en-GGUF:Q6_K` para experimentar con continuación de texto.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente a la conversión completa `Animateus/gemma-4-E4B-GGUF`, con una prueba de continuación de texto de longitud media y temperatura 0. "Mismos tokens" es la proporción de líneas de prueba que se dividen exactamente en los mismos tokens; "caracteres ahorrados" son los caracteres ahorrados por posición; "primera palabra correcta" es la tasa de acierto de la primera palabra.

| Idioma | Recortado para él | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| vi | sí | 100,0 % | 89,2 % | 1,91 → 1,92 | 60,6 % → 60,6 % |
| en | sí | 97,6 % | 72,0 % | 2,36 → 2,38 | 56,6 % → 56,4 % |
| pl | no | 0,0 % | 13,4 % | 1,84 → 0,38 | 42,8 % → 14,1 % |

Medición de rendimiento con 120 pulsaciones: versión completa 4,7 s y 1,2 s de CPU con 538 MB de pico; versión recortada 3,8 s y 0,6 s de CPU con 416 MB de pico. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero Q6_K ocupa 4,21 GB en disco y requiere al menos esa cantidad de memoria para cargarse.
- GPU recomendadas: no especificadas por el autor; el modelo está pensado para ejecución en CPU con llama.cpp.
- ¿Cabe en GPU de consumo? Con 4,21 GB de pesos, cabría en GPUs con 6 GB o más de VRAM, aunque el autor no lo documenta.
- Opciones de despliegue: llama.cpp (probado con `llama-cli`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla.
- Latencia y throughput: 3,8 s y 0,6 s de CPU para 120 pulsaciones en la prueba del autor; no hay datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-vi-en-GGUF | 5.088.576.042 | no disponible | Apache 2.0 + restricciones Gemma | GGUF Q6_K (4,21 GB) | Vocabulario recortado a 79.640 tokens |
| Animateus/gemma-4-E4B-GGUF | 5.088.576.042 | no disponible | Apache 2.0 + restricciones Gemma | GGUF (6,22 GB) | Conversión completa, vocabulario de 262.144 tokens |
| google/gemma-4-E4B | 5.088.576.042 | no disponible | Apache 2.0 + restricciones Gemma | safetensors | Checkpoint original de Google, incluye visión y audio |

## Limitaciones y advertencias

- Es un checkpoint base: no está ajustado por instrucciones y no debe usarse con formato de chat.
- El recorte de vocabulario degrada notablemente idiomas distintos del vietnamita y el inglés americano; en polaco la primera palabra correcta cae del 42,8 % al 14,1 % y los caracteres ahorrados del 1,84 al 0,38.
- No incluye los codificadores de visión ni de audio del modelo base.
- Riesgo de alucinación inherente a un modelo de lenguaje base; no se documentan mitigaciones.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: además de Apache 2.0, se aplican las Gemma Terms of Use, la Prohibited Use Policy y la Intended Use Statement de Google, que el autor indica que siguen vigentes independientemente de quién redistribuya los pesos.
- El repositorio no es una publicación oficial de Google y "Gemma" es una marca de Google LLC.
- Solo se publica una cuantización (Q6_K); no hay alternativas Q4, Q5 o Q8 en este repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-vi-en-GGUF
- Conversión completa del mismo autor: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
