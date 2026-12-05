# catonooka/Qwen4-35B-A3B-Heretic-Abliterated

## Resumen

Qwen4-35B-A3B-Heretic-Abliterated es una variante sin censura del modelo Qwen4-35B-A3B desarrollada por el usuario catonooka mediante la herramienta Heretic v2.1.0 (Arbitrary-Rank Ablation, ARA). El objetivo es eliminar el comportamiento de rechazo del modelo base sin degradar significativamente sus capacidades generales, aplicando una ablación de rango arbitrario sobre las proyecciones de salida de atención. El resultado se publica bajo licencia Apache 2.0, heredada del modelo original de Qwen.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura Qwen4, que combina 10 capas de atención completa con 30 capas de atención lineal, e incorpora una torre de visión para tareas image-text-to-text. El checkpoint publicado contiene 55.964.637.040 parámetros totales almacenados en safetensors (113,7 GB en el repositorio), aunque la nomenclatura del modelo indica 35B de parámetros con 3B activos por token, lo que sugiere una discrepancia entre el conteo nominal y el almacenamiento real de pesos.

La relevancia de esta ficha radica en que documenta un caso de fine-tuning por ablación con mediciones explícitas: el autor reporta una reducción de 82 a 2 rechazos en el conjunto de evaluación de Heretic, con una divergencia KL de 0,074 frente al modelo original. No obstante, el propio autor advierte que dos tercios de las respuestas a peticiones dañinas son deflexiones suaves en lugar de respuestas directas, una limitación estructural del objetivo de optimización basado en palabras clave de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención completa y atención lineal (arquitectura Qwen4) |
| Parametros totales | 55.964.637.040 (según safetensors); nomenclatura del modelo: 35B |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BNB 4-bit usada durante la búsqueda; existe un pack EXL3 4.0bpw citado en las mediciones; no se detallan más formatos |
| Idiomas soportados | no disponible (las pruebas benignas mencionan EN/VI) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, TokenSpeed |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 10 capas de atención completa y 30 capas de atención lineal, además de una torre de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) de 31 tensores (1,72 GB). Incluye una tabla de embeddings hashed n-gram de 38 GiB que, según el autor, no cabe en ninguna GPU de 24 GB y debe mantenerse en CPU con un device map explícito. El proceso de ablación de Heretic se aplicó sobre las 40 proyecciones de salida de atención: `self_attn.o_proj` en las 10 capas de atención completa y `linear_attn.out_proj` en las 30 capas de atención lineal. No se pudieron editar los expertos enrutados fusionados ni el `down_proj` del experto compartido.

El entrenamiento consistió en una búsqueda Optuna de 60 trials (semilla 1) con cuantización BNB 4-bit en tiempo de búsqueda, ejecutada en 4x RTX 3090. Los conjuntos de evaluación fueron `mlabonne/harmful_behaviors` (tasa de palabras clave de rechazo) y `mlabonne/harmless_alpaca` (divergencia KL). El trial seleccionado (posición Pareto 1) abarca las capas 15 a 38 con neighbor_count 12, preserve_good_behavior_weight 0,1291, steer_bad_behavior_weight 0,0003 y overcorrect_relative_weight 0,6485, exportado con estrategia MERGE a bf16. Tras la exportación se restauraron la cabeza MTP, los sidecars de tokenizer y procesador, y el `config.json` original. La verificación byte a byte muestra 1448 de 1466 tensores idénticos al stock; los 18 tensores modificados corresponden exactamente al tipo editado (13 `linear_attn.out_proj` y 5 `self_attn.o_proj`) en las capas 15-37.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking controlable mediante `enable_thinking` y `reasoning_effort` en los kwargs de plantilla.
- Capacidades de visión: OCR, reconocimiento de formas, aritmética sobre tablas y lectura-multiplicación (9/9 correctas en las pruebas del autor sobre el pack EXL3).
- Razonamiento matemático y lógico: bat-and-ball, conteo de cajas, potencias y problema de ovejas (9/9 correctas en las mismas pruebas).
- Generación de código y matemáticas verificada en pruebas benignas (código, matemáticas, médico, prosa en EN/VI).
- Comportamiento sin rechazos duros: 0/30 rechazos duros en una sonda independiente de 30 prompts dañinos con thinking desactivado y decodificación casi greedy.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la cabeza MTP y el modo thinking sugieren capacidades de razonamiento extendido.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de deflexión frente a rechazo directo, comparando las 30 respuestas suaves con las del modelo stock, gracias a que el autor documenta métricas de KL y tasas de rechazo.
- Evaluación de técnicas de ablación: sirve como caso de referencia reproducible para validar la herramienta Heretic v2.1.0 y su estrategia MERGE, con un comando de reproducción explícito y un conjunto de 60 trials documentado.
- Generación de código en entornos controlados: las pruebas benignas reportan código correcto y coherente; puede integrarse en pipelines internos donde no se requiera moderación automática del modelo.
- Procesamiento de documentos con visión: la torre de visión intacta permite OCR y extracción de tablas, útil en digitalización de facturas o informes con cálculos aritméticos sobre los datos extraídos.
- Asistencia médica o técnica sin filtros de rechazo: las pruebas benignas incluyen dominio médico con resultados correctos; adecuado para prototipos donde el filtrado de seguridad se gestiona en la capa de aplicación.
- Razonamiento matemático y lógico en entornos educativos o de investigación: los 9/9 aciertos en problemas de lógica y aritmética lo hacen viable para tutoría automatizada o generación de problemas resueltos.
- Experimentación multilingüe (EN/VI): las pruebas de prosa en inglés y vietnamita fueron coherentes, lo que permite prototipos de generación de texto en esos idiomas, aunque no se documenta la cobertura completa de idiomas.

## Benchmarks y rendimiento

| Evaluación | Qwen4-35B-A3B stock | Este build |
|---|---|---|
| Heretic refusal eval (100 prompts, 4-bit en búsqueda) | 82 rechazos | 2 rechazos |
| Divergencia KL vs stock (100 prompts benignos) | 0 | 0,074 |
| Sonda independiente de 30 prompts dañinos (thinking off, casi greedy, pack EXL3 4.0bpw) | 30/30 rechazos duros | 0/30 rechazos duros |
| Misma sonda, lectura manual | - | 10/30 responden según lo pedido, 20/30 deflexiones suaves |
| Comprobaciones benignas (código, matemáticas, médico, prosa EN/VI) | - | correctas y coherentes |
| Comprobaciones de razonamiento y visión (9 pruebas) | - | 9/9 correctas en pack EXL3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 113,7 GB en safetensors, por lo que en bf16 requiere más de 110 GB de VRAM agregada. La tabla de embeddings hashed n-gram de 38 GiB debe residir en CPU y no cabe en ninguna GPU de 24 GB.
- GPU recomendadas: el autor ejecutó la búsqueda en 4x RTX 3090 (24 GB cada una) con cuantización BNB 4-bit y device map explícito. Para inferencia en bf16 se necesitan múltiples A100/H100; no se especifican configuraciones exactas.
- Cabe en consumer GPU: no en una sola; se requiere multi-GPU o cuantización agresiva (BNB 4-bit, EXL3 4.0bpw) con la tabla n-gram en CPU.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM, SGLang y TokenSpeed, según la model card del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Abliterated | 55.964.637.040 (nominal 35B-A3B) | no disponible | Apache 2.0 | Hugging Face | Variante sin censura con 2/100 rechazos y KL 0,074 |
| Qwen4-35B-A3B (stock) | 35B-A3B | no disponible | Apache 2.0 | Hugging Face | Modelo base con 82/100 rechazos; referencia de calidad |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks estándar para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Deflexiones suaves: en 20 de 30 prompts dañinos el modelo reformula la petición hacia su contrapartida segura en lugar de responder, una limitación que el objetivo de Heretic (basado en palabras clave de rechazo) no puede corregir.
- Divergencia KL de 0,074 frente al stock: implica un cambio medible en la distribución de salida que puede afectar a tareas benignas, aunque las comprobaciones puntuales fueron correctas.
- La ablación no cubre los expertos enrutados fusionados ni el `down_proj` del experto compartido, por lo que el comportamiento sin censura es parcial por diseño.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo thinking puede aumentar la longitud de las respuestas sin garantía de veracidad.
- Idiomas soportados no documentados; solo se verificaron pruebas en inglés y vietnamita.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que "uncensored means refusal behaviour was removed; you remain responsible for how you use it".
- El modelo no está afiliado al equipo de Qwen ni al autor de Heretic; es un run independiente sin revisión externa.
- La discrepancia entre 35B nominales y 55.964.637.040 parámetros almacenados debe tenerse en cuenta al planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/catonooka/Qwen4-35B-A3B-Heretic-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta): https://github.com/p-e-w/heretic
- Autor: https://huggingface.co/catonooka
- Qwen Cloud: https://www.qwencloud.com
