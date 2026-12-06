# MLXBits/Qwen4-35B-A3B-Uncensored-oQ3e-mlx

## Resumen

Qwen4-35B-A3B-Uncensored-oQ3e-mlx es una cuantización de 3 bits (grupo de 64, 3,5 bits efectivos por peso) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por MLXBits para su ejecución en Apple Silicon mediante la librería MLX y la herramienta oMLX 0.8.5. El modelo base es una variante de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades de visión y lenguaje, al que se le han eliminado las negativas de respuesta mediante ablación direccional (abliteration). Esta build reduce el peso de 113,7 GB en BF16 a 30,9 GB, manteniendo el codificador visual y la cabeza MTP.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en equipos Mac con memoria unificada moderada (incluso 24 GB con técnicas de offload), algo impensable con los pesos originales. Incorpora una tabla de n-gramas de 12,8 GB que puede residir en SSD y un esquema de cuantización por capas que preserva las partes sensibles en mayor precisión. El modelo está pensado para generación de texto, razonamiento, código y tareas de imagen-texto, con soporte de tool calling y modo de pensamiento.

La licencia es Apache 2.0, heredada del modelo base Qwen4, y el idioma declarado es únicamente inglés. Al tratarse de una versión "uncensored", el modelo responde a solicitudes que el modelo original rechazaría, lo que traslada al usuario la responsabilidad sobre su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con visión (qwen4_moe), cabeza MTP y tabla de n-gramas |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (modelo MoE con 40 capas y 256 expertos enrutados por capa; no se especifica el número de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e: 3 bits con grupo de 64 en expertos enrutados (3,5 bits efectivos), 4 bits en tabla de n-gramas y cabeza MTP, mixta en atención y shared experts, BF16 en codificador visual |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa, además de expertos compartidos, routers y normas. Incorpora un codificador visual que lo habilita para tareas image-text-to-text, y una cabeza MTP (multi-token prediction) que permite activar la decodificación especulativa "Lightning MTP" en oMLX. La cuantización se realizó con oMLX 0.8.5 en modo oQe (importancia), que mide la sensibilidad de cada capa sobre los pesos BF16 originales y planifica anchos de bits por capa. Se recopiló una matriz de importancia a partir de 1.024 secuencias de 512 tokens y se aplicó a 744 tensores; 12 de 31.488 slots de expertos no recibieron datos de calibración. El paso de refinamiento de error de salida se aplicó a 722 tensores, reduciendo su error ponderado un 8,2% según la métrica interna de oMLX.

El modelo base, OpenUncensored/Qwen4-35B-A3B-Uncensored, es una versión de Qwen4-35B-A3B a la que se le han eliminado las negativas de respuesta mediante ablación direccional. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La build incluye una tabla de n-gramas de 12,8 GB en 4 bits que acelera la decodificación y que puede mantenerse en SSD con la opción de offload de oMLX.

## Capacidades

- Generación de texto y razonamiento multi-turno, con modo de pensamiento (thinking) activable.
- Generación de código (Python y otros lenguajes) y matemáticas.
- Capacidades de visión: pipeline image-text-to-text, con codificador visual en BF16.
- Soporte de tool calling y function calling (heredado del modelo base Qwen4).
- Razonamiento agéntico multi-paso.
- Decodificación especulativa mediante MTP (Lightning MTP en oMLX).
- Capacidades multilingües limitadas al inglés según la model card.
- Modelo "uncensored": responde a solicitudes que el modelo original rechazaría.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede generar y explicar código Python con velocidades de 90-96 t/s en un MacBook Pro M5 Pro de 64 GB, integrándose en editores o terminales sin depender de la nube.
- Análisis de imágenes y documentos escaneados: gracias al codificador visual en BF16, puede describir imágenes, extraer texto y responder preguntas sobre capturas o diagramas en flujos de trabajo de investigación.
- Automatización de tareas agénticas con tool calling: el soporte de function calling permite conectar el modelo a APIs y bases de datos para pipelines multi-paso, con la ventaja de ejecutarse íntegramente en el dispositivo.
- Generación de texto creativo sin restricciones: la variante uncensored permite escribir narrativa o guiones con temáticas que el modelo original rechazaría, útil en entornos de investigación creativa.
- Prototipado de asistentes conversacionales en Apple Silicon: con 30,9 GB y opciones de offload para Macs de 24 GB, sirve para validar productos conversacionales antes de desplegar en infraestructura mayor.
- Investigación sobre alineación y seguridad: al ser una versión abliterated, permite estudiar el comportamiento del modelo ante solicitudes sensibles y comparar con la versión original.
- Evaluación de cuantizaciones en hardware de consumo: la tabla de builds (oQ2.5e, oQ3e, oQ3.5e) facilita medir el impacto de la precisión en latencia y calidad sobre Mac mini y MacBook Pro.

## Benchmarks y rendimiento

Los datos disponibles son del benchmark interno de oMLX 0.8.5 sobre un MacBook Pro con M5 Pro y 64 GB, con Lightning MTP activado. "1K" corresponde a un prompt de 1.024 tokens y "4K" a 4.096 tokens, generando 128 tokens.

| Build | Prompt | TTFT 1K (ms) | Prompt t/s 1K | Generación t/s 1K | Generación t/s 4K |
|---|---|---|---|---|---|
| oQ2.5e | Código (Python) | 449 | 2283 | 90,9 | 84,6 |
| oQ2.5e | Novela (inglés) | 429 | 2385 | 81,1 | 76,0 |
| oQ3e | Código (Python) | 476 | 2150 | 92,3 | 96,2 |
| oQ3e | Novela (inglés) | 447 | 2290 | 90,8 | 86,3 |

En un Mac mini de 24 GB (M4 Pro) con offload de expertos y de tabla n-gramas, la build oQ3e alcanza un pico de 12,5 GB y genera entre 18 y 34 t/s por solicitud. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 30,3 GB de pico con prompt de 4K y 128 tokens generados, sin offload.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (MacBook Pro M5 Pro 64 GB probado); en Macs de 24 GB funciona con offload.
- Cabe en GPU de consumo: sí, en Apple Silicon; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: oMLX 0.8.5 (probado); otras apps MLX necesitan soporte propio de Qwen4 (qwen4_moe) y no han sido probadas.
- Offload: MoE Expert Offload y SSD N-gram Offload permiten ejecutar en 24 GB con un pico de 12,5 GB; el offload de n-gramas ralentiza la decodificación unas 2,5 veces según oMLX.
- Latencia y throughput: TTFT de 447-476 ms con prompt de 1K; generación de 90-96 t/s en M5 Pro 64 GB; 18-34 t/s en M4 Pro 24 GB con offload.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ3e-mlx (este) | 56,8 B totales | no disponible | Apache 2.0 | MLX / oMLX | Cuantización 3 bits para Apple Silicon, visión, uncensored |
| Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx | 56,8 B totales | no disponible | Apache 2.0 | MLX / oMLX | 27,8 GB, 2,6 bits por peso, pico 27,5 GB |
| Qwen4-35B-A3B-Uncensored-oQ3.5e-mlx | 56,8 B totales | no disponible | Apache 2.0 | MLX / oMLX | 31,7 GB, 3,8 bits por peso, pico 31,2 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 56,8 B totales | no disponible | Apache 2.0 | Pesos BF16 (113,7 GB) | Modelo base sin cuantizar |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ablación direccional elimina las negativas de respuesta, por lo que puede generar contenido sensible o inapropiado; el usuario es responsable de su uso.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de fidelidad en la información disponible.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no especificada; no se puede confirmar el máximo de tokens soportado.
- Calidad de la cuantización: 12 de 31.488 slots de expertos no recibieron datos de importancia y 3 tensores se redondearon sin matriz de importancia.
- Compatibilidad limitada: solo probado en oMLX 0.8.5; otras apps MLX requieren soporte de Qwen4 y no han sido validadas.
- El offload de la tabla n-gramas en SSD ralentiza la decodificación aproximadamente 2,5 veces.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base uncensored puede conllevar riesgos legales o de reputación en producción.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta build.

## Enlaces

- Hugging Face: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ3e-mlx
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Build oQ2.5e: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ2.5e-mlx
- Build oQ3.5e: https://huggingface.co/MLXBits/Qwen4-35B-A3B-Uncensored-oQ3.5e-mlx
- Repositorio oMLX: https://github.com/jundot/omlx
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
