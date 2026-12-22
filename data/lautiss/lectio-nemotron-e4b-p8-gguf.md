# lautiss/lectio-nemotron-e4b-p8-GGUF

## Resumen

Lectio (p8) es un ajuste fino del modelo NVIDIA Nemotron 3.5 Bolt E4B, desarrollado por el usuario lautiss y distribuido en formato GGUF para su uso con llama.cpp y LM Studio. Se trata de un asistente especializado en estudio que emplea tool calling para buscar y leer apuntes del usuario (y potencialmente la web), respondiendo únicamente con el material que tiene delante, citando textualmente con su fuente y admitiendo cuando algo no está disponible en lugar de inventarlo.

El modelo parte del checkpoint base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (7.518.069.290 parámetros según metadatos del Hub) y se ha entrenado mediante QLoRA de 4 bits con Unsloth (r=16, alpha=16) sobre 615 ejemplos en español durante 2 épocas, continuando desde el adaptador de la iteración p7. El resultado se ha fusionado y convertido a GGUF, con tokenizer y plantilla de chat copiados del GGUF oficial de NVIDIA para que las llamadas a herramientas se emitan como `tool_calls` reales.

Su relevancia radica en ser un ejemplo práctico de ajuste fino orientado a RAG y tool calling en español, con un enfoque explícito en la reducción de alucinaciones (cero citas inventadas frente a cuatro del modelo base en las pruebas del autor) y un tamaño manejable para equipos de consumo (5,3 GB en Q4_K_M).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: NVIDIA Nemotron 3.5 Bolt E4B) |
| Parámetros totales | 7.518.069.290 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 16384`) |
| Tipos de cuantización | Q4_K_M, Q8_0 |
| Idiomas soportados | es, en |
| Licencia | nvidia-nemotron-base-model-license (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base NVIDIA Nemotron 3.5 Bolt E4B, cuyos detalles concretos (tipo de transformer, mecanismos de atención, composición del dataset original) no se especifican en la información disponible. El ajuste fino se realizó con QLoRA de 4 bits usando Unsloth, con rango r=16 y alpha=16, sobre 615 ejemplos en español durante 2 épocas, partiendo del adaptador de la iteración p7.

El conjunto de entrenamiento combina preguntas sobre material pegado, conversaciones de búsqueda y lectura de notas, temas ausentes del material, preguntas sin herramientas ni material, y búsquedas web en fuentes oficiales. El entrenamiento se aplicó sobre respuestas y llamadas a herramientas, no sobre resultados de herramientas. El modelo es solo texto. El tokenizer y la plantilla de chat se copiaron del GGUF oficial de NVIDIA para garantizar que las llamadas a herramientas se emitan como `tool_calls` reales.

## Capacidades

- Generación de texto en español e inglés.
- Tool calling / function calling: las herramientas se pasan en el campo `tools` de la API compatible con OpenAI y las llamadas salen como `tool_calls` reales.
- Búsqueda y lectura de apuntes mediante herramientas, con encadenamiento de pasos (buscar, leer, responder).
- Búsqueda web en fuentes oficiales cuando se le proporciona la herramienta correspondiente.
- Citación textual con fuente: responde con citas literales del material recuperado.
- Abstención: indica cuando algo no está en el material en lugar de inventarlo (con matices, ver limitaciones).
- Modo de razonamiento (thinking) configurable mediante `enable_thinking`; el autor recomienda desactivarlo (`enable_thinking: false`) para este caso de uso.
- No dispone de capacidades de visión ni audio (modelo solo texto).

## Casos de uso

- Asistente de estudio personal con RAG sobre apuntes: el modelo busca y lee notas del usuario mediante herramientas y responde citando textualmente con la fuente, lo que permite verificar cada afirmación contra el material original.
- Preparación de exámenes con preguntas y respuestas verificables: al exigir citas literales y abstenerse cuando falta información, reduce el riesgo de estudiar contenido inventado.
- Integración en un chat local con LM Studio o llama.cpp: el GGUF Q4_K_M (5,3 GB) cabe en equipos con 8 GB de RAM, lo que permite desplegarlo en portátiles sin GPU dedicada.
- Automatización de consultas sobre documentación técnica en español: el soporte de tool calling permite conectar el modelo a un índice de documentos y devolver respuestas con trazabilidad de fuente.
- Pipeline de búsqueda web asistida en fuentes oficiales: el entrenamiento incluye búsquedas web en fuentes oficiales, útil para tareas de verificación documental.
- Evaluación de técnicas de ajuste fino con Unsloth/QLoRA: el modelo sirve como referencia reproducible de un flujo completo (adaptador, fusión, conversión a GGUF, plantilla de chat compatible con tool calls).
- Prototipado de agentes multi-paso en español: el modelo encadena búsqueda, lectura y respuesta, adecuado para experimentar con agentes de consulta documental antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor publica una prueba con llama.cpp en cuantización Q4_K_M y con thinking desactivado, comparando p8 frente al modelo base:

| Métrica | p8 | Base |
|---|---|---|
| Llamadas a herramientas válidas | 34/34 | 34/34 |
| Resultados de herramienta inventados | 0 | 0 |
| Citas inventadas | 0 | 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ocupa 5,3 GB en disco y el autor lo recomienda para equipos con 8 GB de RAM o más; Q8_0 ocupa 8,0 GB y se recomienda para unos 12 GB de RAM.
- GPU recomendadas: no disponible (no se especifican GPU concretas en la información).
- Cabe en GPU de consumo: sí, al menos en cuantización Q4_K_M, aunque el autor no detalla modelos concretos de GPU; el ejemplo de ejecución usa llama-server.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -c 16384 --chat-template-kwargs '{"enable_thinking": false}' --temp 0`) y LM Studio (importar el GGUF, fijar temperatura 0 y desactivar thinking).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única comparación publicada es frente al modelo base NVIDIA Nemotron 3.5 Bolt E4B (ver sección de benchmarks), donde p8 reduce las citas inventadas de 4 a 0 manteniendo 34/34 llamadas a herramientas válidas.

## Limitaciones y advertencias

- Entrenado principalmente sobre textos de estudio en español; su rendimiento fuera de ese dominio o en inglés no está validado.
- Se abstiene algo menos que la iteración p7 en preguntas sin material, según el propio autor.
- Sin prompt de sistema puede buscar en la web antes que en los apuntes del usuario.
- Las citas deben verificarse siempre contra el material original; el autor lo recomienda explícitamente.
- Con el modo thinking activado puede saltarse la herramienta e inventar la ruta de una nota; el autor recomienda `enable_thinking: false` y temperatura 0.
- Licencia sujeta a la NVIDIA Nemotron 3.5 Bolt E4B (nvidia-nemotron-base-model-license); el autor la destina a uso personal y de estudio, por lo que el uso comercial requiere revisar los términos de la licencia base.
- Modelo solo texto: no admite visión ni audio.
- Riesgo de alucinación no eliminado: aunque las pruebas del autor muestran 0 citas inventadas, la abstención es imperfecta y el modelo puede responder sin material suficiente en algunos casos.

## Enlaces

- Hugging Face: https://huggingface.co/lautiss/lectio-nemotron-e4b-p8-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
