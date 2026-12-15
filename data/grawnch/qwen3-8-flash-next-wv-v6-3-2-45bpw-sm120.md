# Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120

## Resumen

Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120 es una cuantizacion extrema de 2,45 bits por peso (bpw) del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario Grawnch. El modelo original es un transformer híbrido MoE de 180.000 millones de parametros totales con 48 capas que combinan GDN y QSA, 512 expertos enrutados mas 1 compartido y un mecanismo de 4 flujos mHC. La version cuantizada reduce el peso en GPU a 42,97 GB (71,77 GB totales incluyendo un modulo N-Gram PLE en Q4_0 de 28,80 GB y un borrador especulativo DFlash2 autocontenido).

La relevancia de esta ficha radica en que demuestra que es posible comprimir un MoE de 180B a menos de 2,5 bpw manteniendo una divergencia KL de 0,176 frente al modelo BF16 puro en 16.376 tokens no vistos, con una tasa de acuerdo top-1 del 88,01%. El autor reporta velocidades de 311,50 tok/s en decodificacion especulativa greedy sobre una RTX PRO 6000 de 96 GB (sm_120a) y 1.003,19 tok/s agregados en modo batched B=16.

La cuantizacion emplea una mezcla de tecnicas: VQ-4096 en 4D para expertos calientes, VQ8 de 4 cosenos para expertos frios, preludio L00..L07 con al menos 3,00 bpw, SVD top-24 y un lm_head PQ-1 en BF16 puro, seguido de una etapa de co-destilacion global E2E de 1 epoca con 524K tokens contra el profesor BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 48 capas GDN/QSA, 512 expertos enrutados + 1 compartido, 4 flujos mHC |
| Parametros totales | 180.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (soportado por el runtime wv-serve con --max-seq 32768) |
| Tipos de cuantizacion | 2,45 bpw (WV-v6.3); PLE en Q4_0; lm_head en PQ-1 BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer híbrido que alterna capas GDN (Gated Delta Network) y QSA (atención lineal/selectiva), con un total de 48 capas. La componente MoE cuenta con 512 expertos enrutados mas un experto compartido, y el mecanismo mHC de 4 flujos gestiona la informacion residual entre capas.

La cuantizacion WV-v6.3 parte de pesos BF16 puros y aplica un esquema mixto: cuantizacion vectorial VQ-4096 en 4 dimensiones para los expertos mas activos, VQ8 de 4 cosenos para expertos frios, un preludio L00..L07 con al menos 3,00 bpw, SVD top-24 y un lm_head PQ-1 en BF16 puro. Posteriormente se ejecuta una etapa de co-destilacion global E2E de 1 epoca con 524K tokens contra el profesor BF16, con un sobrecoste declarado de 0 bytes adicionales. El autor reporta que el resultado reduce la KLD un 43,6% respecto a la version WV-v6 2.45 bpw previa.

## Capacidades

- Generacion de texto conversacional y de proposito general en el pipeline text-generation.
- Razonamiento y matematicas: el autor reporta 389,4 tok/s en decodificacion especulativa para tareas de matematicas y un acuerdo top-1 del 92,62% en SelfGen_MathCode.
- Generacion de codigo: 280,2 tok/s en decodificacion especulativa para codigo y 221,0 tok/s en la simulacion de RTX 5090.
- Generacion de JSON estructurado: 341,8 tok/s en decodificacion especulativa.
- Decodificacion especulativa con el borrador DFlash2 autocontenido, que acelera la inferencia greedy.
- Recuperacion en contexto largo: 3/3 PASS en la prueba de needle recall con 16,7K tokens.
- Etiquetas think con un guard de colapso activado por defecto en el runtime wv-serve.
- Soporte de prefix caching en el runtime wv-serve.
- Capacidades de tool calling, function calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion con restricciones de VRAM: el modelo cabe en una unica GPU de 48 GB con cuantizacion de 2,45 bpw, lo que permite desplegar un MoE de 180B en entornos donde un BF16 completo (mas de 360 GB) seria inviable. Se usaria con el runtime wv-serve y decodificacion especulativa DFlash2 para obtener 280 tok/s en codigo.
- Razonamiento matematico de baja latencia: la decodificacion especulativa alcanza 389,4 tok/s en tareas de matematicas, adecuada para asistentes interactivos que resuelven problemas paso a paso con etiquetas think.
- Generacion de JSON estructurado para APIs: 341,8 tok/s en decodificacion especulativa y 92,62% de acuerdo top-1 en SelfGen_MathCode permiten usar el modelo como backend de extraccion de datos estructurados en pipelines de integracion.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y 3/3 PASS en needle recall a 16,7K, el modelo sirve para resumen y QA sobre contratos, informes o expedientes que no caben en modelos de contexto corto.
- Servicio multiusuario con batching: el modo batched C++ con B=16 alcanza 1.003,19 tok/s agregados, lo que lo hace apto para un endpoint compartido por varios usuarios concurrentes en una unica RTX PRO 6000 de 96 GB.
- Despliegue en estaciones de trabajo Blackwell: el runtime wv-serve soporta sm_70 y sm_75..sm_120a en Linux y Windows, con un binario sin Python, lo que simplifica el despliegue en equipos con RTX 5090 (32 GiB) mediante DMA hibrido simulado con 96,5% de aciertos.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden reproducir la comparacion entre WV-v6.3, WV-v6 y Unsloth UD-Q2_0 usando las metricas KLD y top-1 agreement reportadas.

## Benchmarks y rendimiento

| Metrica (16.376 tokens no vistos vs BF16 puro) | WV-v6.3 2.45 bpw + E2E | WV-v6 2.45 bpw previo | Unsloth UD-Q2_0 |
|---|---|---|---|
| Tamano (GPU / total con PLE) | 42,97 GB / 71,77 GB | 50,74 GB / 79,54 GB | ~70+ GB |
| KLD en All_Val_16384 | 0,176124 (-43,6% vs v6) | 0,312510 | 0,194990 |
| PPL en All_Val_16384 (BF16 = 2,8962) | 2,9672 (dPPL = +0,0710) | no disponible | no disponible |
| Acuerdo top-1 | 88,01% | no disponible | no disponible |
| KLD / top-1 en WT2_2048 | 0,274454 / 86,33% | no disponible | no disponible |
| KLD / dPPL en External_HeldOut | 0,119304 / -0,2406 | no disponible | no disponible |
| KLD / top-1 en SelfGen_MathCode | 0,036284 / 92,62% | no disponible | no disponible |

| Benchmark de rendimiento (RTX PRO 6000 96 GB, sm_120a, v22.9.0) | Medido |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decodificacion CUDA Graph B=1 | 119,26 tok/s (46,84 GiB VRAM residente) |
| Decodificacion especulativa DFlash2 B=1 | 311,50 tok/s media (Math 389,4; 512-tok 408,7; JSON 341,8; Code 280,2; Prose 234,6) |
| Bucle especulativo C++ batched B=16 | 1.003,19 tok/s agregados |
| Prefill TC (2K / 8K / 16,7K / 32K) | 5.826 / 7.209 / 6.969 / 7.058 tok/s |
| Needle recall en 16,7K | 3/3 PASS |
| DMA hibrido simulado en RTX 5090 32 GiB (96,5% hit) | Math 284,9 / Code 221,0 / Prose 162,3 tok/s |

## Requisitos de hardware

- VRAM estimada: 42,97 GB para los pesos en GPU, 46,84 GiB residentes medidos en decodificacion CUDA Graph. Con el modulo PLE en Q4_0 (28,80 GB) el total asciende a 71,77 GB, aunque el PLE puede residir en CPU o memoria externa segun el runtime.
- GPU recomendadas: RTX PRO 6000 de 96 GB (sm_120a) para el rendimiento medido completo; RTX 5090 de 32 GiB con DMA hibrido simulado (96,5% de aciertos) para decodificacion especulativa parcial.
- Cabe en consumer GPU: si, en RTX 5090 de 32 GiB con el esquema de DMA hibrido simulado reportado por el autor.
- Opciones de despliegue: runtime wv-serve (wv_runtime v1.5.24) con soporte para NVIDIA sm_70 y sm_75..sm_120a en Linux y Windows, binario sin Python, con DFlash2, prefix caching y guard de colapso de etiquetas think activado por defecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 119,26 tok/s en decodificacion B=1 sin especulacion; 311,50 tok/s con DFlash2; 1.003,19 tok/s agregados en B=16; prefill entre 5.826 y 7.209 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / top-1 | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-WV-v6.3 2.45bpw | 180B (MoE) | 32.768 | 0,176124 / 88,01% | 42,97 GB GPU / 71,77 GB total | Apache 2.0 | Hugging Face (228 descargas) |
| Qwen3.8-Flash-Next-WV-v6 2.45bpw | 180B (MoE) | no disponible | 0,312510 / no disponible | 50,74 GB GPU / 79,54 GB total | no disponible | version previa del autor |
| Unsloth UD-Q2_0 | 180B (MoE) | no disponible | 0,194990 / no disponible | ~70+ GB | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B (MoE) | no disponible | referencia (PPL 2,8962) | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 2,45 bpw introduce una degradacion medible: dPPL de +0,0710 frente al BF16 puro y 88,01% de acuerdo top-1, lo que implica que aproximadamente 1 de cada 8 tokens generados difiere del modelo completo.
- El modulo PLE en Q4_0 anade 28,80 GB adicionales, por lo que el despliegue completo requiere 71,77 GB de almacenamiento aunque solo 42,97 GB residan en GPU.
- La licencia Apache 2.0 del modelo base se mantiene, pero el autor no detalla si la cuantizacion derivada conserva las mismas garantias para uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni capacidades de tool calling o agentes; no se puede asumir que el modelo cuantizado las conserve intactas.
- El rendimiento reportado corresponde a una RTX PRO 6000 de 96 GB con sm_120a; en GPUs anteriores (sm_70, sm_75) el runtime funciona pero no se han publicado cifras de throughput.
- El autor recomienda el runtime wv-serve especifico; no hay evidencia de que el modelo funcione con vLLM, llama.cpp u otros motores estandar.
- La model card no documenta el numero de tokens de entrenamiento del modelo base ni la composicion del dataset, por lo que no se pueden evaluar sesgos de datos.
- El repositorio tiene 0 likes y 228 descargas, lo que indica una validacion comunitaria limitada; las metricas son autoinformadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Binarios del runtime wv-runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
