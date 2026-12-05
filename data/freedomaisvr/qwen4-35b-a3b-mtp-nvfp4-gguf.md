# FreedomAISVR/Qwen4-35B-A3B-MTP-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-MTP-NVFP4-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario FreedomAISVR. El modelo base es un transformer de tipo mixture-of-experts (MoE) con vision, disenado para generacion de texto e imagen-texto. La cuantizacion emplea el formato NVFP4 de NVIDIA para Blackwell (valores FP4 E2M1 con escala E4M3 por bloque de 16 y escala FP32 por tensor), pensada para aprovechar los tensor cores FP4 de las GPU RTX 50 series.

La relevancia de esta ficha es doble: por un lado, ofrece una via para ejecutar un modelo MoE de gran tamano en hardware consumer Blackwell mediante llama.cpp; por otro, ilustra un caso delicado de interoperabilidad, ya que el fichero incorpora 551 tensores companion de escala que exigen una build de llama.cpp con soporte de `qwen4exp` y de las escalas NVFP4. Sin esa build, el modelo decodifica los pesos 2688 veces mas pequenos y produce ruido sin mensaje de error.

El repo ocupa 43,5 GB e incluye el modelo de texto en NVFP4 (42,56 GB), un proyector de vision F16 (0,90 GB) y la cabeza MTP (multi-token prediction) para decodificacion especulativa. La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE con vision y MTP) |
| Parametros totales | 56.376.691.111 (dato real en safetensors); la model card indica 35B activos + 20B embedding n-gram + 2B MTP |
| Parametros activos | 3B (segun la model card del autor) |
| Longitud de contexto | no disponible (los ejemplos usan `-c 8192` y `-c 32768`, pero no se declara el maximo) |
| Tipos de cuantizacion | NVFP4 (6,0377 BPW), Q8_0 (embeddings y tensores 1-D), F32 (escalas), F16 (proyector de vision) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad de vision (pipeline `image-text-to-text`). Segun la model card del cuantizador, el modelo residente ronda los 57B parametros: 35B con 3B activados, mas 20B de embedding n-gram y 2B de cabeza MTP. El checkpoint bf16 original pesa 113,6 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion principal de esta publicacion es la cuantizacion NVFP4: cada tensor de pesos se convierte a FP4 E2M1 con escala E4M3 por bloque de 16 valores y una escala FP32 por tensor (convencion `amax/2688` compatible con ModelOpt), almacenada como tensor companion `<name>.scale`. A diferencia de formatos mixtos para MoE, NVFP4 convierte todos los tensores de pesos, no solo los expertos. Los embeddings `token_embd` y `per_layer_token_embd` y los tensores 1-D permanecen en Q8_0 porque `GET_ROWS` no puede aplicar escala. La cabeza MTP se incluye con 6 tensores `blk.40.nextn.*` para decodificacion especulativa. El proceso de construccion paso por un intermedio Q8_0 y requirio un parche local a `llama-quant.cpp`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento activado por defecto, controlable mediante la variable `effort` de la plantilla de chat (`effort == 'off'` lo desactiva).
- Comprension de imagenes mediante el proyector de vision F16 (arquitectura `clip`, proyector `qwen3vl_merger`).
- Decodificacion especulativa mediante la cabeza MTP incluida (`--spec-type draft-mtp`).
- Soporte de plantillas Jinja (`--jinja`) para formateo de conversaciones.
- Ejecucion en llama.cpp con offload de expertos a CPU (`-ncmoe`).
- No se declara soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local de un MoE grande en GPU Blackwell: con una RTX 50 series de 24 GB o mas, el modelo puede residir parcial o totalmente en VRAM y aprovechar los tensor cores FP4 para matmul acelerado.
- Servidor de inferencia multimodal en local: `llama-server` con `--mmproj` permite exponer un endpoint compatible con la API de chat para describir imagenes y responder preguntas sobre ellas.
- Generacion de texto con razonamiento controlado: el modo de pensamiento por defecto y la variable `effort` permiten ajustar el coste computacional segun la tarea, desactivando el razonamiento en tareas simples.
- Aceleracion de generacion con MTP: la cabeza de prediccion multi-token incluida permite decodificacion especulativa para reducir la latencia en cargas interactivas.
- Prototipado de aplicaciones bilingues en/zh: el modelo cubre ambos idiomas, util para herramientas internas de traduccion o asistencia en equipos mixtos.
- Experimentacion con cuantizacion FP4: el repo sirve como referencia practica para evaluar NVFP4 frente a MXFP4_MOE en el mismo modelo base, con ficheros de tamano casi identico (42,56 vs 42,44 GB).
- Inferencia en estaciones de trabajo con GPU de 16 GB: mediante `-ncmoe 36` los expertos se offloadan a RAM del sistema, permitiendo ejecutar el modelo aunque sin ventaja FP4 apreciable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una prueba de humo: `llama-cli -ngl 99 -ncmoe 36 -c 2048` con codigo de salida 0 y salida coherente en una RTX 5060 Ti de 16 GB, Ryzen 7 5700X y 64 GB DDR4-3800. El propio autor indica que el throughput formal NVFP4 frente a MXFP4 en Blackwell con alta ocupacion de VRAM no se ha medido para este modelo.

## Requisitos de hardware

- VRAM estimada: el fichero de texto pesa 42,56 GB; con todos los tensores en VRAM se necesitarian mas de 42 GB, por lo que en tarjetas de 24 GB es necesario offload de expertos a RAM del sistema.
- GPU objetivo: Blackwell (RTX 50 series) con 24 GB o mas para aprovechar el matmul FP4 en tensor cores.
- GPU de 16 GB (RTX 5060 Ti): funciona con `-ncmoe 36`, pero la ventaja FP4 se pierde porque la mayoria de pesos residen en RAM.
- GPU Ada, Ampere, AMD o Intel: carga y ejecuta en rutas genericas de CPU o Vulkan, sin aceleracion FP4; el autor recomienda MXFP4_MOE en ese caso.
- Despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), llama-cpp-python (con builds recientes) y llama-quantize para reproducir la cuantizacion.
- Requisito critico: build de llama.cpp del 2026-12-04 o posterior con soporte de `qwen4exp` y escalas companion NVFP4; commit verificado `c3e91d61`.
- Latencia y throughput: no disponibles; no medidos formalmente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-NVFP4-GGUF | 56,4B totales, 3B activos | no disponible | GGUF NVFP4, 42,56 GB | Apache-2.0 | Objetivo Blackwell; requiere build especifica |
| Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF | mismo base | no disponible | GGUF MXFP4_MOE, 42,44 GB | Apache-2.0 | Mejor opcion en Ada, Ampere, AMD e Intel y en tarjetas de 16 GB |
| Qwen4-35B-A3B (bf16 original) | 56,4B totales | no disponible | safetensors bf16, 113,6 GB | Apache-2.0 | Referencia de calidad; requiere hardware de gama alta |

## Limitaciones y advertencias

- Dependencia estricta de build: sin soporte de `qwen4exp` y de las escalas companion, los pesos se decodifican 2688 veces mas pequenos y la salida es ruido, sin error explicito.
- Los wheels de llama-cpp-python pueden ser anteriores al soporte de `qwen4exp` y NVFP4; el fallo de carga o la salida incoherente indican desajuste de build, no fichero corrupto.
- La cuantizacion se genero por re-cuantizacion desde un intermedio Q8_0, lo que puede acumular perdida de calidad respecto a una cuantizacion directa desde bf16.
- La ventaja de rendimiento FP4 solo aplica a tensores residentes en VRAM; en configuraciones con offload masivo desaparece.
- El fichero no es mas pequeno que la variante MXFP4_MOE (42,56 vs 42,44 GB) porque cuantiza tambien atencion y expertos compartidos.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- No se declara soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion sin verificacion.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP4_MOE: https://huggingface.co/FreedomAISVR/Qwen4-35B-A3B-MTP-MXFP4-MOE-GGUF
- Perfil del autor: https://huggingface.co/FreedomAISVR
