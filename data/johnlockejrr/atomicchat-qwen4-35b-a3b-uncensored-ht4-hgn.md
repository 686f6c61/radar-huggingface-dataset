# johnlockejrr/AtomicChat-Qwen4-35B-A3B-Uncensored-ht4-HGN

## Resumen

AtomicChat-Qwen4-35B-A3B-Uncensored-ht4-HGN es un paquete de pesos cuantizados en formato nativo Halogen (`.hgn`) derivado del modelo Qwen4-35B-A3B en su variante sin censura de AtomicChat, que a su vez parte del checkpoint multimodal Qwen4-35B-A3B de Qwen. Lo publica el usuario johnlockejrr y esta pensado para ejecutarse en GPU integradas AMD Strix Halo (`gfx1151`) mediante el servidor `halogen-flash-server`, que expone una API compatible con OpenAI.

El modelo emplea una arquitectura Mixture-of-Experts (MoE) identificada en la model card como `qwen4_moe`, con 35B parametros totales y 3B activos por token. Los pesos se han convertido desde el BF16 1.8 de AtomicChat (33 shards, ~113,65 GB) a cuantizacion trellis de 4 bits por peso (HT4, codebook `pk16`, id 3), reduciendo el checkpoint principal a 18,4 GB. El paquete incluye ademas una tabla n-gram de 20,5 GB, un draft head para decodificacion especulativa (510 MB) y una torre de vision opcional (893 MB).

Su relevancia radica en que permite ejecutar un MoE de 35B con capacidades multimodales en hardware de consumo AMD (Ryzen AI / Radeon) que normalmente no puede alojar el checkpoint BF16 completo. La contrapartida es que el formato `.hgn` es propietario de Halogen y no carga en Transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4_moe`), transformer con mezcla de expertos |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HT4 (trellis 4 bits/peso, codebook `pk16` id 3) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (no compatible con safetensors/GGUF) |
| Tamano del repo | 40,3 GB |
| Tamano del checkpoint principal | 18,4 GB (`qwen4-35b-a3b-ht4.hgn`) |
| Tabla n-gram | 20,5 GB (`qwen4-35b-a3b-ht4-ngram.hgn`) |
| Draft head | 510 MB (`qwen4-35b-a3b-drafter-v2.hgn`) |
| Torre de vision | 893 MB (`qwen4-35b-a3b-vision.hgn`, opcional) |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (BF16 1.8) y Qwen/Qwen4-35B-A3B |
| Libreria de inferencia | halogen (`halogen-flash-server` 0.22.4+) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El checkpoint original es multimodal: la model card indica que el BF16 de AtomicChat es "the full Qwen4 multimodal checkpoint with the AtomicChat release adapter merged at scale 1.8", y el paquete incluye una torre de vision separada que se activa con `HALOGEN_VISION_TOWER=1`.

El proceso de conversion parte de los 33 shards BF16 (~113,65 GB) de AtomicChat y aplica la herramienta `bf16-to-hgn 0.1.0` con perfil `ht4` y politica `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El tronco y los expertos enrutados se codifican con trellis a 4 bits por peso. La tabla n-gram corresponde a la capa 1 PLE y se lee a traves de la cache de ficheros, sin mantenerse completamente residente. El draft head v2 permite decodificacion especulativa: propone tokens y el modelo principal los verifica. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y otros idiomas (idiomas exactos no disponibles).
- Razonamiento y generacion de codigo, al tratarse de un modelo de la familia Qwen.
- Capacidades multimodales: la torre de vision opcional (`qwen4-35b-a3b-vision.hgn`) habilita entrada de imagenes.
- Decodificacion especulativa mediante el draft head v2 incluido en el paquete.
- Variante "uncensored": el merge del adaptador de AtomicChat elimina parte de los filtros de rechazo del modelo base.
- Servidor con API compatible con OpenAI en el puerto 8731.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.

## Casos de uso

- Asistente local en equipos AMD Strix Halo: el modelo se ejecuta en GPU integrada `gfx1151` mediante `halogen-flash-server`, con el checkpoint HT4 de 18,4 GB y la tabla n-gram de 20,5 GB, lo que permite inferencia local sin GPU dedicada de gran VRAM.
- Procesamiento de imagenes con la torre de vision: activando `HALOGEN_VISION_TOWER=1` se puede usar el modelo para descripcion de imagenes y preguntas visuales en local.
- Generacion de codigo en entornos aislados: al ser una variante sin censura y ejecutarse en local, es adecuada para asistencia de programacion en redes sin acceso a APIs externas.
- Chat multi-turno con API OpenAI-compatible: el servidor expone el puerto 8731 con interfaz compatible, lo que permite integrarlo en aplicaciones existentes que esperan ese contrato.
- Prototipado de agentes con decodificacion especulativa: el draft head v2 acelera la generacion de tokens largos, util en bucles de razonamiento multi-paso.
- Evaluacion de cuantizacion trellis HT4: el paquete sirve como referencia para comparar la fidelidad de la cuantizacion 4 bits frente al BF16 de AtomicChat.
- Despliegue en contenedores Podman/Docker: la model card proporciona comandos completos con montaje de `/dev/kfd` y `/dev/dri`, adecuado para entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los benchmarks BF16 de AtomicChat y a la referencia de rendimiento del motor en `peonist-ai/halogen-qwen4-35b-a3b-ht4`, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada: el checkpoint principal HT4 ocupa 18,4 GB; la tabla n-gram 20,5 GB (no residente completa, se lee por cache); el draft head 510 MB; la torre de vision 893 MB. El total del repo es 40,3 GB.
- GPU objetivo: AMD Strix Halo (`gfx1151`), es decir, Ryzen AI Max / Radeon integrada con memoria unificada.
- No esta disenado para GPU NVIDIA; el formato `.hgn` y el servidor `halogen-flash-server` estan orientados a ROCm en AMD.
- Opciones de despliegue: `halogen-flash-server` 0.22.4+ (draft head v2 requiere 0.22.4+; vision requiere 0.22.2+) en contenedor Podman o Docker, con `--device /dev/kfd --device /dev/dri` y `--ipc=host --ulimit memlock=-1:-1`.
- No carga en Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat-Qwen4-35B-A3B-Uncensored-ht4-HGN (este) | 35B totales / 3B activos | no disponible | Halogen `.hgn` HT4 | Apache-2.0 | Hugging Face, 123 descargas |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B | no disponible | GGUF y BF16 | Apache-2.0 | Hugging Face |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B / 3B | no disponible | Halogen `.hgn` HT4 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible | safetensors (presumible) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El formato `.hgn` es propietario de Halogen: no se puede cargar en Transformers, vLLM, llama.cpp ni herramientas estandar. Solo funciona con `halogen-flash-server`.
- Requiere hardware AMD Strix Halo (`gfx1151`) con ROCm; no hay soporte documentado para NVIDIA.
- La variante "uncensored" elimina filtros de seguridad, lo que incrementa el riesgo de generar contenido inapropiado o danino en produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- No se especifican idiomas soportados ni longitud de contexto.
- La cuantizacion trellis de 4 bits introduce perdida de fidelidad frente al BF16; la model card no publica mediciones de esa degradacion.
- La tabla n-gram de 20,5 GB se lee a traves de cache de ficheros, lo que puede afectar la latencia si el almacenamiento es lento.
- El modelo tiene solo 123 descargas y 2 likes, por lo que la validacion comunitaria es muy limitada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el adaptador de AtomicChat pueden tener condiciones adicionales no detalladas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/AtomicChat-Qwen4-35B-A3B-Uncensored-ht4-HGN
- Modelo base AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Carpeta BF16 de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Notas BF16 de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/main/bf16/README.md
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia HT4 de peonist: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Servidor Halogen: https://github.com/peonist-ai/halogen-flash-server
- Guia de instalacion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de imagenes de Halogen: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Guia de AtomicChat: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
