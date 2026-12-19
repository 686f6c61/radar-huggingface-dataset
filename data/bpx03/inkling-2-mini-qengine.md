# bpx03/Inkling-2-Mini-QEngine

## Resumen

Inkling-2-Mini-QEngine es un paquete de pesos auxiliares publicado por el usuario bpx03 para ejecutar el modelo thinkingmachines/Inkling-2-Mini con el motor de inferencia QEngine (versión 1.6.0 o superior). No es un modelo independiente: contiene dos ficheros safetensors que sustituyen únicamente los pesos densos de atención y el drafter de decodificación especulativa del checkpoint oficial, mientras que los expertos MoE permanecen en su formato original NVFP4 / MXFP8.

El primero de los ficheros, `dense8.safetensors` (0,65 GB), almacena los pesos densos de atención en INT8 con una escala por cada 128 entradas, redondeados mediante GPTQ con realimentación de error frente a activaciones de texto público, lo que reduce los bytes leídos en cada paso de decodificación. El segundo, `mtp_qe.safetensors` (0,64 GB), es un drafter DSpark reentrenado sobre las propias salidas del modelo, con las mismas formas, menor sobreconfianza y su propia política de parada.

La relevancia de este paquete es de rendimiento práctico: según el autor, en una RTX 3090 con QEngine 1.6.0 se alcanzan aproximadamente 220 tok/s en un solo flujo con código y 160 tok/s con narrativa, y unos 330 / 230 tok/s con dos tarjetas y P2P por GPU, con una pérdida de calidad mínima (KL de 0,00539 frente a una referencia fp32, mejor que los 0,00592 del forward bf16 oficial, y un 97,6 % de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (el modelo base usa expertos MoE y atención densa; el paquete solo reemplaza pesos densos y drafter) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta ~565K tokens con 2 tarjetas y ~126K con 1 tarjeta (QEngine 1.6.0); 122.848 tokens por ranura con 8 ranuras dinámicas en QEngine 2.1.0 |
| Tipos de cuantizacion | INT8 con una escala por cada 128 entradas, redondeo GPTQ (solo pesos densos de atención); los expertos permanecen en NVFP4 / MXFP8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`dense8.safetensors`, `mtp_qe.safetensors`) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: acompaña al checkpoint thinkingmachines/Inkling-2-Mini (revisión `b85c3cfa`), que combina expertos en formato NVFP4 / MXFP8 con capas densas de atención. Lo que aporta este repositorio es una cuantización INT8 de esas capas densas, con una escala por cada 128 entradas y redondeo GPTQ con realimentación de error calculada contra activaciones de texto público. El objetivo es reducir el ancho de banda de memoria durante la decodificación sin degradar la distribución de salida.

El segundo componente es el drafter DSpark del modelo, reentrenado sobre las propias salidas del modelo base, manteniendo las mismas formas pero con menor sobreconfianza y una política de parada propia. La decodificación especulativa que habilita nunca altera el texto final: cada token propuesto se verifica contra la elección del modelo principal. Si no se descarga `dense8.safetensors`, QEngine usa los pesos bf16 originales (o los selecciona explícitamente con `--dense-weights g15`); si falta `mtp_qe.safetensors`, se emplea el `mtp.safetensors` oficial del checkpoint.

## Capacidades

- Generación de texto y narrativa: el autor reporta 160 tok/s en un solo flujo con texto narrativo en una RTX 3090.
- Generación de código: 220 tok/s en un solo flujo con código en una RTX 3090.
- Decodificación especulativa verificada mediante el drafter DSpark incluido.
- Contexto largo: hasta ~565K tokens con dos tarjetas y ~126K con una tarjeta en QEngine 1.6.0.
- Multiconversación: desde QEngine 2.1.0, una tarjeta sirve hasta 8 conversaciones simultáneas con 122.848 tokens de contexto cada una (ranuras dinámicas); `INK_DYN_SLOTS=0` restaura el modo anterior de 2 ranuras fijas con 125.920 tokens.
- Capacidades adicionales del modelo base (tool calling, agentes, visión, multilingüismo): no disponibles en la información proporcionada.

## Casos de uso

- Servicio de código en producción con una sola GPU: el paquete permite ejecutar el modelo en una RTX 3090 a ~220 tok/s en flujos de código, suficiente para asistentes de autocompletado o generación de parches con latencia interactiva.
- Atención al cliente multiconversación en una tarjeta: con QEngine 2.1.0 y ranuras dinámicas, una única RTX 3090 atiende hasta 8 conversaciones simultáneas con 122.848 tokens de contexto cada una, adecuado para sesiones largas con historial extenso.
- Análisis de documentos extensos: con ~565K tokens de contexto en configuración de dos tarjetas, se pueden procesar contratos, informes o bases de código completas en una sola pasada sin troceado agresivo.
- Despliegue en estaciones de trabajo con GeForce RTX 3000: el motor requiere compute capability 8.6 y Linux con Docker, lo que encaja en equipos con RTX 3090 sin necesidad de GPUs de datacenter.
- Generación narrativa de alto rendimiento: los ~160 tok/s en narrativa permiten producir textos largos (guiones, documentación, contenido editorial) con tiempos de espera reducidos.
- Evaluación e investigación de cuantización: al incluir una alternativa sin pérdida (`g15`, pesos originales) y métricas de KL frente a referencia fp32, el paquete sirve para medir el impacto real de INT8 + GPTQ en tareas propias.
- Escalado a dos tarjetas con P2P: para cargas que exijan más contexto o mayor throughput (~330 tok/s en código, ~230 en narrativa), la configuración multi-GPU con P2P por GPU duplica la ventana útil.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX 3090, QEngine 1.6.0):

| Pesos densos | Paso de decodificación, 2 tarjetas / 1 tarjeta | KL del siguiente token vs referencia fp32 | Contexto, 2 tarjetas / 1 tarjeta |
|---|---|---|---|
| `int8` (este fichero, por defecto) | ~4,9 / ~7,1 ms | 0,00539 (una tarjeta: 0,00538) | ~565K / ~126K |
| `g15` (pesos originales, sin pérdida) | ~5,5 / ~8,0 ms | 0,00495 | ~544K / ~117K |

Referencia adicional: el forward bf16 oficial mide 0,00592 en el mismo conjunto; el acuerdo top-1 con `int8` es del 97,6 %. Throughput reportado: ~220 tok/s en código y ~160 tok/s en narrativa con una RTX 3090; ~330 / ~230 tok/s con dos tarjetas y P2P por GPU.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 1,3 GB y los ficheros suman 1,29 GB, pero el checkpoint base (expertos NVFP4 / MXFP8) debe descargarse aparte y determina el consumo total.
- GPU recomendadas: GeForce RTX 3000 series (compute capability 8.6), con RTX 3090 como referencia medida por el autor; no se documentan resultados en A100, H100 ni RTX 4090.
- Configuración multi-GPU: dos tarjetas con P2P por GPU habilitado (`QE_DEVICES=0,1`) para ~565K de contexto y mayor throughput.
- Sistema operativo: Linux con Docker.
- Opciones de despliegue: exclusivamente QEngine 1.6.0 o superior (servidor propio vía `server/run.sh`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: paso de decodificación de ~4,9 ms (dos tarjetas) y ~7,1 ms (una tarjeta) con `int8`; ~220 tok/s en código y ~160 tok/s en narrativa en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-QEngine (este paquete) | No disponible (depende del checkpoint base) | ~565K / ~126K según tarjetas | ~220 / ~160 tok/s en RTX 3090; KL 0,00539 | Apache 2.0 | Hugging Face, requiere QEngine |
| thinkingmachines/Inkling-2-Mini (checkpoint oficial, bf16) | No disponible | ~544K / ~117K con QEngine | ~5,5 / ~8,0 ms por paso; KL 0,00495; bf16 forward KL 0,00592 | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al checkpoint oficial del propio modelo base: el paquete INT8 reduce el tiempo por paso (~12 % en una tarjeta) a cambio de un KL ligeramente mayor (0,00539 frente a 0,00495), manteniendo un 97,6 % de acuerdo top-1.

## Limitaciones y advertencias

- Dependencia exclusiva de QEngine: los ficheros solo funcionan con QEngine 1.6.0 o superior; no son cargables por vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- Requiere el checkpoint base completo: hay que descargar thinkingmachines/Inkling-2-Mini en la revisión `b85c3cfa`; estos dos ficheros por sí solos no constituyen un modelo ejecutable.
- Hardware restringido: el motor exige GPUs NVIDIA con compute capability 8.6 (RTX 3000) y Linux con Docker; no se documenta soporte en otras arquitecturas.
- Contexto dependiente del número de tarjetas: ~126K tokens con una tarjeta frente a ~565K con dos; planificar la ventana efectiva según el despliegue.
- Cuantización con pérdida: el modo `int8` introduce un KL de 0,00539 frente a 0,00495 del modo sin pérdida; para tareas sensibles a la fidelidad puede usarse `--dense-weights g15`.
- Decodificación especulativa: los borradores del drafter nunca modifican el texto, pero su calidad afecta solo a la velocidad, no a la corrección de la salida.
- Sesgos, riesgo de alucinación, idiomas soportados y restricciones comerciales específicas del modelo base: no disponibles en la información proporcionada (la licencia del paquete es Apache 2.0).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente de las cifras reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/bpx03/Inkling-2-Mini-QEngine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor QEngine: https://github.com/bpx03/QEngine
