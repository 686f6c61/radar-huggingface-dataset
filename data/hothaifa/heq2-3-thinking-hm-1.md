# Hothaifa/HEQ2.3-Thinking-HM.1

## Resumen

HEQ2.3-Thinking-HM.1 es un ajuste fino (fine-tune) de tipo instruct/thinking desarrollado por Hothaifa Eqbal bajo la marca HEQ-AI, construido sobre el modelo base Hothaifa/HEQ2.3-Thinking-Final, que a su vez se etiqueta como derivado de la familia Gemma 4. El modelo está especializado en generación de código y razonamiento lógico, y se presenta explícitamente como una variante orientada a tareas técnicas frente a otras versiones del autor optimizadas para diálogo conversacional.

Con 31.273 millones de parámetros totales (31,27 B) y un repositorio de 62,6 GB en formato safetensors, se distribuye con licencia Apache 2.0 y pipeline declarado image-text-to-text, aunque la model card no documenta capacidades de visión ni detalles sobre el entrenamiento multimodal. La model card declara soporte de árabe e inglés y una puntuación subjetiva de calidad de código de aproximadamente 7,5/10, sin metodología de evaluación publicada.

Su relevancia actual es limitada y de nicho: se trata de un modelo comunitario con 56 descargas y 0 likes en el momento de la consulta, sin benchmarks verificables ni paper asociado. Resulta interesante como ejemplo de fine-tuning ligero con Unsloth sobre una base grande, pero su adopción en producción exige validación propia debido a los bugs declarados por el propio autor (sensibilidad al prompt y alucinación de identidad en torno al 8 % de las respuestas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, según etiquetas del autor); detalles no disponibles |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit documentada en el ejemplo de la model card (load_in_4bit vía Unsloth); no se listan otras variantes publicadas |
| Idiomas soportados | Árabe (ar) e inglés (en); la metadata de Hugging Face solo lista en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 62,6 GB); no se referencia GGUF |
| Libreria | transformers |
| Pipeline declarado | image-text-to-text |
| Modelo base | Hothaifa/HEQ2.3-Thinking-Final |
| Descargas / likes | 56 / 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `gemma4` y del pipeline `image-text-to-text` declarado en Hugging Face. Por el recuento de parámetros (31,27 B) y el tamaño del repositorio (62,6 GB en safetensors), se trata de un transformer decoder-only de gran tamaño, presumiblemente en precisión bf16/fp16, sin indicios de arquitectura MoE ni de mecanismos híbridos SSM. No se especifican número de capas, dimensión oculta, cabezas de atención ni vocabulario.

Tampoco se publican datos sobre el corpus de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo fases de RLHF, DPO o SFT supervisado. La model card sí menciona el uso de Unsloth para el ajuste fino y la carga en 4 bits, lo que sugiere un entrenamiento eficiente en memoria sobre el modelo base HEQ2.3-Thinking-Final. El autor reconoce un artefacto de entrenamiento heredado del modelo base que provoca alucinación de identidad (mención indebida del nombre del entrenador) en aproximadamente el 8 % de las respuestas, lo que apunta a una sobreajuste sobre datos con marcas de identidad del creador.

## Capacidades

- Generación de código en múltiples lenguajes de programación, con calidad autoevaluada por el autor en torno a 7,5/10.
- Razonamiento lógico y resolución de problemas técnicos, con un modo de "thinking" implícito en el nombre del modelo y en la familia base.
- Combinación de código y explicación técnica cuando el prompt está bien estructurado.
- Ejecución de tareas técnicas multi-paso descritas en lenguaje natural.
- Conversación técnica en inglés y árabe, con calidad fuertemente dependiente de la claridad del prompt.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente autónomo: no documentadas.
- Capacidades de visión: el pipeline declarado es image-text-to-text, pero la model card no describe ni demuestra entrada de imágenes; debe considerarse no verificado.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de programación en IDE: el modelo puede generar funciones completas y explicar su lógica cuando se le proporciona contexto de código y una instrucción explícita; su orientación a código lo hace adecuado para autocompletado y generación de snippets en entornos de desarrollo.
- Generación de scripts de integración con bases de datos y APIs: el ejemplo de la model card (conexión a MongoDB y recuperación de usuarios en Python) ilustra el tipo de tarea para el que fue ajustado, como la escritura de conectores, clientes HTTP y capas de acceso a datos.
- Explicación de código heredado: dado un fragmento de código y una pregunta concreta, el modelo puede describir el flujo de control y señalar posibles errores, siempre que el prompt sea específico.
- Prototipado rápido de utilidades de línea de comandos: generación de scripts de automatización, parseo de ficheros y transformación de datos en tareas de un solo paso.
- Traducción técnica bidireccional árabe-inglés en contextos de documentación de software, aprovechando el soporte declarado de ambos idiomas.
- Tutoría de ejercicios de programación y algoritmia: el modelo puede proponer soluciones y explicar la complejidad, útil en entornos educativos con revisión humana posterior.
- Generación de pruebas unitarias a partir de una función dada, como paso previo a su integración en un pipeline de CI, con validación obligatoria de los tests generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada por el autor es una puntuación subjetiva de calidad de código de aproximadamente 7,5/10, sin metodología, conjunto de evaluación ni comparación con otros modelos. No debe interpretarse como equivalente a HumanEval, MBPP, MMLU, GSM8K ni a ninguna otra métrica estandarizada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 62-64 GB solo para los pesos, más overhead de activaciones y caché KV; se requieren GPUs de 80 GB (A100 80GB, H100 80GB) o sharding multi-GPU.
- VRAM estimada en cuantización 4-bit: aproximadamente 17-20 GB para los pesos, más overhead; cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen ajustado y contexto moderado.
- Cuantización 8-bit: en torno a 33-35 GB, requiere A100 40GB o dos GPUs consumer de 24 GB.
- GPUs recomendadas: A100 80GB o H100 para precisión completa; RTX 4090 / 3090 para 4-bit.
- Despliegue: transformers con `load_in_4bit` y Unsloth según la model card; vLLM, TGI, llama.cpp y Ollama no están documentados para este modelo, y la ausencia de pesos GGUF publicados limita el uso directo en llama.cpp/Ollama sin conversión propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| HEQ2.3-Thinking-HM.1 | 31,27 B | no disponible | Apache 2.0 | Hugging Face, 56 descargas | Fine-tune comunitario sin benchmarks publicados |
| Gemma 2 27B (referencia de familia) | 27 B | 8K tokens (modelo original) | Gemma Terms of Use | Amplia, ecosistema maduro | No es el mismo modelo base; se incluye solo como referencia de tamaño y familia |
| Qwen2.5-Coder 32B | 32,5 B | 128K tokens | Apache 2.0 | Muy amplia, benchmarks publicados | Especializado en código con evaluaciones HumanEval/MBPP verificables |
| DeepSeek-Coder-V2-Lite | 15,7 B (2,4 B activos, MoE) | 128K tokens | DeepSeek License | Amplia | Menor tamaño, benchmarks publicados, licencia con restricciones |

La comparación directa es difícil: el modelo de Hothaifa no publica contexto, benchmarks ni detalles de entrenamiento, y su licencia Apache 2.0 es más permisiva que la de Gemma, pero la falta de evaluación verificable impide situarlo con rigor frente a alternativas consolidadas.

## Limitaciones y advertencias

- Alucinación de identidad declarada por el autor: en aproximadamente el 8 % de las respuestas el modelo puede mencionar el nombre del entrenador en contextos inapropiados, lo que invalida su uso sin filtros en aplicaciones orientadas al usuario final.
- Sensibilidad extrema al prompt: la calidad conversacional se degrada con instrucciones vagas, aunque el autor afirma que la capacidad de código se mantiene.
- Ausencia total de benchmarks publicados: no hay evidencia reproducible de rendimiento en código, matemáticas o razonamiento.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar tareas de contexto largo.
- Idiomas: la metadata de Hugging Face solo lista inglés, pese a que la model card declara árabe; el soporte real de otros idiomas no está verificado.
- Capacidad multimodal no verificada: el pipeline image-text-to-text sugiere visión, pero no hay documentación ni ejemplos que la respalden.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base HEQ2.3-Thinking-Final podría arrastrar condiciones adicionales no aclaradas por el autor; conviene revisar la cadena de licencias antes de desplegar.
- Modelo comunitario con tracción mínima (56 descargas, 0 likes) y sin mantenimiento documentado más allá de la actualización de noviembre de 2026.
- No se han publicado pesos GGUF ni artefactos para vLLM/TGI, lo que obliga a conversión propia para despliegues optimizados.
- Riesgo de sesgos: no evaluado; el corpus de entrenamiento es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hothaifa/HEQ2.3-Thinking-HM.1
- Modelo base: https://huggingface.co/Hothaifa/HEQ2.3-Thinking-Final
- Perfil del autor: https://huggingface.co/Hothaifa
- Unsloth (herramienta de ajuste fino citada): https://github.com/unslothai/unsloth
- Paper, blog o demo oficial: no disponibles
