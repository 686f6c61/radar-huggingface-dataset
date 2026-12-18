# hexoxygen/qwen4-reap50-128exp-hmx

## Resumen

`hexoxygen/qwen4-reap50-128exp-hmx` es una cuantizacion GGUF derivada de `anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF`, a su vez basada en el modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. El autor aplica una poda de expertos conocida como REAP50 (retiene 128 de 256 expertos por capa en las 40 capas, manteniendo 8 activos) y una segunda cuantizacion agresiva (IQ2_XXS/Q1_0 en expertos, Q6_K en tensores no expertos) para reducir el peso a 5,93 GB (5,52 GiB) y hacerlo encajar en un limite de 5,99 GB pensado para despliegue en Hexagon HTP (NPU de Qualcomm).

El modelo esta orientado a inferencia en dispositivo con `llama.cpp` sobre Hexagon HTP o CPU, no a entrenamiento ni a servidores de gran escala. Su relevancia radica en demostrar una receta reproducible de poda + cuantizacion extrema para llevar un MoE de 35B a menos de 6 GB sin perder la estructura de activacion dispersa. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con poda REAP50 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (8 expertos activos por token) |
| Longitud de contexto | No disponible en la model card; los comandos de ejemplo usan `-c 31728` en HTP y `-c 16384` en CPU |
| Tipos de cuantizacion | IQ2_XXS (2,0625 bpw), Q1_0 (1,125 bpw), Q6_K (6,5625 bpw), IQ4_NL, BF16, F16, F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en dos ficheros; el segundo no esta en el repositorio) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 40 capas, 256 expertos por capa y 8 activos por token (35B totales, 3B activos). Sobre esa base, el autor aplica REAP50: retiene 128 de los 256 expertos por capa mediante puntuacion interna por capa (no global MAPLE), de modo que el modelo resultante tiene 40 capas x 128 expertos y sigue activando 8. No se documentan detalles del entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

La cuantizacion se realiza en dos pasos: primero se parte del fichero `Qwen4-35B-A3B-16GB-REAP50-UD-Q4_K_XL.gguf` (ya podado y en cuantizacion UD-Q4_K_XL) y despues se re-cuantiza con `llama-quantize --allow-requantize` usando una imatrix especifica de 128 expertos (`imatrix_k128_reap50.gguf`, 632 entradas, 628 chunks). Los expertos `ffn_down_exps` y los `ffn_gate/up_exps` de las capas 16-39 pasan a IQ2_XXS; los `ffn_gate/up_exps` de las capas 0-15 pasan a Q1_0; los 412 tensores no expertos Q8_0 pasan a Q6_K; el resto (embeddings, norms, router, SSM, PLE) se mantiene en su tipo original. El resultado son 881 tensores en el primer split de 5.928.153.632 bytes.

## Capacidades

- Generacion de texto autoregresiva con activacion dispersa MoE (8 de 128 expertos por token).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B, aunque degradados por la cuantizacion extrema (IQ2_XXS/Q1_0 en expertos).
- Soporte de tool calling y function calling: el comando de ejemplo usa `--jinja` y el autor menciona que reutiliza los parametros del "128exp TOOLF", lo que indica que la plantilla de chat y el modo herramienta del modelo base se conservan.
- Modo de razonamiento configurable mediante presupuesto (`--reasoning-budget 1024`) y sin preservacion de razonamiento (`--no-reasoning-preserve`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Ejecucion en Hexagon HTP (NPU) con `GGML_HEXAGON_OPFUSION` y offload de capas (`-ngl 99`), o en CPU pura (`-ngl 0`).

## Casos de uso

- Inferencia local en dispositivo con NPU Hexagon: el modelo esta disenado para caber en un limite de 5,99 GB y ejecutarse con `llama-server` sobre HTP, lo que permite desplegar un MoE de 35B en hardware movil o edge con aceleracion Qualcomm.
- Asistente de codigo en estaciones de trabajo sin GPU dedicada: con cuantizacion IQ2_XXS/Q6_K y modo CPU (`-ngl 0 -c 16384`), puede servir como asistente de autocompletado y chat tecnico en equipos con 8-16 GB de RAM.
- Agentes con tool calling en entornos locales: la conservacion de la plantilla Jinja y del modo herramienta permite integrar el modelo en flujos de agentes que invocan funciones, aunque con la precision reducida por la cuantizacion.
- Experimentacion en investigacion sobre poda de expertos: el repositorio incluye la imatrix recortada, el fichero de tipos por tensor y los comandos de reproduccion, lo que lo convierte en una referencia reproducible para estudiar el impacto de REAP50 en calidad.
- Prototipado de pipelines RAG con contexto medio (16K-32K tokens): los comandos de ejemplo configuran ventanas de 16.384 y 31.728 tokens, adecuadas para documentos tecnicos y conversaciones multi-turno.
- Evaluacion comparativa de cuantizaciones extremas: sirve como punto de partida para medir la perdida de calidad entre IQ2_XXS y configuraciones mas conservadoras (el autor menciona que existe una variante de 6,83 GB con todos los expertos en IQ2_XXS y no expertos en Q8_0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 5,52 GiB para el primer split; el segundo split (PLE, IQ4_NL) ocupa 11.520.258.240 bytes (unos 10,7 GiB), por lo que el conjunto completo requiere aproximadamente 16,3 GiB de almacenamiento. En ejecucion, el autor indica `-ot per_layer_token_embd=CPU`, lo que sugiere que el PLE se mantiene en CPU mientras el resto va a HTP.
- GPU/NPU recomendadas: Hexagon HTP (NPU Qualcomm) con `-dev HTP0`; en CPU, cualquier procesador con al menos 16 GB de RAM.
- Cabe en GPU consumer: no hay datos de ejecucion en GPU dedicada; el diseno apunta a NPU Hexagon o CPU.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-quantize`) con soporte Hexagon (`GGML_HEXAGON_OPFUSION`, `lib` y `/vendor/lib64`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los comandos de ejemplo fijan `-t 5` en HTP y `-t 8` en CPU, `-fa on`, `-ctk f16 -ctv f16` en HTP y `-ctk q8_0 -ctv q8_0` en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `hexoxygen/qwen4-reap50-128exp-hmx` | 35B totales / 3B activos (128 expertos por capa) | No disponible (ejemplos a 16K-32K) | Apache-2.0 | GGUF split en 2 ficheros; el segundo no esta en el repo | Cuantizacion IQ2_XXS/Q1_0/Q6_K, 5,52 GiB |
| `anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF` | 35B / 3B activos | No disponible | No disponible | GGUF | Modelo base del que deriva esta ficha |
| `AmSach/Qwen4-35B-A3B-MAPLE-GGUF` | 35B / 3B activos | No disponible | No disponible | GGUF | Poda global MAPLE en lugar de REAP por capa; comparte el split PLE |
| Qwen4-35B-A3B original | 35B / 3B activos (256 expertos) | No disponible | Apache-2.0 (segun licencia heredada) | Pesos originales | Sin poda ni cuantizacion extrema |

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS (2,0625 bpw) y Q1_0 (1,125 bpw) en los expertos degrada notablemente la calidad respecto al modelo base; no hay benchmarks que cuantifiquen la perdida.
- El repositorio no contiene el segundo split (`per_layer_token_embd.weight`, IQ4_NL, 11,52 GB); sin el, el modelo no carga. Hay que descargarlo de `AmSach/Qwen4-35B-A3B-MAPLE-GGUF` o del split `Qwen4-35B-A3B-UD-IQ2_S-00002-of-00002.gguf` y renombrarlo.
- La poda REAP50 reduce los expertos de 256 a 128 por capa con puntuacion interna por capa, no global; puede afectar de forma desigual a dominios especializados.
- Riesgo de alucinacion elevado por la combinacion de poda y cuantizacion extrema; no se recomienda para tareas de alta precision sin validacion.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue homogeneo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los splits intermedios pueden tener condiciones adicionales no detalladas en esta ficha.
- El despliegue en HTP requiere un entorno especifico (`llama.cpp` con soporte Hexagon, `LD_LIBRARY_PATH` a `lib` y `/vendor/lib64`, variables `LLAMA_MMAP_RANDOM` y `GGML_HEXAGON_OPFUSION`), lo que limita la portabilidad.
- El modelo no incluye pipeline declarado en Hugging Face y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hexoxygen/qwen4-reap50-128exp-hmx
- Modelo base: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF
- Repositorio MAPLE con el split PLE compartido: https://huggingface.co/AmSach/Qwen4-35B-A3B-MAPLE-GGUF
- `llama.cpp` (motor de inferencia y cuantizacion): https://github.com/ggml-org/llama.cpp
