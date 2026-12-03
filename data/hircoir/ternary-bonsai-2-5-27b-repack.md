# HirCoir/Ternary-Bonsai-2.5-27B-Repack

## Resumen

Ternary Bonsai 2.5 27B Repack es un empaquetado listo para ejecutar del modelo Ternary Bonsai 2.5 27B, desarrollado originalmente por PrismML sobre una base Qwen3.8-27B. El repack, publicado por HirCoir, no modifica los pesos: agrupa el modelo ternario en formato GGUF PTQ1_0 junto con un runtime compilado (fork PrismML de llama.cpp), un script de arranque con calculo automatico de contexto multi-GPU y un tunel publico. El objetivo es eliminar la friccion de despliegue de un modelo cuantizado a 1,75 bits por peso que el llama.cpp estandar no puede cargar.

El modelo cuenta con 27.320.697.856 parametros (27,36B) y una ventana de contexto nativa de hasta 262.144 tokens, con 131.072 tokens como tope verificado cuando se activa la decodificacion especulativa MTP. La arquitectura Qwen3.8 emplea 64 capas, de las cuales solo 16 de atencion completa almacenan KV, con 4 cabezas KV y head_dim de 256. El resultado es un modelo de gran tamano que cabe en 6,6 GB de disco gracias a la cuantizacion ternaria, lo que lo hace viable en GPUs de consumo y en instancias cloud modestas como una Tesla T4.

La relevancia actual del repack radica en que combina un modelo de 27B con una huella de memoria muy reducida y un contexto largo, algo poco habitual en esta categoria. Incluye ademas una draft head MTP para decodificacion especulativa, servidor OpenAI-compatible y soporte de razonamiento por defecto con esfuerzo `xhigh`. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8 (64 capas, 16 de atencion completa con KV, 4 cabezas KV, head_dim 256) |
| Parametros totales | 27.320.697.856 (27,36B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativo; 131.072 verificado con MTP activo |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bits por peso); KV cache configurable en f16, q8_0 (por defecto) o q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Ternary-Bonsai-2.5-27B-PTQ1_0-mtp.gguf`, 6.232.818.944 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.8, un transformer con 64 capas en el que solo 16 capas de atencion completa almacenan la cache KV, lo que reduce drasticamente el coste de memoria por token. Con 4 cabezas KV y head_dim de 256, el consumo de KV cache por token es de 65.536 bytes en f16, 34.816 bytes en q8_0 y 18.432 bytes en q4_0. La cuantizacion ternaria PTQ1_0 comprime los pesos a 1,75 bits por peso, lo que explica que un modelo de 27,36B ocupe solo 6,23 GB en disco.

El repack incorpora una draft head MTP (multi-token prediction) para decodificacion especulativa, configurada con `--spec-type draft-mtp`, `--spec-draft-n-min 0`, `--spec-draft-n-max 3` y `--spec-draft-p-min 0.1`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo piensa por defecto con esfuerzo `xhigh`, lo que implica generacion de tokens de razonamiento antes de la respuesta final.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens verificados.
- Razonamiento explicito con modo de pensamiento por defecto (esfuerzo `xhigh`), adecuado para problemas de varios pasos.
- Decodificacion especulativa mediante draft head MTP, que acelera la generacion en decode.
- Servidor OpenAI-compatible (`/v1/chat/completions`, `/health`), lo que permite integrarlo con clientes y frameworks existentes.
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI (no se detalla en la model card, pero es inherente a la interfaz servida).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida en este repack; la torre de vision es opcional y consumiria 600-900 MiB adicionales de VRAM si se anadiese el `mmproj`.
- Audio: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a sus 131.072 tokens verificados, adecuado para analisis de contratos, informes o bases de codigo completas en una sola sesion.
- Despliegue en hardware modesto: con 6,23 GB de pesos y KV cache q8_0, cabe en una Tesla T4 de 15 GB con contexto de 131.072 tokens al ~78% de VRAM, lo que permite servir un modelo de 27B en instancias cloud economicas.
- Razonamiento y resolucion de problemas: el modo de pensamiento con esfuerzo `xhigh` lo hace util para tareas de analisis que requieren descomposicion en pasos, como diagnostico tecnico o planificacion.
- Backend de agentes: la API OpenAI-compatible y el soporte de tool calling permiten integrarlo en frameworks de agentes que encadenan llamadas a herramientas y razonamiento multi-paso.
- Prototipado rapido con tunel publico: el script `run.sh` levanta llama-server en `127.0.0.1:8080` y expone un tunel `*.gradio.live`, lo que facilita demos y pruebas remotas sin infraestructura adicional.
- Generacion de codigo asistida: con contexto largo puede procesar repositorios completos y generar parches o explicaciones, integrándose en pipelines de desarrollo mediante la API compatible.
- Experimentacion con cuantizacion ternaria: util para investigadores que quieran evaluar el impacto de PTQ1_0 y MTP en calidad y velocidad frente a cuantizaciones convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de rendimiento operativo: aproximadamente 50-55 tokens por segundo en decode con MTP activo, medido en una Tesla T4 en Modal. El contexto verificado con MTP es de 131.072 tokens y el servidor responde con `n_ctx` 131072 y `/health` 200.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 5.944 MiB (5,8 GiB); con reserva MTP de 2.048 MiB el total base es de 7.368 MiB, mas la KV cache segun contexto.
- KV cache por token: 65.536 B en f16, 34.816 B en q8_0 (por defecto), 18.432 B en q4_0.
- En una Tesla T4 (15.360 MiB): contexto de 131.072 tokens con KV q8_0, total estimado ~12,05 GiB (~78% de VRAM).
- GPU recomendadas: Tesla T4 como minimo verificado; A100, H100 o RTX 4090 ofrecerian margen para contexto completo de 262.144 tokens y mayor throughput.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos ~8 GB para pesos mas reserva MTP; una RTX 3060 de 12 GB o superior permitiria contextos moderados.
- Opciones de despliegue: exclusivamente el fork PrismML de llama.cpp (release `prism-b12178-03ec600`, Linux CUDA 12.4 x64) incluido en el repack; el llama.cpp estandar rechaza el tipo PTQ1_0. El servidor es OpenAI-compatible.
- Latencia y throughput: ~50-55 tok/s en decode con MTP activo en T4; primera llamada con timeout recomendado de al menos 120 s por arranque en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Repack | 27,36B | 262.144 nativo / 131.072 con MTP | PTQ1_0 ternario (1,75 bits) | Apache 2.0 | GGUF + runtime PrismML |
| Ternary Bonsai 2.5 27B (original) | 27,36B | 262.144 nativo | PTQ1_0 ternario | Apache 2.0 | GGUF en prism-ml |
| Modelos Qwen3 de ~27B en GGUF | ~27B | variable | Q4_K_M, Q5_K_M, etc. | Apache 2.0 (segun variante) | llama.cpp estandar |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas. La ventaja diferencial del repack es la combinacion de tamano (27B), huella (6,23 GB) y contexto (131.072 tokens verificados) con un runtime ya empaquetado.

## Limitaciones y advertencias

- El archivo PTQ1_0 solo funciona con el fork PrismML de llama.cpp; el llama.cpp estandar lo rechaza como tipo desconocido, lo que limita la portabilidad.
- La cuantizacion ternaria a 1,75 bits puede degradar la calidad frente a los pesos originales en tareas sensibles; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El modo de pensamiento por defecto (`xhigh`) incrementa el consumo de tokens y la latencia; es necesario usar `max_tokens` generoso y timeouts de al menos 120 s en la primera llamada.
- Sin `mmproj` no hay capacidades de vision; anadirlo consume 600-900 MiB adicionales de VRAM.
- El tope de contexto verificado con MTP es 131.072 tokens, la mitad del maximo nativo de 262.144.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar riesgos de alucinacion y cobertura linguistica.
- El repack esta empaquetado para Linux CUDA 12.4 x64; no se mencionan builds para macOS, Windows o ROCm.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion a PrismML y al runtime incluidos en `NOTICE.txt`.

## Enlaces

- Repack en Hugging Face: https://huggingface.co/HirCoir/Ternary-Bonsai-2.5-27B-Repack
- Modelo original: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Runtime (fork PrismML de llama.cpp): PrismML-Eng/llama.cpp, release `prism-b12178-03ec600` (referenciado en la model card, sin URL directa proporcionada)
- Repack de referencia OrcaCyber Nano 1.0: mencionado en la model card, sin URL proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
