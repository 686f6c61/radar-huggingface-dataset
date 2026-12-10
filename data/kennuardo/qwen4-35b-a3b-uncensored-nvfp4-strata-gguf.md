# kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF es una cuantizacion GGUF de 4 bits (NVFP4) del modelo Qwen4-35B-A3B en su variante "uncensored", publicada por el usuario kennuardo. El modelo base es la edicion de OpenUncensored sobre Qwen4-35B-A3B, que elimina las direcciones de rechazo mediante una edicion de rango 2 sobre 78 tensores (escritores residuales de las capas 8 a 33). El autor aplica una recalibracion por capa (fuerza 1.75-1.80 en lugar de 1.5) para preservar el efecto de la edicion tras el redondeo a NVFP4, ya que la cuantizacion a 4 bits degrada aproximadamente la mitad del cambio original.

Se trata de un modelo MoE de 35.037.668.480 parametros totales, con arquitectura `qwen4exp` de 40 bloques, distribuido como GGUF de 21,5 GB mas una capa MTP (multi-token prediction) separada de 0,96 GB en Q8_0. La cuantizacion esta disenada para el motor Strata (0.2.27/0.2.28) sobre GPU NVIDIA, con soporte de contexto de 256K y K/V en int8. El autor declara explicitamente que es una build de aficionado, no oficial, y desaconseja su uso en produccion frente a alternativas con mediciones formales.

La relevancia de esta ficha es doble: por un lado documenta un caso practico de preservacion de ediciones de pesos tras cuantizacion agresiva; por otro, advierte de los riesgos de los modelos "abliterated" sin filtros de seguridad, que responden a peticiones que el modelo original rechaza, incluido contenido danino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, arquitectura GGUF `qwen4exp`, 40 bloques |
| Parametros totales | 35.037.668.480 |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 256K (configuracion de ejecucion medida) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (pesos densos y MTP), BF16 (politica mixta) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal 21,5 GB + MTP 0,96 GB), tokenizer aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, distribuido en 40 bloques con 256 expertos enrutados. La variante de OpenUncensored aplica una edicion de rango 2 de la forma `W' = W − 1.5·B·Bᵀ·W` sobre 78 tensores (escritores residuales de las capas 8 a 33), con el objetivo de eliminar las direcciones de rechazo del modelo. Esta build parte de la conversion sin perdida de RadixArk/Qwen4-35B-A3B-NVFP4, conserva los 52 tensores densos editados en BF16 y luego Q8_0, y vuelve a redondear los 26 tensores de expertos enrutados editados (`experts.down_proj`, 256 expertos, capas 8 a 33) a NVFP4 usando las escalas de bloque propias de RadixArk, con una fuerza calibrada por capa de 1.75 a 1.80 en lugar de 1.5.

La calibracion consigue que el componente de rechazo quede en 0.49-0.51x del original tras el redondeo a 4 bits, equivalente al 0.50x del modelo BF16 de OpenUncensored; sin calibracion quedaria en torno a 0.75x. El resto de la build es identico a la version no uncensored: mismos codigos de expertos de RadixArk para las capas 0-7 y 34-39, misma politica Q8_0/BF16 y misma capa MTP (la edicion no toca la cabeza MTP). El archivo `edit-calibration.json` documenta los valores por capa. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con modo de razonamiento (thinking) configurable mediante parametros de muestreo diferenciados.
- Razonamiento multi-paso y respuestas extendidas (hasta 8.192 tokens en modo thinking).
- Capacidad de vision: el `mmproj` generado a partir del checkpoint de RadixArk funciona sin cambios, ya que la edicion no afecta al vision tower.
- Decodificacion especulativa mediante capa MTP (multi-token prediction) con aceptacion de borradores en torno al 71-76 %.
- Respuestas sin rechazo: el modelo contesta peticiones que el original declina, incluidas peticiones daninas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y edicion de pesos: permite estudiar como se preserva (o degrada) una edicion de rango 2 al cuantizar a NVFP4, con el archivo `edit-calibration.json` como referencia reproducible de la fuerza por capa.
- Evaluacion de tecnicas de cuantizacion extrema: sirve para comparar el comportamiento de NVFP4 con escalas de bloque calibradas frente a redondeo directo, midiendo la tasa de aceptacion de borradores MTP y la fidelidad de la edicion.
- Analisis de robustez de filtros de seguridad: util para medir la eficacia real de los mecanismos de rechazo de un modelo tras aplicar ediciones abliterated y cuantizacion, en entornos de laboratorio controlados.
- Despliegue local en GPU de consumo para experimentacion: con 21,5 GB de GGUF y una RTX 5070 Ti de 16 GB el autor reporta unos 221 tok/s en decodificacion con MTP activo, lo que permite iterar rapidamente en un puesto de trabajo domestico.
- Procesamiento de documentos largos con vision: el contexto de 256K y el soporte de imagenes permiten analizar documentos escaneados o capturas en una sola pasada, siempre que se acepte el riesgo de contenido sin filtrar.
- Generacion de respuestas creativas sin restricciones de estilo: para prototipos de escritura o roleplay donde el modelo original resulta demasiado restrictivo, asumiendo la responsabilidad legal y etica del contenido generado.

## Benchmarks y rendimiento

El autor reporta mediciones propias de velocidad e infraestructura, no benchmarks academicos estandar:

| Metrica | Valor |
|---|---|
| Decodificacion (RTX 5070 Ti, MTP con pesos 1207) | ~221 tok/s |
| Decodificacion (MTP con pesos anteriores) | 212-216 tok/s |
| Tasa de aceptacion de borradores MTP (pesos 1207) | ~71 % |
| Tasa de aceptacion de borradores MTP (pesos anteriores) | ~76 % |
| Contexto de evaluacion | 256K, K/V int8 |
| Respuestas evaluadas | 1.844 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 21,5 GB y la capa MTP 0,96 GB; con K/V en int8 y contexto de 256K el consumo adicional es significativo. El autor lo ejecuta en una RTX 5070 Ti de 16 GB, lo que implica offload parcial a RAM del sistema o uso de memoria unificada.
- GPU recomendadas: el autor valida RTX 5070 Ti (16 GB); para carga completa en VRAM se necesitarian GPUs de 24 GB o mas (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, con la RTX 5070 Ti como referencia medida, aunque con posible offload.
- Opciones de despliegue: motor Strata 0.2.27 / 0.2.28 con `-DSTRATA_GEOMETRY=q4_lite`, `iq_pack.py` con `--compat-bf16`, tabla PLE `Qwen4-35B-A3B-PLE-Q4.gguf` y runtime MTP compilado desde `mtp/`; prefill con `STRATA_PREFILL_NVFP4=w4a8`.
- Latencia y throughput: ~221 tok/s en decodificacion con MTP en la configuracion medida (RTX 5070 Ti, Threadripper, Linux).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF | 35B (3B activos) | 256K | NVFP4 + Q8_0 | Apache 2.0 | Build de aficionado, sin benchmarks academicos |
| kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF | 35B (3B activos) | 256K | NVFP4 + Q8_0 | Apache 2.0 | Version no uncensored del mismo autor, con MTP identico |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | no disponible | BF16 | no disponible | Modelo base sin cuantizar; preserva el 0.50x del componente de rechazo |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | NVFP4 | no disponible | Checkpoint NVFP4 de referencia con escalas de bloque propias |

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: responde a peticiones que el original rechaza, incluidas peticiones daninas. No debe desplegarse frente a usuarios que esperan un asistente alineado.
- Build de aficionado no oficial: el autor lo declara explicitamente y recomienda preferir builds formales de OpenUncensored o terceros cualificados si existen.
- Sin benchmarks academicos: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad estandarizadas; las unicas metricas son de velocidad y aceptacion de borradores MTP.
- La cuantizacion NVFP4 degrada parcialmente la edicion abliterated: sin la calibracion por capa, el componente de rechazo sube a ~0.75x en lugar de ~0.50x, lo que puede reintroducir rechazos de forma inconsistente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos abliterated suelen mostrar mayor propension a generar contenido factualmente incorrecto al perder parte de las direcciones de rechazo.
- Idiomas soportados: no disponible; no se documenta cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor limita el modelo a fines de investigacion y educativos y declina toda responsabilidad por el uso o las salidas.
- Dependencia de un motor especifico: requiere Strata 0.2.27/0.2.28 y pasos de build manuales (`iq_pack.py`, compilacion del runtime MTP, tabla PLE externa); no es plug-and-play con llama.cpp u Ollama estandar.
- Generado por agentes de IA: la build, los tests y la model card fueron realizados por Claude Opus 5.5 y Claude Fable 5.2, lo que anade un nivel adicional de verificacion manual recomendable.
- Contexto de 256K con K/V int8: el consumo de memoria adicional puede forzar offload incluso en GPUs de 24 GB si se usa el contexto completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-Uncensored-NVFP4-Strata-GGUF
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Checkpoint NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build no uncensored del mismo autor: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Tabla PLE para Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
