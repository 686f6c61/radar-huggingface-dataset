# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF de 34.660.610.688 parámetros (35B nominales) del modelo Tiel-Coder-35B-A3B, un fine-tune orientado a programación agéntica construido sobre la base ornith-ai/Ornith-1.5-35B-A3B. El autor de esta ficha es kingjones777, que parte del GGUF publicado por peculiar-ragdoll y lo recuantiza en formatos ROCmFP4 (tipos de tensor TYPE_100 y TYPE_101) pensados específicamente para GPUs integradas AMD Strix Halo (gfx1151, Ryzen AI Max+ 395), donde la memoria unificada sustituye a la VRAM discreta.

La relevancia del artefacto es de infraestructura más que de modelado: permite ejecutar un modelo MoE de 35B con contexto de 131.072 tokens en un equipo de consumo con 128 GB de memoria unificada, usando el motor Super Roc (fork de llama.cpp con soporte ROCmFP4) y obteniendo velocidades de generación en torno a 58-74 tok/s y preprocesado de prompt de 1.150-1.900 tok/s. El repositorio ocupa 18,7 GB y se distribuye bajo licencia Apache 2.0.

Conviene subrayar desde el principio una advertencia de procedencia que el propio autor declara: esta cuantización se aplicó sobre un Q8 (UD-Q8_K_XL, 35,81 GiB) y no sobre pesos en BF16/F32, por lo que la pérdida de precisión es acumulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo de tensor `qwen35moe` en llama.cpp) |
| Parametros totales | 34.660.610.688 (35B nominales) |
| Parametros activos | A3B (aproximadamente 3B activos, segun la nomenclatura del modelo) |
| Longitud de contexto | 131.072 tokens (configurado y cargado en las mediciones) |
| Tipos de cuantizacion | ROCmFP4 (TYPE_100 / TYPE_101, 4,251 bpw en expertos MoE), Q5_K en embeddings, Q6_K en lm head, F32 en normas y sesgos; `general.file_type` = 106 (`Q4_0_ROCMFP4_STRIX_LEAN`) |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (17,46 GiB el archivo; 18,7 GB el repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con aproximadamente 35B parámetros totales y unos 3B activos por token, identificado en el runtime como `qwen35moe`. El modelo base es ornith-ai/Ornith-1.5-35B-A3B, sobre el que peculiar-ragdoll aplicó un fine-tune orientado a programación agéntica (Tiel-Coder). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica de este repositorio no reside en el entrenamiento sino en la cuantización: se usan formatos ROCmFP4 (desarrollados por el equipo ROCmFPX) para los pesos de los expertos MoE, con atención mixta (mitad TYPE_100, mitad TYPE_101), embeddings de tokens en Q5_K y cabeza de salida en Q6_K. El autor justifica explícitamente no dejar el lm head en 4 bits porque cada token muestreado atraviesa esa capa y su error impacta directamente en el argmax. Las normas y sesgos se mantienen en F32. El proceso es una recuantización con `--allow-requantize` desde un Q8, no desde precisión completa.

## Capacidades

- Generación de texto conversacional y de código, con especialización declarada en programación agéntica.
- Modo de razonamiento con etiquetas think, desactivable en el comando de servicio y activable por petición mediante `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling: en las mediciones del autor se registran 7/8 llamadas correctas tanto en modo requerido como automático.
- Razonamiento multi-paso y flujos de agente, favorecido por la ventana de 131.072 tokens.
- Caché de prompt eficaz: en el segundo turno se reutilizaron 6.962 de 6.986 tokens de prompt.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente de programación local en un portátil o mini-PC con Ryzen AI Max+ 395: el modelo cabe completo en memoria unificada (18,0 GiB residentes en GTT) y genera código a 74 tok/s, lo que permite un bucle de edición interactivo sin depender de la nube.
- Agente de código autónomo con tool calling: los 131.072 tokens de contexto permiten cargar árboles de proyecto, resultados de tests y trazas de ejecución, y las pruebas del autor muestran una tasa de llamadas a herramienta correctas de 7/8.
- Revisión y refactorización de repositorios medianos: la ventana larga admite incluir varios archivos y el historial de cambios en una sola petición, con caché de prompt que abarata los turnos sucesivos.
- Servidor de inferencia local compatible con API de endpoints: el comando `superroc serve` expone un endpoint estilo OpenAI en `127.0.0.1:8080`, integrable en pipelines de CI/CD o en herramientas tipo Lemonade.
- Generación de tests y documentación a partir de código existente: el preprocesado de prompt a 1.150-1.900 tok/s hace viable alimentar prompts de miles de tokens de forma repetida.
- Evaluación e investigación de cuantizaciones de bajo bit en hardware AMD: el repositorio sirve como referencia reproducible para medir el impacto de ROCmFP4 frente a Q4 convencional en un MoE de 35B.
- Despliegue en entornos sin GPU discreta: al residir en memoria del sistema, el modelo puede compartir equipo con otras cargas de CPU, a costa de un ancho de banda medido de unos 215 GB/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas son de rendimiento de inferencia en un Ryzen AI Max+ 395 con 128 GB, gfx1151 y ROCm 7.2.4, con descarga completa en GPU:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1825,7 |
| Prompt tok/s (p8k) | 1898,6 |
| Generacion tok/s (p1k) | 73,72 |
| Generacion tok/s (p8k) | 67,46 |
| Generacion de codigo tok/s | 74,0 (media de 2 prompts) |
| Llamadas a herramienta (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter (decodificacion especulativa) | desactivado |
| Prompt processing (medicion alternativa) | 1156 tok/s (1209,9 / 1156,3 / 1155,0 / 1155,9 / 1153,6) |
| Generacion (medicion alternativa) | 58,75 tok/s (59,59 / 58,77 / 58,75 / 58,70 / 58,69) |
| Memoria residente en GTT | 18,0 GiB |

Las dos tandas de mediciones corresponden a configuraciones distintas del motor (la primera con Super Roc 0.20.0 y la segunda con una compilación desde el fork ROCmFPX); el autor no publica cifras para GPUs discretas ni para otras variantes de RDNA.

## Requisitos de hardware

- VRAM/memoria: 17,46 GiB de archivo y 18,0 GiB residentes en GTT en la medición del autor; se recomienda un equipo con al menos 32 GB de memoria unificada o VRAM para margen de contexto y sistema operativo.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GB; es el chip para el que está afinado el motor Super Roc.
- Compatibilidad ampliada (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la compilación AMD Preview 1; sin velocidades publicadas.
- GPU de consumo: no está pensado para GPUs NVIDIA ni para tarjetas AMD discretas de gama de consumo; el autor advierte que las cifras no son comparables con una GPU discreta.
- Despliegue: Super Roc (motor propio del autor, basado en llama.cpp/ggml) y fork ROCmFPX de llama.cpp compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; integración documentada con Lemonade. El llama.cpp upstream no funciona porque carece de los tipos de tensor ROCmFP4.
- Latencia y throughput: 58,75-74 tok/s de generación y 1.156-1.899 tok/s de preprocesado de prompt según configuración y longitud de prompt; carga en 2 s.
- Si la GPU tiene menos memoria que el modelo, es posible mantener capas en memoria del sistema a costa de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN (este) | 34,66B totales, ~3B activos | 131.072 | GGUF ROCmFP4 + Q5_K/Q6_K | Apache 2.0 | Hugging Face, 592 descargas |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF | 35B clase A3B | No disponible | GGUF (incluye UD-Q8_K_XL de 35,81 GiB) | No disponible en la informacion | Hugging Face |
| ornith-ai/Ornith-1.5-35B-A3B | 35B clase A3B | No disponible | Pesos originales (formato no disponible) | No disponible en la informacion | Hugging Face |

La comparativa se limita a las variantes de la misma familia porque la información proporcionada no incluye datos de modelos alternativos de otros autores con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Cuantización sobre cuantización: el archivo se generó con `--allow-requantize` a partir de un Q8 (UD-Q8_K_XL), no de pesos BF16/F32, por lo que la pérdida de calidad es mayor que la de un Q4 construido desde precisión completa. El autor lo advierte explícitamente.
- Dependencia de runtime no estándar: requiere Super Roc o el fork ROCmFPX de llama.cpp en el commit d3ca537; llama.cpp upstream no carga los tipos de tensor ROCmFP4.
- Hardware muy específico: las velocidades publicadas solo aplican a Strix Halo (gfx1151); para otras GPUs AMD solo hay una compilación preview sin métricas y sin garantía de funcionamiento.
- Ausencia de benchmarks de calidad: no hay datos de MMLU, HumanEval ni similares para este artefacto ni para el modelo base en la información disponible, de modo que el impacto real de la cuantización en tareas de código no está cuantificado.
- Idiomas no documentados: la model card no enumera idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como cualquier modelo de código, puede generar APIs o llamadas inexistentes, especialmente en modo agéntico con tool calling.
- Sesgos: no disponibles; no hay documentación sobre sesgos del modelo base ni del fine-tune.
- Licencia: Apache 2.0 permite uso comercial, pero las obligaciones de atribución deben verificarse también respecto al modelo base y al GGUF intermedio, cuyas licencias no se detallan en la información disponible.
- Memoria compartida: al residir en GTT, el rendimiento depende del ancho de banda de la memoria del sistema (~215 GB/s medidos) y puede degradarse si la CPU compite por ella.
- Estado del repositorio: 0 likes y 592 descargas en la fecha de consulta; es un artefacto de nicho mantenido por un autor individual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF
- GGUF de origen: https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
