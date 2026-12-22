# ahrazzle/holosphere-v4-monarch2-sm86-15m

## Resumen

HoloSphere-V4 Monarch-2 15M es un modelo de lenguaje a nivel de byte (byte-level) de 15,1 millones de parametros desarrollado por Moissanite Labs / Foundation-0 y publicado bajo el identificador `ahrazzle/holosphere-v4-monarch2-sm86-15m`. Su rasgo diferencial es que no almacena tablas de vocabulario en memoria HBM ni para la entrada ni para la salida: la proyeccion byte-a-vector se calcula en tiempo de ejecucion a partir de un patron Walsh-Hadamard fijo, y la proyeccion de salida se factoriza en dos bloques de 16x16 residentes en memoria compartida (SMEM) de la CTA.

La arquitectura es un transformer causal de 6 capas con dimension oculta D=512, 16 cabezas de atencion y d_ff=800, con vocabulario de 256 bytes. El backbone se empaqueta en formato A_16 Block-H4 a 4,5 bits por peso con correccion de errores Hamming extendida, lo que reduce el checkpoint a 8,9 MB. El modelo esta pensado como checkpoint de investigacion para inferencia eficiente y verificacion de hardware (GPU sm_86, RTX 3080 Laptop), no como asistente general.

Su relevancia radica en el compromiso que documenta el propio autor: alcanza 2,7412 BPB en T=8192 frente a 3,5933 de RoPE-nGPT, pero empeora en +0,1581 BPB respecto a la variante HoloSphere-V3 con cabeza densa. Es decir, sacrifica algo de calidad a cambio de un consumo de VRAM pico de 24,81 MiB y una velocidad de 1.863 tok/s en crudo (2.146 tok/s con CUDA Graph) sobre una unica GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HoloSphereV4ForCausalLM (transformer causal, D=512, H=16, L=6, d_ff=800, vocab_size=256) |
| Parametros totales | 15.110.144 (metadatos Hub: 1.524.224 pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a T=8192) |
| Tipos de cuantizacion | Backbone A_16 Block-H4 a 4,5 bpw con Hamming extendido [16, 11, 4]; cabeza Monarch-2 en FP16 |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8.904.848 B, 4,5 bpw backbone) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 6 capas con dimension 512, 16 cabezas y dimension de feed-forward 800, operando sobre un vocabulario de 256 bytes. La innovacion principal esta en las dos proyecciones de vocabulario. La entrada no almacena los 256 vectores de byte: los genera analiticamente mediante un patron Walsh-Hadamard `H_256 x bent4` escalado por 1/sqrt(32) (con M·M^T = 8I), seguido de una convolucion depthwise causal estricta de 2.048 parametros con kernel 4, que acota los IDs de entrada a [0, 259]. La salida sustituye la matriz densa D x V por una proyeccion Monarch 16x16 en dos etapas, en FP16, con 8.448 parametros (16.896 B) residentes en SMEM, una matriz H_256 ortonormal unitaria (±1/16), un sesgo de unigramas de 512 B y un FWHT_256 x bent4 sin matrices mediante warp-shuffle.

El backbone empaqueta las 54 capas lineales en formato A_16 Block-H4 (936.960 bloques, 0 errores de sindrome) desde el primer paso de entrenamiento (Step-0). El entrenamiento se realizo en 600 pasos sobre 19.660.800 tokens UTF-8 con semilla 2026, usando un corpus multidisciplinar de licencia abierta: wikitext-2-raw-v1, stdlib de Python, SymPy/SciPy/NumPy y codigo de sistemas Apache-2.0/MIT. La cabeza Monarch-2 se ejecuta en 27 registros, 1 recurso de barrera de CTA, 20.480 B de SMEM y 0 bytes de stack/spills, sin instrucciones LDL/STL. El modelo incluye verificacion de digests SHA-256 en memoria antes de construir los pesos (libre de TOCTOU) y recuperacion en caliente de fallos SEC (16/16, deriva 0,0) y DED (1/1, 64/64 tokens exactos) mediante rollback de 16 bytes.

## Capacidades

- Generacion de texto a nivel de byte en ingles y codigo fuente.
- Razonamiento basico y modelado de secuencias cortas (evaluado hasta T=8192).
- Generacion de codigo en dominios de Python stdlib, computacion cientifica (SymPy/SciPy/NumPy) y codigo de sistemas.
- Inferencia de baja latencia con CUDA Graph sobre GPU sm_86.
- Verificacion de integridad de pesos en tiempo de carga (receipts SHA-256).
- Recuperacion de errores de hardware en caliente (SEC/DED).
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Investigacion en arquitecturas con vocabulario implicito: sirve como referencia reproducible para estudiar el impacto de eliminar tablas de embedding y head densas en el consumo de VRAM y la calidad resultante.
- Verificacion de hardware y tolerancia a fallos: los receipts SHA-256 y la recuperacion SEC/DED en sm_86 permiten validar pipelines de inferencia con deteccion de corrupcion de pesos.
- Prototipado de inferencia en GPU de consumo: con 24,81 MiB de VRAM pico y 1.863 tok/s en crudo, es adecuado para experimentos de decodificacion en portatiles con RTX 3080 Laptop sin ocupar memoria.
- Benchmarking de cuantizacion a 4,5 bpw: el formato A_16 Block-H4 con Hamming extendido permite comparar esquemas de correccion de errores frente a cuantizacion estandar.
- Generacion de codigo en dominios acotados: al haberse entrenado con stdlib de Python y librerias cientificas, puede usarse como baseline en tareas de autocompletado de fragmentos cortos en esos dominios.
- Educacion y demostracion de transformers a nivel de byte: el tamano de 15M y la ruta de referencia en PyTorch facilitan la inspeccion del flujo completo sin infraestructura de gran escala.
- Evaluacion de BPB como metrica: util para comparar modelos byte-level frente a token-level en tareas de compresion y modelado de lenguaje.

## Benchmarks y rendimiento

| Metrica | HoloSphere-V4 Monarch-2 15M | RoPE-nGPT | HoloSphere-V3 (cabeza densa) |
|---|---|---|---|
| BPB a T=8192 | 2,7412 | 3,5933 | 2,5831 (inferido de +0,1581 BPB) |
| Diferencia vs V3 | +0,1581 BPB | No disponible | Referencia |
| Tokens/s (crudo, RTX 3080) | 1.863,17 | No disponible | No disponible |
| Tokens/s (CUDA Graph) | 2.145,83 | No disponible | No disponible |
| VRAM pico | 24,81 MiB | No disponible | No disponible |
| Consumo | 43,43 W; 0,02029 J/tok | No disponible | No disponible |
| Paridad de exportacion | 64/64 (2,861e-6) | No disponible | No disponible |
| Paridad sm_86 | 64/64 (1,907e-6) | No disponible | No disponible |

Evaluado en 600 pasos de entrenamiento (19.660.800 tokens UTF-8, semilla 2026) con evaluacion exacta de cabeza FP16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,81 MiB pico en RTX 3080 Laptop segun el autor; el checkpoint ocupa 8,9 MB en disco.
- GPU recomendadas: NVIDIA RTX 3080 Laptop (sm_86); cualquier GPU Ampere o superior con soporte CUDA.
- Cabe en GPU de consumo: si, con margen amplio; el modelo completo cabe en practicamente cualquier GPU moderna.
- Opciones de despliegue: ruta nativa PyTorch con kernels CUDA sm_86 del repositorio Moissanite-Labs/kernels; existe una ruta de referencia en PyTorch para portabilidad. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.863,17 tok/s en crudo y 2.145,83 tok/s con CUDA Graph sobre RTX 3080 Laptop; 43,43 W y 0,02029 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloSphere-V4 Monarch-2 15M | 15,1M | No disponible (evaluado a 8192) | 2,7412 BPB a T=8192 | Apache 2.0 | Hugging Face |
| HoloSphere-V3 (cabeza densa) | ~15M | No disponible | 2,5831 BPB a T=8192 (inferido) | Apache 2.0 | Hugging Face (coleccion del autor) |
| RoPE-nGPT (referencia del autor) | No disponible | No disponible | 3,5933 BPB a T=8192 | No disponible | No disponible |

La comparativa se limita a las referencias publicadas por el propio autor en la model card. No se dispone de datos de modelos externos de tamano comparable (por ejemplo, GPT-2 small o TinyLlama) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor lo describe como checkpoint de investigacion para inferencia eficiente y verificacion de hardware, no como asistente general.
- Calidad inferior a HoloSphere-V3 en +0,1581 BPB a T=8192; el ahorro de memoria tiene un coste medible en modelado.
- Entrenado solo con 19,66 millones de tokens en 600 pasos, lo que limita severamente su cobertura linguistica y factual.
- Idiomas soportados: solo ingles y codigo; no hay soporte multilingue documentado.
- Riesgo alto de alucinacion y de generar texto incoherente fuera de los dominios de entrenamiento (wikitext, stdlib de Python, librerias cientificas, codigo de sistemas).
- Longitud de contexto maxima no documentada; las evaluaciones se realizan a T=8192 pero no se especifica el limite de entrenamiento.
- Sin soporte de tool calling, function calling, agentes, vision ni audio.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el autor no ofrece soporte ni mantenimiento.
- Dependencia de kernels CUDA especificos para sm_86 para alcanzar el rendimiento declarado; la ruta de referencia en PyTorch es mas lenta.
- Los receipts de verificacion SHA-256 y la recuperacion SEC/DED son parte del diseno, pero su correcto funcionamiento depende de la implementacion de los kernels del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/holosphere-v4-monarch2-sm86-15m
- Variante mlabs: https://huggingface.co/ahrazzle/Holosphere-v4-Monarch2-sm86-15M-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- Repositorio de arquitectura: https://github.com/Moissanite-Labs/holosphere
- Repositorio de kernels: https://github.com/Moissanite-Labs/kernels
- Perfil del autor: https://huggingface.co/ahrazzle
