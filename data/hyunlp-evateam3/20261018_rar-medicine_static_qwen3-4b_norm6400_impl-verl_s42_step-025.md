# hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-025

## Resumen
Checkpoint de un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario hyunlp-evateam3 dentro de un experimento denominado «261018 Medicine static pilot» (semilla 42, paso 25). Se trata de un modelo de generación de texto de 4.000 millones de parámetros orientado a conversación, con licencia Apache 2.0 y pesos en formato safetensors para la librería transformers. Su relevancia es limitada: es un artefacto intermedio de investigación con 0 descargas y 0 likes, sin model card técnica detallada ni resultados publicados.

El repositorio contiene en la raíz una exportación BF16 para Transformers y, en el subdirectorio `original_checkpoint/`, los ficheros nativos de veRL/FSDP junto con metadatos. Por su nombre y base, parece un piloto de ajuste con aprendizaje por refuerzo (veRL) sobre datos del dominio médico en modo «static», pero no se aportan detalles sobre el conjunto de datos, la configuración de entrenamiento ni las métricas obtenidas.

Al no haber información publicada sobre idiomas, cuantizaciones específicas ni benchmarks, esta ficha marca explícitamente esos campos como «no disponible» y se apoya en lo conocido del modelo base cuando resulta pertinente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (heredada de Qwen/Qwen3-4B-Instruct-2507); detalles internos (capas, atención, activación) no disponibles en la información proporcionada |
| Parametros totales | 4.000 millones (4B) según el nombre del modelo y su base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponibles; los pesos publicados son BF16 safetensors |
| Idiomas soportados | No disponibles en la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (exportación BF16 para transformers) y checkpoint nativo veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo es un ajuste fino del base Qwen/Qwen3-4B-Instruct-2507, un transformer causal de 4.000 millones de parámetros. El repositorio incluye una exportación en BF16 para transformers y, en `original_checkpoint/`, los ficheros nativos de veRL/FSDP (verl) con metadatos, lo que indica que el ajuste se realizó mediante un pipeline de aprendizaje por refuerzo con FSDP. El identificador del experimento (`rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-025`) sugiere datos o tareas del dominio médico en un escenario «static» con normalización a 6400, pero no se documenta el número de tokens, la composición del dataset, ni si hubo RLHF, DPO u otro método. No se describen innovaciones técnicas adicionales.

## Capacidades
- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Ajuste orientado al dominio médico según el nombre del experimento (`rar-medicine`), aunque no se detalla el alcance.
- Compatibilidad con Transformers y con endpoints/TGI (`text-generation-inference`, `endpoints_compatible` según tags).
- Capacidades heredadas del base (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo) no están verificadas en esta model card y no se confirmar en este checkpoint.
- No se reporta modo de razonamiento explícito, visión, audio ni otras modalidades.

## Casos de uso
- Investigación de ajuste con aprendizaje por refuerzo en dominio médico: el checkpoint (paso 25) sirve para inspeccionar curvas de entrenamiento veRL/FSDP y comparar semillas.
- Evaluación interna de fine-tuning sobre Qwen3-4B: útil como punto de referencia intermedio para medir deriva respecto al modelo base.
- Reproducción de experimentos: al incluir el checkpoint nativo de veRL y la semilla 42, permite reproducir el pipeline de entrenamiento.
- Desarrollo de prototipos de preguntas y respuestas médicas en entorno controlado (solo como base experimental, sin validación clínica).
- Integración en pipelines de generación de texto con Transformers o TGI para pruebas de regresión.
- Servido experimental en endpoints compatibles para comparar latencia y calidad frente al base Qwen3-4B-Instruct-2507.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: ~8 GB en BF16 (4B parámetros) para los pesos; el pico real depende del contexto y del batch y no está documentado.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs con 16 GB en BF16 con batch pequeño.
- Consumer GPU: sí, cabe en GPUs de 16 GB o más en BF16; con cuantización a 8 o 4 bits cabría en GPUs de 8-12 GB (no se publican cuantizaciones del autor).
- Opciones de despliegue: transformers (formato publicado), text-generation-inference y endpoints compatibles según tags; vLLM/llama.cpp/Ollama no confirmados pero compatibles con Qwen3-4B si se convierten los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| hyunlp-evateam3/…rar-medicine…step-025 | 4B | no disponible | Apache 2.0 | checkpoint de investigación, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | Apache 2.0 (según base) | modelo oficial con soporte y documentación |
| Otros ajustes de Qwen3-4B en HF | 4B | variable | variable | no disponible |

## Limitaciones y advertencias
- Es un checkpoint intermedio (step 25) de un piloto, no un modelo final validado.
- Sin model card técnica detallada: faltan idiomas, contexto, datos de entrenamiento y evaluación.
- Riesgo de alucinación y errores clínicos: no debe usarse en aplicaciones médicas reales sin validación externa.
- Posibles sesgos heredados del modelo base y del dataset, no analizados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones desaconseja producción.
- 0 descargas y 0 likes: sin comunidad de validación.
- Repositorio de 25.7 GB, probablemente por el doble almacenamiento (export BF16 + checkpoint nativo).

## Enlaces
- Hugging Face: https://huggingface.co/hyunlp-evateam3/20261018_rar-medicine_static_qwen3-4b_norm6400_impl-verl_s42_step-025
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
