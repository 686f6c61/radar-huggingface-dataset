# flintglass/Inkling-2-Mini-PrismJava-GGUF

## Resumen

`flintglass/Inkling-2-Mini-PrismJava-GGUF` es una cuantización en formato GGUF (`Q4_K_M`, 16,28 GB) del ajuste fino `flintglass/Inkling-2-Mini-PrismJava` (Wave 58), un especialista en Java 21 (OpenJDK 21) derivado del modelo base `thinkingmachines/Inkling-2-Mini`, con 26.070.385.152 parámetros totales y arquitectura MoE (denominada 26B-A3B en la model card). El autor es el usuario de Hugging Face `flintglass`, que publica el modelo bajo licencia Apache-2.0 y lo entrena sobre el corpus sintético `flintglass/PrismJava-Hard-Corpus`, verificado de forma activa con `javac --release 21 -Xlint:all -Werror` y `java -ea`.

El problema que resuelve es la generación de código Java 21 que compile sin advertencias y pase baterías de pruebas adversariales ocultas, un escenario donde el modelo base apenas alcanza un 2,20 % de Pass@1 en `hard_test` (n=500). Tras el ajuste fino, el modelo reporta un 61,80 % de Pass@1 y un 90,4 % de compilación sin advertencias, además de reducir la longitud media de salida de 1789,5 a 999,8 tokens. Su relevancia actual radica en ofrecer un especialista de código Java 21 ejecutable en local mediante `llama.cpp` u Ollama con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (denominada 26B-A3B en la model card); no se detalla la arquitectura interna del transformer |
| Parametros totales | 26.070.385.152 (metadatos del Hub; ~26B) |
| Parametros activos | No disponible (la model card indica "A3B" pero no especifica el número exacto) |
| Longitud de contexto | No disponible (el ejemplo de `llama-server` usa `-c 8192`) |
| Tipos de cuantizacion | `Q4_K_M` (única variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-PrismJava-Q4_K_M.gguf`, 16,28 GB) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un modelo de mezcla de expertos (MoE) de aproximadamente 26B parámetros totales, y se ajusta mediante PEFT LoRA sobre el corpus `flintglass/PrismJava-Hard-Corpus`. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; sí indica que el corpus se sintetizó con el modelo Apache-2.0 `google/gemma-4-26b-a4b-it` y que cada solución fue compilada y ejecutada en vivo con OpenJDK 21 (`javac --release 21 -Xlint:all -Werror` + `java -ea`) frente a arneses de pruebas visibles y ocultos.

La selección de checkpoint se realizó estrictamente sobre el conjunto de validación (`best_epoch=2`). El benchmark `hard_test` está compuesto por clases Java 21 de biblioteca estándar (records, interfaces selladas, pattern matching, streams, `java.util.concurrent`, `java.time`); los proyectos Maven/Gradle multimódulo y los frameworks de terceros como Spring o Netty quedan fuera de la distribución evaluada, según se aclara en la propia model card.

## Capacidades

- Generación de código Java 21 conforme a OpenJDK 21, con énfasis en compilación sin advertencias bajo `-Xlint:all -Werror`.
- Resolución de problemas de programación Java con baterías de pruebas adversariales ocultas.
- Uso de características modernas del lenguaje: records, interfaces selladas, pattern matching, streams, `java.util.concurrent` y `java.time`.
- Salida más concisa que el modelo base: reducción del 44,1 % en tokens medios de salida (1789,5 → 999,8).
- Compatibilidad con endpoints de inferencia y con `llama.cpp` y Ollama.
- Capacidad conversacional (tag `conversational` en el Hub).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de codificación Java 21 en el IDE: el modelo genera clases Java 21 que compilan con `-Xlint:all -Werror`, lo que reduce la iteración de corrección manual de avisos del compilador.
- Generación de pruebas unitarias en Java: útil para crear arneses de pruebas con `java -ea` que el propio modelo puede validar antes de devolver la solución.
- Migración de código heredado a Java 21: reescritura de constructos antiguos hacia records, interfaces selladas y pattern matching, aprovechando el conocimiento del modelo sobre la biblioteca estándar de Java 21.
- Automatización de pipelines de CI para Java: integración con `llama-server` en el puerto 8080 para revisar o generar diffs de Java que serán validados por `javac` y la ejecución de pruebas en el pipeline.
- Asistencia en concurrencia con `java.util.concurrent`: generación de implementaciones de productor-consumidor, ejecutores y futuros con pruebas de ejecución verificación mediante `java -ea`.
- Despliegue local con Ollama: ejecución mediante `ollama run hf.co/flintglass/Inkling-2-Mini-PrismJava-GGUF:Q4_K_M` en entornos sin conexión o con requisitos de privacidad, al mantener todo el procesamiento en local.
- Prototipado de utilidades de fecha y hora con `java.time`: generación de código para conversiones, zonas horarias y cálculos temporales con verificación de compilación.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al ajuste fino original (`Inkling-2-Mini-PrismJava`), evaluado sobre `hard_test` (n=500) con arneses idénticos entre modelo base y entrenado:

| Modelo | All-Java 21 Pass@1 | Compilación sin advertencias | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Inkling-2-Mini-PrismJava` (26B-A3B MoE) | 61,80 % | 90,4 % | 84,8 % | 61,8 % | 999,8 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 55,40 % | 79,0 % | 76,8 % | 55,4 % | 947,7 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 35,00 % | 73,4 % | 60,8 % | 35,0 % | 954,7 |
| Qwen3.8-27B (`qwen/qwen3.5-27b`) | 32,80 % | 53,4 % | 46,0 % | 32,8 % | 1137,4 |
| Qwen3.6-35B-A3B (`qwen/qwen3.5-35b-a3b`) | 27,20 % | 48,6 % | 39,4 % | 27,2 % | 1208,3 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 25,20 % | 43,8 % | 41,6 % | 25,2 % | 1792,7 |
| Base idéntico (`thinkingmachines/Inkling-2-Mini`) | 2,20 % | 3,6 % | 3,6 % | 2,2 % | 1789,5 |

No se han publicado resultados de benchmarks en la información disponible para la variante cuantizada `Q4_K_M`; las cifras anteriores corresponden al ajuste fino publicado por el mismo autor.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16,28 GB solo para los pesos `Q4_K_M`; con contexto de 8192 tokens y caché KV se recomienda disponer de 20 GB o más de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB), RTX 3090 (24 GB); una GPU de 24 GB permite cargar los pesos completos de la cuantización.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como RTX 4090 o RTX 3090 con contexto moderado; en GPUs de 16 GB no cabe la cuantización `Q4_K_M` completa.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama; el Hub etiqueta el repositorio como `endpoints_compatible`. No se documenta soporte para vLLM ni TGI con este GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Uso de CPU: no se documenta; el tamaño de 16,28 GB hace inviable una ejecución fluida solo en CPU para la mayoría de equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Java 21 Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Inkling-2-Mini-PrismJava` (este modelo) | ~26B totales (MoE) | No disponible | 61,80 % | Apache-2.0 | GGUF `Q4_K_M` en Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 55,40 % | No disponible en la información proporcionada | Modelo de terceros citado en la model card |
| DeepSeek-V3.2 | No disponible | No disponible | 35,00 % | No disponible en la información proporcionada | Modelo de terceros citado en la model card |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 27,20 % | No disponible en la información proporcionada | Modelo de terceros citado en la model card |
| `thinkingmachines/Inkling-2-Mini` (base) | ~26B (MoE) | No disponible | 2,20 % | No disponible | Modelo base en Hugging Face |

La comparativa se limita a los datos de la model card: el especialista lidera en Pass@1 y en compilación sin advertencias sobre el conjunto evaluado, aunque Gemma-4-31B-IT produce salidas algo más cortas (947,7 frente a 999,8 tokens medios).

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre un corpus sintético generado por `google/gemma-4-26b-a4b-it`, puede heredar sesgos del modelo generador y del formato de datos sintéticos.
- Riesgo de alucinación: el modelo está optimizado para clases Java 21 de la biblioteca estándar; fuera de ese ámbito (Maven/Gradle multimódulo, Spring, Netty) el rendimiento no está evaluado y puede degradarse significativamente.
- El 61,80 % de Pass@1 en `hard_test` implica que cerca de 4 de cada 10 problemas ocultos fallan; no es un modelo fiable sin verificación de compilación y pruebas en producción.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo deriva de `thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en la información proporcionada; conviene verificar la compatibilidad de la licencia del modelo base antes de un despliegue comercial.
- La variante publicada en este repositorio es una cuantización `Q4_K_M`; no hay resultados de benchmarks propios para la versión cuantizada, por lo que las cifras del ajuste fino original pueden no trasladarse exactamente.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-29; no existe validación independiente de terceros.
- No se documentan idiomas soportados ni capacidades de tool calling o agentes; la integración en orquestadores de agentes requeriría verificación empírica.
- La longitud de contexto no está especificada; el ejemplo de arranque usa 8192 tokens y no debe asumirse una ventana mayor sin probarla.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismJava-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Inkling-2-Mini-PrismJava
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJava-Hard-Corpus
