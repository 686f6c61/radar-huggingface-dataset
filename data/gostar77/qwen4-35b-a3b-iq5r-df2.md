# gostar77/qwen4-35b-a3b-iq5r-df2

## Resumen

Qwen4-35B-A3B IQ5R + DFlash2 es una cuantizacion del modelo Qwen4-35B-A3B de Qwen (Alibaba), empaquetada en formato `.rad` para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. La publica el usuario gostar77 y combina tres piezas: los expertos enrutados del MoE original cuantizados a ~5 bits mediante GPTQ con codigos trellis (TCQ-16), el drafter de decodificacion especulativa DFlash2 de RadixArk fusionado en el mismo fichero, y la tabla PLE de n-gramas conservada en BF16 completo. El resultado es un unico fichero de 63,31 GiB que ocupa 25,2 GiB en las GPUs y lee el resto desde RAM del host.

El modelo base es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, con atencion hibrida que incluye GatedDeltaNet, hyper-connections y una tabla PLE (probablemente positional learned embeddings o n-gram lookup) de gran tamano. Soporta entrada imagen-texto y una ventana de contexto de 262.144 tokens, con entrenamiento hasta 1M. La relevancia de esta ficha es doble: por un lado documenta una cuantizacion agresiva (5 bits) con evaluacion KL rigurosa frente a BF16; por otro, es un ejemplo de despliegue optimizado para hardware AMD consumer y profesional, un nicho poco cubierto por las herramientas habituales (llama.cpp, vLLM).

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita uso comercial. El autor reporta que esta cuantizacion queda mas cerca de BF16 que la variante IQ8R en KL media y p99, y empatada en top-1, con la salvedad de que el modelo es inusualmente sensible a cualquier cambio numerico, incluido el simple uso de KV cache en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (GatedDeltaNet + atencion), hyper-connections, tabla PLE de n-gramas, vision tower |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | Expertos enrutados a 5 bits (TCQ-16, codebook `mad`, FWHT-128, GPTQ); trunk en int8 rotado (FWHT-128); drafter int8 RTN; router, normas, gates GDN, embeddings, tabla PLE y vision tower en BF16 |
| Idiomas soportados | No disponible (la evaluacion incluye Wikipedia en 15 idiomas, pero no se declara lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (motor radiance), un unico fichero de 63,31 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo capacidad. Incorpora atencion hibrida con capas GatedDeltaNet (un mecanismo de estado recurrente lineal) combinadas con atencion clasica, hyper-connections para el flujo residual, un router de expertos y una tabla PLE de n-gramas de gran tamano. El pipeline es image-text-to-text, por lo que incluye un vision tower para procesar imagenes junto al texto.

Sobre el entrenamiento del modelo base no se aporta informacion en la model card (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se detalla es el proceso de cuantizacion: los expertos enrutados se comprimen a 5 bits mediante GPTQ calibrado contra Hessians por experto, usando codigos trellis TCQ-16 con codebook `mad`, transformada FWHT-128 y escalas de fila en f32; el trunk (atencion, GatedDeltaNet, experto compartido y lm_head) se guarda como int8 rotado con GPTQ donde hay Hessian y RTN con busqueda de escala en el resto; el drafter DFlash2 se integra como int8 RTN con `block_size=8` (7 tokens por pasada) para decodificacion especulativa. La tabla PLE se mantiene en BF16 completo (38,15 GiB) y se lee desde RAM del host, lo que permite que solo 25,2 GiB residan en las GPUs. No se usa FP8 en ningun punto del fichero.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (262.144+ tokens).
- Razonamiento multi-paso y modo de pensamiento (la evaluacion incluye fuentes como openthoughts y opencodereasoning).
- Generacion de codigo y razonamiento sobre codigo (fuentes magicoder, opencodereasoning, swe-agent).
- Matematicas y razonamiento matematico (fuente openr1-math).
- Vision: pipeline image-text-to-text con vision tower en BF16, por lo que acepta imagenes como entrada.
- Tool calling y function calling (fuente tool-calls en la evaluacion).
- Capacidades de agente y razonamiento multi-paso orientado a tareas de ingenieria (fuente swe-agent).
- Decodificacion especulativa integrada mediante el drafter DFlash2 (7 tokens por pasada), que acelera la generacion.
- Capacidades multilingues: la evaluacion cubre Wikipedia en 15 idiomas, aunque no se declara una lista oficial de idiomas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144+ tokens de ventana, manteniendo el hilo de la conversacion y el historial de cliente sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests, con la ventaja de que solo 3B parametros estan activos por token.
- Agentes de ingenieria de software: la evaluacion incluye la fuente swe-agent, por lo que esta pensado para tareas de edicion de repositorio y razonamiento multi-paso sobre codigo.
- Razonamiento matematico asistido: util para resolver problemas paso a paso y verificar derivaciones, con el modo de pensamiento activable.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios junto al texto.
- Despliegue en hardware AMD: es una de las pocas opciones de un MoE de 35B cuantizado a 5 bits lista para ROCm y RDNA4, adecuada para equipos con GPUs AMD consumer o profesionales.
- Servicio de inferencia con decodificacion especulativa: el drafter DFlash2 integrado permite reducir latencia en generacion autoregresiva sin necesidad de un segundo modelo separado.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Lo que si publica es una evaluacion de calidad de cuantizacion mediante divergencia KL frente al modelo BF16, sobre 223 documentos retenidos y 651.762 posiciones puntuadas:

| Run | Mean KL | Median KL | p99 | p99.9 | Top-1 agree | Stable-position mean KL | PPL vs BF16 |
|---|---|---|---|---|---|---|---|
| IQ6R (67,2 GiB) | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 0,01386 | 1,000x |
| IQ5R (esta ficha, 63,3 GiB) | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 0,01495 | 1,002x |
| IQ8R (54,2 GiB, FP8 HC + E4M3 PLE) | 0,1689 | 0,00448 | 3,52 | 12,21 | 90,77 % | 0,01443 | 0,986x |
| Control: BF16 + KV int8 | 0,1366 | 0,00309 | 2,89 | 11,01 | 91,95 % | 0,00146 | - |
| Control: BF16, prefill batch 4096 | 0,0023 | 0,00000 | 0,05 | 0,38 | 99,63 % | 0,00031 | - |
| Control: BF16 rerun | 0,0000 | 0 | 0 | 0 | 100 % | 0 | - |

El autor advierte que la KL media esta dominada por el efecto cascada: un cambio pequeno al inicio de una respuesta desplaza mucho los tokens posteriores. La columna de posiciones estables (61 % de las posiciones que el control int8-KV mueve menos de 0,01) es la mas limpia para comparar cuantizaciones. En esa columna, IQ5R (0,01495) queda ligeramente por debajo de IQ6R (0,01386) y por encima de IQ8R (0,01443). Por fuente, los peores resultados se dan en swe-agent (mean KL 0,6160) y tool-calls (0,2479), y los mejores en openr1-math (0,0181) y openthoughts (0,0157).

## Requisitos de hardware

- VRAM en GPU: 25,2 GiB para esta cuantizacion IQ5R (frente a 35,1 GiB de la IQ8R), ya que la tabla PLE de 38,15 GiB se lee desde RAM del host.
- RAM del host: se necesita espacio suficiente para la tabla PLE completa en BF16 (38,15 GiB) mas el resto del fichero; el fichero total es de 63,31 GiB.
- GPU recomendadas: GPUs AMD RDNA4 con ROCm (el motor radiance esta construido para AMD RDNA4 / ROCm). No se indica soporte para NVIDIA ni para otras arquitecturas.
- GPU consumer: el requisito de 25,2 GiB en GPU queda por encima de GPUs consumer de 24 GiB; encaja en GPUs AMD de gama alta con 32 GiB o mas, o en configuraciones multi-GPU.
- Opciones de despliegue: motor radiance (version 2.5.0 para construccion, 2.6.0 para medicion). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 (7 tokens por pasada) deberia reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta ficha (IQ5R + DFlash2) | 35B totales, 3B activos | 262.144+ | `.rad`, AMD RDNA4 / ROCm | Apache 2.0 | Repo de 68 GiB, 0 descargas |
| gostar77/qwen4-35b-a3b-iq6r-df2 | 35B totales, 3B activos | 262.144+ | `.rad`, AMD RDNA4 / ROCm | Apache 2.0 | 67,2 GiB, mas cercano a BF16 |
| StillDeadcode/qwen4-35b-a3b-iq8r-rtn | 35B totales, 3B activos | 262.144+ | `.rad`, AMD RDNA4 / ROCm | Apache 2.0 | 54,2 GiB, FP8 HC + E4M3 PLE |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales, 3B activos | 262.144+ (hasta 1M) | safetensors, cualquier hardware | Apache 2.0 | Modelo original de Qwen |

Las tres cuantizaciones comparten arquitectura y contexto; difieren en tamano, precision y calidad KL. IQ5R ocupa 63,3 GiB, IQ6R 67,2 GiB e IQ8R 54,2 GiB, pero IQ5R pone menos peso en GPU (25,2 GiB) que IQ8R (35,1 GiB) porque conserva la tabla PLE en BF16 en RAM del host. En calidad, IQ6R es la mas cercana a BF16, seguida de IQ5R e IQ8R segun la KL media.

## Limitaciones y advertencias

- Exclusivo de hardware AMD RDNA4 con ROCm y del motor radiance; no hay soporte documentado para NVIDIA, CUDA ni para las herramientas de inferencia habituales.
- El modelo base es inusualmente sensible a cambios numericos: incluso mantener pesos BF16 y usar KV cache en int8 produce una KL media de 0,1366, cerca de la de las cuantizaciones (0,157-0,169).
- La KL media esta dominada por efectos cascada; para comparar cuantizaciones conviene mirar la columna de posiciones estables, no solo la media.
- El rendimiento en tareas de agente y tool calling es el mas degradado por la cuantizacion (mean KL 0,6160 en swe-agent y 0,2479 en tool-calls), por lo que conviene validar estos casos antes de produccion.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo de lenguaje, persiste el riesgo habitual, y la cuantizacion puede amplificarlo en contextos largos.
- No se declara una lista oficial de idiomas soportados; la evaluacion multilingue se limita a Wikipedia en 15 idiomas.
- El fichero requiere leer 38,15 GiB desde RAM del host, lo que anade latencia y exige memoria del sistema abundante.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de la cuantizacion en dominios no evaluados.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantizacion IQ6R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-df2
- Cuantizacion IQ8R de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
