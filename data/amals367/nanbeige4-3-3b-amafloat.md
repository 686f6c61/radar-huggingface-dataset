# AmaLS367/Nanbeige4.3-3B-AmaFloat

## Resumen

Nanbeige4.3-3B-AmaFloat es una distribucion del modelo Nanbeige4.3-3B empaquetada en el formato propietario AmaFloat, un esquema de compresion sin perdidas de pesos BF16. No se trata de un finetune ni de una cuantizacion: los pesos son identicos bit a bit a los del modelo original, pero ocupan un 67,3 % del espacio en disco y reducen el consumo de VRAM en aproximadamente 2,2 GB. El autor de la distribucion es AmaLS367, mientras que el modelo base pertenece a Nanbeige.

El modelo base es un transformer con capas en bucle (looped transformer): sus 22 capas se ejecutan dos veces por token (`num_loops: 2`), lo que duplica el flujo de pesos por cada token generado. Por eso la compresion resulta especialmente relevante en este caso, ya que cada token recorre los pesos dos veces. La distribucion esta pensada para ejecutarse con el runtime AmaFloat, no con `transformers`.

La relevancia actual del artefacto es metodologica: demuestra que es posible comprimir pesos BF16 sin perdida de calidad (perplejidad identica en WikiText-2) mediante codificacion Huffman canonica del byte alto y decodificacion en registros dentro del kernel GEMV. El coste es un 20 % menos de velocidad de decodificacion en Tesla T4 y un tiempo de carga mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (looped transformer), 22 capas ejecutadas 2 veces por token |
| Parametros totales | 3B (aproximado, segun el nombre del modelo base; no se detalla el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica; compresion sin perdidas BF16 (formato `.amaf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (formato propio del runtime AmaFloat); convertible byte a byte a `.safetensors` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con reutilizacion de capas: 22 capas que se ejecutan dos veces por token, con una cache KV por pasada y una normalizacion final aplicada al residual entre pasadas (operacion `OP_NORM`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta distribucion es el formato AmaFloat: cada peso BF16 se descompone en byte alto (signo, exponente y bit superior de mantisa) y byte bajo (cola de mantisa). El byte alto se codifica con Huffman canonico con longitud limitada, aprovechando su baja entropia (~2,6 bits) en redes entrenadas, mientras que el byte bajo se almacena en crudo. La decodificacion se realiza en registros dentro del kernel GEMV, manteniendo el mismo orden de evaluacion FMA que el kernel BF16 estandar, lo que garantiza logits identicos. El modo `--hz` mantiene los pesos codificados en VRAM y ejecuta todo el paso de decodificacion en un unico kernel CUDA persistente.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, con modo chat en el runtime).
- Razonamiento y generacion de texto general, heredados del modelo base Nanbeige4.3-3B.
- Ejecucion con logits bit-identicos a los del checkpoint BF16 original.
- Verificacion de integridad: la herramienta `amafloat verify` decodifica los 201 tensores de los 2 shards y comprueba que coinciden con los bytes originales.
- Conversion reversible a `.safetensors` para su uso en otros runtimes.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Despliegue en GPU de 8 GB: el modelo completo ocupa 6706 MiB con `--hz`, frente a 8914 MiB en BF16, lo que permite ejecutarlo en tarjetas consumer donde la version BF16 no cabe.
- Investigacion sobre compresion de pesos: sirve como referencia reproducible para evaluar esquemas de compresion sin perdidas, ya que incluye verificacion bit a bit y comparativa de perplejidad.
- Entornos con VRAM limitada y tolerancia a menor velocidad: el 20 % de caida en decodificacion en T4 se compensa con 2,2 GB menos de memoria, util en servicios con multiples instancias por GPU.
- Prototipado en Google Colab gratuito: el notebook oficial permite ejecutar el modelo en una T4 sin necesidad de infraestructura propia.
- Validacion de pipelines de inferencia: la comparacion de logits y perplejidad frente a `transformers` BF16 permite auditar la fidelidad numerica de un runtime alternativo.
- Archivado y distribucion de checkpoints: el 67,3 % de tamano en disco reduce el coste de almacenamiento y transferencia de los pesos, con restauracion exacta posterior.
- Benchmarking de kernels CUDA memory-bound: el modelo sirve para medir el efecto de la decodificacion en registros sobre GPUs con distinto ancho de banda.

## Benchmarks y rendimiento

Datos medidos en Tesla T4 (16 GB, sm_75, Colab gratuito, driver 580.82, CUDA 13.0):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 8,340 GB | 5,616 GB (67,3 %) |
| Pesos GEMV en VRAM | 7953 MiB | 5487 MiB (−31 %) |
| VRAM, modelo completo | 8914 MiB | 6706 MiB |
| Decodificacion (batch 1, media de 3 rondas) | 18,7 tok/s | 15,0 tok/s |
| Perplejidad WikiText-2 (1023 tokens) | 25,0031 | 25,0031 (logits identicos) |
| Tiempo de carga (2 nucleos de CPU) | 43,1 s | 76,9 s |

Frente a `transformers` (misma T4, BF16, atencion eager): los mismos 5 tokens siguientes para el prompt por defecto (el 4.º y el 5.º intercambiados) y perplejidad 24,7929 frente a 25,0031 sobre los mismos 1023 tokens (NLL +0,3 %), atribuible al orden de suma sobre 44 pasadas de capa.

## Requisitos de hardware

- VRAM estimada: 6706 MiB para el modelo completo con `--hz`; 8914 MiB en BF16.
- GPU recomendadas: Tesla T4 (medida oficial), A100 y H100 para mayor throughput; requiere CUDA sm_75 o superior.
- GPU consumer: no cabe en 4 GB ni siquiera con `--hz`; si cabe en tarjetas de 8 GB o mas. En GPUs memory-bound como las RTX 30/40 de portatil, el autor indica que los mismos kernels decodifican entre un 7 y un 20 % mas rapido que BF16 en otros modelos, aunque este modelo solo se midio en T4.
- Despliegue: exclusivamente mediante el runtime AmaFloat (`amafloat-run`), compilado con Cargo. `transformers`, vLLM, llama.cpp, Ollama y TGI no cargan `.amaf` directamente; para usarlos hay que descomprimir a `.safetensors` con `amafloat decompress`.
- Latencia y throughput: 15,0 tok/s en T4 con `--hz`; carga de 76,9 s con 2 nucleos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-AmaFloat | 3B | no disponible | `.amaf`, convertible a safetensors | Apache 2.0 | Compresion sin perdidas, logits identicos, 6706 MiB VRAM |
| Nanbeige4.3-3B (base) | 3B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin comprimir, 8914 MiB VRAM, 18,7 tok/s en T4 |
| Otros modelos de 3B con cuantizacion (GGUF/AWQ/GPTQ) | ~3B | variable | GGUF, safetensors cuantizado | variable | Cuantizacion con perdida; no se dispone de comparativa directa en la informacion |

## Limitaciones y advertencias

- No es compatible con `transformers` ni con los runtimes de inferencia habituales; requiere el runtime AmaFloat y compilarlo desde el repositorio.
- La decodificacion con `--hz` es un 20 % mas lenta en T4; la ganancia de memoria tiene un coste en latencia en GPUs con poco computo por byte de ancho de banda.
- El tiempo de carga se casi duplica (76,9 s frente a 43,1 s con 2 nucleos de CPU).
- Solo se han publicado mediciones en Tesla T4; el rendimiento en otras GPU no esta verificado para este modelo.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en la documentacion disponible.
- El modelo base tiene 3B parametros, por lo que su capacidad de razonamiento y codigo es limitada en comparacion con modelos mayores.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base en su propia model card.
- El repositorio registra 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Nanbeige4.3-3B-AmaFloat
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md#nanbeige43-3b-looped-layers
- Licencia del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/README.md
