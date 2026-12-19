# ahrazzle/holosphere-v3-unified-sm86-15m

## Resumen

HoloSphere-V3 Unified 15M es un modelo de lenguaje de nivel byte (byte-level) de pequeno tamano desarrollado por Moissanite Labs / Foundation-0 y publicado bajo el identificador `ahrazzle/holosphere-v3-unified-sm86-15m`. Su propuesta principal no es la calidad conversacional, sino la investigacion de mecanismos de memoria de contexto largo: sustituye la tabla de embeddings aprendida por una transformada de Walsh-Hadamard fija y reemplaza la cache KV creciente por un estado recurrente de tamano constante, lo que permite operar de forma nativa con `T = 8192` tokens sin que el consumo de memoria crezca con la longitud de la secuencia.

La arquitectura `HoloSphereV3ForCausalLM` tiene `D=512`, `H=16`, `L=6`, `d_ff=800` y un vocabulario de `V=260` (bytes mas tokens especiales), con `15.234.817` parametros totales y `0` parametros de embedding de entrada. Los pesos se entrenan desde el primer paso en un formato cuantizado `A_16 Block-H4` de aproximadamente `4,50 bpw`, con codificacion Extended Hamming `[16, 11, 4]`, exportando `0` errores de sindrome. Es un checkpoint de investigacion para estudiar memoria de contexto largo y kernels CUDA de bajo nivel, no un asistente general ni un modelo de instrucciones.

El modelo se ejecuta en una unica GPU de consumo (NVIDIA RTX 3080 Laptop de 8 GiB) y su referencia en PyTorch tambien funciona en CPU. El compromiso declarado por el autor es explicito: alcanza `2,5832 BPB` en `T=8192` frente a `3,5933` del baseline RoPE-nGPT, pero entrena mas lento (`15.813,6 tok/s` frente a `39.260,5 tok/s`) y consume mas VRAM pico (`2.895,78` frente a `2.302,11 MiB`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `HoloSphereV3ForCausalLM` (transformer causal con inyeccion de bytes `H_256 x bent4`, holonomia Cayley `SU(2)` y estado recurrente Woodbury `O(1)`); `D=512`, `H=16`, `L=6`, `d_ff=800`, `V=260`, `C=32` |
| Parametros totales | `15.234.817` (metadatos del Hub: `1.528.256`; la model card declara `15.234.817` totales y no-embedding) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | `8192` tokens nativo, con memoria de estado `O(1)` |
| Tipos de cuantizacion | `A_16 Block-H4` Extended Hamming `[16, 11, 4]`, `4,50 bpw` (cuantizacion aplicada desde el paso 0 del entrenamiento, no posterior) |
| Idiomas soportados | Ingles (`en`) y codigo (`code`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (libreria `pytorch`); artefacto de `8.963.044 B`; SHA-256 verificado `aebf0f8f3465ab5e20e0370eabbb9e2e65da2a6bcdc36b54fbd1b3d3744d9323` |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 6 capas con atencion en espacio de caracteristicas (feature-space value-ring attention) combinada con una recurrencia Woodbury `Chunk32` en precision `FP32` para el estado `S_fast`. La entrada no usa tabla de embeddings: cada byte se proyecta mediante una transformada de Walsh-Hadamard enmascarada con `bent4` (Maiorana-McFarland), lo que produce un vector fijo de 256 dimensiones con `0` parametros de embedding y `0/2048` warps constantes. A esto se anade una convolucion causal en profundidad sobre bytes de `4*D = 2.048` parametros, estrictamente causal, con `0,0` de fuga de tokens futuros. La holonomia se calcula con una parametrizacion Cayley `SU(2)` sin funciones trigonometricas.

El entrenamiento se realiza con pesos cuantizados desde el paso 0 mediante `SiliquantA16BlockH4STE` (escalado ortonormal exacto `H_4 / 2`) y el optimizador `A16Int8ErrorFeedbackAdamW` (`beta_ef = 0.99`, histéresis `0,1*s`, `||ef||_inf <= 2*s`). La model card reporta `55` matrices de bloque y cabeza entrenadas en este regimen, `945.280` bloques y `0` errores de sindrome Extended Hamming, con `0,0` de deriva de desquantizacion. No se especifica el numero total de tokens de entrenamiento ni la composicion del dataset.

Como innovacion adicional, los kernels CUDA para Ampere `sm_86` incorporan recuperacion de fallos de memoria en caliente: reparacion SEC en linea `16/16` con `0,0` de deriva y rollback DED `1/1` mediante un digest `Pi_{t0}` de `16 B` que recupera `64/64` tokens exactos. El autor reporta `max |delta_logit| = 2.861e-06` en los kernels sin spill y `51/51` teoremas demostrados en Lean 4.36.0 con `0` axiomas `Classical.choice`.

## Capacidades

- Generacion de texto a nivel de byte (prediccion del siguiente byte), no de subpalabras.
- Modelado de contexto largo nativo de hasta `8192` tokens con memoria de estado constante (`0,8906 MiB` frente a `192,0 MiB` de cache KV RoPE para `B=2, T=8192`, factor `215,58x`).
- Modelado de codigo como secuencia de bytes (el tag de idioma incluye `code`), sin tokenizador BPE.
- Ejecucion en una unica GPU de consumo y en CPU mediante la referencia PyTorch portable.
- Recuperacion de errores de memoria en los kernels CUDA `sm_86` (SEC en linea y rollback DED de `16 B`).
- No dispone de soporte documentado de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento. La model card indica explicitamente que no es un asistente general ni un modelo de seguimiento de instrucciones.

## Casos de uso

- Investigacion de memoria de contexto largo: el modelo sirve como banco de pruebas para comparar mecanismos de estado recurrente `O(1)` frente a cache KV clasica, midiendo BPB a `T=8192` con un presupuesto de memoria fijo.
- Desarrollo y validacion de kernels CUDA: los kernels `sm_86` con reparacion SEC/DED en linea permiten estudiar tecnicas de tolerancia a fallos en inferencia bare-metal sobre Ampere.
- Experimentos de cuantizacion desde el paso 0: al entrenar directamente en `A_16 Block-H4` a `4,50 bpw`, es util para evaluar tecnicas de quantizacion consciente durante el entrenamiento (QAT) con codigos de correccion de errores.
- Prototipado de modelos byte-level: al carecer de tokenizador, simplifica pipelines de investigacion sobre modelado de texto y codigo sin dependencias de vocabulario BPE.
- Docencia y reproduccion de resultados: el checkpoint es pequeno (`8.963.044 B`) y cabe en una RTX 3080 Laptop de 8 GiB o en CPU, lo que facilita reproducir experimentos academicos de arquitectura.
- Evaluacion de tecnicas de inyeccion de entrada sin embeddings: la proyeccion Walsh-Hadamard `bent4` es un caso de estudio concreto para comparar alternativas a las tablas de embedding aprendidas.
- Pruebas de inferencia en entornos con restricciones de memoria: el estado constante de `0,8906 MiB` permite escenarios donde la cache KV creciente seria inviable, aunque con la calidad limitada propia de un modelo de 15M.

## Benchmarks y rendimiento

| Metrica | HoloSphere-V3 Unified 15M | RoPE-nGPT (baseline) |
|---|---|---|
| BPB a `T=8192` | `2,5832` | `3,5933` |
| Diferencia de BPB | `-1,0102` | referencia |
| Velocidad de entrenamiento | `15.813,6 tok/s` | `39.260,5 tok/s` (FlashAttn) |
| VRAM pico de entrenamiento | `2.895,78 MiB` | `2.302,11 MiB` |
| Memoria de estado / cache a `B=2, T=8192` | `0,8906 MiB` | `192,0 MiB` (cache KV RoPE) |
| Compresion de cache | `215,58x` | referencia |
| Decodificacion | `2.138,5 tok/s` | no disponible |
| Prefill | `74.163,44 tok/s` | no disponible |
| `max |delta_logit|` (kernels) | `2.861e-06` | no disponible |
| Paridad de exportacion | `4.768e-06` | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son metricas internas del autor sobre perplejidad en bits por byte y rendimiento de kernels, no evaluaciones de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa `8.963.044 B` (aproximadamente 8,5 MiB) a `4,50 bpw`; el estado recurrente anade `0,8906 MiB` a `B=2, T=8192`, por lo que la huella total es muy reducida (del orden de decenas de MiB incluyendo activaciones y buffers).
- GPU recomendadas: NVIDIA RTX 3080 Laptop de 8 GiB es el hardware de referencia declarado; los kernels estan escritos para Ampere `sm_86` (familia RTX 30 y A100/A10 con `sm_86`/`sm_80` segun compatibilidad de compilacion). No se documentan requisitos para H100.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos pocos GiB de VRAM; la referencia PyTorch tambien se ejecuta en CPU.
- Opciones de despliegue: el repositorio usa la libreria `pytorch` y kernels CUDA propios (`Moissanite-Labs/silikernels`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato `safetensors` es compatible con cargadores PyTorch estandar, pero la arquitectura `HoloSphereV3ForCausalLM` requiere codigo del repositorio `Moissanite-Labs/holosphere`.
- Latencia y throughput: `2.138,5 tok/s` en decodificacion y `74.163,44 tok/s` en prefill segun la model card; el entrenamiento rinde `15.813,6 tok/s`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloSphere-V3 Unified 15M | `15.234.817` | `8192` nativo, estado `O(1)` | Byte-level, sin embeddings, cuantizacion desde paso 0 | Apache 2.0 | Hugging Face (`ahrazzle/holosphere-v3-unified-sm86-15m`) |
| RoPE-nGPT (baseline del autor) | no disponible | no disponible | Transformer con RoPE y cache KV clasica | no disponible | baseline interno, no publicado como checkpoint |
| Modelos byte-level de ~15M (p. ej. variantes GPT-2 pequenas) | ~15-20M | tipicamente 1024 | Byte-level o BPE con embeddings aprendidos | variable | no disponible como comparacion directa en la informacion proporcionada |

La comparativa se limita al baseline RoPE-nGPT declarado por el autor, que es el unico punto de referencia con cifras publicadas en la model card. No se dispone de datos de benchmarks cruzados con modelos de terceros.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente que no es un asistente general ni un modelo de seguimiento de instrucciones; no debe usarse como chatbot ni en tareas de instruccion sin ajuste.
- Vocabulario byte-level de `V=260`: la generacion es byte a byte, lo que limita la eficiencia y la calidad respecto a modelos con tokenizador subword del mismo tamano.
- Idiomas: solo ingles (`en`) y codigo (`code`); no hay soporte multilingue documentado.
- Sesgos: no se documentan analisis de sesgos; al entrenarse sobre datos no especificados, se heredan los sesgos de esa distribucion, desconocida.
- Alucinacion: no se reportan evaluaciones de factualidad; en un modelo de 15M el riesgo de contenido incoherente es alto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de avisos; no obstante, la ausencia de garantias y el caracter de investigacion desaconsejan uso en produccion sin evaluacion previa.
- Dependencia de hardware: los kernels optimizados apuntan a Ampere `sm_86`; en otras arquitecturas hay que recurrir a la referencia PyTorch, con rendimiento no documentado.
- Compromiso de rendimiento: el modelo entrena mas lento y con mayor VRAM pico que el baseline RoPE-nGPT, segun el propio autor.
- Metadatos inconsistentes: el Hub declara `1.528.256` parametros de pesos mientras la model card declara `15.234.817`; conviene verificar el checkpoint antes de integrarlo.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/holosphere-v3-unified-sm86-15m
- Coleccion Aletheia (arquitecturas geometricas): https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- Repositorio de arquitectura y pruebas formales: https://github.com/Moissanite-Labs/holosphere
- Repositorio de kernels: https://github.com/Moissanite-Labs/silikernels
- Perfil del autor: https://huggingface.co/ahrazzle
