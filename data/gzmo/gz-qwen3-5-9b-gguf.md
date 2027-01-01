# gzmo/GZ-Qwen3.5-9B-GGUF

## Resumen

GZ-Qwen3.5-9B-GGUF es una cuantizacion GGUF del modelo Qwen3.5-9B (desarrollado por Qwen) publicada por el usuario gzmo. El paquete combina una receta de cuantizacion mixta con imatrix (tensores sensibles en Q8_0 y capas FFN en Q5_K_M) con una fusion de cuatro adaptadores LoRA especializados mediante el metodo TSV-M con descomposicion QR y blanqueado de Procrustes. El resultado ocupa 7,53 GiB y conserva intacta la cabeza Multi-Token Prediction (tensores `blk.32.*` / `mtp.layers.0.*`), pensada para decodificacion especulativa con llama.cpp.

El modelo resuelve el problema de desplegar un LLM de 9B parametros con calidad cercana a Q8_0 en hardware de gama consumo (16 GiB de VRAM) con un consumo energetico medido mediante NVML. El autor declara 89,53 % de precision combinada en un benchmark propio de cuatro ejes (HumanEval, MBPP, BFCL y GSM8K, n=2140), frente a 89,67 % de Q8_0 completo y 85,46 % de Qwen3.5-9B-Q8_0 sin ajuste.

Es relevante ahora porque demuestra que una fusion de especialistas ortogonales mas una cuantizacion mixta selectiva puede igualar estadisticamente al modelo sin cuantizar mientras reduce el consumo energetico (4,16x en modo interactivo frente a Q8_0 en una RTX 5070 Ti de 16 GiB) y preserva el cabezal MTP, que las herramientas estandar de fusion eliminan silenciosamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 con Multi-Token Prediction (MTP); fusion de adaptadores LoRA sobre el modelo base |
| Parametros totales | No disponible (la model card no declara el recuento; el nombre indica 9B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la evaluacion RULER / NoLiMa se realizo a 16K) |
| Tipos de cuantizacion | GGUF mixta: Q8_0 en tensores sensibles (atencion, SSM, embeddings, head, MTP) y Q5_K_M en FFN; variante MTP-KL-Q5_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una fusion de cuatro LoRA especializados de rango r=16 entrenados sobre la misma base: `w4_sftrpo` (SFT+RPO multidominio), `w4_coding` (RLVR de codigo), `w5_sftrpo` (SFT+RPO dirigido) y `w10_sdpo` (SDPO con trazas de error de `bwrap`). El solapamiento entre vectores singulares por pares es de 0,0117 a 0,0168 en valor absoluto (aproximadamente 98,5 % ortogonales). La fusion se realiza con el metodo TSV-M: descomposicion QR de bajo rango mas blanqueado de Procrustes, aplicada a 248 tensores de adaptador en 21 segundos de CPU con error absoluto maximo de 8,11e-05, copiando los 527 tensores no LoRA (incluidos `mtp.layers.0.*`) sin modificar.

Sobre el modelo fusionado se aplica cuantizacion mixta guiada por imatrix de cuatro ejes, con Q8_0 en tensores sensibles y Q5_K_M en las capas FFN. En produccion conviene saber que la herramienta `merge_and_save_fp32()` de Hugging Face elimina silenciosamente la cabeza MTP; el exportador QR de este modelo la preserva. La model card declara cero solapamiento de 13-gramas contra los conjuntos de evaluacion reservados.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico (GSM8K, MATH-500, AIME) y resolucion de problemas de competicion.
- Generacion y reparacion de codigo (HumanEval, MBPP, LiveCodeBench v5/v6, BigCodeBench-Hard), incluida reparacion en un turno a partir de trazas de error.
- Tool calling y function calling, medido con BFCL (93,5 % de precision, n=400).
- Razonamiento multi-paso compatible con agentes y ejecucion iterativa.
- Decodificacion especulativa mediante la cabeza Multi-Token Prediction intacta (`draft-mtp`).
- Contexto largo de hasta 16K verificado en RULER / NoLiMa (98-99 %).
- Salida en formato GGUF para llama.cpp y endpoints compatibles con la API de OpenAI.

## Casos de uso

- Asistentes de codigo en estacion de trabajo: con 7,53 GiB, el modelo cabe en tarjetas de 16 GiB y soporta repositorios de contexto medio (hasta 16K tokens verificados), ademas de reparar errores de compilacion o sandbox en un turno.
- Agentes de tool calling en produccion: el 93,5 % de precision en BFCL indica que es adecuado para orquestar llamadas a funciones en flujos automatizados donde la fiabilidad de la seleccion de herramienta es critica.
- Inferencia en el borde o en dispositivos con recursos limitados: el paquete fue optimizado para edge AI con telemetria NVML, y el modo interactivo consume aproximadamente 100 J por intento, adecuado para equipos autonomos con presupuesto energetico reducido.
- Servicios batch de evaluacion de codigo: con 8 slots (`-np 8`) se obtienen 30,05 respuestas correctas por kJ y 0,185 s por tarea, util para pipelines de CI/CD que validan soluciones o generan parches.
- Evaluacion de matemáticas de nivel avanzado: el 59,92 % en MATH-500 L4-L5 y el 15 % en AIME permiten usarlo como generador de soluciones candidatas en sistemas de verificacion.
- Despliegue con decodificacion especulativa en llama.cpp: la cabeza MTP conservada habilita aceleracion sin ajustes adicionales en pipelines que ya usan `draft-mtp`.
- Sustitucion de un Q8_0 completo en entornos donde la VRAM es justa: la calidad estadisticamente equivalente (p = 0,461) con 1,58 GiB menos de peso permite liberar memoria para el historial de contexto.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Suite | Resultado | Tamano muestral |
|---|---|---|
| ext-bench (4-Axis Combined) | 89,53 % | n=2140 |
| BFCL Tool-Calling | 93,5 % | n=400 |
| HumanEval solo + 1-turn bwrap repair | 83,54 % | n=164 |
| MATH-500 L4-L5 | 59,92 % (Phase-2 OPD) | n=262 |
| AIME 24/25 | 15,00 % (MTP-KL-Q5_K_M) | n=60 |
| LiveCodeBench v5/v6 | 25,44 % | n=342 |
| BigCodeBench-Hard | 5,41 % | n=148 |
| RULER / NoLiMa 16K | 98,00-99,00 % | n=100 |
| Hard Un-Saturated Gate combinado | 38,71 % (Phase-2 OPD) · 39,47 % (MTP-KL) | n=912 |

Comparacion declarada frente a Q8_0: ext-bench 89,53 % frente a 89,67 % (p = 0,461, sin diferencia significativa) y frente a Qwen3.5-9B-Q8_0 sin ajuste 85,46 % (+4,07 puntos porcentuales, p < 10^-10). El modelo tambien declara 3,29-3,34x menos energia que Dory2.0-4B L=4 en la misma huella de 7,53 GiB.

## Requisitos de hardware

- VRAM estimada: 7,53 GiB de pesos; con KV cache y overhead de llama.cpp, aproximadamente 10-12 GiB para contexto de 16K.
- GPU de referencia declarada: RTX 5070 Ti de 16 GiB (rendimiento 201,4 tok/s en modo interactivo `-np 1`; 999,0 tok/s agregados en dual-GPU con 16 slots).
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4070 Ti, RTX 5070 Ti 16 GB).
- Opciones de despliegue: llama.cpp (formato nativo), servidor OpenAI-compatible (`endpoints_compatible`), y teoricamente vLLM o TGI con soporte GGUF (no verificado por el autor).
- Consumo energetico medido: 99,9-102,6 J por intento en modo interactivo; 35,40 J por intento en batch (`-np 8`); 36,30 J por intento en data-parallel dual-GPU.
- Latencia: 0,51 s por tarea en interactivo; 0,185 s por tarea en batch; 0,1019 s por tarea en dual-GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| GZ-Qwen3.5-9B-GGUF (este) | 9B (no declarado) | 16K verificado | 89,53 % ext-bench; 93,5 % BFCL | Apache 2.0 | GGUF |
| Qwen3.5-9B-Q8_0 (base sin ajuste) | 9B | no disponible | 85,46 % ext-bench | Apache 2.0 | GGUF |
| Qwen3.5-9B-Q8_0 completo | 9B | no disponible | 89,67 % ext-bench | Apache 2.0 | Safetensors / GGUF |
| Dory2.0-4B L=4 | 4B | no disponible | energia 1301 J en el mismo banco | no disponible | no disponible |

El modelo ofrece calidad estadisticamente equivalente al Q8_0 completo con 1,58 GiB menos de peso y una reduccion energetica de 4,16x en modo interactivo frente a Q8_0 bruto. Dory2.0-4B L=4 es mas pequeno pero consume 3,29-3,34x mas energia en el mismo benchmark de 7,53 GiB.

## Limitaciones y advertencias

- Idioma: solo se declara ingles; no hay evaluacion multilingue y el rendimiento en castellano no es fiable.
- Los resultados de benchmarks son autoreportados y no verificados (`verified: false` en el model-index); el conjunto ext-bench es propio y podria no ser comparable con evaluaciones publicas estandar.
- Riesgo de alucinacion propio de un modelo de 9B en tareas de razonamiento complejo: el 15 % en AIME y el 5,41 % en BigCodeBench-Hard indican que no debe usarse sin verificacion en contextos de alta exigencia.
- El autor recomienda el archivo Phase-2 OPD como predeterminado; las variantes MTP-KL-Q5_K_M y Wave-10 tienen diferencias de precision marginales (p = 0,494 frente a la promocion) y conviene fijar el hash del archivo para no cambiar de comportamiento entre despliegues.
- Las metricas energeticas se midieron con NVML en una RTX 5070 Ti; en otras GPU el consumo puede variar.
- Licencia Apache 2.0 (permite uso comercial), pero los modelos base y adaptadores LoRA subyacentes deben respetar tambien sus propias condiciones.
- La documentacion indica que `merge_and_save_fp32()` de Hugging Face elimina la cabeza MTP; no reexportar con esa herramienta si se depende de la decodificacion especulativa.
- No se declara la longitud maxima de contexto soportada mas alla de 16K verificado; no asumir contextos mayores sin probar.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/GZ-Qwen3.5-9B-GGUF
- Blog del autor: https://www.gzmo.at
- Espacio de demostracion: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Selector de VRAM: https://gzmo.at/#foundry
- Ko-fi del autor: https://ko-fi.com/gzmo_ai
- Dataset de telemetria: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
