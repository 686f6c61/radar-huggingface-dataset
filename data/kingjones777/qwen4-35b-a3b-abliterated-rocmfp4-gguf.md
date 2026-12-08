# kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF es una cuantizacion GGUF en 4 bits (formato ROCmFP4) del modelo Qwen4-35B-A3B en su variante "abliterated", es decir, con el alineamiento de seguridad sustancialmente reducido. Lo publica el usuario kingjones777 y deriva del modelo base Qwen/Qwen4-35B-A3B de Alibaba Qwen, del que hereda arquitectura MoE con capacidades de vision y tool calling. El objetivo declarado es ofrecer una build optimizada para maquinas AMD "Strix Halo" (Ryzen AI Max+ 395, gfx1151, 128 GiB de memoria unificada) usando el motor Super ROC 0.22.1.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantizacion inusual que reconstruye el modelo abliterated desde los pesos BF16 oficiales en lugar de recuantizar el GGUF del editor, evitando el doble redondeo a 4 bits; por otro, advierte de que se trata de un modelo sin salvaguardas, pensado para investigacion de seguridad e interpretabilidad, no para despliegue en produccion sin capas de moderacion propias.

El repo ocupa 35,6 GB y acumula 2.655 descargas y 3 likes en el momento de la consulta. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion, tensores SSM, hyper-connections y capa MTP; derivada de Qwen4-35B-A3B |
| Parametros totales | 35B nominales (el campo safetensors del repo indica 146.882.560, dato no coherente con el nombre; se toma el valor nominal del modelo base) |
| Parametros activos | A3B, aproximadamente 3B activos por token (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 (4 bits), con mezcla de tipos; incluye tensores en BF16 y Q8_0; imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y unos 3B activos por token. La model card de esta build menciona explicitamente tensores de atencion (Q/K/V, attn_output), tensores SSM (ssm_out), proyecciones de expertos y shared-expert (ffn_down_exps, ffn_down_shexp), routers, hyper-connection tensors, una tabla de embeddings n-gram y una capa MTP (multi-token prediction) que actua como drafter para decodificacion especulativa. Tambien figura la etiqueta vision, lo que indica soporte multimodal de imagen.

El proceso de construccion no es una recuantizacion del GGUF del editor, sino una reconstruccion: el autor comparo cada tensor del fichero Mix-33G del editor con los pesos BF16 oficiales y determino que la abliteracion consiste en proyectar fuera un subespacio tridimensional del residual stream de 2.048 dimensiones (las mismas tres direcciones en todas las capas). De los 882 tensores del modelo principal, 760 quedan intactos y se toman de los pesos BF16 oficiales, mientras que 122 se reconstruyen a plena precision como W − R Rᵀ W desde el BF16. La proyeccion recuperada concentra el 99,3 % de la energia de diferencia de los tensores de escritura en 8 bits, y dos estimaciones independientes coinciden con un coseno de 0,99998. El modelo reconstruido se cuantizo despues con la receta ROCmFP4 e imatrix del autor. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Capacidades de vision (etiqueta vision en el repo).
- Tool calling y function calling (etiqueta tool-calling).
- Soporte de agentes y razonamiento multi-paso.
- Decodificacion especulativa mediante la capa MTP integrada, con tasas de aceptacion de borradores del 64,9 al 68,4 %.
- Modo "uncensored": reduccion sustancial del alineamiento de seguridad y de la tasa de rechazo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de interpretabilidad: estudiar el mecanismo de rechazo comparando este modelo con el Qwen4 original, ya que la abliteracion se ha caracterizado como una proyeccion exacta de tres direcciones del residual stream.
- Red teaming y evaluacion de robustez: generar respuestas que el modelo alineado rechazaria para probar clasificadores y filtros de moderacion propios antes de desplegarlos.
- Estudio de mecanismos de refusal: analizar como varian las activaciones y la tasa de aceptacion de borradores MTP entre el modelo abliterated y el regular (67,3 % frente a 75,4 % en una peticion concreta).
- Despliegue local en hardware AMD Strix Halo: inferencia en un Ryzen AI Max+ 395 con 128 GiB de memoria unificada usando Super ROC 0.22.1, con 2.808 tok/s de procesamiento de prompt y 91,9 tok/s de generacion medidos.
- Experimentacion con cuantizacion FP4 en ROCm: banco de pruebas para comparar recetas de cuantizacion (imatrix, mezcla de tipos) sobre silicio gfx1151.
- Generacion de codigo y automatizacion con tool calling en entornos controlados de investigacion, aprovechando la capa MTP para reducir latencia.
- Analisis de documentos con vision en pipelines internos, siempre con moderacion adicional por la ausencia de salvaguardas.

## Benchmarks y rendimiento

Las cifras publicadas son medidas de rendimiento de inferencia, no de calidad en benchmarks academicos. Se tomaron el 2026-12-05 en un Ryzen AI Max+ 395 (gfx1151, 128 GiB), sobre un prompt de 3.231 tokens, temperatura 0 y cache fria (media de 2 rondas).

| Configuracion | Procesamiento de prompt (tok/s) | Generacion (tok/s) |
|---|---:|---:|
| Este fichero + overlay, Super ROC 0.22.1, drafter MTP | 2.808 | 91,9 |
| Mix-33G del editor, llama.cpp 1579b02 Vulkan, MTP integrado, 2 tokens de borrador | 931 | 72,2 |
| Mix-33G del editor, llama.cpp 1579b02 ROCm, MTP integrado, 2 tokens de borrador | 1.122 | 68,3 |
| Valores del editor recodificados para Super ROC, Super ROC 0.22.1, drafter MTP | 2.151 | 87,3 |
| Qwen4 ROCmFP4 regular (no abliterated) + overlay, Super ROC 0.22.1, drafter MTP | 2.822 | 98,6 |

En nueve prompts adicionales (256 tokens generados, temperatura 0, ficheros alternados) este fichero promedia 90,6 y 90,9 tok/s frente a 89,0 y 89,3 tok/s del fichero regular, con aceptacion de borradores del 67,4 % y 67,0 %. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repo pesa 35,6 GB; en un sistema con memoria unificada de 128 GiB como el Ryzen AI Max+ 395 cabe holgadamente.
- GPU objetivo: AMD Ryzen AI Max+ 395 con iGPU gfx1151 (arquitectura Strix Halo). El autor lo ha medido exclusivamente en ese hardware.
- GPU de consumo: no hay datos de ejecucion en RTX 4090 u otras GPU consumer; el formato ROCmFP4 esta pensado para ROCm sobre AMD.
- Motor de despliegue: Super ROC 0.22.1 (repositorio del autor), con soporte de la capa MTP como drafter. Tambien se menciona llama.cpp (versiones Vulkan y ROCm) para el fichero del editor.
- Throughput medido: 2.808 tok/s de prefill y 91,9 tok/s de generacion con drafter MTP; sin drafter el autor indica que ambos ficheros rinden igual, aunque no publica la cifra.
- No se dispone de estimaciones de latencia para otras GPU ni para despliegues multi-usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-abliterated ROCmFP4) | 35B totales, ~3B activos | no disponible | GGUF ROCmFP4 | Apache 2.0 | Sin alineamiento de seguridad; optimizado para gfx1151 |
| Qwen4-35B-A3B (base oficial) | 35B totales, ~3B activos | no disponible | BF16 y otros | Apache 2.0 | Modelo alineado de referencia |
| Qwen4-35B-A3B ROCmFP4 regular (mismo autor) | 35B totales, ~3B activos | no disponible | GGUF ROCmFP4 | Apache 2.0 | Misma receta sin abliterar; 98,6 tok/s de generacion medidos |
| Mix-33G abliterated del editor (orcarouter) | 35B totales, ~3B activos | no disponible | GGUF mixto | Apache 2.0 | Fichero de origen; 68,3-72,2 tok/s de generacion en llama.cpp |

No se dispone de datos de benchmarks de calidad que permitan comparar rendimiento cognitivo entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated: el alineamiento de seguridad esta sustancialmente reducido y cumplira muchas peticiones daninas, poco eticas, ofensivas o ilegales que el original rechazaria.
- Uso previsto exclusivamente de investigacion (interpretabilidad, seguridad de IA, red teaming, evaluacion de robustez); requiere capas propias de moderacion y prevencion de abuso antes de cualquier despliegue.
- El comportamiento de rechazo no se ha medido en este fichero concreto; las cifras del editor corresponden a su modelo a plena precision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.
- El rendimiento medido corresponde a un unico equipo (Ryzen AI Max+ 395, gfx1151) y a un motor concreto (Super ROC 0.22.1); no es extrapolable a otras GPU o backends.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina toda responsabilidad por el uso y exige cumplimiento de la ley aplicable.
- El campo de parametros del repo safetensors (146.882.560) no es coherente con el tamano nominal de 35B; conviene tratar ese dato con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-abliterated-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF abliterated del editor: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Motor Super ROC: https://github.com/kingjones30/superroc
