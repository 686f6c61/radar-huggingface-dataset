# fajardc/Inkling-2-Mini-Prime-Maya-L-GGUF

## Resumen

Inkling-2-Mini-Prime-Maya-L-GGUF es una conversión a formato GGUF del modelo nokeepai/Inkling-2-Mini-Prime v1.1, una variante afinada mediante RL del modelo de razonamiento Inkling 2 Mini de Thinking Machines Lab. El modelo base es un mixture-of-experts con 26.400 millones de parámetros totales (3.400 millones activos) y una arquitectura singular: 24 capas en las que las 12 intermedias se ejecutan tres veces (looping). Admite entrada de texto e imagen y está pensado para tareas de razonamiento multi-paso y generación de código.

La conversión la firma el usuario fajardc y está orientada exclusivamente al motor Project Maya (`maya-ik2`), que lee el layout `inkling2`. No es compatible con llama.cpp: para ese runtime existe otra conversión del mismo autor. El archivo conserva los bits y escalas NVFP4 originales de los expertos de las capas 0-19 del checkpoint, mientras que el resto de tensores se recuantiza a Q8_0, BF16 o F32. El resultado ocupa 17,63 GB y soporta hasta 262.144 tokens de contexto en Maya.

La relevancia de esta ficha radica en que documenta una conversión hecha en hardware de consumo (una RTX 3090 y una RTX 3070 Ti) que consigue velocidades de decodificación notables para un modelo de este tamaño, gracias a la combinación de expertos NVFP4, decodificación especulativa (DSpark) y caché FP8. Es un caso práctico de despliegue local de un MoE de 26B con visión y contexto de 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2`: transformer MoE con 24 capas, las 12 intermedias ejecutadas tres veces (looping), 128 expertos con 8 activos |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 262.144 tokens (256K) en Maya |
| Tipos de cuantizacion | Expertos de capas 0-19 en NVFP4 (bits y escalas originales); expertos de capas 20-23, atención y routers en Q8_0; proyecciones sink y tap de capas de atención completa en BF16; normas, gates y convoluciones cortas en F32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo: `Inkling-2-Mini-Prime-v1.1-Maya-L-NVFP4.gguf`, 17,63 GB) |
| Vision | El modelo base incluye torre de visión; este archivo no la contiene (Maya la obtiene por separado) |
| Runtime compatible | Project Maya (`maya-ik2`) exclusivamente; llama.cpp no lee el layout `inkling2` |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un mixture-of-experts con 24 capas, de las cuales las 12 centrales se ejecutan tres veces (looping), una innovación que aumenta la profundidad efectiva sin incrementar el número de parámetros. Cada capa enruta a 8 de sus 128 expertos. El checkpoint original distribuye los expertos de las capas 0-19 en NVFP4 y los de las capas 20-23 en MXFP8.

Sobre ese modelo, nokeep entrenó el add-on Prime: un adaptador LoRA mediante aprendizaje por refuerzo sobre tareas inofensivas, con el objetivo de que el modelo piense menos, escriba código en lugar de solo describirlo y complete trabajo multi-paso. La versión v1.1 añadió 20 pasos adicionales de entrenamiento contra bucles. La conversión de fajardc no aplica ninguna cuantización propia: usa el convertidor de Project Maya (`tools/ik2/checkpoint_gguf.py`) para reempaquetar el checkpoint en el layout que lee `maya-ik2`. El validador de Maya confirma que 734 de 734 tensores coinciden en nombre, forma y tipo, que los expertos NVFP4 son bit-exactos respecto al checkpoint y que los tensores F32 también lo son.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y presupuesto de pensamiento configurable.
- Generación de código, con tendencia entrenada a producir código ejecutable en lugar de descripciones.
- Procesamiento de imagen y texto (image-text-to-text) cuando se le proporciona la torre de visión.
- Llamada a herramientas (tool calling), verificada en las pruebas del autor.
- Ejecución de tareas multi-paso hasta su finalización, gracias al entrenamiento RL del add-on Prime.
- Soporte de peticiones concurrentes (probado con dos peticiones simultáneas).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Asistente de código en local: el modelo genera código en lugar de solo explicarlo, y con decodificación de 134 tokens/s en una RTX 3090 resulta viable como copiloto en el escritorio del desarrollador sin depender de la nube.
- Análisis de documentos largos con imagen: con 256K de contexto y visión, puede resumir un informe de 108K tokens (probado a 142 tokens/s de decodificación) e incorporar figuras o capturas como entrada.
- Automatización de tareas con tool calling: el soporte verificado de llamadas a herramientas permite integrarlo en flujos que consultan APIs o ejecutan comandos, con razonamiento multi-paso para encadenar acciones.
- Atención al cliente técnica: conversaciones multi-turno en inglés con contexto largo para mantener el historial completo de un caso sin truncar.
- Procesamiento por lotes de prompts cortos: las pruebas con 20 prompts cortos en inglés muestran respuestas estables, adecuado para clasificación o extracción en pipelines.
- Investigación sobre MoE con looping: el modelo sirve como banco de pruebas para estudiar el efecto del looping de capas y de la cuantización NVFP4 de expertos en calidad y velocidad.
- Despliegue en estación de trabajo con una sola GPU de 24 GB: el archivo ocupa 23,9 GB de VRAM a contexto completo con el drafter, por lo que cabe en una RTX 3090 con contexto reducido o con la torre de visión en otra GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad de decodificación y lectura de prompt en una RTX 3090 con Project Maya v1.1.89, contexto de 262.144 tokens, caché FP8 y drafter DSpark activos:

| Métrica | Este archivo (NVFP4) | GSQ-RCO IQ3_S |
|---|---|---|
| Decodificación, código (tok/s) | 134 | 84-87 |
| Decodificación, chat (tok/s) | 104-121 | 76-80 |
| Decodificación, resumen de prompt de 7K (tok/s) | 109-152 | 95-97 |
| Decodificación, respuesta a prompt de 108K (tok/s) | 142 | 71 |
| Lectura de prompt, 7K tokens (tok/s) | 2.530-2.550 | 1.940-1.980 |
| Lectura de prompt, 108K tokens (tok/s) | 2.180 | 1.810 |
| VRAM ocupada (contexto completo, con drafter) | 23,9 GB | 18,1 GB |

No se midió divergencia KL: llama.cpp, la herramienta usada para ello en el archivo GSQ-RCO, no puede abrir este layout.

## Requisitos de hardware

- VRAM estimada: 23,9 GB en una RTX 3090 a contexto completo de 262.144 tokens con caché FP8 y drafter; contextos menores requieren menos memoria. El archivo pesa 17,63 GB.
- GPU probada: RTX 3090 (24 GB) para el modelo y RTX 3070 Ti para el codificador de imagen, en la máquina del autor (Ryzen 9 5900X, 64 GB de RAM).
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) siempre que se ajuste el contexto o se acepte que Maya desactive parte de los CUDA graphs por falta de memoria.
- Opciones de despliegue: exclusivamente Project Maya (`maya-ik2`) con el script `maya.sh --setup --model inkling-2-mini`. No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Throughput medido: 134 tok/s en código, 104-121 tok/s en chat, 2.180-2.550 tok/s de lectura de prompt en la RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime (esta conversión) | 26,07B | 3,4B | 256K | Apache 2.0 | Solo Project Maya |
| Inkling-2-Mini-Prime GSQ-RCO IQ3_S (misma familia, otra conversión) | 26,07B | 3,4B | 256K (en Maya) | Apache 2.0 | llama.cpp / Maya con parches |
| Inkling 2 Mini original (thinkingmachines) | 26,4B | 3,4B | no disponible en la información | no disponible en la información | no disponible en la información |

La comparación de rendimiento entre esta conversión y el archivo GSQ-RCO IQ3_S del mismo modelo está en la tabla de benchmarks: la NVFP4 es entre un 30 % y un 100 % más rápida en decodificación según el caso, a costa de 5,8 GB más de VRAM. No se dispone de datos de benchmarks de calidad para comparar con otras familias de modelos.

## Limitaciones y advertencias

- Solo funciona con Project Maya; llama.cpp y otros runtimes no leen el layout `inkling2`.
- Idiomas: únicamente inglés según la model card; no se garantiza calidad en castellano.
- El add-on Prime no elimina el comportamiento de rechazo: el modelo rechaza peticiones aproximadamente con la misma frecuencia que el original.
- Riesgo de bucles en razonamiento: la v1.1 se entrenó específicamente contra bucles, lo que sugiere que versiones previas los sufrían; conviene monitorizar respuestas largas.
- Riesgo de alucinación no cuantificado: no se publicaron evaluaciones de fidelidad.
- El archivo no incluye la torre de visión; sin ella, las capacidades de imagen no están disponibles.
- VRAM elevada a contexto completo: 23,9 GB dejan poco margen en una GPU de 24 GB y obligan a Maya a prescindir de algunos CUDA graphs.
- No se midió divergencia KL respecto al checkpoint original, por lo que la fidelidad de la recuantización Q8_0 de atención y routers no está cuantificada.
- Conversión personal no oficial: no procede de Thinking Machines Lab, nokeep ni Project Maya.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del add-on Prime por separado.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/fajardc/Inkling-2-Mini-Prime-Maya-L-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversión para llama.cpp del mismo autor: https://huggingface.co/fajardc/Inkling-2-Mini-Prime-GSQ-RCO-GGUF
- Archivo Maya-L de referencia de Project Maya: https://huggingface.co/peasantsmith/Inkling-2-Mini-Maya-GGUF
- Repositorio Project Maya: https://github.com/mw00/project-maya
- Documentación de Inkling 2 en Maya: https://github.com/mw00/project-maya/blob/main/docs/INKLING2.md
- GGUF de referencia de unsloth (vocabulario): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
