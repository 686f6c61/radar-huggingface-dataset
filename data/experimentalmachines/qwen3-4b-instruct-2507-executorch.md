# experimentalmachines/Qwen3-4B-Instruct-2507-ExecuTorch

## Resumen

Qwen3-4B-Instruct-2507-ExecuTorch es una exportación del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, empaquetada por el usuario experimentalmachines para su ejecución en dispositivos móviles mediante ExecuTorch, el runtime de inferencia on-device de PyTorch. No se trata de un modelo nuevo, sino de una conversión del modelo base a formato `.pte` (PyTorch ExecuTorch) con cuantización de pesos a 8 bits (esquema 8da4w con GPTQ para XNNPACK y Vulkan) y a 4 u 8 bits para los aceleradores NPU de MediaTek, con el objetivo de que un modelo de 4.000 millones de parámetros pueda ejecutarse íntegramente en un teléfono Android.

El repositorio cubre tres backends: XNNPACK (CPU, cualquier arm64), Vulkan (GPU, cualquier arm64) y MediaTek NeuroPilot (NPU, específicamente los SoC Dimensity 9300 y Dimensity 9400). Cada variante se publica con ventanas de contexto fijas de 2k, 4k, 8k, 16k y 32k tokens para CPU y GPU, y de 2k a 4k para NPU. El tamaño del repositorio (97,3 GB) refleja la acumulación de todas las variantes y fragmentos, no el peso de una sola descarga.

La relevancia de esta ficha radica en que demuestra la viabilidad de llevar un modelo de la familia Qwen3 a inferencia local en hardware de consumo sin conexión, con licencia Apache 2.0 y pesos abiertos. Es un artefacto de despliegue, no un modelo entrenado desde cero, por lo que sus capacidades heredan las del Qwen3-4B-Instruct-2507 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); exportada a ExecuTorch `.pte` |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens segun el fichero (ventana fija embebida) |
| Tipos de cuantizacion | 8da4w con GPTQ (XNNPACK y Vulkan); a16w4kv8 y a16w8 con GPTQ (MediaTek NeuroPilot) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch), dividido en fragmentos para NPU (chunk1of4 a chunk4of4) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros desarrollado por Alibaba Qwen, con ajuste por instrucciones (post-training) respecto al modelo base Qwen3-4B. La model card de esta exportación no detalla la composición del dataset de entrenamiento, el número de tokens ni si se emplearon RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aquí.

La innovación técnica de este repositorio no está en el entrenamiento sino en el pipeline de exportación y cuantización: se generan artefactos ExecuTorch con cuantización de pesos a 8 bits (8da4w) y activaciones en 8 bits para XNNPACK, y variantes Vulkan para GPU integrada. Para los SoC MediaTek se emplea el backend NeuroPilot con cuantización a16w4kv8 (Dimensity 9300) y a16w8 (Dimensity 9400), dividiendo el modelo en cuatro fragmentos por la limitación de tamaño de los binarios NPU. La ventana de contexto está fijada dentro del fichero: el runtime reserva todo el KV cache al cargar, de modo que debe elegirse el fichero con la ventana más grande que el dispositivo pueda sostener (el campo `fits_phone_budget` de cada `config.json` estima el ajuste contra un presupuesto de 5 GB).

## Capacidades

- Generación de texto e instrucciones en modo chat, heredadas de Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas de nivel 4B según el modelo base (sin benchmarks publicados en esta exportación).
- Generación de código, con soporte del modelo base para tareas de programación.
- Capacidades multilingües: no detalladas en la información disponible; dependen del modelo base.
- Inferencia on-device sin conexión en Android (arm64) mediante ExecuTorch 1.5.1.
- Tres backends de ejecución: CPU (XNNPACK), GPU (Vulkan) y NPU (MediaTek NeuroPilot).
- Integración con la app Android openweights para despliegue en teléfono.
- Soporte de tool calling y agentes: no confirmado en la información proporcionada para esta exportación.

## Casos de uso

- Asistente conversacional offline en Android: la variante XNNPACK de 2k o 4k tokens (2,66 GB) permite mantener un chat multi-turno sin conexión en cualquier teléfono arm64, con el contexto suficiente para conversaciones cortas.
- Autocompletado y redacción en el dispositivo: el fichero Vulkan de 8k (3,46 GB) aprovecha la GPU integrada para generar texto con mayor fluidez en apps de notas o correo, sin enviar datos a la nube.
- Procesamiento de documentos locales: la variante de 32k tokens (2,72 GB en CPU) permite resumir o extraer información de documentos de hasta unas decenas de páginas directamente en el teléfono, manteniendo la privacidad.
- Asistencia en campo sin cobertura: técnicos o personal sanitario en entornos sin red pueden usar el modelo para consultar procedimientos o redactar informes mediante el backend NPU del Dimensity 9400 (a16w8, 4k tokens).
- Prototipado de apps móviles con IA: desarrolladores que integren ExecuTorch 1.5.1 pueden validar flujos de generación de texto en CI o en emuladores arm64 usando los ficheros XNNPACK antes de pasar a NPU.
- Investigación en eficiencia on-device: el repositorio sirve como referencia para medir latencia y consumo de un transformer de 4B cuantizado en CPU, GPU y NPU de MediaTek, comparando ventanas de contexto y esquemas de cuantización.
- Asistente de código local: con la ventana de 8k o 16k en Vulkan, el modelo puede sugerir fragmentos de código en un IDE móvil o en un entorno de desarrollo en tablet arm64, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo (smoke tests): los ficheros XNNPACK superaron la prueba con la respuesta "Paris", mientras que los ficheros Vulkan y MediaTek solo fueron verificados estructuralmente por falta de runtime NPU en el host de exportación. No se proporcionan cifras de latencia, throughput ni precisión.

## Requisitos de hardware

- VRAM/RAM estimada: 2,66-2,72 GB para XNNPACK (CPU), 3,42-3,61 GB para Vulkan (GPU), y aproximadamente 2,0-4,8 GB sumando los cuatro fragmentos NPU según variante (0,46 GB × 3 + 0,65 GB en MT6989; 1,10 GB × 3 + 1,49 GB en MT6991 a 2k).
- Presupuesto de referencia: la model card usa un presupuesto de 5 GB por dispositivo (`fits_phone_budget`).
- GPU recomendadas: no aplica GPU de escritorio; el backend Vulkan está pensado para GPU integrada arm64 (Adreno, Mali). Para servidor no se ofrecen artefactos.
- Consumer GPU: no procede; el objetivo es hardware móvil. Los ficheros XNNPACK corren en cualquier CPU arm64.
- NPU: exclusivamente MediaTek Dimensity 9300 (MT6989) y Dimensity 9400 (MT6991) con el runner NeuroPilot correspondiente.
- Opciones de despliegue: ExecuTorch 1.5.1 (CPU y GPU), app openweights para Android, runner NeuroPilot para NPU. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-ExecuTorch (este) | 4B | 2k-32k (fijo por fichero) | `.pte` ExecuTorch (CPU/GPU/NPU) | Apache 2.0 | Hugging Face, 852 descargas |
| Qwen3-4B-Instruct-2507 (original) | 4B | hasta 262.144 tokens (modelo base) | safetensors | Apache 2.0 | Hugging Face |
| Gemma 3 4B (Google) | 4B | 128k | safetensors, GGUF | Gemma license | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128k | safetensors, GGUF | Llama license | Hugging Face |

La comparativa se limita a datos conocidos del modelo base y alternativas de tamaño similar; no se dispone de cifras de rendimiento comparadas para esta exportación concreta.

## Limitaciones y advertencias

- Es un artefacto de exportación, no un modelo entrenado: cualquier limitación del Qwen3-4B-Instruct-2507 original (sesgos, alucinaciones, conocimiento con fecha de corte) se hereda sin cambios.
- La ventana de contexto es fija por fichero y el KV cache se reserva completo al cargar; elegir una ventana mayor de la que el dispositivo soporta provoca fallos de memoria.
- Los ficheros Vulkan y NPU solo fueron verificados estructuralmente; no hay evidencia de ejecución correcta en dispositivo publicada en la model card.
- Los artefactos NPU están atados a SoC concretos (Dimensity 9300 y 9400) y a un runner específico; no son portables a otros aceleradores.
- No hay benchmarks de precisión ni de latencia: no se puede afirmar que la cuantización 8da4w o a16w4kv8 preserve la calidad del modelo original sin evaluación propia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y de las dependencias (ExecuTorch, GPTQ, runners MediaTek) antes de distribuir.
- El repositorio ocupa 97,3 GB; descargar solo los ficheros necesarios para el dispositivo objetivo.
- Idiomas soportados no documentados en esta exportación; verificar el comportamiento multilingüe contra el modelo base antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-4B-Instruct-2507-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- App openweights (Android): https://github.com/alpharomercoma/openweights
- ExecuTorch (PyTorch): https://github.com/pytorch/executorch
