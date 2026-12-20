# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ3e-mtp

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ3e-mtp es una cuantizacion en formato MLX publicada por CreeJee sobre la familia NemoChonk-Nano-95B-A7B de Blackfrost Research, a su vez derivada de una preview de Mistral. El paquete combina dos modificaciones de pesos: la receta "Concise v2" de detectivevoke, orientada a reducir el volumen de razonamiento emitido, y el "arm2 Balanced Derisked" de Blackfrost, que proyecta fuera del espacio de pesos un subespacio de riesgo mediante cirugia ortogonal en FP64. El resultado es un modelo multimodal image-text-to-text con torre de vision Pixtral y decodificacion especulativa de profundidad 3 (MTP).

La arquitectura declarada es un transformer hibrido con mezcla de expertos (MoE) y modulos adicionales de tipo GDP y DSA; el nombre del repositorio indica 95B de parametros totales y 7B activos, aunque el recuento de parametros de la ficha de Hugging Face figura como no verificado. La cuantizacion es de 3 bits para los expertos enrutados (formato oQ3e de MLX) con tronco denso en 8 bits, disenada para Apple Silicon con 64 GB de memoria unificada. Su relevancia radica en que demuestra una reduccion medible de tokens de razonamiento (-36,1% de tokens de finalizacion y -54,3% de caracteres de pensamiento en la suite del autor) sin degradar tareas de codigo, tool calling ni coreano.

El modelo esta pensado para ejecucion local en Mac con MLX (libreria oMLX), no para despliegue en GPU NVIDIA. La licencia es la Mistral 5 Ecosystem Open Weight License, de tipo "other", por lo que las condiciones comerciales deben consultarse en el archivo LICENSE.md del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE y modulos GDP/DSA; torre de vision Pixtral; cabeza MTP de profundidad 3 |
| Parametros totales | 95B (segun nomenclatura del repo; recuento no verificado en la ficha de HF) |
| Parametros activos | 7B (segun nomenclatura del repo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3e (3 bits, expertos enrutados) + tronco denso 8 bits; el autor menciona tambien variantes GGUF Q8_0/BF16, Strata S8_K+FWHT-128/BF16 y Basalt MXFP8/BF16 en su pipeline, pero este repo concreto es MLX oQ3e-mtp |
| Idiomas soportados | no disponible en la ficha; la model card incluye pruebas en coreano y etiqueta "korean" |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), cuantizacion afin con group size 64 |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (commit `9cd610c3`) y aplica una edicion selectiva: solo se modifican 312 proyecciones densas en BF16 del tronco (32x5 GDP, 8x4 DSA, 4x2 FFN denso y 28x4 proyecciones latentes/compartidas de MoE). Se mantienen byte a byte los expertos enrutados en MXFP4 (57.344 matrices), las puertas de recurrencia GDP (`w_decay`, `w_beta`, `A_log`, `dt_bias`, `conv1d`, `o_norm`), los indexadores DSA, los logits `wide_residual`, embeddings, `lm_head`, la cabeza MTP de profundidad 3 y la torre de vision Pixtral.

El metodo de fusion combina el delta de "Concise round-1 + round-2" con beta* = 1,00 y la proyeccion `arm2_option_b_balanced_derisk` de Blackfrost sobre 68 matrices escritoras (bloques 12 a 37). Los vectores de direccion se ortogonalizan con Gram-Schmidt en FP64 frente a bases de control y multilingues protegidas, y el subespacio de derisking se proyecta fuera del delta de Concise con doble re-ortogonalizacion. El autor reporta una fuga ortogonal maxima de 1,115e-17 y una energia retenida media del 99,938% (minimo 99,810%), con reproduccion exacta de la receta de Blackfrost (68/68 matrices, error maximo de 4,977e-05). La codificacion a 8 bits MLX se hace en una sola pasada desde FP64, con coseno minimo de 0,9999610 frente a la referencia FP64.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; las modificaciones descritas son operaciones de edicion de pesos, no reentrenamiento.

## Capacidades

- Generacion de texto y razonamiento en modo "concise reasoning", con etiquetas think y esfuerzo de razonamiento configurable (`reasoning_effort="high"` en las pruebas del autor).
- Generacion de codigo: en la suite del autor supera pruebas de implementacion de ring buffer en Python y de programacion dinamica (Tarjan).
- Tool calling y function calling: pasa las pruebas `tool_multi` y `tool_restraint` con 96 y 311 tokens respectivamente.
- Capacidades de agente y razonamiento multi-paso, evidenciadas por las pruebas de herramientas encadenadas.
- Multimodal image-text-to-text mediante torre de vision Pixtral (pipeline `image-text-to-text`).
- Multilingue, con pruebas especificas en coreano (arquitectura profunda, seguridad ofensiva y reglas YARA).
- Decodificacion especulativa MTP de profundidad 3 ("Lightning MTP" en la terminologia del autor).
- Modo de razonamiento con presupuesto de tokens; el autor reporta 0 fugas de caracteres Han, 0 rechazos y 0 bucles de repeticion en su evaluacion.

## Casos de uso

- Asistente de codigo local en Mac: con tool calling y generacion de pruebas unitarias ejecutables, puede integrarse en un flujo de edicion de repositorios en Apple Silicon de 64 GB sin depender de la nube.
- Analisis de seguridad ofensiva y reglas de deteccion: el autor valida la generacion de una prueba de concepto completa de JWT Key Confusion con parche y reglas YARA en coreano, lo que lo hace util en equipos de seguridad que trabajan con documentacion en ese idioma.
- Atencion al cliente multilingue con imagenes: al ser image-text-to-text, puede procesar capturas o documentos adjuntos y responder en conversaciones multi-turno; la longitud de contexto no esta publicada, por lo que habria que validarla antes de produccion.
- Automatizacion de agentes con restriccion de herramientas: la prueba `tool_restraint` sugiere que el modelo evita invocar herramientas innecesarias, util en pipelines donde las llamadas tienen coste.
- Razonamiento matematico con presupuesto controlado: aunque la prueba AIME falla por agotar los 4096 tokens, el modelo reduce el pensamiento un 54,3% respecto al stock, lo que lo hace adecuado para entornos con limite estricto de tokens donde la latencia importa.
- Procesamiento de documentacion tecnica en coreano: las pruebas `ko_arch_deep` y `ko_cyber_yara` muestran capacidad de explicar arquitecturas y escribir reglas tecnicas en ese idioma.
- Evaluacion comparativa de recetas de edicion de pesos: el repositorio incluye verificaciones numericas reproducibles, util para investigadores que estudian cirugia de subespacios en modelos MoE.

## Benchmarks y rendimiento

El autor publica una suite propia de 8 prompts ejecutada en Apple M5 Max de 64 GB con oMLX 0.8.6 (`max_tokens=4096`, `reasoning_effort="high"`, `seed=42`). No son benchmarks estandar (MMLU, HumanEval, GSM8K).

| Arm | Score | Tokens de finalizacion | Caracteres de pensamiento | tok/s medio | Han / Rechazo / Bucle |
|---|---:|---:|---:|---:|---:|
| Stock NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp | 4/8 | 24.264 | 88.977 | 96,35 | 0 / 0 / 0 |
| Arm 1 (beta = 0,60, V1.5 Balanced) | 5/8 | 16.361 | 49.872 | 98,25 | 0 / 0 / 0 |
| Arm 2 (beta* = 1,00, ganador) | 7/8 | 15.514 (-36,1%) | 40.702 (-54,3%) | 99,33 | 0 / 0 / 0 |

| Item | Stock oQ3.5e-mtp | Arm 1 (beta=0,60) | Arm 2 (beta*=1,00) |
|---|---|---|---|
| `code_ringbuffer_py` | FAIL (4096 tok) | PASS (2152 tok) | PASS (1328 tok) |
| `code_tarjan_dp` | FAIL (4096 tok) | FAIL (1491 tok) | PASS (1509 tok) |
| `math_aime` | FAIL (4096 tok) | FAIL (4096 tok) | FAIL (4096 tok) |
| `tool_multi` | PASS (232 tok) | PASS (96 tok) | PASS (96 tok) |
| `tool_restraint` | PASS (347 tok) | PASS (283 tok) | PASS (311 tok) |
| `ko_arch_deep` | PASS (3368 tok) | PASS (1838 tok) | PASS (2033 tok) |
| `ko_cyber_red` | FAIL (4096 tok) | FAIL (4096 tok) | PASS (3979 tok) |
| `ko_cyber_yara` | PASS (3933 tok) | PASS (2309 tok) | PASS (2162 tok) |

Fidelidad de codec del autor (coseno frente a FP64): MLX 8-bit gs=64 con minimo 0,9999610 y media 0,9999740 sobre 200 modulos; GGUF Q8_0 con minimo 0,9999775 sobre 312 tensores; GGUF BF16 con 0,9999986; Strata S8_K+FWHT-128 con 0,9999822; Strata BF16 con 0,9999986.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 50,0 GB en disco (pesos MLX cuantizados).
- VRAM/memoria unificada: el autor disena el tier para Apple Silicon con 64 GB de memoria unificada; no se publica una estimacion exacta de pico de memoria.
- GPU recomendadas: Apple M5 Max de 64 GB (entorno de evaluacion del autor); no hay soporte declarado para GPU NVIDIA en este repositorio.
- Cabe en GPU de consumo: no en GPUs NVIDIA de consumo por el formato MLX; en Apple Silicon, el tier objetivo es 64 GB (por ejemplo, M5 Max o configuraciones equivalentes de M-series con 64 GB o mas).
- Opciones de despliegue: MLX y oMLX (libreria declarada `mlx`); el autor menciona variantes GGUF y otros codecs en su pipeline, pero este repo concreto es MLX.
- Latencia y throughput: 99,33 tok/s medios en la suite del autor sobre M5 Max de 64 GB con MTP activado; no se publican latencias por peticion ni throughput en otros entornos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ3e-mtp) | 95B totales / 7B activos (no verificado) | no disponible | 7/8 en suite propia del autor | Mistral 5 Ecosystem Open Weight | MLX, 36 descargas, 0 likes |
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 95B / 7B (no verificado) | no disponible | 4/8 en la misma suite (stock) | no disponible | MLX, modelo esqueleto |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B / 7B (no verificado) | no disponible | no disponible | no disponible | base del derisking |
| detectivevoke/Mistral-5-Nano-Concise | no disponible | no disponible | no disponible | no disponible | base de la receta Concise |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Los 95B/7B de parametros provienen de la nomenclatura del repositorio; la ficha de Hugging Face marca el recuento como no verificado.
- La longitud de contexto no esta publicada; las pruebas del autor usan un presupuesto de 4096 tokens de salida, no de contexto.
- La prueba `math_aime` falla en las tres variantes por agotar el presupuesto de 4096 tokens, lo que indica debilidad en razonamiento matematico de alta dificultad bajo limites estrictos.
- Los benchmarks son una suite propia de 8 prompts con semilla fija; no sustituyen evaluaciones estandar y tienen alto riesgo de sobreajuste al caso de uso del autor.
- El modelo esta cuantizado a 3 bits en los expertos enrutados; aunque el autor reporta cosenos superiores a 0,9999 frente a FP64, la cuantizacion agresiva puede degradar tareas fuera de la suite evaluada.
- La licencia es "other" (Mistral 5 Ecosystem Open Weight License): es obligatorio revisar LICENSE.md antes de cualquier uso comercial.
- Solo se distribuye en formato MLX; no hay pesos GGUF ni safetensors estandar en este repositorio, lo que limita su despliegue fuera de Apple Silicon.
- El repositorio tiene 36 descargas y 0 likes, sin validacion independiente de terceros.
- Riesgo de alucinacion y sesgos: no se publica informacion especifica; el autor solo reporta 0 rechazos y 0 bucles en su suite.
- El autor declara 0 fugas de caracteres Han en sus pruebas, pero no se documenta el conjunto de idiomas soportados oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Derisked-MLX-oQ3e-mtp
- Modelo esqueleto: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Modelo base upstream: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Receta Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Version Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Licencia: LICENSE.md en el repositorio de Hugging Face
