# kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-ROCmFP4-GGUF es una cuantización en 4 bits (formato ROCmFP4) del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, publicado por el usuario kingjones777. El modelo base incorpora visión, tool calling y decodificación especulativa mediante MTP (multi-token prediction), y esta variante está optimizada específicamente para hardware AMD "Strix Halo", en concreto el Ryzen AI Max+ 395 con GPU integrada gfx1151 y ROCm.

El problema que resuelve es el despliegue eficiente de un MoE de 35B en memoria unificada de 128 GiB sin GPU dedicada, manteniendo velocidades de generación superiores a 100 tok/s. La cuantización se construyó a partir del GGUF en BF16 y de la importance matrix (imatrix) publicados en el repositorio oficial, e incluye un archivo MTP derivado del Q8_0 oficial con la cabeza de salida en ROCmFP4.

Es relevante ahora porque demuestra que un MoE de 35B con visión y tool calling puede ejecutarse en un equipo de escritorio con APU AMD a velocidades de 114-141 tok/s en generación y más de 3.000 tok/s en procesamiento de prompt, con 222 tok/s agregados en 8 sesiones concurrentes, según las mediciones del autor con el motor Super Roc 0.26.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | Aproximadamente 3B (según la model card) |
| Longitud de contexto | Hasta 65.536 tokens en los ejemplos de despliegue del autor (contexto máximo del modelo base: no disponible) |
| Tipos de cuantizacion | ROCmFP4 (4 bits), con archivo MTP en Q8_0/ROCmFP4; el repo incluye variantes Q4_0-ROCmFP4-STRIX_LEAN-imatrix-hcq8-ssmf32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token, lo que permite velocidades de inferencia propias de un modelo de 3B con la capacidad de representación de uno de 35B. Incluye soporte de visión y tool calling, y dispone de un mecanismo MTP (multi-token prediction) que actúa como drafter para decodificación especulativa.

Esta variante no es un reentrenamiento: es una cuantización a 4 bits en formato ROCmFP4 construida a partir del GGUF en BF16 y de la importance matrix (imatrix) publicados en el repositorio oficial ggml-org/Qwen4-35B-A3B-GGUF. El autor aplica además un "overlay" específico para gfx1151 y un archivo MTP derivado del Q8_0 oficial en el que la cabeza de salida se almacena en ROCmFP4. Los detalles de datos de entrenamiento, composición del dataset, RLHF/DPO y número de tokens del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto con arquitectura MoE de 35B totales y ~3B activos.
- Razonamiento y modo "thinking" (la model card menciona thinking off/on en las pruebas).
- Generación de código: el autor reporta 126,0 tok/s de media en seis prompts de programación.
- Tool calling y function calling (etiqueta `tool-calling`; verificado en las pruebas del autor con llamadas requeridas y automáticas).
- Capacidades de visión: entrada de imágenes verificada en las pruebas del motor Super Roc 0.26.0 (etiqueta `vision`).
- Soporte de agentes y razonamiento multi-paso (drafter DFlash2 "Agent" y receta `--recipe auto`).
- Multilingüe: no disponible (idiomas no declarados en la model card).
- Decodificación especulativa con dos drafters (DFlash2 y MTP), seleccionados por longitud de prompt.
- Procesamiento de prompts largos: hasta 65.536 tokens de contexto en los ejemplos.

## Casos de uso

- Asistente de programación local en estación de trabajo AMD: con 126 tok/s en prompts de código y tool calling verificado, el modelo puede integrarse en un IDE o CLI de agente que ejecute herramientas (lectura de archivos, ejecución de tests) sin depender de la nube.
- Atención al cliente multi-turno con contexto largo: la ventana de 65.536 tokens y la reutilización de caché (4.292 de 4.313 tokens reutilizados en el segundo turno según el autor) permiten conversaciones largas con historial extenso.
- Procesamiento de documentos e imágenes: la capacidad de visión permite extraer información de capturas o documentos escaneados combinada con generación de texto.
- Servidor de inferencia concurrente para equipos pequeños: 8 sesiones simultáneas a 221-222 tok/s agregados con `-j 8` y prompts ya en caché, adecuado para un equipo de desarrollo compartiendo un único nodo.
- Pipelines de análisis de código en CI/CD: el modelo puede revisar diffs, generar resúmenes de cambios o sugerir correcciones mediante tool calling, ejecutándose en hardware local sin coste por token.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y los drafters agent-tuned (DFlash2-Agent) están orientados a tareas de agente con varias llamadas a herramientas.
- Evaluación e investigación de cuantizaciones: el repositorio incluye tablas de perplejidad y velocidades comparadas con el Q4_K_M oficial, útil para estudiar el impacto de ROCmFP4 en calidad y rendimiento.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad (no de benchmarks de calidad tipo MMLU o HumanEval) en Ryzen AI Max+ 395, gfx1151, ROCm 7.2.4, 128 GiB, con Super Roc 0.26.0, temperatura 0, 256 tokens generados, caché fría:

| Prompt (tokens) | 0.25.0 MTP (prompt / generación) | 0.26.0 `--recipe auto` (prompt / generación) |
|---|---:|---:|
| 1.576 | 3.180,0 / 102,1 tok/s | 3.255,0 / 114,3 tok/s |
| 13.394 | 3.130,1 / 99,3 tok/s | 3.159,9 / 123,1 tok/s |
| 26.831 | 3.109,6 / 97,9 tok/s | 3.202,3 / 141,3 tok/s |
| Seis prompts de código (media) | 99,5 tok/s | 126,0 tok/s |

Otras mediciones publicadas:

| Prueba | ROCmFP4 + overlay | Q4_K_M oficial |
|---|---:|---:|
| Prompt 942 tokens (0.22.8): prompt / generación | 2.917,6 / 95,5 tok/s | 2.545,5 / 98,3 tok/s |
| Prompt 2.112 tokens: prompt / generación | 3.255,3 / 93,8 tok/s | 2.797,6 / 88,5 tok/s |
| Prompt 9.141 tokens: prompt / generación | 3.081,6 / 93,7 tok/s | 2.699,0 / 100,9 tok/s |
| Prompt 36.061 tokens: prompt / generación | 3.059,3 / 100,4 tok/s | 2.664,1 / 92,2 tok/s |
| Perplejidad long6k (prompt pass) | 5,1271 | 5,0726 |
| Perplejidad long6k (token a token) | 5,1191 | 5,0927 |
| 8 sesiones concurrentes (`-j 8`, 0.26.0) | 221-222 tok/s totales | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el autor lo ejecuta en Ryzen AI Max+ 395 con 128 GiB de memoria unificada; el tamaño del repo es de 37,3 GB, por lo que el archivo principal ocupa del orden de decenas de GB. No se indica un mínimo explícito.
- GPU recomendadas: específicamente AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) con ROCm 7.2.4. No hay datos para NVIDIA u otras GPU.
- ¿Cabe en GPU de consumo? No hay datos sobre RTX 4090 u otras GPU de consumo; el diseño apunta a APUs AMD con memoria unificada grande, no a GPU discretas.
- Opciones de despliegue: Super Roc (motor del autor, versiones 0.22.x a 0.26.0) con `superroc serve llm --recipe auto`; también se menciona el uso de GGUF, por lo que en principio es compatible con motores GGUF, aunque solo Super Roc está verificado en la información disponible.
- Latencia y throughput: 114,3-141,3 tok/s de generación tras prompts de 1,6K a 27K tokens; 126,0 tok/s en código; 3.160-3.255 tok/s de procesamiento de prompt; 222 tok/s agregados con 8 sesiones concurrentes.
- Drafters adicionales: DFlash2-Agent Q4_K_M (336.753.056 bytes, Apache-2.0) y archivo MTP incluido en el repo; el drafter añade carga y memoria extra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFP4-GGUF (este) | 35B total / ~3B activos | hasta 65.536 en ejemplos | 114-141 tok/s gen., ~3.200 tok/s prompt en Ryzen AI Max+ 395 | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B total / ~3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF Q4_K_M oficial | 35B total / ~3B activos | no disponible | 87-101 tok/s gen., 2.485-2.798 tok/s prompt en las mismas pruebas | Apache-2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B-DFlash2-GGUF (drafter) | 336 MB (archivo) | no aplica | no aplica (drafter) | Apache-2.0 | Hugging Face, GGUF |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de modelos de otras familias en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, requiere verificación en producción.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; el contexto máximo del modelo base no está confirmado (los ejemplos usan 65.536 tokens).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; el drafter DFlash2 también es Apache-2.0.
- Hardware muy específico: las mediciones y optimizaciones (overlay, ROCmFP4, gfx1151) están orientadas a AMD Strix Halo con ROCm; el rendimiento en otras plataformas no está verificado.
- Calidad de cuantización: la perplejidad en long6k es ligeramente superior a la del Q4_K_M oficial (5,1271 frente a 5,0726 en prompt pass), lo que indica una pequeña pérdida de calidad.
- Dependencia de un motor concreto: las recetas `--recipe auto`, el overlay y el soporte de drafters están verificados en Super Roc; otros motores GGUF no están probados en la información disponible.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño real de los pesos debe comprobarse en los archivos del repo (37,3 GB en total).
- Las pruebas de igualdad de respuestas (8 de 8 idénticas con y sin drafter) son del autor y en condiciones concretas (greedy, thinking off); no garantizan comportamiento idéntico en otros ajustes.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/agentionai/Qwen4-35B-A3B-DFlash2-GGUF
- DFlash2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
