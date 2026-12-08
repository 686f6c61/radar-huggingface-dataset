# LuoHuaZC/Dark-Craving-26B-A4B-rad

## Resumen

Dark-Craving-26B-A4B-rad es un contenedor de inferencia en formato `.rad` para el motor radiance (orientado a GPUs AMD RDNA4 con ROCm). Empaqueta el modelo Dark-Craving-26B-A4B, un merge publicado por ReadyArt que parte de Gemma 4 26B-A4B-it de Google, junto con el drafter de decodificacion especulativa DFlash de z-lab, en un unico fichero de 33,94 GiB con cuantizacion selectiva FP8 E4M3.

El modelo subyacente es un transformer con arquitectura MoE (26B parametros totales, 4B activos, segun la nomenclatura A4B) con una longitud de contexto entrenada de 262.144 tokens. La innovacion principal del contenedor es la integracion del drafter DFlash, que emplea difusion por bloques para proponer 15 tokens por paso, verificados posteriormente por el modelo principal.

Es relevante para desarrolladores que trabajen sobre hardware AMD RDNA4 (por ejemplo, Radeon AI PRO R9700) y necesiten servir un modelo de contexto largo con decodificacion especulativa y API compatible con OpenAI. El autor reporta velocidades de decodificacion de referencia de 159,0 tok/s en prosa y 249,3 tok/s en codigo con ventana adaptativa sobre dos R9700, aunque esas cifras corresponden al contenedor base gemma4-26b-a4b-dflash-fp8 y no a este merge concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Gemma 4 26B-A4B) con drafter DFlash de difusion por bloques |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | 262.144 tokens (longitud entrenada del checkpoint) |
| Tipos de cuantizacion | FP8 E4M3 por bloque 128x128 con escalas bf16 en expertos enrutados (gate_up) y en el drafter; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE): 26B parametros totales con 4B activos por token. La model card no detalla el proceso de entrenamiento del checkpoint original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. El checkpoint Dark-Craving-26B-A4B es a su vez un merge publicado por ReadyArt sobre Gemma 4 26B-A4B-it de Google; la model card no especifica la receta de merge.

La innovacion tecnica del contenedor es doble. Por un lado, la cuantizacion selectiva: solo las proyecciones gate_up de los expertos enrutados y todas las capas lineales del drafter se cuantizan a FP8 E4M3 por bloques de 128x128 con escalas bf16; las proyecciones down de los expertos, la atencion, el MLP denso, el router, las normas y el embedding atado permanecen en bf16 tal como los distribuye el checkpoint. Por otro lado, el drafter DFlash aplica difusion por bloques: denoisa un bloque completo (un token ancla mas 15 tokens mascara) en una sola pasada, con una ventana especulativa fija de 15 tokens (o desactivada), y el modelo principal verifica cada token emitido.

## Capacidades

- Generacion de texto y razonamiento en el decodificador de texto del checkpoint (la torre de vision no esta incluida en el fichero).
- Tool calling y salida estructurada a traves del servidor radiance, que expone la API de OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Decodificacion especulativa con drafter DFlash, con ventana fija de 15 tokens o modo adaptativo (`--draft-window adaptive`).
- Contexto largo de hasta 262.144 tokens (longitud entrenada), configurable en el servidor con `--max-model-len`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la model card.

## Casos de uso

- Servicio de chat compatible con OpenAI sobre GPUs AMD RDNA4: el contenedor se sirve con `radiance --model ... --tp 2` y expone los endpoints estandar, lo que permite sustituir backends CUDA por hardware ROCm sin reescribir el cliente.
- Procesamiento de documentos largos: con 262.144 tokens de contexto entrenado, el modelo puede ingerir contratos, informes o bases de codigo extensas en una sola pasada sin trocear.
- Generacion de codigo asistida con baja latencia: el autor reporta 249,3 tok/s en codigo con ventana adaptativa en el contenedor base sobre dos R9700, lo que lo hace adecuado para autocompletado o generacion interactiva en IDE.
- Agentes con tool calling: la salida estructurada y el soporte de function calling del servidor permiten integrar el modelo en orquestadores de agentes que necesiten invocar APIs externas.
- Despliegue en infraestructura AMD de doble GPU: el contenedor esta pensado para tensor parallelism (`--tp 2`) sobre dos tarjetas profesionales RDNA4, un escenario tipico en estaciones de trabajo con ROCm.
- Investigacion sobre decodificacion especulativa con difusion por bloques: el contenedor permite experimentar con ventanas de borrador fijas o adaptativas y medir tasas de aceptacion frente a decodificacion autoregresiva clasica.
- Prototipado de asistentes de contexto largo en entornos con restricciones de memoria: la cuantizacion FP8 selectiva reduce el peso del fichero a 33,94 GiB frente a un checkpoint bf16 completo, manteniendo en bf16 las capas mas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de rendimiento reportada es la velocidad de decodificacion del contenedor base gemma4-26b-a4b-dflash-fp8, no de este merge:

| Metrica | Ventana fija (15 tokens) | Ventana adaptativa |
|---|---|---|
| Prosa (tok/s) | 113,7 | 159,0 |
| Codigo (tok/s) | 216,7 | 249,3 |

Condiciones: una secuencia, dos Radeon AI PRO R9700. El autor indica que la velocidad de este contenedor "se espera que siga" a la del contenedor base, sin medicion propia publicada.

## Requisitos de hardware

- VRAM estimada: el fichero pesa 33,94 GiB; con cache KV en FP8 y contexto de 65.536 tokens (configuracion de ejemplo) se necesita margen adicional sobre ese peso base. No se especifica una cifra exacta de VRAM total en la model card.
- GPU recomendadas: AMD RDNA4 con ROCm, en particular Radeon AI PRO R9700 en configuracion de dos tarjetas con `--tp 2`.
- Cabe en GPU consumer: no disponible; el contenedor esta orientado a GPUs profesionales AMD RDNA4 y el motor radiance no soporta CUDA segun la informacion proporcionada.
- Opciones de despliegue: exclusivamente el motor radiance (version 1.5.0 a 1.17.0), con imagen Docker `stilldeadcode/radiance`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; cifras de referencia del contenedor base, no de este merge.
- Parametros de servidor de ejemplo: `--tp 2 --max-model-len 65536 --kv-cache-dtype fp8 --max-num-seqs 8 --max-num-batched-tokens 2048 --draft-window adaptive`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Dark-Craving-26B-A4B-rad (este) | 26B totales / 4B activos | 262.144 | `.rad` | Apache 2.0 | radiance (AMD ROCm) |
| ReadyArt/Dark-Craving-26B-A4B | 26B totales / 4B activos | no disponible | safetensors (checkpoint) | no disponible | generico |
| z-lab/gemma-4-26B-A4B-it-DFlash | drafter (tamano no disponible) | no disponible | no disponible | no disponible | como drafter |
| gemma4-26b-a4b-dflash-fp8 (contenedor base) | 26B totales / 4B activos | 262.144 | `.rad` | no disponible | radiance (AMD ROCm) |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Exclusivo de AMD RDNA4 con ROCm y del motor radiance: no es portable a CUDA, vLLM, llama.cpp ni Ollama sin conversion previa.
- Solo texto: la torre de vision del checkpoint original no esta incluida en el fichero.
- El drafter DFlash solo propone tokens; la calidad final depende de la verificacion del modelo principal, pero una tasa de aceptacion baja degrada el throughput.
- La ventana especulativa es fija en 15 tokens o desactivada; no admite valores intermedios segun la model card.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion ni cobertura idiomatica para este merge concreto.
- El modelo base es un merge de terceros (ReadyArt) sobre Gemma 4; la model card no detalla la receta de merge ni los datos de entrenamiento originales.
- Licencia Apache 2.0 declarada en el repo, pero conviene verificar las condiciones de la licencia del checkpoint Gemma 4 subyacente antes de uso comercial.
- El autor advierte que las cifras de velocidad son expectativas basadas en el contenedor base, no mediciones de este fichero.
- Repositorio con 40 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/LuoHuaZC/Dark-Craving-26B-A4B-rad
- Modelo base (merge): https://huggingface.co/ReadyArt/Dark-Craving-26B-A4B
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Gemma 4 26B-A4B-it: https://huggingface.co/google/gemma-4-26B-A4B-it
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Contenedor base de referencia: https://huggingface.co/your-namespace/gemma4-26b-a4b-dflash-fp8 (enlace tal como aparece en la model card; la ruta `your-namespace` parece un marcador de posicion sin resolver)
