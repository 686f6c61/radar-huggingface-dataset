# jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Standard

## Resumen

HexaShell-Qwen3.5-4B-Range1K-D2-Standard es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3.5-4B de Alibaba, publicado por el usuario jungwook2358. El modelo está especializado en la generación de código a partir de observaciones visuales en el contexto de robótica, concretamente en el entorno de simulación LIBERO-PRO. El pipeline declarado en el Hub es `image-text-to-text`, lo que confirma su naturaleza multimodal (entrada de imagen y texto, salida de texto).

El ajuste se realizó sobre el conjunto de datos Range1K D2, compuesto por 1.000 demostraciones exitosas de LIBERO-PRO, 10.527 ejemplos de entrenamiento y 8.754 imágenes. Durante el entrenamiento se congeló el codificador visual y el módulo de fusión (merger), mientras que todos los parámetros del modelo de lenguaje se ajustaron. El resultado es un checkpoint orientado a tareas de robótica donde el modelo debe traducir observaciones visuales en código ejecutable.

El modelo tiene 4,54 mil millones de parámetros, licencia Apache 2.0 y se distribuye en formato safetensors para la librería Transformers. Su relevancia radica en ser un ejemplo de adaptación de un VLM generalista a un dominio robótico concreto mediante SFT de bajo coste (329 pasos de optimización, una época).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-4B con codificador visual y merger) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un modelo multimodal de tipo transformer que combina un codificador visual con un modelo de lenguaje. En este ajuste fino se congelaron el codificador visual y el merger, y se actualizaron únicamente los parámetros del modelo de lenguaje, lo que reduce el coste computacional del entrenamiento y preserva la representación visual preentrenada.

El entrenamiento utilizó el dataset Range1K D2 (1.000 demostraciones exitosas de LIBERO-PRO, 10.527 ejemplos, 8.754 imágenes) durante una época, con 329 pasos de optimización, batch global de 32 y semilla 42. Se empleó AdamW con learning rate pico de 1e-5, warmup del 5 % y decaimiento coseno. La infraestructura fue de cuatro GPU A100 de 80 GB con FSDP2 y precisión mixta BF16. El entrenamiento se realizó con Transformers 5.4.0 y con el modo de razonamiento (etiquetas think) desactivado. Para las rangos etiquetados se usaron distribuciones candidatas estándar, y fuera de esos rangos se mantuvieron los tokens objetivo originales.

## Capacidades

- Generación de código a partir de observaciones visuales (image-text-to-text).
- Razonamiento multimodal orientado a robótica: interpretación de escenas y traducción a código de control.
- Ajuste específico para el entorno de simulación LIBERO-PRO.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- Capacidades multilingües: no disponibles (no declaradas).
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible explícitamente; el caso de uso declarado es generación de código desde observaciones.

## Casos de uso

- Generación de código de control robótico en simulación: el modelo recibe observaciones visuales de LIBERO-PRO y produce código de control; es adecuado porque fue ajustado específicamente sobre demostraciones exitosas de ese entorno.
- Evaluación de políticas robóticas en bucle cerrado simulado: integrado en el harness de evaluación de HexaShell con el formato de observación y plantilla de chat correspondientes, permite validar el código generado antes de llevarlo a hardware.
- Prototipado de tareas de manipulación en LIBERO-PRO: útil para generar secuencias de acciones a partir de imágenes de la escena durante el desarrollo de nuevas tareas en el simulador.
- Investigación en SFT multimodal de bajo coste: sirve como referencia reproducible (semilla 42, hiperparámetros documentados, FSDP2) para estudiar el efecto de congelar el codificador visual en VLMs de ~4B.
- Generación de datos sintéticos de código robótico: el modelo puede producir variantes de código a partir de observaciones para ampliar datasets de entrenamiento en robótica.
- Docencia y experimentación en visión-lenguaje-acción: ejemplo práctico de adaptación de un VLM generalista a un dominio concreto con un presupuesto de entrenamiento reducido (329 pasos en 4×A100).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint contiene pesos de inferencia y que no se incluye ningún resultado de evaluación en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB para los pesos (4,54B parámetros × 2 bytes) más overhead de activaciones y KV cache; el tamaño del repositorio es de 9,1 GB.
- GPU recomendadas: A100 80 GB o H100 para entrenamiento (el autor usó 4×A100 80 GB con FSDP2); para inferencia, GPU con al menos 12-16 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (por ejemplo RTX 4080/4090) en BF16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: Transformers (librería declarada, con `AutoProcessor` y `Qwen3_5ForConditionalGeneration`); compatibilidad con endpoints del Hub. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Range1K-D2-Standard | 4,54B | no disponible | Robótica (LIBERO-PRO), image-text-to-text | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face |
| Otros modelos robóticos de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base Qwen3.5-4B, del que este checkpoint es un ajuste fino: comparte arquitectura y tamaño, pero añade especialización en generación de código para LIBERO-PRO a costa de posibles regresiones en capacidades generales no evaluadas. No se dispone de datos de benchmarks para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un modelo base generalista, hereda los sesgos de este, no documentados en la ficha.
- Riesgo de alucinación: el código generado puede ser incorrecto; la propia model card advierte de que debe validarse en simulación antes de usarlo para controlar hardware.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el entrenamiento se realizó con el modo de razonamiento (etiquetas think) desactivado, por lo que el comportamiento con razonamiento activado no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B, no detallada en la información disponible.
- Caveats para producción: el checkpoint no incluye evaluación en held-out; el formato de observación y la plantilla de chat deben coincidir con los del harness de HexaShell; se requiere Transformers 5.4.0 o compatible; el modelo está orientado a un único entorno (LIBERO-PRO) y su generalización a otros dominios robóticos no está demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Standard
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Range1K D2: https://huggingface.co/datasets/jungwook2358/hexashell-range1k-d2-qstudy
- Repositorio del dataset (revisión citada): https://huggingface.co/datasets/jungwook2358/hexashell-range1k-d2-qstudy/tree/3ba50d9bbe790a84231801de87d660422789a9e3
