# BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mul1

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mul1 es una cuantización EXL3 de precisión mixta del modelo MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored, también conocido como "Abyss 1". Lo publica el usuario BobClawblaw y su objetivo declarado es ejecutar un modelo de tipo DeepSeek V4.1 Flash con una ventana de contexto de 1.048.576 tokens en equipos Apple Silicon de 512 GB (M3 Ultra y M5 Ultra) mediante el runtime TensorFold con backend Metal 4 NAX.

El modelo subyacente es un transformer de tipo Mixture of Experts con 384 expertos enrutados y top-6 activos, y un total de 114.530.145.234 parámetros según los pesos en safetensors. La cuantización aplica 3.0 bits por peso a los expertos enrutados, 6.0 bpw a las proyecciones densas y 8.0 bpw a la cabeza LM, con calibración basada en hessianas completas en cascada sobre 256 muestras mixtas de prosa, código, matemáticas y razonamiento.

Su relevancia es doble: por un lado demuestra que es posible servir un modelo de más de 100.000 millones de parámetros con contexto de un millón de tokens en hardware de consumo profesional de Apple; por otro, conserva componentes nativos poco habituales, como las capas borrador DSpark (mtp.0..2) para decodificación especulativa, la torre de visión y las tablas Engram externas. La licencia es MIT y el repositorio ocupa 222,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (deepseek_v41), con capas borrador DSpark y torre de vision nativa |
| Parametros totales | 114.530.145.234 |
| Parametros activos | 384 expertos enrutados con top-6 (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | EXL3 de precision mixta: 3.0 bpw expertos enrutados, 6.0 bpw proyecciones densas, 8.0 bpw lm_head; existe variante companera de 2.5 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), con tablas Engram empaquetadas en formato binario propio (engram-l1-r0of1.bin, engram-l14-r0of1.bin) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de la familia DeepSeek V4.1, con 384 expertos enrutados y enrutamiento top-6, proyecciones densas compartidas (attn.*, ffn.shared_experts.*, engram.wkv) y una cabeza LM de gran vocabulario (129.280 tokens). El modelo incorpora tres capas borrador DSpark (mtp.0..2) en FP8/FP4 que actúan como cabezas de decodificación especulativa, una torre de visión nativa y un mecanismo Engram con tablas externas empaquetadas que se referencian mediante la variable de entorno TF_DSV41_ENGRAM_DIR.

El proceso de cuantización no reentrena el modelo: aplica EXL3 con hessianas completas en cascada sobre 256 muestras mixtas de prosa, código, matemáticas y razonamiento, y preserva sin modificar los componentes nativos (borradores DSpark, torre de visión y token map Engram). El resultado ocupa 207,0 GiB en disco, con 199,0 GiB de pesos cableados, 5,4 GiB de repack denso NAX, 15,8 GiB de buffers objetivo (4 slots KV CSA2 de 1M) y 8,0 GiB del borrador DSpark, para un total activo de 228,2 GiB. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en prosa, código, JSON y razonamiento con modo thinking.
- Razonamiento de múltiples pasos y modo thinking con etiquetas think, verificado sin fugas en las pruebas de calificación.
- Tool calling y function calling, validado en el módulo tools del recipe-harness.
- Capacidades agénticas: el módulo agentic-hermes pasa 4/4 con 0 lecturas repetidas y 90,0% de acierto en caché de prefijo en caliente.
- Visión: torre de visión nativa preservada, con prueba de visión superada 6/6 a 36,4 tok/s.
- Generación de ensamblador (asm) y cadenas de razonamiento (chain), ambas con 4/4 en las pruebas.
- Decodificación especulativa mediante las capas DSpark, con una aceleración medida de 2,00× (89,5 tok/s frente a 44,8 tok/s).
- Contexto largo de hasta 1.048.576 tokens con caché de prefijo (99,8% de acierto en conversaciones multi-turno).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local sobre Mac de 512 GB: el modelo puede generar código, JSON y ensamblador con velocidades de 111,3 tok/s en código y 141,6 tok/s en JSON a concurrencia 1, integrándose en flujos de desarrollo sin depender de la nube.
- Análisis de repositorios completos: con 1M de tokens de contexto y 99,8% de acierto en caché de prefijo, permite cargar bases de código enteras y hacer preguntas multi-turno sobre ellas.
- Agentes autónomos con herramientas: el soporte de tool calling y el módulo agentic-hermes validado (4/4, 20,5 s) lo hacen adecuado para pipelines de agentes que leen ficheros, ejecutan comandos y encadenan pasos.
- Procesamiento de documentos largos con visión: la torre de visión nativa y el contexto de 1M permiten transcribir y razonar sobre PDFs, capturas y diagramas extensos.
- Servicio de inferencia en estación de trabajo Apple: con TensorFold dsv41-metal-serve y --parallel 4, se pueden atender varias sesiones concurrentes (209,3 tok/s a c=8) en un único M5 Ultra.
- Razonamiento matemático y lógico asistido: los modos logic-off y logic-thinking pasan 10/10, útiles para tutoría, verificación de demostraciones o generación de ejercicios resueltos.
- Prototipado de investigación sin censura: al derivar de una variante uncensored, sirve para estudiar comportamientos del modelo en dominios sensibles, siempre bajo la licencia MIT y con las cautelas éticas correspondientes.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor sobre Apple M5 Ultra de 512 GB con NAX v3, DSpark activado y contexto de 1M. No son comparables directamente con benchmarks académicos estándar.

| Prueba | Resultado |
|---|---|
| ΔPPL (FP64, 64K tokens, vocab 129.280) | +0,395% (7,310 frente a 7,281) |
| KL divergencia | 0,0620 (código 0,0420) |
| Top-1 accuracy | 91,12% (código 95,64%) |
| Top-5 accuracy | 99,51% |
| ttft-hello | PASS (159 ms en frío, 57 ms hello, 4 ms en caliente 6/6 cacheados, 188 ms thinking) |
| logic-off / logic-thinking | PASS 10/10 / PASS 10/10 (0 fugas) |
| agentic-hermes | PASS 4/4 (0 lecturas repetidas, 90,0% caché de prefijo, 20,5 s) |
| vision | PASS 6/6 (36,4 tok/s) |
| asm | PASS 4/4 (95,3 tok/s) |
| chain | PASS 4/4 |
| tools | PASS 1/1 |
| turns (caché de prefijo) | 99,8% (TTFT en caliente 73 ms) |
| prefill | 1.649 tok/s (4K), 1.921 (8K), 2.064 (16K), 2.110 (32K) |
| speculative | 89,5 tok/s con draft frente a 44,8 tok/s sin draft (2,00×) |
| bench_dsv41.py c=1 | 68,8 prosa / 111,3 código / 141,6 JSON / 75,5 code-thinking |
| bench_dsv41.py c=4 | 139,6 tok/s (+17,7%) |
| bench_dsv41.py c=8 | 209,3 tok/s (+21,2%) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio unificado estimado: 228,2 GiB activos (199,0 GiB pesos + 5,4 GiB repack NAX + 15,8 GiB buffers KV CSA2 de 1M + 8,0 GiB borrador DSpark); 207,0 GiB en disco.
- Hardware objetivo: Apple Silicon de 512 GB (M3 Ultra o M5 Ultra), con aproximadamente 284 GiB de margen.
- Existe una variante de 2,5 bpw para Macs de 256 GB.
- No cabe en GPUs de consumo convencionales (RTX 4090, 24 GB) ni en configuraciones multi-GPU estándar sin cuantización adicional.
- Despliegue: runtime TensorFold con el comando tensorfold-dsv41 serve (backend Metal 4 NAX, PR #7717), con variables TF_EXPERIMENTAL=deepseek, TF_DSV41_ENGRAM_DIR, TF_DSV41_ASSETS, TF_EXL3_FAST=1 y TF_DSV41_CSA2_SGMM=1. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Throughput medido: 68,8 tok/s en prosa a concurrencia 1, 209,3 tok/s a concurrencia 8; prefill de 1.649 a 2.110 tok/s entre 4K y 32K; TTFT en caliente de 57-73 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw (este) | 114.530.145.234 (MoE top-6) | 1.048.576 | MIT | Hugging Face, requiere TensorFold |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (base) | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw (variante companera) | mismo modelo base | 1.048.576 | MIT | Hugging Face, para Macs de 256 GB |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo entrenado: la calidad depende del proceso EXL3 y de la calibración; la pérdida medida es de +0,395% en perplejidad y 91,12% de Top-1, no idéntica al original.
- Requiere hardware muy específico: Apple Silicon de 512 GB y el runtime TensorFold; no es portable a GPUs NVIDIA/AMD ni a frameworks estándar.
- El modelo base es una variante uncensored, lo que implica mayor riesgo de generar contenido sensible o inapropiado y exige filtros y políticas de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- El contexto de 1M consume 15,8 GiB solo en buffers KV CSA2, lo que limita la concurrencia efectiva y exige planificación de memoria.
- Dependencia de componentes externos (tablas Engram empaquetadas, variables de entorno) que deben configurarse correctamente o el modelo no arranca.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Las cifras de rendimiento proceden de pruebas del propio autor, no de una evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-3.0bpw-dense6bpw-mul1
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Variante de 2,5 bpw: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1017-Abyss1-EXL3-2.5bpw-dense6bpw-mul1
- PR de TensorFold con soporte Metal 4 NAX: https://github.com/ashhart/TensorFold/pull/7717
