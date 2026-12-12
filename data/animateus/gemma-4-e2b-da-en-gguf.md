# Animateus/gemma-4-E2B-da-en-GGUF

## Resumen

`Animateus/gemma-4-E2B-da-en-GGUF` es una conversión a GGUF del checkpoint base `google/gemma-4-E2B` de Google, publicada por el usuario Animateus y optimizada para su uso en llama.cpp. No se trata de un modelo entrenado desde cero ni de un ajuste fino: es una redistribución cuantizada y con el vocabulario recortado del modelo original de Google, pensada específicamente para las sugerencias de texto en dispositivo de la aplicación TypeSeer.

La modificación principal respecto al modelo original es la reducción del vocabulario de 262.144 tokens a 87.966, conservando únicamente los tokens utilizados por el danés y el inglés estadounidense en corpus web (FineWeb y FineWeb-2), además de los tokens de control, bytes y ASCII imprimible. Esto reduce el tamaño del archivo de 3,85 GB a 2,34 GB en cuantización Q6_K, a costa de degradar notablemente el rendimiento en otros idiomas.

El modelo tiene 2.819.277.859 parámetros totales y, según la model card, aproximadamente la mitad de ellos corresponden a tablas de embedding con una fila por token, lo que explica el impacto del recorte del vocabulario en el tamaño final. Se distribuye bajo licencia Apache 2.0, aunque con las restricciones de uso adicionales de la familia Gemma de Google. Es un checkpoint base, sin ajuste por instrucciones, por lo que debe utilizarse para continuación de texto y no para conversación con formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, checkpoint base); detalles de capas no disponibles |
| Parametros totales | 2.819.277.859 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (importancia ponderada, con importance matrix) |
| Idiomas soportados | Danés e inglés estadounidense (vocabulario recortado); otros idiomas funcionan de forma degradada |
| Licencia | Apache 2.0, con las restricciones de uso de Gemma aplicables |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B`, un checkpoint base de la familia Gemma 4 de Google. La model card indica que el modelo original tiene un vocabulario de 262.144 tokens y que aproximadamente la mitad de sus parámetros son tablas de embedding con una fila por token. No se proporcionan detalles sobre el número de capas, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; al ser un checkpoint base, no se ha aplicado ajuste por instrucciones.

La intervención de Animateus consiste en una conversión a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), seguida de un recorte del vocabulario y una cuantización a Q6_K usando la misma importance matrix que `Animateus/gemma-4-E2B-GGUF`. El recorte conserva los tokens que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma, los tokens necesarios para las fusiones del tokenizador y todos los tokens de control, byte y ASCII imprimible; se eliminan las filas correspondientes de `token_embd` y `per_layer_token_embd`, y se renumeran los ids de token, remapeando los ids de tokens especiales. Los codificadores de audio y visión no están incluidos en este GGUF.

## Capacidades

- Generación de texto por continuación: es un checkpoint base, por lo que se le debe proporcionar texto sin formato para continuar, no instrucciones con formato de chat.
- Sugerencias de texto en dispositivo: caso de uso principal declarado, orientado a la aplicación TypeSeer.
- Predicción de la siguiente palabra y autocompletado: la model card reporta métricas específicas de acierto de la primera palabra y de caracteres ahorrados en tareas de continuación.
- Soporte de danés e inglés estadounidense con vocabulario completo tras el recorte.
- Capacidad degradada en otros idiomas: las palabras ausentes del vocabulario se representan con tokens más cortos o bytes, con peor predicción.
- No incluye capacidades de visión ni de audio en este archivo GGUF.
- Soporte de tool calling y de agentes: no disponible (checkpoint base sin ajuste por instrucciones).
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Sugerencias de texto en dispositivo para teclados y aplicaciones de escritura: el modelo está diseñado para ejecutarse localmente en CPU con un consumo de memoria moderado (258 MB de pico en la prueba de 120 pulsaciones de la model card), lo que lo hace adecuado para autocompletado en tiempo real sin conexión.
- Autocompletado en danés en aplicaciones de productividad: al conservar el 100 % de los tokens del danés, mantiene el mismo rendimiento que el modelo completo en esa lengua (46,9 % de acierto en la primera palabra y 1,65 caracteres ahorrados por posición).
- Autocompletado en inglés estadounidense: conserva el 97,6 % de los tokens idénticos y prácticamente el mismo rendimiento que el modelo completo (55,9 % frente a 56,0 % en primera palabra correcta).
- Prototipado e investigación con llama.cpp: al ser un GGUF de 2,34 GB, permite experimentar con un modelo Gemma 4 en hardware de consumo sin necesidad de infraestructura de GPU.
- Aplicaciones de escritura con requisitos estrictos de privacidad: la inferencia local en CPU evita enviar el texto del usuario a servidores externos.
- Evaluación de técnicas de recorte de vocabulario: el repositorio documenta métricas comparativas entre el modelo completo y el recortado, útil para estudiar el compromiso entre tamaño y calidad multilingüe.
- Generación de texto genérica en danés e inglés: como modelo base, puede usarse para continuación de texto en estas dos lenguas, aunque sin las garantías de un modelo ajustado por instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye mediciones propias de la tarea de continuación de texto de TypeSeer comparando el modelo completo con el recortado:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| da | sí | 100,0 % | 83,2 % | 1,65 → 1,65 | 46,9 % → 46,9 % |
| en | sí | 97,6 % | 72,2 % | 2,36 → 2,37 | 56,0 % → 55,9 % |
| pl | no | 0,0 % | 13,6 % | 1,75 → 0,42 | 40,4 % → 14,6 % |

Mediciones de rendimiento en 120 pulsaciones: modelo completo 2,3 s de tiempo total, 0,9 s de CPU y 373 MB de pico de memoria; modelo recortado 1,8 s, 0,5 s de CPU y 258 MB de pico.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q6_K ocupa 2,34 GB; la model card reporta un pico de 258 MB de memoria en la prueba de continuación de texto, lo que sugiere que puede ejecutarse en memoria del sistema sin GPU.
- GPU recomendadas: no se especifican en la información disponible; al ser un GGUF para llama.cpp, puede ejecutarse tanto en CPU como en GPU compatibles con llama.cpp.
- Cabe en GPU de consumo: sí, dado el tamaño del archivo de 2,34 GB, es compatible con GPUs de consumo con suficiente memoria, aunque no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (probado con la build b11115 en la conversión); el repositorio incluye el comando `llama-cli -hf Animateus/gemma-4-E2B-da-en-GGUF:Q6_K`. Otras herramientas compatibles con GGUF no se mencionan explícitamente.
- Latencia y throughput: en la prueba de 120 pulsaciones, 1,8 s de tiempo total y 0,5 s de CPU con el modelo recortado; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|---|
| Animateus/gemma-4-E2B-da-en-GGUF | 2.819.277.859 | no disponible | da, en (vocabulario recortado) | Apache 2.0 + restricciones Gemma | GGUF Q6_K | 2,34 GB |
| Animateus/gemma-4-E2B-GGUF | no disponible | no disponible | no disponible | Apache 2.0 + restricciones Gemma | GGUF | 3,85 GB |
| google/gemma-4-E2B | 2.819.277.859 (según dato de safetensors del derivado) | no disponible | no disponible | Apache 2.0 + restricciones Gemma | safetensors | no disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se han proporcionado datos de otros modelos de la misma categoría para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El recorte del vocabulario degrada gravemente el rendimiento en idiomas distintos del danés y el inglés estadounidense: en polaco, la primera palabra correcta cae del 40,4 % al 14,6 % y los caracteres ahorrados de 1,75 a 0,42.
- Es un checkpoint base sin ajuste por instrucciones: no debe usarse con formato de chat ni para seguir instrucciones complejas; la model card recomienda introducir texto sin formato para continuar.
- No incluye los codificadores de audio ni de visión del modelo original.
- Riesgo de alucinación: no se documenta de forma específica, pero es inherente a un modelo de lenguaje base de este tamaño.
- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento sobre corpus web (FineWeb y FineWeb-2) puede introducir sesgos presentes en esos datos.
- Restricciones de licencia: aunque la licencia declarada es Apache 2.0, Google aplica restricciones de uso adicionales a la familia Gemma (Terms of Use, Prohibited Use Policy e Intended Use Statement) que no quedan anuladas por la etiqueta Apache y siguen aplicando a estos pesos.
- No es una publicación oficial de Google: "Gemma" es una marca de Google LLC y el repositorio no está afiliado, respaldado ni patrocinado por Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-4-E2B-da-en-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante GGUF completa: https://huggingface.co/Animateus/gemma-4-E2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Gemma Intended Use Statement: https://ai.google.dev/gemma/intended_use_statement
