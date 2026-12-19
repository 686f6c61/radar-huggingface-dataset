# ahrazzle/holosphere-v4-monarch2-sm86-15m

## Resumen

HoloSphere-V4 Monarch-2 15M es un modelo de lenguaje a nivel de byte desarrollado por Moissanite Labs / Foundation-0 (publicado bajo el usuario ahrazzle en Hugging Face). Se trata de un checkpoint de investigacion orientado a inferencia eficiente y verificacion de hardware, no a un asistente general. Su propuesta tecnica central es eliminar por completo las tablas de vocabulario almacenadas en HBM, tanto de entrada como de salida: la proyeccion byte-a-vector se calcula al vuelo mediante un patron Walsh-Hadamard fijo, y la proyeccion de salida se factoriza en dos bloques de 16x16 residentes en memoria compartida (SMEM) de la CTA.

El modelo tiene 15.110.144 parametros (metadatos del Hub: 1.524.224 en pesos completos), arquitectura `HoloSphereV4ForCausalLM` con D=512, H=16, L=6, d_ff=800 y vocab_size=256, y un backbone cuantizado a 4,5 bits por peso con correccion de errores (A_16 Block-H4). El checkpoint ocupa 8.904.848 bytes. Se ejecuta en una unica GPU de consumo (NVIDIA RTX 3080 Laptop) con un pico de 24,81 MiB de VRAM asignada.

Su relevancia actual es doble: por un lado, demuestra que es posible reducir drasticamente la huella de memoria de las capas de vocabulario en modelos de lenguaje; por otro, incorpora mecanismos de verificacion de integridad (digests SHA-256 comprobados en memoria antes de construir los pesos) y recuperacion de fallos de hardware en caliente, con rollback de 16 bytes. El coste de esta eficiencia es una perdida de calidad medible: 2,7412 BPB a T=8192 frente a 3,5933 de RoPE-nGPT, pero +0,1581 BPB peor que HoloSphere-V3 con cabeza densa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HoloSphereV4ForCausalLM (transformer causal a nivel de byte, D=512, H=16, L=6, d_ff=800, vocab_size=256) |
| Parametros totales | 15.110.144 (metadatos del Hub: 1.524.224 en pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a T=8192; no se especifica la ventana maxima) |
| Tipos de cuantizacion | Backbone A_16 Block-H4 a 4,5 bpw con Extended Hamming [16, 11, 4]; cabeza Monarch-2 en FP16 |
| Idiomas soportados | ingles (en) y codigo (code) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8.904.848 B, 4,5 bpw en el backbone) |

## Arquitectura y entrenamiento

El modelo sigue el diseno HoloSphere-V3 y sustituye las tablas de vocabulario convencionales por mecanismos analiticos. En la entrada, la inyeccion de bytes se realiza mediante `H_256 x bent4` escalado por 1/sqrt(32) (con M·Mᵀ = 8I), seguida de una convolucion depthwise estrictamente causal de 2.048 parametros con kernel=4, que acota los IDs de entrada a [0, 259]. En la salida, la proyeccion densa D x V se reemplaza por una proyeccion Monarch-16x16 en dos etapas, residente en SMEM (8.448 parametros en FP16 = 16.896 B), con una matriz H_256 ortonormal unitaria (±1/16), un sesgo de unigramas de bytes de 512 B y un FWHT_256 x bent4 sin matrices mediante warp-shuffle.

El backbone empaqueta 54 capas lineales en 936.960 bloques A_16 Block-H4 con 0 errores de sindrome, aplicado desde el primer paso de entrenamiento (Step-0). La cabeza Monarch-2 se ejecuta en 27 registros, con 1 recurso de barrera CTA, 20.480 B de SMEM, 0 B de stack/spills y 0 instrucciones LDL/STL. El entrenamiento se realizo durante 600 pasos sobre 19.660.800 tokens UTF-8 (seed=2026) con un corpus multidisciplinar de licencia abierta: wikitext-2-raw-v1, biblioteca estandar de Python, SymPy/SciPy/NumPy y codigo de sistemas con licencias Apache-2.0 y MIT. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto a nivel de byte en ingles y codigo.
- Modelado de lenguaje autorregresivo con prediccion del siguiente byte.
- Inferencia de bajo consumo de memoria: 0 B de tablas de vocabulario en HBM para entrada y salida.
- Verificacion de integridad en memoria: `from_pretrained` comprueba digests SHA-256 de `config.json`, `model.safetensors`, `verification_receipt.json` y `ptxas_v4_head_zero_spill_receipt.json` antes de construir los pesos.
- Recuperacion de fallos de hardware en caliente: el codigo `sm_86` se recupera de 16/16 fallos SEC (0,0 drift) y de 1/1 fallo DED (64/64 tokens exactos mediante 16 B Pi_{t0}).
- Ruta de referencia en PyTorch para portabilidad.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en eficiencia de memoria de vocabulario: el modelo sirve como banco de pruebas para validar tecnicas de inyeccion analitica de bytes y cabezas de salida factorizadas en modelos de lenguaje, comparando su BPB frente a baselines como RoPE-nGPT y HoloSphere-V3.
- Verificacion de hardware y tolerancia a fallos: los mecanismos de comprobacion de digests y recuperacion de fallos SEC/DED permiten usarlo en experimentos de fiabilidad de memoria en GPUs `sm_86`, midiendo drift y exactitud de recuperacion.
- Inferencia en GPU de consumo: con 24,81 MiB de pico de VRAM en una RTX 3080 Laptop, es adecuado para prototipos de generacion de byte en entornos con recursos muy limitados, como portatiles o dispositivos embebidos con CUDA.
- Evaluacion de decodificacion especulativa y CUDA Graphs: la diferencia entre 1.863,17 tok/s en bruto y 2.145,83 tok/s con CUDA Graph lo convierte en un caso de estudio para medir el impacto de la captura de grafos en modelos pequenos.
- Reproduccion de resultados academicos: al publicar digests SHA-256 verificados y semilla de entrenamiento (seed=2026), permite reproducir el entrenamiento de 600 pasos sobre el corpus descrito y validar los 2,7412 BPB a T=8192.
- Benchmarking de kernels CUDA: los repositorios de kernels asociados (Moissanite-Labs/silikernels) y las metricas de registros, SMEM y spills (0 LDL/STL) lo hacen util como caso de prueba para optimizacion de kernels en `sm_86`.

## Benchmarks y rendimiento

| Metrica | HoloSphere-V4 Monarch-2 15M | RoPE-nGPT | HoloSphere-V3 (cabeza densa) |
|---|---|---|---|
| BPB a T=8192 | 2,7412 | 3,5933 | 2,5831 (inferido de +0,1581 BPB) |
| Tokens/s en bruto (RTX 3080) | 1.863,17 | no disponible | no disponible |
| Tokens/s con CUDA Graph | 2.145,83 | no disponible | no disponible |
| Paridad de exportacion | 64/64 (2,861e-6) | no disponible | no disponible |
| Paridad `sm_86` | 64/64 (1,907e-6) | no disponible | no disponible |
| Potencia | 43,43 W; 0,02029 J/tok | no disponible | no disponible |

Evaluacion realizada durante 600 pasos de entrenamiento (19.660.800 tokens UTF-8, seed=2026) con evaluacion exacta de la cabeza en FP16 sobre el corpus multidisciplinar descrito. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24,81 MiB de pico asignado en inferencia segun el autor; el checkpoint pesa 8.904.848 B.
- GPU recomendadas: NVIDIA RTX 3080 Laptop (verificado por el autor); cualquier GPU con arquitectura `sm_86` o superior compatible con CUDA. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, verificado en RTX 3080 Laptop.
- Opciones de despliegue: ruta nativa CUDA `sm_86` con CUDA Graphs y ruta de referencia en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.863,17 tok/s en bruto y 2.145,83 tok/s con CUDA Graph; consumo de 43,43 W y 0,02029 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB (T=8192) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloSphere-V4 Monarch-2 15M | 15.110.144 | no disponible | 2,7412 | Apache 2.0 | Hugging Face |
| HoloSphere-V3 (cabeza densa) | no disponible | no disponible | 2,5831 (inferido) | Apache 2.0 | Coleccion del autor en Hugging Face |
| RoPE-nGPT | no disponible | no disponible | 3,5933 | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de parametros, contexto ni licencia de RoPE-nGPT ni del tamano exacto de HoloSphere-V3. Frente a V3, Monarch-2 sacrifica 0,1581 BPB a T=8192 a cambio de una cabeza de salida de 16.896 B en SMEM en lugar de una matriz densa D x V.

## Limitaciones y advertencias

- Es un checkpoint de investigacion para inferencia eficiente y verificacion de hardware, no un asistente general; no debe usarse como chatbot ni para tareas de produccion orientadas a usuario final.
- Perdida de calidad frente a la variante de cabeza densa: +0,1581 BPB a T=8192 respecto a HoloSphere-V3.
- Entrenamiento muy corto (600 pasos, 19,66 M tokens), lo que limita la cobertura y la calidad del modelo en dominios fuera del corpus descrito.
- Solo soporta ingles y codigo; no hay capacidades multilingues documentadas.
- No se documenta la longitud maxima de contexto; las evaluaciones se realizan a T=8192 y no se garantiza el comportamiento mas alla.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo a nivel de byte de 15M de parametros, la generacion coherente de texto largo es limitada.
- El rendimiento publicado (tok/s, VRAM, potencia) corresponde a una RTX 3080 Laptop con arquitectura `sm_86`; no hay datos de otras GPU.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de idoneidad para produccion.
- La ruta de referencia en PyTorch existe para portabilidad, pero no se documenta su rendimiento ni su paridad numerica completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/holosphere-v4-monarch2-sm86-15m
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- Repositorio GitHub (arquitectura y pruebas formales): https://github.com/Moissanite-Labs/holosphere
- Repositorio de kernels: https://github.com/Moissanite-Labs/silikernels
- Perfil del autor: https://huggingface.co/ahrazzle
