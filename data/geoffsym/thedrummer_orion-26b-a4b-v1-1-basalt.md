# geoffsym/TheDrummer_Orion-26B-A4B-v1.1-basalt

## Resumen

TheDrummer_Orion-26B-A4B-v1.1-basalt es un empaquetado (pack) del modelo TheDrummer/Orion-26B-A4B-v1.1, un fine-tune de google/gemma-4-26B-A4B-it, preparado por el usuario geoffsym para el motor de inferencia Basalt. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos a un formato optimizado para hardware NVIDIA Blackwell: expertos enrutados en NVFP4, atención/MLP/cabeza en FP8, torre de visión en BF16 y un drafter de decodificación especulativa (gemma-4-26B-A4B-it-assistant).

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token (de ahí el sufijo A4B), con capacidades multimodales imagen-texto y una ventana de contexto que el pack declara servir hasta 262.144 tokens. La relevancia de este artefacto es práctica: permite ejecutar un modelo multimodal MoE de gran contexto en una GPU de consumo Blackwell (RTX 5060 Ti de 16 GB) con un rendimiento medido de aproximadamente 109 tokens/s en decodificación.

El pack está pensado exclusivamente para el motor Basalt 0.6.0 o superior sobre arquitecturas NVIDIA sm_120 (Blackwell), por lo que no es un formato portable a otros runtimes como llama.cpp o vLLM. La licencia es Apache 2.0, heredada del modelo base y de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), base Gemma 4 |
| Parametros totales | 26B (aprox., segun nombre del modelo base) |
| Parametros activos | 4B (aprox., segun sufijo A4B) |
| Longitud de contexto | 262.144 tokens (configuracion de servicio del pack) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, MLP, cabeza), BF16 (torre de vision); KV cache FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario `.basalt` (18.425.226.856 bytes, 17,16 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) derivado de google/gemma-4-26B-A4B-it, con una torre de visión para entrada multimodal imagen-texto. TheDrummer/Orion-26B-A4B-v1.1 es un fine-tune de ese modelo base; no se dispone de detalles sobre el dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

La innovación de este pack concreto es de despliegue, no de entrenamiento: cuantiza los expertos enrutados a NVFP4 y el resto de componentes (atención, MLP, cabeza) a FP8, mantiene la torre de visión en BF16 y añade un modelo drafter (gemma-4-26B-A4B-it-assistant) para decodificación especulativa, con una tasa de aceptación de borradores del 60,0 % medida en el benchmark del autor. El pack se construye con la herramienta `tools/convert/convert.py` de Basalt y requiere el motor Basalt 0.6.0+ sobre NVIDIA Blackwell (`sm_120`).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16.
- Ventana de contexto larga: hasta 262.144 tokens en la configuración de servicio documentada.
- Decodificación especulativa integrada mediante drafter, con aceleración de decodificación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar hasta 262.144 tokens de contexto combinando texto e imágenes, adecuado para revisar informes extensos, contratos escaneados o documentación técnica con figuras en una sola pasada.
- Asistentes conversacionales de contexto largo: al mantener una ventana de 256K tokens, puede sostener conversaciones multi-turno con historial extenso sin truncar, útil en soporte técnico especializado.
- Procesamiento de imagen-texto en local: la torre de visión en BF16 permite describir, resumir o extraer información de capturas, diagramas y fotografías en un equipo de sobremesa con GPU de consumo.
- Prototipado e investigación en hardware de consumo: con 11,28 GiB de VRAM medidos en una RTX 5060 Ti de 16 GB, es viable experimentar con un MoE multimodal de 26B en una estación de trabajo personal.
- Generación asistida de documentación técnica a partir de capturas de pantalla o diagramas de arquitectura, combinando entrada visual y salida de texto largo.
- Evaluación comparativa de fine-tunes: al ser un pack del fine-tune Orion sobre Gemma 4, sirve para medir el efecto de ese fine-tune frente al modelo base en tareas multimodales y de contexto largo.
- Inferencia de baja latencia en Blackwell: con 109,4 tokens/s de decodificación medida, es adecuado para aplicaciones interactivas que requieran respuestas rápidas en local.

## Benchmarks y rendimiento

Medido por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.6.2.560.g9c51e137b`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | fp16 | 2.048 | 1637,8 | 109,4 | 60,0 % | 11,28 | 12,25 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,28 GiB medidos en la configuración de servicio con contexto de 262.144 tokens y KV en FP16; el pack ocupa 17,16 GiB en disco.
- RAM del sistema: 12,25 GiB medidos en el benchmark del autor, además de 64 GB DDR4 en el equipo de prueba.
- GPU recomendadas: exclusivamente NVIDIA Blackwell (`sm_120`), como la RTX 5060 Ti de 16 GB empleada en la medición; no se documenta soporte para A100, H100 ni RTX 4090 (arquitecturas anteriores a Blackwell).
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB según la medición publicada; se recomienda reservar al menos 1 GiB adicional (`--vram-reserve-mib 1024`).
- Opciones de despliegue: únicamente el motor Basalt 0.6.0 o superior mediante `basalt-inference serve`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1637,8 t/s a profundidad de prompt de 2048 y decodificación de 109,4 t/s con decodificación especulativa (60,0 % de aceptación de borradores), medidos en la RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheDrummer_Orion-26B-A4B-v1.1-basalt (este pack) | 26B totales / 4B activos | 262.144 | `.basalt` (NVFP4/FP8/BF16) | Apache 2.0 | Hugging Face, solo motor Basalt en Blackwell |
| TheDrummer/Orion-26B-A4B-v1.1 (modelo base del pack) | 26B totales / 4B activos | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (modelo original) | 26B totales / 4B activos | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face |
| jesdga/Gemma-4-Basalt (misma receta, modelo base sin fine-tune) | 26B totales / 4B activos | no disponible | `.basalt` | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo de calidad entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: requiere NVIDIA Blackwell (`sm_120`) y el motor Basalt 0.6.0+; no funciona en GPUs anteriores ni en otros runtimes de inferencia.
- Formato propietario: el pack `.basalt` no es portable a llama.cpp, vLLM, Ollama o TGI, lo que limita su integración en infraestructuras existentes.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4, hereda los sesgos del modelo original, no documentados aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no documentados; no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y del fine-tune Orion, ya que el pack solo declara heredar la licencia.
- Decodificación especulativa: la tasa de aceptación del drafter es del 60,0 % en la medición publicada; el rendimiento puede variar según la carga y el tipo de prompt.
- Contexto largo: aunque se sirve con 262.144 tokens, no se han publicado evaluaciones de calidad (por ejemplo, recuperación en el medio del contexto) a esa longitud.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/TheDrummer_Orion-26B-A4B-v1.1-basalt
- Modelo base del pack: https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Modelo original Gemma 4: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter de decodificación especulativa: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
