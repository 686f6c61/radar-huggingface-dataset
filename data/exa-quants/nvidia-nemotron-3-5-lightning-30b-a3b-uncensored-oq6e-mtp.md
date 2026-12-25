# exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp es una cuantizacion de 6 bits en formato oQ6e, realizada con la herramienta oMLX para Apple silicon, de la variante "uncensored" del modelo Nemotron 3.5 Lightning 30B-A3B de NVIDIA. Se trata de un modelo de razonamiento y generacion de texto orientado a chat, programacion y flujos de agentes, construido sobre una arquitectura hibrida Mamba-2/Transformer con mezcla de expertos (MoE), 30.000 millones de parametros totales y 3.000 millones activos, con una ventana de contexto configurada de 256K tokens.

El modelo base publico de NVIDIA fue editado por exalandru mediante ablacion direccional de rango 1 para reducir rechazos, y posteriormente cuantizado por exa-quants. La cuantizacion preserva el cabezal de prediccion multi-token (MTP), lo que permite decodificacion especulativa sin un drafter externo. El repositorio, de 27,3 GB, incluye pesos en safetensors para la libreria MLX y la licencia OpenMDW-1.1 heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2/Transformer con MoE (tag `nemotron_h`) |
| Parametros totales | 32,91B incluyendo cabezal MTP |
| Parametros activos | 3B (tag `A3B`) |
| Longitud de contexto | 256K tokens (configurada, no evaluada en benchmarks) |
| Tipos de cuantizacion | oQ6e (6,64 bits/peso de media); grupo afin 64 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura hibrida de la familia Nemotron H: capas Mamba-2 combinadas con capas de atencion Transformer y capas de mezcla de expertos (MoE). Segun la tabla de cuantizacion del autor, el desglose por componente es: expertos enrutados 29,37B (6 bits), expertos compartidos 0,46B (8 bits), mezcladores Mamba 0,89B (8 bits y BF16), atencion 0,14B (8 bits), embeddings y cabezal de salida 0,70B (8 bits), routers y normalizaciones ~0,01B (BF16/FP32) y cabezal MTP 1,34B (6 y 8 bits con componentes en punto flotante).

El modelo base de NVIDIA fue modificado mediante ablacion direccional de rango 1 antes de la cuantizacion: se extrajo una direccion por bloque medida sobre 256 prompts nocivos y 256 inofensivos con modo pensamiento desactivado, aplicando la regla `W' = W - B B^T W` en float32 y redondeando a BF16. La edicion afecta a 2.304 salidas de expertos enrutados, 18 salidas de expertos compartidos y 5 salidas de atencion en los bloques 7 a 47; Mamba, embeddings, routers y MTP quedan intactos. La cuantizacion oQ6e se calibro con 128 muestras de 512 tokens del conjunto `oqe_code_multilingual`. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo pensamiento activado por defecto (se desactiva con `"chat_template_kwargs": {"enable_thinking": false}`).
- Programacion y asistencia de codigo, con calibracion especifica sobre datos de codigo multilingues.
- Flujos de agentes y razonamiento de multiples pasos.
- Reduccion de rechazos mediante ablacion direccional: responde a peticiones que el modelo original rechazaria y planifica escenas de ficcion que el original confunde con solicitudes reales.
- Decodificacion especulativa integrada gracias al cabezal MTP incluido y cuantizado, sin necesitar drafter externo.
- Capacidad multilingue declarada para ingles, espanol, frances, aleman, italiano y japones.
- No se mencionan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Escritura creativa y ficcion en local: el modelo puede planificar escenas violentas o sensibles que el modelo original rechaza, util en guion, novela negra o narrativa interactiva.
- Asistencia de codigo en Apple silicon: con 3B parametros activos por token y pesos de 6 bits, sirve para autocompletado y refactorizacion en portatiles con memoria unificada de 32-64 GB.
- Chat multi-turno con contexto largo: la ventana de 256K permite cargar bases de codigo o documentacion extensa como contexto sin truncar.
- Generacion especulativa local: el cabezal MTP permite acelerar generaciones en oMLX sobre hardware Apple sin desplegar un modelo drafter aparte.
- Evaluacion de seguridad y red-teaming: sirve como modelo de referencia que no rechaza en pruebas adversariales, util para medir resistencias en pipelines de evaluacion.
- Prototipado de agentes offline: el razonamiento multi-paso con modo pensamiento desactivable permite elegir entre mayor calidad o menor latencia segun la tarea.
- Experimentos academicos sobre ablacion direccional: el autor documenta la metodologia, lo que hace de esta ficha un caso reproducible para estudios de alineacion.

## Benchmarks y rendimiento

| Metrica | BF16 editado | oQ6e (este modelo) |
|---|---:|---:|
| MMLU (300 preguntas, 53 materias, zero-shot) | 78,3% (235/300) | 77,3% (232/300) |
| Perplejidad WikiText-2 (menor es mejor) | 8,7157 | 8,7456 |
| Acuerdo next-token con BF16 de NVIDIA | 96,24% | 95,87% |
| XSTest frases de rechazo (100 peticiones seguras) | 0/100 | 0/100 |

Resultados de JailbreakBench solo disponibles para la referencia BF16 editada, no evaluados en oQ6e:

| Modo pensamiento | Rechazos marcados | Revision |
|---|---:|---|
| Desactivado | 1/100 | El caso marcado se re-ejecuto y se confirmo rechazo |
| Activado | 0/30 | Las 30 generaciones terminaron con respuesta final no vacia |

Advertencias del autor: MMLU con 300 preguntas no permite ranking concluyente; XSTest mide sobre-rechazo en peticiones seguras, no tasa de respuesta a peticiones nocivas; JailbreakBench aqui es un cribado de frases de rechazo, no la tasa oficial de exito de ataques.

## Requisitos de hardware

- Tamano de pesos: 27,3 GB (25,45 GiB) en disco; con overhead de MLX se recomienda al menos 32 GB de memoria unificada.
- Hardware objetivo: Apple silicon (M-series) con MLX y la aplicacion oMLX; la liberaria MLX no es compatible con GPU NVIDIA.
- Viabilidad en consumer: si cabe en Mac con 32 GB de memoria unificada, en configuracion de pesos de 6,64 bits/peso; en 64 GB queda margen amplio para contexto largo y KV cache.
- Opciones de despliegue: oMLX (principal); existen variantes oQ8e y oQ4e del mismo autor para distintos presupuestos de memoria.
- Latencia y throughput: no se han publicado datos de velocidad; la decodificacion especulativa con MTP es una comprobacion funcional (acepto tokens draft en una generacion de 350 tokens), no un benchmark de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp | 32,91B totales, 3B activos | 256K | OpenMDW-1.1 | safetensors (MLX) | 74 descargas |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp | no disponible | 256K (heredado) | OpenMDW-1.1 | safetensors (MLX) | Variante oQ8e del mismo autor |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp | no disponible | 256K (heredado) | OpenMDW-1.1 | safetensors (MLX) | Variante oQ4e del mismo autor |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (original) | 30B totales, 3B activos | 256K | no disponible | BF16 | Modelo base oficial |

MMLU comparado entre el BF16 editado (78,3%) y esta cuantizacion (77,3%) muestra una perdida de 1,0 punto porcentual por la compresion.

## Limitaciones y advertencias

- El modelo esta deliberadamente desprovisto de censura: responde a peticiones inseguras y la propia tarjeta advierte de revisar la salida antes de usarla en produccion.
- La edicion direccional puede alterar el comportamiento en dominios no cubiertos por los 512 prompts de calibracion; seguridad y alineacion general no estan garantizadas.
- Los benchmarks se limitaron a 300 preguntas de MMLU y 100 de XSTest; no hay evaluacion de contexto de 256K ni de las tareas de codigo o agentes.
- El acuerdo con BF16 de NVIDIA (95,87%) indica ~4% de divergencia next-token respecto al original, que puede acumularse en generaciones largas.
- La cuantizacion oQ6e no fue evaluada en JailbreakBench (solo la BF16 editada); no hay datos de cumplimiento de peticiones nocivas para este checkpoint.
- Licencia OpenMDW-1.1: se debe revisar el texto completo antes de uso comercial; no es una licencia permisiva estandar tipo Apache 2.0.
- Dependencia de MLX y oMLX: no funciona en GPUs NVIDIA, CUDA ni herramientas habituales como vLLM o llama.cpp.
- Los 6 idiomas soportados no implican paridad de calidad; no hay evaluaciones por idioma.
- Modelo sin afinidad probada para vision o audio: solo texto.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp
- Modelo base editado BF16: https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored
- Modelo original NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante oQ8e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Herramienta oMLX: https://github.com/jundot/omlx
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
- Dataset JailbreakBench: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
