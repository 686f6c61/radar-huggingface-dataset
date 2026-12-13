# Animateus/gemma-4-E4B-sv-GGUF

## Resumen

`Animateus/gemma-4-E4B-sv-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E4B` de Google, realizada por el usuario Animateus para el motor llama.cpp. No es una versión oficial de Google: se trata de una redistribución derivada con una modificación sustancial del vocabulario, recortado de 262.144 tokens a 43.088 para optimizar el modelo al idioma sueco. El objetivo declarado es el uso en el motor de sugerencias de texto en dispositivo de TypeSeer.

El modelo conserva la arquitectura, las capas y los pesos del checkpoint original (4.601.995.818 parámetros), pero elimina las filas de las tablas de embeddings correspondientes a tokens poco frecuentes en sueco, además de los encoders de audio y visión. El resultado es un archivo Q6_K de 3,81 GB frente a los 6,22 GB de la conversión GGUF completa, lo que reduce el uso de memoria y el tiempo de inferencia en CPU.

Es relevante para desarrolladores que necesiten un modelo de continuación de texto ligero, multilingüe con sesgo al sueco, ejecutable en hardware modesto mediante llama.cpp. No está pensado para instrucciones conversacionales: es un checkpoint base sin ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), checkpoint base; sin encoders de audio ni visión en esta conversión |
| Parametros totales | 4.601.995.818 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia ponderada, importance matrix); único archivo publicado |
| Idiomas soportados | Sueco (optimizado); inglés y otros idiomas funcionan con peor calidad por el recorte de vocabulario |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma de Google que siguen aplicando |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 43.088 tokens (original: 262.144) |
| Tamano del archivo | 3,81 GB (Q6_K) |
| SHA-256 | `c0134830e17a374a7ab7e76c3fc5fc80b6a85abea29364c9b0772af603e2eaca` |
| Modelo base | google/gemma-4-E4B |

## Arquitectura y entrenamiento

Se trata de un transformer de la familia Gemma 4 en su variante base (no ajustada por instrucciones). La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp (build b11115) a bf16, seguida de un recorte del vocabulario y una cuantización a Q6_K con la misma importance matrix que la conversión completa de Animateus. No se modificaron capas ni pesos más allá de las filas de `token_embd` y `per_layer_token_embd` correspondientes a los tokens eliminados.

El recorte del vocabulario se basó en un criterio de frecuencia: se conservaron los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2), los tokens necesarios para construir esos tokens, y todos los tokens de control, byte y ASCII imprimible. Los identificadores de token se renumeraron y los identificadores de tokens especiales se remapearon. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no lo detalla.

## Capacidades

- Generación y continuación de texto en sueco, con vocabulario optimizado para ese idioma.
- Continuación de texto en otros idiomas (incluido el inglés) con calidad degradada, ya que las palabras ausentes del vocabulario se representan con tokens más cortos o bytes.
- Sugerencia de texto en dispositivo (autocompletado), caso de uso principal declarado por el autor.
- No incluye capacidades de visión ni audio en esta conversión, aunque el checkpoint original pudiera tenerlas.
- No es un modelo ajustado por instrucciones: no se recomienda su uso con formato de chat ni para seguir instrucciones.
- Soporte de tool calling / function calling: no disponible en esta conversión base.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al sueco y, con menor calidad, al inglés y otros idiomas.

## Casos de uso

- Autocompletado en teclados móviles y aplicaciones de escritura en sueco: el modelo está diseñado para predecir la siguiente palabra o fragmento con un vocabulario reducido, lo que reduce el uso de memoria (389 MB de pico en la prueba del autor) y permite ejecución en dispositivo.
- Sugerencia de texto en tiempo real en editores: con 120 pulsaciones el modelo completa en 3,0 s con 0,5 s de CPU en la medición del autor, adecuado para entornos con recursos limitados.
- Generación de texto en sueco en servidores sin GPU: el formato GGUF y la cuantización Q6_K permiten ejecución en CPU con llama.cpp.
- Prototipado de aplicaciones de escritura asistida en sueco: el modelo base permite experimentar con continuación de texto sin necesidad de infraestructura de GPU.
- Filtrado y clasificación de texto sueco mediante puntuaciones de verosimilitud: al ser un modelo de lenguaje base, puede usarse para calcular probabilidades de secuencias en tareas de corrección o detección de errores.
- Investigación sobre compresión de vocabulario: el repositorio documenta el impacto del recorte en distintos idiomas, útil para estudiar el equilibrio entre tamaño y calidad multilingüe.

## Benchmarks y rendimiento

La model card incluye mediciones comparativas frente a la conversión GGUF completa (`Animateus/gemma-4-E4B-GGUF`) en la prueba de continuación de texto de TypeSeer (longitud media, temperatura 0):

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| Sueco (sv) | sí | 100,0% | 91,8% | 1,72 → 1,72 | 43,6% → 43,7% |
| Inglés (en) | no | 54,2% | 57,4% | 2,36 → 2,36 | 56,6% → 55,4% |

Rendimiento medido con 120 pulsaciones: versión completa 3,8 s, 1,0 s de CPU, 536 MB de pico; versión recortada 3,0 s, 0,5 s de CPU, 389 MB de pico. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q6_K ocupa 3,81 GB y el autor reporta un pico de 389 MB de memoria en su prueba de continuación de texto.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU mediante llama.cpp.
- ¿Cabe en GPU de consumo? Sí, por tamaño del archivo (3,81 GB) cabría en GPUs con 6 GB o más de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Animateus/gemma-4-E4B-sv-GGUF:Q6_K`); compatible con endpoints según los tags del repositorio.
- Latencia y throughput: 3,0 s para 120 pulsaciones con 0,5 s de CPU y 389 MB de pico en la medición del autor; no se dispone de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-4-E4B-sv-GGUF | 4.601.995.818 | no disponible | 43.088 | Apache 2.0 + restricciones Gemma | GGUF Q6_K |
| Animateus/gemma-4-E4B-GGUF | no disponible | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | GGUF |
| google/gemma-4-E4B | no disponible | no disponible | 262.144 | Apache 2.0 + restricciones Gemma | safetensors |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario degrada notablemente el rendimiento en idiomas distintos del sueco: en inglés solo el 54,2% de las líneas se tokenizan igual y la primera palabra correcta baja del 56,6% al 55,4%.
- Es un checkpoint base sin ajuste por instrucciones: no debe usarse con formato de chat ni para seguir instrucciones.
- No incluye los encoders de audio ni visión del modelo original.
- Riesgo de alucinación y sesgos: no documentado en la información disponible, pero inherente a un modelo de lenguaje base entrenado con texto web.
- Licencia: aunque el repositorio se distribuye bajo Apache 2.0, las restricciones de uso de Gemma de Google (Terms of Use, Prohibited Use Policy, Intended Use Statement) siguen aplicándose a los pesos.
- No es una versión oficial de Google; "Gemma" es una marca de Google LLC y el repositorio no está afiliado ni patrocinado por Google.
- Longitud de contexto no documentada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E4B-sv-GGUF
- Conversión GGUF completa: https://huggingface.co/Animateus/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
