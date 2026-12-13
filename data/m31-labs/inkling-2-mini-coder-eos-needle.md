# M31-Labs/Inkling-2-Mini-Coder-Eos-Needle

## Resumen

Inkling-2-Mini-Coder-Eos-Needle es un adaptador LoRA de codigo publicado por M31-Labs sobre el modelo base thinkingmachines/Inkling-2-Mini-Base (revision b733a3f3232b24bf3f8015d80ca16705d972d40a). Se distribuye en un formato propietario de adaptadores denominado `.eosn` v3, con ABI `looped-moe-lora-v1`, y esta pensado para inyectar capacidades de generacion de codigo en un modelo MoE con arquitectura "looped" (repeticion de bloques) sin necesidad de reentrenar los pesos completos. El adaptador se entrena y ejecuta con el runtime Eos, escrito en Go, sobre kernels CUDA propios.

El objetivo declarado es el despliegue en GPUs de consumo o de borde con menos de 15 GiB de VRAM, combinando expertos empaquetados en formato TQ3 (aproximadamente 8,72 GiB) con pesos densos en Q4. Los artefactos son muy pequenos (8,86 MB en bf16 y 5,62 MB en q4), lo que confirma que se trata exclusivamente de los pesos del adaptador, no del modelo completo: el modelo base debe descargarse y prepararse por separado mediante el comando `eos moe prepare`.

La relevancia de esta publicacion es acotada pero concreta: demuestra un flujo de entrenamiento LoRA en Go puro sobre kernels CUDA personalizados, con evaluacion verificada en Tesla T4 y L4, y una mejora medible en tareas de codigo (pass@1 ejecutable de 0,2500 a 0,3333 en T4 sobre 24 problemas). No es un modelo independiente ni un checkpoint completo, sino un complemento del ecosistema Eos aplicado a un modelo base de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base MoE con bloques repetidos (looped-MoE); ABI `looped-moe-lora-v1` |
| Parametros totales | no disponible (el adaptador tiene 19 proyecciones con rank 16; el modelo base no reporta cifras en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y q4 para el adaptador; TQ3 para expertos del modelo base y Q4 para pesos densos |
| Idiomas soportados | no disponible (la model card menciona fluidez general en ingles preservada) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.eosn` v3 (formato propietario del runtime Eos); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base descrito como "looped-MoE", es decir, un transformer con mezcla de expertos en el que determinados bloques se reutilizan en varias pasadas. Los modulos objetivo del LoRA son `attn_out`, `mlp_parallel` y `router` en las capas 18 a 23, ademas de la cabeza de vocabulario (`vocab_head`), sumando 19 proyecciones con rango 16 y alpha 32. Esta seleccion concentra la adaptacion en las capas profundas y en el router de expertos, lo que permite modificar el comportamiento de enrutamiento y la proyeccion de salida sin tocar el resto de la red.

El entrenamiento se realizo en Go puro con kernels CUDA del runtime Eos sobre una NVIDIA L4, en 32 pasos divididos en 18 pasos iniciales, reanudacion desde un checkpoint `.eosckpt` y 14 pasos finales sobre 1.600 muestras de codigo no solapadas. La perdida de evaluacion en el conjunto reservado descendio de 0,50060 a 0,46437 y finalmente a 0,43112. No se documenta el volumen total de tokens, la composicion del dataset ni el uso de RLHF o DPO; la informacion disponible solo indica que el dataset es de codigo y que se preservo la fluidez en ingles general.

## Capacidades

- Generacion y completado de codigo, con verificacion explicita de completados idiomaticos en Go a traves de un endpoint compatible con la API de OpenAI.
- Mejora de la validez sintactica del codigo generado: la tasa AST valida pasa de 0,0625 a 0,1250 sobre 16 muestras.
- Mejora en patrones quirurgicos de edicion de codigo: de 0,8125 a 0,8750 en T4 y de 0,7500 a 0,8750 en L4.
- Mejora en compilacion ejecutable y `pass@1` sobre 24 problemas: de 0,2500 a 0,3750 en compilacion y de 0,2500 a 0,3333 en `pass@1` (T4).
- Soporte de decodificacion especulativa mediante el flag `--speculative auto` del runtime Eos (19 tokens aceptados de 59 propuestos en la prueba registrada).
- Servido como endpoint compatible con OpenAI (`/v1/models` y `/v1/chat/completions`).
- Conservacion de la fluidez general en ingles, con tasas de 17,66-18,35 tok/s en BF16 y 17,42-18,05 tok/s en Q4.
- No se documenta soporte de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado de codigo en IDE sobre hardware modesto: el adaptador Q4 ocupa 10.595 MiB de los 15.360 MiB de una Tesla T4, dejando unos 4,65 GiB de margen para el resto del stack, lo que permite ejecutar un servidor de completado local en una GPU de gama de entrada de centro de datos.
- Asistente de refactorizacion acotada: la mejora en "patrones quirurgicos" (0,8750 frente a 0,8125 del base) sugiere utilidad en tareas de edicion puntual de funciones existentes, donde el modelo debe modificar fragmentos sin reescribir el archivo completo.
- Generacion de codigo Go en pipelines internos: la evaluacion se realizo con un arnes que incluye `go1.22.2`, y el endpoint verificado produce completados idiomaticos en Go, por lo que encaja en flujos de CI que necesiten proponer parches o stubs compilables.
- Prototipado en estaciones de trabajo con una sola GPU: al requerir menos de 15 GiB, cabe en tarjetas como L4 (22,5 GiB) o T4, y potencialmente en GPUs de consumo con 16 GiB o mas, aunque no se documentan pruebas en estas ultimas.
- Servicio de bajo throughput para equipos pequenos: con 15,88 tok/s en decodificacion Q4 sobre T4, es adecuado para uso interactivo individual o por unos pocos usuarios concurrentes, no para serving de alta concurrencia.
- Evaluacion e investigacion de adaptadores LoRA en formato `.eosn`: sirve como referencia reproducible para estudiar el efecto de adaptar solo capas profundas y el router en un MoE, dado que la model card publica perdidas de entrenamiento y metricas por conjunto.
- Despliegue en entornos de borde con requisitos de licencia permisiva: la licencia Apache 2.0 del adaptador facilita su inclusion en productos comerciales, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

Resultados verificados en NVIDIA Tesla T4 (15.360 MiB, arnes completo con Go, Python y Node):

| Modelo (T4, TQ3+Q4) | AST valida (16) | Patron quirurgico (16) | NLL de referencia | Compilacion ejecutable (24) | `pass@1` (24) |
|---|---|---|---|---|---|
| Base Inkling-2-Mini-Base | 0,0625 | 0,8125 | 0,288295 | 0,2500 (6/24) | 0,2500 (6/24) |
| inkling2-mini-coder-v1-q4.eosn | 0,1250 | 0,8750 | 0,282281 | 0,3750 (9/24) | 0,3333 (8/24) |

Resultados verificados en NVIDIA L4 (22,5 GiB, sin toolchain de Go en la VM):

| Modelo (L4, TQ3+Q4) | AST valida (16) | Patron quirurgico (16) | NLL de referencia | Compilacion ejecutable (24) | `pass@1` (24) |
|---|---|---|---|---|---|
| Base | 0,0625 | 0,7500 | 0,288406 | 0,2500 | 0,2500 |
| Adaptador BF16 | 0,1250 | 0,8750 | 0,282181 | 0,3333 | 0,2917 |
| Adaptador Q4 | 0,1250 | 0,8750 | 0,282281 | 0,3333 | 0,2917 |

Rendimiento de decodificacion en T4: 15,88 tok/s con el adaptador Q4 (`cached_load_ms = 13,98 ms`), y 7,25 tok/s con decodificacion especulativa automatica. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM residente medida con `eos serve` y el adaptador Q4 en T4: 10.595 MiB de 15.360 MiB (10,35 GiB), con aproximadamente 4,65 GiB de margen.
- El adaptador en si ocupa 8,86 MB en bf16 y 5,62 MB en q4; el grueso de la VRAM corresponde al modelo base con expertos en TQ3 (unos 8,72 GiB) y pesos densos en Q4.
- GPUs verificadas: NVIDIA Tesla T4 (15.360 MiB) y NVIDIA L4 (22,5 GiB). No se documentan pruebas en RTX 4090, A100, H100 ni otras tarjetas.
- Cabe en GPUs de consumo con al menos 15 GiB de VRAM segun el diseno declarado, aunque no hay verificacion publicada en esas tarjetas.
- Despliegue exclusivamente mediante el runtime Eos: `eos moe prepare` para preparar la cache de expertos y `eos serve` con `--moe-backend cuda` y `--moe-expert-format tq3`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 15,88 tok/s en decodificacion Q4 sobre T4; 17,42-18,05 tok/s en pruebas de fluidez general con Q4 y 17,66-18,35 tok/s con BF16 en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Coder-Eos-Needle | no disponible (adaptador LoRA sobre Inkling-2-Mini-Base) | no disponible | `pass@1` 0,3333 en T4 (24 problemas) | Apache 2.0 | Hugging Face, requiere runtime Eos |
| Inkling-2-Mini-Base (sin adaptador) | no disponible | no disponible | `pass@1` 0,2500 en T4 (24 problemas) | no disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores de codigo comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base frente al que se entrena el adaptador.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y preparar el modelo base thinkingmachines/Inkling-2-Mini-Base en la revision exacta indicada y usar el runtime Eos; no funciona con cargadores estandar de Hugging Face, vLLM o llama.cpp.
- El formato `.eosn` v3 y la ABI `looped-moe-lora-v1` son propietarios y ligados a una version concreta de Eos; cambios de version pueden romper la compatibilidad.
- El entrenamiento fue muy corto (32 pasos sobre 1.600 muestras), lo que limita la generalizacion: las mejoras absolutas son modestas (por ejemplo, `pass@1` de 0,2500 a 0,3333) y se midieron sobre conjuntos pequenos (16 y 24 problemas).
- Las metricas de evaluacion varian entre T4 y L4 (compilacion 0,3750 frente a 0,3333), lo que sugiere sensibilidad al entorno y al arnes de evaluacion; no deben extrapolarse a otros dominios de codigo.
- No se documentan sesgos conocidos, comportamiento multilingue ni politicas de seguridad; la model card solo menciona fluidez en ingles.
- Riesgo de alucinacion de APIs y funciones no verificado: no hay evaluaciones de fidelidad factual en documentacion ni de generacion de codigo con dependencias externas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial depende tambien de la licencia y condiciones del modelo base, que no se detallan en la informacion disponible.
- El rendimiento de 15,88 tok/s en T4 es bajo para serving concurrente; la decodificacion especulativa reduce el throughput a 7,25 tok/s en la prueba registrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/M31-Labs/Inkling-2-Mini-Coder-Eos-Needle
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Revision del modelo base: b733a3f3232b24bf3f8015d80ca16705d972d40a
