# ddolyniuk/Qwen4-35B-A3B-Compact-Uncensored-Strata

## Resumen

Qwen4-35B-A3B-Compact-Uncensored-Strata es un derivado finetuneado del checkpoint `strata-engine/Qwen4-35B-A3B-Strata`, que a su vez desciende del modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario ddolyniuk y aplica una tecnica de "abliteracion" en espacio de pesos (weight-space refusal orthogonalization) sobre la variante compacta `q4_lite` del contenedor Strata v1.2. El objetivo declarado es reducir los comportamientos por defecto de rechazo del modelo base sin anadir nueva alineacion de seguridad.

El modelo conserva la arquitectura Mixture-of-Experts (MoE) del Qwen4-35B-A3B original, con 10.240 expertos enrutados que permanecen byte a byte identicos al checkpoint upstream. La intervencion se limita a 49 tensores del tronco (`S8_K`) que escriben en el flujo residual: 7 proyecciones de salida de atencion completa con compuertas, 18 proyecciones de salida de DeltaNet y 24 proyecciones down de expertos compartidos, sumando 234,88 M de parametros modificados.

Es relevante porque ilustra una tecnica emergente de edicion de pesos declarativa (WISP, Weight Space Programming) aplicada directamente sobre un formato de contenedor cuantizado propietario (Strata), sin reentrenamiento por gradientes ni recuantizacion completa. El repositorio ocupa 11,5 GB y el fichero de pesos principal pesa 10,70 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa con compuertas y capas Gated DeltaNet (hibrida) |
| Parametros totales | 35B (nominal, segun nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | A3B (aproximadamente 3B activos, segun nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (valor de `--max-ctx` en el ejemplo de ejecucion; maximo nativo no disponible) |
| Tipos de cuantizacion | Contenedor Strata `q4_lite` (tronco `S8_K`, 8 bits con rotacion FWHT-128); tabla PLE en Q8_0 o Q4 GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (Strata v1.2, cabecera de 16 KiB); PLE en `.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 10.240 expertos enrutados y un diseno hibrido que combina capas de atencion completa con compuertas (Gated Full Attention) y capas Gated DeltaNet, un mecanismo de atencion lineal recurrente. Los tensores del tronco se almacenan en formato `S8_K`, que guarda los pesos como W · H₁₂₈ (rotacion FWHT-128 sobre el eje de entrada/columna) en 8 bits.

El finetune no es un entrenamiento por gradientes. Se aplico la tecnica WISP (Weight Space Programming): primero se extrajo una direccion unitaria de rechazo frente a cumplimiento (dim = 2048) en la base del flujo residual mediante `fwht128(lm_head.weight)`; despues se ortogonalizo esa direccion en 49 tensores `S8_K` que escriben en el residual, con `ablate_strength = 0.85` y `axis = out`. Como los pesos `S_K` almacenan W · H₁₂₈, la multiplicacion por la izquierda en el eje de salida conmuta exactamente con la rotacion FWHT-128, lo que permite editar los pesos en el dominio rotado sin deshacer la transformacion. El delta de Frobenius relativo queda entre el 1,65 % y el 2,50 %, la SQNR de recuantizacion entre 45,43 y 46,08 dB, y el coseno de supervivencia de la edicion entre 0,9530 y 0,9781. El contenedor mantiene la alineacion de 16 KiB y un delta de tamano de 0 B.

## Capacidades

- Generacion de texto y razonamiento multi-turno heredados del modelo base Qwen4-35B-A3B.
- Capacidades MoE con 10.240 expertos enrutados y expertos compartidos, con activacion dispersa de aproximadamente 3B parametros.
- Atencion hibrida: capas de atencion completa con compuertas combinadas con capas Gated DeltaNet para procesamiento de secuencias largas.
- Comportamiento de rechazo reducido por ortogonalizacion de la direccion de rechazo en el flujo residual (abliteracion).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como la ortogonalizacion de una direccion de rechazo en el espacio de pesos afecta al comportamiento del modelo, con telemetria tensor a tensor incluida en el fichero `wisp-card.json`.
- Experimentacion con edicion de pesos declarativa: el script `qwen4_35b_strata_abliterate.wisp` (1,2 KiB) sirve como ejemplo reproducible de parcheo WISP sobre un contenedor Strata cuantizado.
- Despliegue en entornos de investigacion con el runtime `strata-q4-lite`: el fichero es un reemplazo directo del checkpoint `Qwen4-35B-A3B-Compact.strata`, con contexto de 32.768 tokens y KV cache en int8.
- Generacion de texto en dominios donde los rechazos por defecto resultan un obstaculo (por ejemplo, ficcion, redaccion creativa o analisis de contenido sensible), siempre con salvaguardas a nivel de aplicacion.
- Pruebas comparativas de comportamiento entre el modelo abliterado y el upstream, manteniendo identicos los 10.240 expertos enrutados y 845 tensores del tronco.
- Evaluacion de tecnicas de cuantizacion en 8 bits con rotacion FWHT: la SQNR reportada (45-46 dB) permite medir la fidelidad de la recuantizacion tras la edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 10,70 GiB; con overhead del runtime, tabla PLE y KV cache en int8 para 32.768 tokens, se estima un consumo superior a los 12-14 GiB, aunque no se dispone de cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: el tamano del fichero (10,70 GiB) sugiere que podria caber en GPUs con 16 GB o mas de VRAM, pero no se confirma en la documentacion.
- Opciones de despliegue: exclusivamente el runtime `strata-q4-lite` del proyecto Strata; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requiere ademas la tabla PLE emparejada (`Qwen4-35B-A3B-PLE-Q8_0.gguf` o `Qwen4-35B-A3B-PLE-Q4.gguf`) y los ficheros de tokenizer del repositorio `strata-engine/Qwen4-35B-A3B-Strata`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Compact-Uncensored-Strata (este) | 35B totales / ~3B activos | 32.768 (runtime) | `.strata` q4_lite | Apache 2.0 | Publicado, 0 descargas |
| strata-engine/Qwen4-35B-A3B-Strata (upstream) | 35B totales / ~3B activos | no disponible | `.strata` | Apache 2.0 | Base del finetune |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Modelo base de la cadena |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ortogonalizacion de rechazo reduce los comportamientos de rechazo por defecto pero no anade nueva alineacion de seguridad; es necesario aplicar salvaguardas a nivel de aplicacion en produccion.
- El modelo puede generar contenido sensible o inapropiado con mayor facilidad que el base; no es adecuado para despliegues sin moderacion externa.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente al modelo base.
- Idiomas soportados no documentados; se desconoce la cobertura multilingue efectiva.
- El formato `.strata` es propietario y solo se ejecuta con el runtime `strata-q4-lite`, lo que limita la portabilidad frente a GGUF, safetensors o formatos estandar.
- Requiere ficheros auxiliares (tabla PLE y tokenizer) del repositorio upstream para funcionar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la edicion.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; no hay validacion externa de su comportamiento.
- La edicion afecta a 234,88 M de parametros; aunque el delta de Frobenius es bajo (1,65-2,50 %), podria degradar capacidades no medidas en los benchmarks.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ddolyniuk/Qwen4-35B-A3B-Compact-Uncensored-Strata
- Modelo upstream Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
