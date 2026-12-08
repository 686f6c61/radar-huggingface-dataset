# donicrosby/Qwen4-35B-A3B-Uncensored-loom

## Resumen

Qwen4-35B-A3B-Uncensored-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario donicrosby a partir del checkpoint GGUF sin modificar `OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF`, concretamente la cuantización `Q4_K_M`. No es un modelo nuevo ni un fine-tuning: es un artefacto de empaquetado que permite servir el GGUF original sobre la pila Loom, optimizada para GPUs integradas AMD, en concreto el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35 000 millones de parámetros totales con aproximadamente 3 000 millones activos por token, según indica su nombre. Incorpora capacidades de visión (pipeline image-text-to-text, con proyector `mmproj` en BF16), tool calling estilo OpenAI, modo de razonamiento con niveles de esfuerzo y decodificación especulativa MTP con profundidad 3. La ventana de contexto declarada es de 1 048 576 tokens por petición, con hasta 4 peticiones concurrentes.

La relevancia de este paquete es de infraestructura más que de modelado: demuestra que un MoE de 35B en cuantización Q4_K_M puede servirse en hardware de consumo AMD con aceleración ROCm mediante Loom, con pruebas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) frente a la referencia de llama.cpp. El paquete tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según nomenclatura A3B del modelo base |
| Parametros totales | 35 000 millones (según nombre del modelo; no confirmado en la información disponible) |
| Parametros activos | ~3 000 millones por token (según nombre del modelo; no confirmado) |
| Longitud de contexto | 1 048 576 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` + `model.json` |
| Tokens máximos de salida | 4096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultáneas |
| Decodificación especulativa | MTP, profundidad 3, activada por defecto |
| Muestreo | solo decodificación greedy (sin sampling) |
| Entrada multimodal | imagen (partes `image_url` estilo OpenAI) |
| Audio | no soportado |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base: no se indican número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí se documenta es la arquitectura de despliegue: Loom compila kernels específicos para el GGUF y los valida contra implementaciones de referencia (224/224 tests de kernel superados) y contra la salida de llama.cpp sobre el mismo checkpoint (comparación greedy token a token, con divergencias solo en casos de casi-empate). También se valida la fidelidad de las probabilidades del siguiente token frente a una ejecución en f32 del mismo GGUF mediante una prueba de divergencia KL.

La innovación técnica destacable no está en el modelo sino en el runtime: decodificación especulativa MTP con profundidad 3 activada por defecto, espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elástica. El paquete incluye además una tabla de rendimiento frente a llama.cpp ROCm, aunque todos los valores de throughput están sin medir ("—") en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Control de esfuerzo de razonamiento mediante `reasoning_effort` con valores low, high y xhigh (por defecto high).
- Tool calling estilo OpenAI, con campos `tools` y `tool_calls`.
- Entrada de imágenes mediante partes `image_url` estilo OpenAI, con proyector `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf`.
- Decodificación especulativa MTP integrada en el runtime (profundidad 3).
- Servicio de API compatible con `/v1/chat/completions` de OpenAI.
- Contexto muy largo: hasta 1 048 576 tokens por petición.
- Concurrencia de hasta 4 peticiones simultáneas.
- Sin soporte de audio ni de muestreo (solo greedy).

## Casos de uso

- Análisis de documentos extensos: con una ventana de 1 048 576 tokens, el modelo puede procesar informes, expedientes o bases de código completas en una sola petición, útil para resumen y extracción de datos sobre corpus que no caben en modelos de contexto estándar.
- Asistente técnico con acceso a herramientas: el soporte de tool calling estilo OpenAI permite conectarlo a APIs internas, bases de datos o sistemas de ficheros en flujos de automatización, con el modo de razonamiento configurable según la complejidad de la tarea.
- Procesamiento de documentos escaneados o capturas: la entrada de imágenes vía `image_url` habilita la transcripción y el razonamiento sobre diagramas, tablas e imágenes dentro de pipelines de digitalización.
- Despliegue en estación de trabajo con GPU integrada AMD: el paquete está pensado para Strix Halo (Ryzen AI Max+ 395), lo que permite servir un MoE de 35B en cuantización Q4_K_M sin GPU dedicada, con Loom o mediante Lemonade (`lemonade pull donicrosby/Qwen4-35B-A3B-Uncensored-loom`).
- Evaluación comparativa de runtimes: la tabla de rendimiento frente a llama.cpp ROCm y las pruebas de corrección (`golden`, `compare`, `kl`) hacen del paquete una referencia útil para medir la madurez de Loom frente a llama.cpp sobre el mismo GGUF.
- Generación de código y tareas de razonamiento multi-paso: con modo thinking y esfuerzo alto, adecuado para asistencia en desarrollo, revisión de parches y resolución de problemas que requieren cadena de razonamiento, siempre que se acepte decodificación greedy.
- Prototipado de agentes con contexto largo: la combinación de tool calling, 4 peticiones concurrentes y contexto de un millón de tokens permite mantener memoria de trabajo extensa entre pasos de un agente sin truncar el historial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card incluye una tabla de rendimiento de inferencia (decode y prefill a distintos tamaños de contexto, 4 streams y aceptación de decodificación especulativa) frente a llama.cpp ROCm, pero todos los valores están marcados como no medidos ("—") en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un MoE de 35B en Q4_K_M requiere del orden de 20 GB de pesos, pero la cifra exacta no se documenta en la información proporcionada.
- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W según la metodología de roofline de la model card.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; el paquete está orientado a GPUs AMD vía ROCm.
- GPU de consumo: el empaquetado apunta a GPU integrada AMD de la familia Strix Halo; no hay datos de compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` (pipx install "hrx-loom[hf]==0.3.0"), Lemonade (`lemonade pull`) y, como referencia comparativa, llama.cpp ROCm.
- Latencia y throughput: no disponibles; la tabla de la model card no contiene valores medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-loom | 35B totales / ~3B activos (según nombre) | 1 048 576 | Loom + GGUF Q4_K_M | MIT | Paquete de despliegue para Strix Halo; sin benchmarks de calidad publicados |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos (según nombre) | no disponible | GGUF | no disponible | Checkpoint base sin modificar del que deriva este paquete |
| llama.cpp ROCm (runtime) | n/a | n/a | GGUF | MIT | Motor de referencia usado en las pruebas de corrección y en la comparativa de rendimiento |

No se dispone de datos de benchmarks que permitan una comparación de calidad con alternativas de la misma categoría; la comparativa anterior se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El paquete no incluye ningún ajuste fino propio: hereda íntegramente el comportamiento, los sesgos y las limitaciones del checkpoint `OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF`, cuya model card no se detalla en la información disponible.
- La etiqueta "Uncensored" del modelo base sugiere un alineamiento reducido; no hay documentación en la información proporcionada sobre filtros de seguridad, por lo que conviene evaluar el comportamiento antes de exponerlo a usuarios finales.
- Riesgo de alucinación: no cuantificado; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Solo decodificación greedy: no hay soporte de sampling (temperatura, top-p, top-k), lo que limita el control sobre diversidad y creatividad de las respuestas.
- Límite de 4096 tokens de salida por petición (preset `max_tokens`), muy inferior a la ventana de entrada de 1 048 576 tokens.
- Concurrencia máxima de 4 peticiones, insuficiente para cargas de producción con muchos usuarios simultáneos.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- El rendimiento solo está validado en hardware AMD Strix Halo (gfx1151); no hay datos para otras GPUs ni para CUDA.
- La licencia MIT se declara a nivel de paquete, pero la licencia del modelo base no se especifica en la información disponible; conviene verificarla antes de un uso comercial.
- El paquete tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-08): no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/donicrosby/Qwen4-35B-A3B-Uncensored-loom
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
