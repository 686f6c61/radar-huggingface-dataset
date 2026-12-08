# doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw

## Resumen

`doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw` es una cuantizacion asimetrica de alta fidelidad del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario doth4580. Aplica una codificacion trellis de 16 estados (`L=16`) con asignacion de bits asimetrica y calibracion hessiana sobre las matrices de los expertos enrutados del MoE, manteniendo en BF16 intactas las subespacios criticas no enrutadas (embeddings, cabezal de salida, atencion hibrida, routers, expertos compartidos y el tronco de vision). El resultado comprime los 113,68 GB en BF16 hasta 32,13 GB (3,54x) con una perdida de perplejidad de solo -0,0405 respecto al BF16 de referencia.

El modelo base combina una arquitectura hibrida con 30 capas Gated DeltaNet (recurrentes) y 10 capas QSA de atencion completa con contexto de 1M tokens, un MoE de 256 expertos con top-8 y SwiGLU, conexiones residuales de 4 flujos (hyper-connections), embeddings por capa (PLE) de 128 dimensiones y un ViT de 27 capas para vision. La cuantizacion emplea el contenedor nativo TFP5 v5 / PWV5 v5 disenado para Tensor Cores Blackwell (GB10), lo que la hace especialmente relevante para desplegar un modelo de 35B con vision en hardware consumer de gama alta con 128 GiB de memoria unificada.

Esta variante concreta (tier "Pro", 3,33 bpw medios) se presenta como el punto de equilibrio de alta fidelidad de una escalera de cinco cuantizaciones, con 91,15% de acuerdo top-1 y KL de 0,09584 nats frente al BF16, lo que la situa como opcion para razonamiento largo y generacion de codigo donde la precision de los logits importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet (GDN) + 10 capas QSA de atencion completa, SwiGLU, 4-stream hyper-connections, PLE de 128 dim, ViT de 27 capas, MTP nativo |
| Parametros totales | 3.325.242.003 (segun safetensors del repo; el modelo base se denomina 35B-A3B) |
| Parametros activos | No disponible con precision (MoE top-8 sobre 256 expertos; el nombre del base sugiere ~3B activos) |
| Longitud de contexto | 1M tokens (segun la model card, capas QSA) |
| Tipos de cuantizacion | Trellis asimetrica TFQ5: 3,00 bpw en `gate_proj`, 3,50 bpw en `up_proj` y `down_proj`; PLE en NVFP4 a 4,50 bpw; resto en BF16 |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (contenedor TFP5 v5 / PWV5 v5), mas fichero `ple_ngram_nvfp4.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que intercala 30 capas Gated DeltaNet, un mecanismo recurrente con estado, con 10 capas de atencion completa QSA que habilitan el contexto de 1M tokens. La capa feed-forward es un MoE de 256 expertos con enrutamiento top-8 y activacion SwiGLU, acompanado de expertos compartidos con compuerta. Incorpora conexiones residuales de 4 flujos (hyper-connection mixers), una tabla de embeddings por capa (PLE) de 128 dimensiones con 160.003.584 filas, un ViT de 27 capas para entrada de imagen y un modulo MTP (multi-token prediction) nativo.

Esta publicacion no entrena el modelo, sino que lo cuantiza. La calibracion se realiza con un corpus de 384 x 1.024 = 393.216 tokens en cuatro dominios (prosa, codigo con tool calls, matematicas con razonamiento y chat), sin solapamiento de 32-gramas con el conjunto de evaluacion. La innovacion principal es la asignacion asimetrica de bits segun la sensibilidad de cada matriz del SwiGLU: `gate_proj` recibe 3,00 bpw porque su salida pasa por SiLU, que amortigua exponencialmente las preactivaciones negativas; `up_proj` y `down_proj` reciben 3,50 bpw por su participacion lineal y por las colas pesadas del producto bilineal. La cuantizacion de `down_proj` se calibra en una segunda etapa con la matriz hessiana post-cuantizacion. Se aplica un codificador trellis de 16 estados con decodificacion tipo Viterbi y verificacion XXH64 de las 31.488 matrices de expertos cuantizadas. El trabajo extiende los principios de SealKV desde MoEs de dos matrices con ReLU2 a MoEs de tres matrices con SwiGLU.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento mediante etiquetas think.
- Generacion y edicion de codigo, con soporte de tool calling en formato XML de Qwen4.
- Razonamiento matematico y problemas de varios pasos.
- Vision: entrada image-text-to-text gracias al ViT de 27 capas en BF16.
- Soporte de function calling y agentes con razonamiento encadenado.
- Contexto largo de hasta 1M tokens para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues en ingles, chino y codigo.
- Prediccion multi-token (MTP) nativa para decodificacion especulativa.

## Casos de uso

- Razonamiento largo y analisis de documentos: la ventana de 1M tokens permite procesar informes completos o bases de codigo extensas sin trocear, manteniendo la coherencia entre secciones.
- Generacion de codigo en produccion: el soporte de tool calling y el formato XML de Qwen4 permiten integrarlo en pipelines de CI/CD para revision, generacion de tests y correccion automatica.
- Agentes autonomos multi-paso: la combinacion de function calling, razonamiento con etiquetas think y contexto largo lo hace adecuado para tareas que requieren planificacion y ejecucion de herramientas.
- Asistente multimodal de soporte: al aceptar imagen y texto, puede interpretar capturas de pantalla, diagramas o documentos escaneados en flujos de atencion al cliente.
- Analisis de repositorios y migracion de codigo: con contexto de 1M tokens puede razonar sobre multiples ficheros y proponer refactorizaciones coherentes.
- Despliegue en estacion de trabajo con GB10: al ocupar 32,13 GB en el contenedor TFP5, cabe en un unico dispositivo de 128 GiB de memoria unificada, habilitando inferencia local de un modelo de 35B con vision.
- Evaluacion de fidelidad de cuantizaciones: util como referencia para comparar tecnicas de cuantizacion trellis frente a NVFP4 en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion (no benchmarks de tareas) evaluadas en FP64 sobre 64 x 1.024 secuencias y 65.472 predicciones, con 0 solapamiento de 32-gramas con el corpus de calibracion.

| Metrica | Este repo (3,33 bpw) | BF16 de referencia | NVFP4 (RadixArk) |
|---|---|---|---|
| Perplejidad (held-out) | 6,2206 (-0,0405) | 6,2611 (base) | no disponible |
| KL(T=1.0) | 0,09584 nats | 0 | no disponible |
| KL(T=0.7) | 0,13530 nats | 0 | no disponible |
| Acuerdo top-1 | 91,15% | 100% | no disponible |
| Tamano en disco | 32,13 GB | 113,68 GB | 46,92 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 32,13 GB para los pesos cuantizados, mas la tabla PLE en NVFP4 (11,52 GB) y overhead de activaciones y cache KV; en la practica requiere un dispositivo con al menos 48-64 GB de memoria para contexto moderado.
- GPU recomendadas: NVIDIA GB10 (Blackwell) con 128 GiB de memoria unificada, que es el objetivo de diseno del contenedor TFP5/PWV5; el formato depende de Tensor Cores Blackwell.
- En consumer GPU: cabe en un GB10 de 128 GiB; no es viable en RTX 4090 (24 GB) sin offload agresivo a SSD y CPU, y el soporte de TFP5 en GPUs no Blackwell no esta confirmado.
- Opciones de despliegue: el repo usa `library_name: custom`, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama o TGI; requiere el runtime especifico del autor. La model card menciona la opcion `--ple-offload ssd` para descargar la tabla PLE a disco.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia |
|---|---|---|---|---|---|
| Este repo (Asym-TFQ5 3,33 bpw) | 35B-A3B | 1M | Trellis asimetrica | 32,13 GB | Apache 2.0 |
| doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw | 35B-A3B | 1M | Trellis 4,00 bpw | 34,88 GB | Apache 2.0 |
| doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw | 35B-A3B | 1M | Trellis 3,00 bpw | 30,75 GB | Apache 2.0 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B-A3B | 1M | NVFP4 | 46,92 GB | no disponible |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B | 1M | ninguna | 113,68 GB | Apache 2.0 |

Frente a las variantes de la misma escalera, este tier ofrece mejor fidelidad que las de 3,00 bpw y 2,67 bpw a cambio de 1,4-2,6 GB adicionales. Frente a NVFP4, ocupa un 31,5% menos de disco con metricas de fidelidad reportadas por el autor, aunque no hay comparacion directa de tareas publicada.

## Limitaciones y advertencias

- El modelo solo soporta ingles, chino y codigo; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La cuantizacion introduce una degradacion medible: -0,0405 de perplejidad y 91,15% de acuerdo top-1, con perdida adicional en tareas de razonamiento sensible a los logits.
- El contenedor TFP5/PWV5 esta disenado para Tensor Cores Blackwell (GB10); no hay garantia de funcionamiento en GPUs anteriores ni en runtimes estandar.
- Requiere el runtime custom del autor; no es compatible con vLLM, llama.cpp, Ollama o TGI de forma directa.
- La tabla PLE ocupa 11,52 GB adicionales y puede necesitar offload a SSD en configuraciones ajustadas.
- El numero de parametros reportado por safetensors (3.325.242.003) no coincide con la denominacion "35B" del modelo base; conviene verificar el inventario real de pesos antes de dimensionar el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos derivados deben cumplir tambien las condiciones de Qwen.
- Solo 57 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4,00 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Variante 3,00 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Variante 2,67 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Variante 2,33 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional referenciado: https://arxiv.org/abs/2611.22019
