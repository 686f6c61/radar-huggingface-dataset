# Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120

## Resumen

Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120 es una cuantizacion extrema del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario Grawnch bajo el esquema propietario "Weave" (WV-v6.3) combinado con una fase de co-destilacion global E2E de una epoca sobre 524.000 tokens frente al profesor original en BF16. El modelo base es un transformer hibrido de tipo MoE con 180.000 millones de parametros totales, 48 capas hibridas GDN/QSA, 512 expertos enrutados mas 1 compartido y un mecanismo de cuatro flujos mHC.

La relevancia de esta publicacion reside en el nivel de compresion: reduce los pesos en GPU a 42,97 GB (71,77 GB contando el modulo PLE en Q4_0 y el drafter especulativo DFlash2) manteniendo una divergencia KL de 0,176 frente al BF16 puro en una validacion ciega de 16.376 tokens, lo que supone una mejora del 43,6 % respecto a la version WV-v6 previa y supera al cuantizado UD-Q2_0 de Unsloth. Esta pensado para ejecutarse en GPUs Blackwell con arquitectura sm_120a, como la RTX PRO 6000 de 96 GB, y tambien admite sm_86 y sm_89 mediante el runtime universal wv_runtime.

La ficha describe una cuantizacion, no un modelo fundacional nuevo: hereda las capacidades del Qwen3.8-Flash-Next original, pero las condiciones de despliegue, licencia y rendimiento vienen determinadas por el formato Weave y el runtime propietario del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 48 capas GDN/QSA, 512 expertos enrutados + 1 compartido, 4 flujos mHC |
| Parametros totales | 180.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificado en prefill (16,7K needle recall 3/3); max-seq configurable en runtime (ejemplo 8192) |
| Tipos de cuantizacion | Weave WV-v6.3 a 2,45 bpw; VQ-4096 4D en expertos calientes, VQ8 4-coset en expertos frios, prelude L00-L07 a >= 3,00 bpw, Top-24 SVD, lm_head PQ-1 en BF16 puro, PLE en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado), runtime wv_runtime v1.5.11+ |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE hibrida con 48 capas que alternan atencion GDN (Gated Delta Network, lineal) y QSA (atencion cuadratica), 512 expertos enrutados mas uno compartido y un esquema de cuatro flujos mHC. Esta cuantizacion no reentrena el modelo desde cero: parte de los pesos BF16 originales y aplica una pipeline de compresion por etapas que combina cuantizacion vectorial de 4096 entradas en 4 dimensiones para los expertos mas activos, VQ8 de 4 cosets para los expertos frios, un prelude de capas L00-L07 mantenido a 3,00 bpw o superior, descomposicion SVD truncada a rango 24 y un lm_head en BF16 puro con cuantizacion PQ-1.

Sobre esa base se ejecuta una fase de co-destilacion global E2E de una epoca con 524.000 tokens frente al profesor BF16, sin anadir overhead de almacenamiento. El paquete incluye ademas un drafter especulativo DFlash2 autocontenido y un modulo PLE (probablemente embeddings posicionales o de lookup extendido) cuantizado en Q4_0 que ocupa 28,80 GB. El resultado es un artefacto autocontenido que no requiere el modelo original para inferencia, aunque si el runtime wv_runtime para deserializar el formato Weave.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (hasta 32K tokens verificados en prefill).
- Razonamiento matematico y generacion de codigo, con la mayor fidelidad relativa al BF16 en el conjunto SelfGen_MathCode (KLD 0,036, Top-1 92,62 %).
- Decodificacion especulativa integrada mediante DFlash2, que multiplica por 2,6 el throughput greedy respecto a la decodificacion plana.
- Salida estructurada JSON verificada en el benchmark interno (341,8 tok/s en modo especulativo).
- Recuperacion en contexto largo (needle recall 3/3 a 16,7K tokens).
- Compatibilidad con el runtime universal wv_runtime en sm_86, sm_89 y sm_120a, en Linux y Windows.
- Soporte de tool calling, agentes y modo thinking: no confirmado en la informacion disponible; se heredaria del modelo base pero no se documenta en esta model card.

## Casos de uso

- Despliegue de un MoE de 180B en una unica GPU Blackwell de 96 GB: la cuantizacion a 2,45 bpw permite mantener el modelo completo en 42,97 GB de VRAM, dejando margen para cache KV y batching en una RTX PRO 6000.
- Servicio de chat de baja latencia en produccion: con decodificacion especulativa DFlash2 se alcanzan 311,5 tok/s medios en B=1, suficiente para interacciones conversacionales con tiempo de primera respuesta bajo.
- Procesamiento por lotes de documentos largos: el prefill a 7.000 tok/s en secuencias de 8K a 32K y el needle recall 3/3 a 16,7K lo hacen apto para resumen y extraccion sobre contratos, informes o articulos extensos.
- Generacion de codigo en pipelines de CI/CD: la alta fidelidad en SelfGen_MathCode (Top-1 92,62 %) y el throughput de 280 tok/s en modo Code permiten integrarlo en revisiones automatizadas o generacion de tests.
- Razonamiento matematico asistido: 389,4 tok/s en tareas de matemáticas con el drafter activo, util para tutoria o verificacion de calculos en entornos educativos.
- Inferencia en estaciones de trabajo con GPUs consumer de gama alta: el modo hibrido DMA simulado en RTX 5090 de 32 GB con 96,5 % de acierto ofrece 284,9 tok/s en Math y 221 tok/s en Code, habilitando uso local en equipos de desarrollo.
- Prototipado de agentes con salida JSON estructurada: 341,8 tok/s en JSON y paridad greedy 96/96 pasos garantizan consistencia en llamadas a funciones y pipelines de agentes.

## Benchmarks y rendimiento

Resultados publicados por el autor frente al BF16 puro y a UD-Q2_0 de Unsloth, sobre 16.376 tokens ciegos de validacion:

| Metrica | WV-v6.3 2,45 bpw + E2E | WV-v6 2,45 bpw previo | Unsloth UD-Q2_0 |
|---|---:|---:|---:|
| Tamano GPU / total con PLE | 42,97 GB / 71,77 GB | 50,74 GB / 79,54 GB | ~70+ GB |
| KLD All_Val_16384 | 0,176124 (-43,6 % vs v6) | 0,312510 | 0,194990 |
| PPL All_Val_16384 (BF16 = 2,8962) | 2,9672 (dPPL +0,0710) | no disponible | no disponible |
| Top-1 token agreement | 88,01 % | no disponible | no disponible |
| KLD / Top-1 WT2_2048 | 0,274454 / 86,33 % | no disponible | no disponible |
| KLD / dPPL External_HeldOut | 0,119304 / -0,2406 | no disponible | no disponible |
| KLD / Top-1 SelfGen_MathCode | 0,036284 / 92,62 % | no disponible | no disponible |

Rendimiento medido en RTX PRO 6000 96 GB, sm_120a, runtime v22.9.0:

| Benchmark | Medido |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decode plano B=1 con CUDA Graph | 119,26 tok/s (46,84 GiB VRAM residente) |
| Decode especulativo DFlash2 B=1 | 311,50 tok/s medios (Math 389,4; 512-tok 408,7; JSON 341,8; Code 280,2; Prose 234,6) |
| Bucle especulativo C++ B=16 | 1.003,19 tok/s agregados |
| Prefill TC (2K / 8K / 16,7K / 32K) | 5.826 / 7.209 / 6.969 / 7.058 tok/s |
| Needle recall a 16,7K | 3/3 PASS |
| RTX 5090 32 GB hibrido DMA simulado (96,5 % hit) | Math 284,9 / Code 221,0 / Prose 162,3 tok/s |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son internas del autor y miden fidelidad respecto al BF16, no capacidad absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: 42,97 GB de pesos en GPU mas cache KV; en la medicion real con CUDA Graph el consumo residente fue de 46,84 GiB para B=1.
- Espacio en disco: 71,77 GB totales (incluye PLE Q4_0 de 28,80 GB y drafter DFlash2).
- GPU recomendadas: RTX PRO 6000 96 GB (Blackwell, sm_120a) para el modo completo con DFlash2 y batching; RTX 5090 32 GB en modo hibrido DMA con offload; A100 y H100 no estan verificadas en la model card.
- Compatibilidad de arquitectura: sm_86 (Ampere consumer), sm_89 (Ada) y sm_120a (Blackwell) mediante wv_runtime v1.5.11+ en Linux y Windows.
- Opciones de despliegue: exclusivamente el runtime wv_runtime (`python -m wv_runtime.serve`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 311,5 tok/s medios en B=1 especulativo, 1.003 tok/s agregados en B=16, prefill de 5.826 a 7.209 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | KLD (All_Val) | Licencia | Runtime |
|---|---|---:|---:|---:|---|---|
| WV-v6.3 2,45 bpw (este) | 180B MoE | 32K | 71,77 GB | 0,176 | Apache 2.0 | wv_runtime |
| WV-v6 2,45 bpw | 180B MoE | 32K | 79,54 GB | 0,313 | Apache 2.0 | wv_runtime |
| Unsloth UD-Q2_0 | 180B MoE | no disponible | ~70+ GB | 0,195 | Apache 2.0 | llama.cpp |
| Qwen3.8-Flash-Next BF16 (original) | 180B MoE | no disponible | ~360 GB (estimado) | 0 (referencia) | Apache 2.0 | vLLM, TGI, etc. |

## Limitaciones y advertencias

- El formato Weave y el runtime wv_runtime son propietarios del autor; no hay integracion con ecosistemas estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y crea dependencia de un unico mantenedor.
- La cuantizacion a 2,45 bpw introduce una perdida medible: PPL 2,9672 frente a 2,8962 del BF16 (dPPL +0,071) y Top-1 agreement del 88,01 %, lo que implica un 12 % de tokens en los que el modelo cuantizado discrepa del original.
- Las cifras de rendimiento y calidad provienen exclusivamente de la model card del autor; no hay validacion independiente ni benchmarks academicos publicados.
- No se documentan idiomas soportados; se asume herencia del modelo base, pero no hay confirmacion en la informacion disponible.
- No se detallan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de contexto mas alla del verificado a 16,7K.
- El modo hibrido DMA en RTX 5090 se presenta como simulacion con 96,5 % de acierto de cache, no como una medicion de produccion; el rendimiento real en consumer puede diferir.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial del runtime wv_runtime y del formato Weave deberia verificarse por separado con el autor.
- El repositorio tiene solo 218 descargas y 0 likes en el momento de la ficha, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Binarios y requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
