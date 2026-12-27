# bleugreen/Muse-Glimmer-1.5-30B-oQ3h

## Resumen

Muse-Glimmer-1.5-30B-oQ3h es una cuantizacion trellis de 3 bits (esquema `oQ3h`) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario bleugreen. El checkpoint, en formato MLX y con un total de 15,89 GiB (17,06 GB) repartidos en 4 shards, esta pensado para ejecutarse en Apple Silicon mediante el motor oMLX, que incorpora soporte para el formato `omlx_oqh` v2.

El modelo base es una arquitectura `muse_glimmer` de tipo image-text-to-text: procesa imagenes y texto y genera texto. La cuantizacion utiliza rotacion de Hadamard y realimentacion de error Hessiano block-LDLQ, con 98.295.808 teselas trellis de Viterbi y una imatrix de 128 muestras (`oqe_code_multilingual`). Segun el autor, el resultado pesa 2,25 GiB menos que una cuantizacion QAD de 4 bits y presenta una divergencia KL 1,53 veces menor frente a los pesos BF16.

Su relevancia practica radica en que permite cargar un modelo de 30.000 millones de parametros en memoria unificada de Mac con 12,35 GiB de RAM de GPU activa en modo solo texto (15,93 GiB con el codificador de vision activo), lo que lo hace viable en equipos Apple Silicon de gama alta sin depender de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (multimodal image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 30B segun el nombre del modelo (recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis v2 (`omlx_oqh`, 3 bits) en lineales del decodificador; affine `g64` 4 bits en `embed_tokens` y 6 bits en `lm_head`; vision encoder y projector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 15,89 GiB / 17,06 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones o si emplea mezcla de expertos). El pipeline declarado es image-text-to-text y la familia se identifica como `muse_glimmer`. El checkpoint incluye un codificador de vision y un projector, ambos en BF16, que ocupan 3,451 GiB (21,7 % del total) y pueden omitirse mediante el interruptor `skip_vision_encoder` de oMLX para operar en modo solo texto.

La cuantizacion se genero con oMLX (`oQ3h`, trellis v2) sobre el checkpoint BF16 de meta-models/Muse-Glimmer-1.5-30B. Se aplico a 416 de 416 lineales del decodificador, con asignacion de precision variable: `mlp.down_proj` en t4/t5, `mlp.gate_proj` y `mlp.up_proj` en t3/t4, `self_attn.o_proj` en t4/t5, `self_attn.q_proj` en t4, `self_attn.gate_proj` en t3/t4, `self_attn.k_proj` en t4/t5 y `self_attn.v_proj` en t4/t5/t6. El calibrado empleo una imatrix en streaming de 128 muestras (`oqe_code_multilingual`). No se dispone de informacion sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Comprension de imagenes mediante codificador de vision y projector en BF16, desactivable para ahorrar memoria.
- Codigo: las pruebas del autor se realizaron sobre secuencias de Rust, Python, sistemas de ML y sistemas distribuidos, con una tasa de coincidencia top-1 frente a BF16 del 99,0 % en Rust y 98,7 % en Python.
- Decodificacion especulativa opcional con un drafter DFlash-2 (`block_size=8`, modo `adaptive`), que eleva el rendimiento de 60,4 a 188,4 tokens por segundo en decodificacion de una sola secuencia.
- Conversacion multi-turno declarada en los tags del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento en varios pasos: no disponible en la informacion proporcionada.
- Idiomas y capacidades multilingues: no disponible; la imatrix de calibracion se denomina `oqe_code_multilingual`, lo que sugiere cobertura multilingue, pero no se especifica que idiomas.
- Modo texto con ahorro de memoria (vision-skip): no disponible como funcionalidad del modelo, si como opcion del motor oMLX.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint se carga con `omlx serve --model-dir` sobre Mac con memoria unificada; en modo solo texto consume 12,35 GiB de RAM de GPU activa, lo que permite ejecutar un modelo de 30B en equipos de gama alta sin GPU dedicada.
- Asistente de codigo para Rust y Python en local: las metricas de coincidencia top-1 con BF16 (99,0 % y 98,7 %) sobre secuencias de esos lenguajes indican que la cuantizacion degrada poco la generacion de codigo, lo que permite usarla en editor o terminal.
- Analisis de documentacion tecnica con imagenes: el pipeline image-text-to-text permite pasar capturas de diagramas de arquitectura, tablas o errores de compilacion como entrada de imagen y obtener texto; requiere mantener activo el vision encoder (15,93 GiB de RAM de GPU activa).
- Generacion acelerada con drafter: para aplicaciones interactivas, la incorporacion del drafter DFlash-2 lleva el rendimiento de 60,4 a 188,4 tokens por segundo en una sola secuencia, con 14,09 GiB de memoria activa; adecuado para chat en tiempo real en local.
- Evaluacion y desarrollo de tecnicas de cuantizacion: el repositorio documenta la asignacion de precision por capa y las metricas de KL y coincidencia top-1 frente a BF16, util para investigar esquemas trellis o comparar with cuantizaciones QAD de 4 bits.
- Servidor local multimodal con ahorro de memoria: oMLX puede desactivar el codificador de vision cuando solo se necesita texto, reduciendo la memoria activa de 15,93 a 12,35 GiB en el mismo equipo, lo que permite alternar entre cargas segun demanda.
- Investigacion de sistemas de ML y distribuidos: el autor verifico sobre secuencias de estas areas; el modelo puede emplearse para redactar o revisar configuraciones y documentacion de infraestructura, aunque no se ofrecen benchmarks cuantitativos especificos de esa tarea.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion en un Apple M5 Ultra con oMLX 0.8.9, frente al checkpoint BF16 base y contra Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit):

| Metrica | Muse-Glimmer-1.5-30B-oQ3h | Muse-Glimmer-1.5-30B-QAD-INT4 |
|---|---:|---:|
| RAM de GPU activa, solo texto | 12,35 GiB | 14,60 GiB |
| RAM de GPU activa, VLM completo | 15,93 GiB (carga en 2,05 s) | ~18,0 GiB |
| Solo texto + DFlash-2 | 14,09 GiB | 16,34 GiB |
| KL media frente a BF16 | 0,0204 (1,53x menor) | 0,0312 |
| Coincidencia top-1 con BF16 | 96,0 % (99,0 % Rust, 98,7 % Python) | 94,0 % |
| Decodificacion M=1, mediana de 3 ejecuciones | 60,4 tok/s | 60,0 tok/s |
| Decodificacion M=1 + DFlash-2 (block=8) | 188,4 tok/s | 223,7 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las pruebas se limitaron a secuencias mantenidas de Rust, Python, sistemas de ML y sistemas distribuidos.

## Requisitos de hardware

- Memoria: el checkpoint ocupa 15,89 GiB / 17,06 GB en disco. La RAM de GPU activa medida es de 12,35 GiB en modo solo texto, 15,93 GiB con vision activa y 14,09 GiB con DFlash-2 y vision desactivada.
- GPU compatibles: el formato MLX y el motor oMLX estan orientados a Apple Silicon; las mediciones se hicieron en un M5 Ultra. No hay datos para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada para solo texto (12,35 GiB activos mas sistema) y con 24 GB o mas para uso multimodal con vision. No es compatible con CUDA.
- Opciones de despliegue: oMLX (descarga con `hf download` y arranque con `omlx serve --model-dir`), requiriendo una version con soporte de `muse_glimmer` oQh v2 trellis (`omlx_oqh` formato v2).
- Latencia y throughput: carga de 2,05 s en modo multimodal; 60,4 tok/s en decodificacion de una sola secuencia; 188,4 tok/s con DFlash-2 (`block_size=8`, modo adaptativo) en un M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / tamano | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ3h | 30B (no verificado) | oQ3h trellis, 15,89 GiB | no disponible | Apache 2.0 | KL 0,0204; 60,4 tok/s; 188,4 tok/s + DFlash-2 |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 30B | QAD INT4, ~18,0 GiB activos | no disponible | no disponible | KL 0,0312; 60,0 tok/s; 223,7 tok/s + DFlash-2 |
| Muse-Glimmer-1.5-30B (BF16 base) | 30B | BF16, referencia | no disponible | Apache 2.0 (segun el derivado) | referencia para KL y coincidencia top-1 |
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | 30B | QAT INT4 + DFlash-2 | no disponible | no disponible | usado como drafter en las pruebas del autor |

No se dispone de datos de otros modelos de la misma categoria fuera de la familia Muse-Glimmer para comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Requiere una compilacion de oMLX con soporte de `muse_glimmer` oQh v2 trellis (`omlx_oqh` formato v2); versiones anteriores no podran cargar el checkpoint.
- Formato MLX: no hay pesos GGUF ni safetensors estandar para llama.cpp, vLLM, TGI o Ollama en la informacion disponible.
- La cuantizacion de 3 bits introduce perdida: la coincidencia top-1 con BF16 es del 96,0 % global, con el 4,0 % restante de tokens divergentes que pueden degradar la precision en tareas sensibles.
- La longitud de contexto, los idiomas soportados y los parametros exactos no estan documentados en el repositorio; no se puede asumir un tamano de ventana concreto.
- El recuento de parametros de 30B procede del nombre del modelo y esta marcado como no verificado; no deben inferirse tamano de pesos o VRAM a partir de el.
- Los benchmarks son internos del autor sobre cuatro dominios de codigo y sistemas; no hay resultados en MMLU, HumanEval ni otros estandares, por lo que la comparacion con otros modelos es limitada.
- Con DFlash-2 el rendimiento es menor que en la cuantizacion QAD INT4 (188,4 frente a 223,7 tok/s), pese a la menor memoria y KL.
- Aunque la licencia es Apache 2.0, el repositorio incluye un `USAGE_POLICY.md` adicional cuyas restricciones no se detallan en la informacion disponible; conviene revisarlo antes de uso comercial.
- El codificador de vision ocupa 3,451 GiB en BF16 y no esta cuantizado; en equipos con 16 GB de memoria unificada el uso multimodal completo (15,93 GiB activos) puede no ser viable.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/bleugreen/Muse-Glimmer-1.5-30B-oQ3h
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio oMLX: https://github.com/jundot/omlx
- Commit de construccion: https://github.com/bleugreen/omlx/commit/179e0751a
- Pull request relacionado: https://github.com/jundot/omlx/pull/6999
- Drafter DFlash-2 usado en pruebas: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
