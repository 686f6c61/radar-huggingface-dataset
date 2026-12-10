# Chocofoxy/Qwen4-35B-A3B-Unbound-NVFP4-capy-flash

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4-capy-flash es un artefacto de inferencia en formato `.ninfer` para el motor capy-flash, generado por el usuario Chocofoxy a partir del checkpoint NVFP4 de Qwen4-35B-A3B-Unbound publicado por nokeep. No se ha realizado ningún entrenamiento: se trata de una conversión de formato que reempaqueta los pesos cuantizados (expertos enrutados en NVFP4, capas densas en Q8, cabeza de salida en Q6) junto con la torre de visión y la capa MTP en un único contenedor optimizado para capy-flash v0.17.4 o superior.

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) de Alibaba Cloud con 35 mil millones de parámetros totales y 3 mil millones activos por token, sobre el que nokeep aplicó un proceso de "desbloqueo" que elimina las capas de rechazo del modelo original. La variante Unbound responde a instrucciones que el Qwen4 original declina, lo que la hace relevante para investigación sobre alineamiento, evaluación de salvaguardas y despliegues donde el operador asume la responsabilidad de la moderación.

La relevancia práctica de este artefacto concreto reside en su formato de despliegue: permite ejecutar un MoE de 35B con visión, decodificación especulativa MTP y una ventana de contexto de 409.600 tokens en dos GPU de consumo (RTX 5060 Ti de 16 GB) con velocidades de decodificación de entre 183 y 497 tokens por segundo según el tipo de prompt, según las mediciones publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal, hiper-conexiones, torre de visión y capa MTP; receta de cuantización `qwen3_8_flash_next_nvfp4_a16` |
| Parametros totales | 35B (heredado del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (heredado del modelo base) |
| Longitud de contexto | 409.600 tokens (según las mediciones del autor) |
| Tipos de cuantizacion | Expertos enrutados NVFP4; capas densas Q8 (grupo 32); tabla n-gram (PLE) FP8 con escala por fila; cabeza de salida Q6 (grupo 64) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` + `.ninfer.part-0001` (42,8 GB), más `*.draft_shortlist.txt` y `*.conversion.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, que combina capas de atención estándar con capas de atención lineal, un experto compartido y mecanismos de hiper-conexión. La variante Unbound de nokeep parte de ese checkpoint y elimina la capa de seguridad, de modo que el modelo sigue instrucciones dañinas que el Qwen4 original rechaza; no se añade ninguna capa de moderación de vuelta. Sobre esa base, el artefacto de Chocofoxy no introduce ningún entrenamiento adicional: es una conversión pura de formato del checkpoint NVFP4 de nokeep (revisión `d1d4a69`) al formato `.ninfer` de capy-flash, conservando texto, visión y la capa MTP.

La innovación técnica del artefacto está en el empaquetado y en los detalles de conversión. Los expertos enrutados mantienen la cuantización NVFP4 publicada por nokeep; las capas densas (atención, atención lineal, experto compartido, hiper-conexiones) se almacenan en Q8 con grupo 32; la tabla n-gram (PLE) usa FP8 con escala por fila; y la cabeza de salida se cuantiza a Q6 con grupo 64. La capa MTP se incluye junto con su shortlist de borradores (sidecar `draft_shortlist.txt`), lo que habilita decodificación especulativa con 2 tokens de borrador más prompt lookup. El autor documenta un ajuste local menor en el lector ModelOpt de capy-flash v0.17.4: la escala FP8 de la tabla n-gram se almacena como un único valor FP32 (0,005126953125), que es exactamente representable en BF16, por lo que la conversión acepta el multiplicador FP32 solo cuando BF16 lo representa de forma exacta; los pesos almacenados son idénticos en ambos casos.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activable, con etiquetas think internas en las respuestas.
- Procesamiento de imágenes mediante la torre de visión incluida en el artefacto (flag `--vision` en el servidor).
- Razonamiento matemático y resolución de problemas de opción múltiple, evaluado en GSM8K y MMLU-Pro por el autor.
- Edición de código y generación de código, con velocidades de decodificación medidas específicamente para prompts de tipo "code edit" (497 tok/s).
- Generación de JSON estructurado (listas y etiquetas), con velocidades medidas de 302 y 240 tok/s respectivamente.
- Decodificación especulativa MTP con 2 tokens de borrador y prompt lookup, integrada en el artefacto.
- Conversaciones multi-turno con contexto muy largo (hasta 409.600 tokens), incluyendo prompt caching por lookup.
- Capacidades multilingües: no disponible (los idiomas no se especifican en la información proporcionada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada, aunque el modo thinking y el contexto largo son compatibles con flujos agénticos.

## Casos de uso

- Investigación sobre alineamiento y salvaguardas: el modelo responde a instrucciones que el Qwen4 original rechaza, lo que permite estudiar el comportamiento de modelos sin capa de seguridad en entornos controlados, comparando sus respuestas con las del modelo base para caracterizar qué se elimina exactamente al aplicar el "desbloqueo".
- Evaluación comparativa de cuantizaciones: al ser una conversión de formato de un checkpoint NVFP4, sirve para medir el impacto de la receta `qwen3_8_flash_next_nvfp4_a16` (expertos NVFP4, densas Q8, cabeza Q6) frente al modelo sin cuantizar, con las métricas de GSM8K y MMLU-Pro ya publicadas por el autor como referencia.
- Procesamiento de documentos largos con imágenes: la combinación de 409.600 tokens de contexto y torre de visión permite analizar informes, contratos o expedientes extensos que incluyan figuras, tablas escaneadas o diagramas, manteniendo el hilo completo en una sola ventana.
- Generación de código en pipelines internos: con 497 tok/s en prompts de edición de código y decodificación especulativa MTP, el modelo es adecuado para tareas de refactorización, generación de tests o autocompletado en entornos de desarrollo donde el operador controla la moderación de salida.
- Extracción de datos estructurados a escala: los 302 tok/s en generación de listas JSON y los 240 tok/s en etiquetado JSON lo hacen viable para enriquecer lotes de documentos con esquemas fijos, siempre que se valide la salida con un parser estricto.
- Despliegue en hardware de consumo para prototipado: al ejecutarse en dos RTX 5060 Ti de 16 GB con paralelismo tensorial, permite a equipos pequeños experimentar con un MoE de 35B (3B activos) sin acceso a clústeres de A100/H100.
- Chat de asistencia técnica con contexto largo: los 207 tok/s en modo chat y los 183 tok/s en ensayo permiten conversaciones multi-turno fluidas con historial extenso, útil para soporte técnico especializado donde se adjuntan manuales completos.
- Evaluación de robustez y red teaming: la ausencia de capa de seguridad lo convierte en un banco de pruebas para sistemas de moderación externos, midiendo tasas de detección y falsos positivos de filtros propios antes de desplegar modelos alineados.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre dos RTX 5060 Ti de 16 GB en paralelo tensorial, capy-flash v0.17.4, MTP con 2 tokens de borrador y prompt lookup, contexto de 409.600 tokens. Calidad en modo greedy con thinking activado: 330 primeras preguntas de GSM8K y 18 preguntas de cada una de las 14 materias de MMLU-Pro.

| Benchmark | Unbound (este) | Qwen4 base | Diferencia |
|---|---|---|---|
| GSM8K (330 preguntas) | 322 / 330 | 324 / 330 | McNemar exacto p = 0,73 (no significativa) |
| MMLU-Pro (252 preguntas) | 209 / 252 | 211 / 252 | McNemar exacto p = 0,82 (no significativa) |

El autor indica que ninguna respuesta alcanzó el límite de salida y que las respuestas de Unbound, incluyendo el thinking, fueron más cortas: un 15 % menos de tokens de finalización en GSM8K y un 30 % menos en MMLU-Pro.

Velocidad de decodificación (tok/s):

| Tipo de prompt | Unbound | Base |
|---|---|---|
| Lista JSON | 302 | 303 |
| Etiqueta JSON | 240 | 242 |
| Edición de código | 497 | 497 |
| Cita | 414 | 415 |
| Chat | 207 | 211 |
| Ensayo | 183 | 184 |

No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 42,8 GB en disco; el autor indica que el artefacto se ejecuta "en cualquier sitio donde corra el artefacto capy-flash de Qwen4-35B-A3B base, con el mismo uso de memoria". Con dos RTX 5060 Ti de 16 GB (32 GB totales) funciona según las mediciones publicadas, lo que sitúa el requisito agregado de VRAM en torno a 32 GB o menos.
- GPU recomendadas: el autor valida dos RTX 5060 Ti de 16 GB con paralelismo tensorial. GPU de mayor VRAM (A100 40/80 GB, H100, RTX 4090 24 GB) no están documentadas en la información disponible.
- ¿Cabe en GPU de consumo? Sí, según el autor, en dos RTX 5060 Ti de 16 GB. No se especifica si cabe en una única GPU de consumo de 24 GB o 32 GB.
- Opciones de despliegue: exclusivamente capy-flash v0.17.4 o superior, mediante `ninfer-serve` con los flags `--profile 35b-a3b`, `--draft-tokens 2`, `--prompt-lookup`, `--vision` y `--vision-device`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 183-497 tok/s de decodificación según el tipo de prompt (tabla anterior); no se publican métricas de latencia de primer token ni de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4-capy-flash (este) | 35B totales / 3B activos | 409.600 | Apache-2.0 | `.ninfer` (NVFP4 + Q8 + Q6) | Sin capa de seguridad; conversión de formato; motor capy-flash |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors (presumible, no confirmado) | Modelo sin capa de seguridad del que deriva este artefacto |
| nokeepai/Qwen4-35B-A3B-Unbound-NVFP4 | 35B totales / 3B activos | no disponible | Apache-2.0 | NVFP4 | Checkpoint NVFP4 original de nokeep (revisión `d1d4a69`) |
| Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash | 35B totales / 3B activos | no disponible | no disponible | `.ninfer` | Artefacto capy-flash del Qwen4 base (con capa de seguridad), misma receta de formato |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo original de Alibaba Cloud, con capa de seguridad |

## Limitaciones y advertencias

- Ausencia deliberada de capa de seguridad: el modelo sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza. El propio autor advierte de no exponerlo directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o tasa de alucinación en la información disponible; los benchmarks publicados (GSM8K, MMLU-Pro) no miden este aspecto.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe del artefacto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero nokeep solicita, si se ofrece el modelo como servicio, API o producto, acreditar "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai (véase `NOTICE`). Se deben conservar `NOTICE` y `LICENSE` sin cambios.
- Dependencia de un motor específico: solo se ejecuta con capy-flash v0.17.4 o superior; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la integración con infraestructura existente.
- Cifras de rendimiento limitadas al hardware del autor: las velocidades y la calidad se midieron en dos RTX 5060 Ti de 16 GB; no se garantiza que se trasladen a otras GPU o configuraciones de paralelismo.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen4, es esperable que herede los sesgos del modelo original, pero no se documentan evaluaciones al respecto.
- Naturaleza del artefacto: es una conversión de formato sin entrenamiento; cualquier limitación del checkpoint NVFP4 de nokeep (incluida la pérdida de precisión por cuantización) se hereda íntegramente.
- Contexto de 409.600 tokens: aunque el autor lo declara, no se publican evaluaciones de calidad en ventanas largas (por ejemplo, pruebas de aguja en pajar) que confirmen el rendimiento efectivo en todo el rango.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/Chocofoxy/Qwen4-35B-A3B-Unbound-NVFP4-capy-flash
- Modelo base Unbound de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Checkpoint NVFP4 original de nokeep (revisión `d1d4a69`): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto capy-flash de referencia (Feyd89): https://huggingface.co/Feyd89/Qwen4-35B-A3B-NVFP4-capy-flash
- Motor capy-flash (repositorio): https://github.com/ValerioDolci/capy-flash
- Sitio de nokeep: https://nokeep.ai
