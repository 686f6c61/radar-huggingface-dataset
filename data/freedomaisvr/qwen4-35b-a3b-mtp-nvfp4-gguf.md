# FreedomAISVR/Qwen4-35B-A3B-MTP-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-MTP-NVFP4-GGUF es una cuantizacion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por FreedomAISVR para su uso con llama.cpp. Se trata de un modelo de mezcla de expertos (MoE) con capacidad de vision (pipeline image-text-to-text) que, segun la model card del autor, cuenta con 35B de parametros con 3B activados, mas 20B de embedding n-gram y 2B de MTP (multi-token prediction), lo que resulta en aproximadamente 57B de parametros residentes. El repositorio de safetensors declara 56.376.691.111 parametros totales.

La particularidad de esta publicacion es el formato NVFP4, disenado especificamente para las GPU NVIDIA Blackwell (serie RTX 50). Emplea valores de 4 bits E2M1 con una escala E4M3 cada 16 valores, mas una escala de peso FP32 por tensor almacenada como tensor companero. A diferencia de otros formatos mixtos para MoE, NVFP4 convierte todos los tensores de pesos, no solo los expertos.

El modelo es relevante para desarrolladores que dispongan de hardware Blackwell y quieran ejecutar un modelo MoE multimodal de gran contexto con aceleracion FP4 en tensor cores. La licencia Apache-2.0 facilita su uso comercial. No obstante, presenta requisitos estrictos de version de llama.cpp y una advertencia importante sobre el manejo de las escalas companeras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE transformer con vision y MTP) |
| Parametros totales | 56.376.691.111 (segun safetensors); ~57B residentes segun model card |
| Parametros activos | 3B (mas 20B de embedding n-gram y 2B de MTP) |
| Longitud de contexto | no disponible de forma explicita (se han medido pruebas a 128K) |
| Tipos de cuantizacion | NVFP4 (6.0377 BPW); tensores auxiliares Q8_0 y F32; proyector de vision en F16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parametros y 3B activados, al que se anaden 20B de embedding n-gram y 2B de MTP, lo que eleva el total residente a unos 57B. La arquitectura GGUF se identifica como `qwen4exp`. Incluye un proyector de vision separado en F16 (arquitectura `clip`, proyector `qwen3vl_merger`), lo que habilita la entrada de imagenes. Incorpora seis tensores `blk.40.nextn.*` correspondientes a MTP (multi-token prediction).

La cuantizacion NVFP4 emplea valores de 4 bits E2M1 con escala E4M3 cada 16 valores y una escala de peso FP32 por tensor (convencion global `amax/2688`, compatible con ModelOpt). El archivo contiene 1463 tensores: 551 pesos NVFP4, 551 tensores companeros `.scale` en F32, 886 tensores F32, 25 en Q8_0 y 1 en F16. Los tensores `token_embd`, `per_layer_token_embd` y los tensores 1-D permanecen en Q8_0 porque `GET_ROWS` no puede aplicar escala. La generacion se realizo en una pasada (requantizada desde un intermedio Q8_0). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y comprension de imagenes (pipeline image-text-to-text) mediante el proyector de vision F16.
- Prediccion multi-token (MTP) mediante los tensores `nextn`, que puede acelerar la decodificacion.
- Arquitectura MoE con 3B de parametros activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- Soporte de contexto largo (se han realizado pruebas a 128K tokens).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia multimodal en local sobre GPU Blackwell: el modelo procesa imagenes y texto en un unico pipeline, adecuado para prototipos de analisis de documentos o capturas con descripcion en ingles o chino.
- Despliegue de un MoE de gran contexto en una RTX 50 con 24 GB o mas: gracias a NVFP4 y a la aceleracion FP4 en tensor cores, se puede mantener una parte relevante de los tensores en VRAM y obtener velocidades de decodificacion superiores a las de formatos genericos.
- Procesamiento de conversaciones largas: con contexto de hasta 128K tokens medido, sirve para resumir o consultar documentos extensos en ingles o chino.
- Aceleracion de decodificacion mediante MTP: en escenarios de generacion de texto interactiva, los tensores `nextn` permiten generar varios tokens por paso y reducir la latencia percibida.
- Experimentacion e investigacion con cuantizacion FP4: util para evaluar el rendimiento real de NVFP4 frente a MXFP4_MOE en hardware Blackwell dentro de pipelines de llama.cpp.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` permite integrarlo en infraestructuras de inferencia gestionadas que acepten GGUF.
- Offload parcial en GPU de 16 GB: con `-ncmoe` se pueden descargar expertos a RAM del sistema y ejecutar el modelo en una RTX 5060 Ti, aunque con menor ventaja del formato FP4.

## Benchmarks y rendimiento

Mediciones realizadas por el autor en una RTX 5060 Ti de 16 GB, Ryzen 7 5700X, 64 GB DDR4-3800, con `-fa on`, KV cache q8_0 y `-np 1`.

| Prueba (128K contexto, `-ncmoe 20`) | Build antiguo `c3e91d61` (4 dic) | Build nuevo `279ba5e9` (9 dic) |
|---|---|---|
| Prefill pp512 | 584,44 t/s | 585,16 ± 2,4 t/s |
| Decode tg128 | 29,10 t/s | 42,31 ± 0,03 t/s (+45%) |

Barrido de `-ncmoe` a 128K contexto (medido sobre el hermano MXFP4_MOE, misma geometria):

| `-ncmoe` | Prefill pp512 | Decode tg128 |
|---|---|---|
| 36 | 392,71 t/s | 18,40 t/s |
| 30 | 533,30 t/s | 24,55 t/s |

Comparativa de formatos a 16 GB y 128K contexto: NVFP4 42,31 t/s frente a MXFP4_MOE 42,71 t/s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 42,56 GB, mas 0,90 GB del proyector de vision; para mantener todos los tensores en VRAM se necesitan mas de 43 GB.
- GPU recomendadas: Blackwell (RTX 50 series) con 24 GB o mas para aprovechar la aceleracion FP4 en tensor cores; H100/A100 no disponen de FP4 nativo y no se benefician del formato.
- En RTX 5060 Ti de 16 GB funciona con `-ncmoe` para descargar expertos a RAM del sistema, aunque la ventaja FP4 se pierde en gran medida.
- En Ada, Ampere, AMD e Intel carga por rutas CPU/Vulkan genericas sin aceleracion FP4; el autor recomienda MXFP4_MOE en esos casos.
- Opciones de despliegue: llama.cpp (requerido), con soporte de endpoints compatibles. Requiere un build de llama.cpp del 2026-12-04 o posterior con soporte de escalas companeras NVFP4 (commit verificado `c3e91d61`); para el rendimiento medido se recomienda un build del 2026-12-11 o posterior (verificado `279ba5e9`, build 3971).
- Throughput medido: prefill ~585 t/s y decode ~42 t/s en RTX 5060 Ti con `-ncmoe 20` y contexto 128K.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento (16 GB, 128K) | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-NVFP4-GGUF (este) | ~57B residentes (3B activos) | NVFP4, 42,56 GB | probado a 128K | 42,31 t/s decode | apache-2.0 |
| Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF | ~57B residentes (3B activos) | MXFP4_MOE, 42,44 GB | probado a 128K | 42,71 t/s decode | apache-2.0 |
| Qwen/Qwen4-35B-A3B (base) | ~57B residentes (3B activos) | safetensors bf16, 113,6 GB | no disponible | no disponible | apache-2.0 |

## Limitaciones y advertencias

- Requisito estricto de version de llama.cpp: los archivos incluyen 551 tensores companeros `<name>.scale` en F32. Un build que no conozca `qwen4exp` o que ignore estas escalas decodificara los pesos 2688 veces mas pequenos, produciendo ruido sin mensaje de error.
- Cuantizacion de una sola pasada desde un intermedio Q8_0, lo que puede introducir perdida de calidad adicional frente a una cuantizacion directa.
- El formato NVFP4 solo aporta ventaja de velocidad en tensores residentes en VRAM; en GPU de 16 GB con expertos en RAM del sistema la ventaja desaparece y el rendimiento es equivalente a MXFP4_MOE.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Los tensores de embedding (`token_embd`, `per_layer_token_embd`) permanecen en Q8_0, lo que puede afectar ligeramente la calidad frente a una cuantizacion homogenea.
- Riesgo de alucinacion inherente al modelo base; no se documentan medidas de mitigacion especificas.
- Las mediciones de rendimiento son sensibles a la presion de memoria del sistema anfitrion (se han observado 29,10, 41,75 y 42,31 t/s en la misma configuracion).
- No se dispone de informacion sobre sesgos conocidos del modelo base en la documentacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP4_MOE: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF
- Perfil del autor: https://huggingface.co/FreedomAISVR
