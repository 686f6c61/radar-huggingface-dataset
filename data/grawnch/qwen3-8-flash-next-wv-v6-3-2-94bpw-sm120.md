# Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120

## Resumen

Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120 es una cuantizacion extrema de 2,94 bits por peso del modelo Qwen/Qwen3.8-Flash-Next, un transformer de arquitectura MoE hibrida con 180.000 millones de parametros totales. La publica el usuario Grawnch bajo licencia Apache 2.0, empleando su propio formato propietario "Weave" (WV-v6.3) y una tecnica de co-destilacion end-to-end en etapa 3 contra el profesor original en BF16. El objetivo es comprimir un modelo de gran tamano hasta 50,17 GB de pesos en GPU (78,97 GB en total, incluyendo el modulo PLE y el borrador especulativo DFlash2) manteniendo una perplejidad muy proxima a la del modelo original.

La relevancia practica es clara: permite ejecutar un modelo de 180B en una unica GPU profesional Blackwell de 96 GB (RTX PRO 6000) con velocidades de decodificacion de 119 tok/s en modo greedy y hasta 317 tok/s con decodificacion especulativa DFlash2, y con recall correcto en contextos largos de hasta 16.700 tokens. El autor reporta una divergencia KL de 0,1168 frente al BF16 puro, con una perplejidad de 2,8633 (frente a 2,8962 del profesor) y una tasa de acuerdo top-1 del 91,00% sobre 16.376 tokens ciegos.

El modelo base, Qwen3.8-Flash-Next, emplea 48 capas hibridas GDN/QSA, 512 expertos enrutados mas uno compartido y un esquema de 4 flujos mHC. Esta ficha describe exclusivamente la version cuantizada publicada por Grawnch, que requiere su runtime propio (wv_runtime) y no es compatible con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (48 capas GDN/QSA, 512 expertos enrutados + 1 compartido, 4 flujos mHC) |
| Parametros totales | 180.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens verificados en prefill; 16.700 tokens validados con needle recall |
| Tipos de cuantizacion | 2,94 bpw (Weave WV-v6.3); expertos calientes VQ-4096 4D; expertos frios VQ8 4 cosets; preludio L00-L07 >= 3,00 bpw; lm_head PQ-1 en BF16 puro |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime propietario wv_runtime) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE hibrido que combina capas de atencion lineal GDN (Gated Delta Network) con capas QSA, distribuidas en 48 bloques. Cuenta con 512 expertos enrutados mas un experto compartido y un esquema de 4 flujos mHC (multi-head composition). Esta version cuantizada se construye desde los pesos BF16 originales aplicando cuantizacion vectorial diferenciada: VQ-4096 en 4 dimensiones para los expertos mas activos, VQ8 de 4 cosets para los expertos frios, y manteniendo el lm_head en BF16 puro con PQ-1. El preludio (capas L00 a L07) se mantiene a 3,00 bpw o superior para preservar la calidad de las primeras capas.

Tras la cuantizacion, el autor aplica una etapa de co-destilacion global end-to-end de 1,00 epoca sobre 524.000 tokens contra el profesor BF16, sin anadir overhead de almacenamiento. El paquete incluye ademas un modulo PLE (Probabilistic Language Extension) de 28,80 GB en Q4_0 N-Gram y un borrador especulativo DFlash2 autocontenido que permite decodificacion especulativa sin modelo auxiliar externo. El resultado es un artefacto de 79 GB que se ejecuta integramente en el runtime wv_runtime v1.5.3, con soporte para sm_86, sm_89 y sm_120a en Linux y Windows.

## Capacidades

- Generacion de texto conversacional y continuacion de secuencias con calidad cercana al BF16 (91,00% de acuerdo top-1).
- Razonamiento matematico y generacion de codigo: el autor reporta 429,6 tok/s en tareas de matematicas y 260,4 tok/s en codigo con decodificacion especulativa.
- Generacion de JSON estructurado (352,2 tok/s medidos).
- Decodificacion especulativa integrada mediante el borrador DFlash2, que acelera la inferencia entre 2 y 3 veces respecto al modo greedy plano.
- Soporte de contexto largo: prefill de hasta 32.000 tokens y needle recall correcto a 16.700 tokens.
- Ejecucion en GPU consumer de gama alta mediante DMA hibrido simulado (RTX 5090 de 32 GB con 86,2% de tasa de acierto).
- Compatibilidad con CUDA Graphs para decodificacion de baja latencia.
- Tool calling, function calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un modelo de 180B en una unica GPU profesional: el modelo cabe en una RTX PRO 6000 de 96 GB con 53,78 GiB residentes, lo que permite desplegar un MoE de gran escala sin infraestructura multi-GPU.
- Servicio conversacional de baja latencia: los 317 tok/s medios con DFlash2 y los 967 tok/s agregados en lote B=16 permiten atender varias sesiones concurrentes en una sola maquina.
- Generacion de codigo en pipelines de CI/CD: la velocidad de 260,4 tok/s en codigo y el soporte de contexto de 32K lo hacen util para autocompletado y revision de parches en repositorios grandes.
- Procesamiento de documentos largos: el needle recall verificado a 16,7K tokens permite resumir contratos, articulos o informes extensos manteniendo la coherencia.
- Razonamiento matematico asistido: los 429,6 tok/s en tareas de matematicas facilitan la resolucion iterativa de problemas con verificacion paso a paso.
- Despliegue en estaciones de trabajo con RTX 5090: el modo DMA hibrido simulado alcanza 149,7 tok/s en matematicas y 120,8 tok/s en prosa, suficiente para prototipado y evaluacion local.
- Generacion de datos sinteticos y destilacion: el modelo puede actuar como generador a gran escala en una sola GPU, con throughput agregado cercano a 1.000 tok/s.

## Benchmarks y rendimiento

| Metrica | WV-v6.3 2.94 bpw + E2E | WV-v6.3 2.94 bpw PTQ | BF16 puro |
|---|---:|---:|---:|
| KLD en All_Val_16384 ciego | 0,116815 | 0,121953 | referencia |
| Perplejidad en All_Val_16384 | 2,8633 | 2,9470 | 2,8962 |
| Acuerdo top-1 | 91,00% | 90,70% | referencia |
| KLD en WT2_2048 | 0,188910 | no disponible | referencia |
| Perplejidad en WT2_2048 | 2,1396 | no disponible | 2,1310 |
| KLD en External_HeldOut | 0,071088 | no disponible | referencia |
| KLD en SelfGen_MathCode | 0,018350 | no disponible | referencia |
| Acuerdo top-1 en SelfGen_MathCode | 94,94% | no disponible | referencia |

Rendimiento medido en RTX PRO 6000 96 GB (sm_120a), runtime v22.9.0:

| Benchmark | Resultado |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decodificacion B=1 con CUDA Graph | 119,23 tok/s (53,78 GiB VRAM) |
| Decodificacion especulativa B=1 DFlash2 | 317,19 tok/s de media (Math 429,6; 512-tok 416,6; JSON 352,2; Code 260,4; Prose 226,6) |
| Bucle especulativo C++ por lotes B=16 | 967,45 tok/s agregados (B=8 598,7; B=4 588,1; B=2 477,4) |
| Prefill TC a 2K / 8K / 16,7K / 32K | 5.706 / 6.991 / 6.601 / 6.930 tok/s |
| Needle recall a 16,7K | 3/3 PASS |
| RTX 5090 32 GiB con DMA hibrido (86,2% hit) | Math 149,7; Code 122,1; Prose 120,8 tok/s |

## Requisitos de hardware

- VRAM estimada: 53,78 GiB residentes en GPU para los pesos (50,17 GB de pesos GPU); el total del repositorio es de 78,97 GB incluyendo PLE y borrador especulativo.
- GPU recomendadas: NVIDIA RTX PRO 6000 de 96 GB (objetivo principal, sm_120a); RTX 5090 de 32 GB mediante DMA hibrido; compatible con arquitecturas sm_86 y sm_89 segun el runtime.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB con el modo DMA hibrido, con velocidades de 120-150 tok/s.
- Opciones de despliegue: exclusivamente wv_runtime v1.5.3 (instalador pip y CLI `python -m wv_runtime.serve`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 119,23 tok/s en greedy B=1; 317,19 tok/s con DFlash2; 967,45 tok/s agregados en B=16; prefill de 5.700 a 6.991 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-WV-v6.3-2.94bpw (este) | 180B | 32K | Apache 2.0 | safetensors + wv_runtime | 50,17 GB GPU; 317 tok/s con DFlash2 |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B | no disponible | Apache 2.0 | safetensors | Referencia de calidad; requiere mucha mas VRAM |
| Alternativas cuantizadas de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos publicados |

No se dispone de informacion sobre otras cuantizaciones comparables del mismo modelo base ni de modelos de tamano similar con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El formato Weave WV-v6.3 es propietario y requiere el runtime wv_runtime; no funciona con herramientas estandar del ecosistema (llama.cpp, vLLM, Ollama, TGI).
- Solo se ha validado exhaustivamente en sm_120a (Blackwell); el soporte para sm_86 y sm_89 esta anunciado pero no se aportan metricas de rendimiento en esas arquitecturas.
- La cuantizacion a 2,94 bpw introduce divergencia respecto al BF16: la perplejidad en WT2_2048 es 2,1396 frente a 2,1310 del original, y el acuerdo top-1 baja al 91%.
- El autor no reporta evaluaciones de sesgos, toxicidad ni alineacion; se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; se desconoce el rendimiento multilingue de esta version.
- El repositorio tiene solo 186 descargas y 0 likes, lo que implica escasa validacion independiente por parte de la comunidad.
- El modelo base Qwen3.8-Flash-Next no se ha verificado de forma independiente en esta ficha; los datos de arquitectura y parametros provienen de la model card del autor.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la dependencia del runtime propietario puede condicionar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime wv-runtime-binaries: https://huggingface.co/Grawnch/wv-runtime-binaries
- Instalador del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/wheels/wv_runtime_installer-1.5.3-py3-none-any.whl
