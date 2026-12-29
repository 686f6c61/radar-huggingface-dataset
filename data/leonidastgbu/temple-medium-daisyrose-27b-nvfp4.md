# LeonidasTGBU/Temple-Medium-DaisyRose-27B-NVFP4

## Resumen

Temple-Medium-DaisyRose-27B-NVFP4 es una variante cuantizada a NVFP4 del modelo RadixArk/DaisyRose-27B, publicada por el usuario LeonidasTGBU. El modelo base es un transformer denso de 27.000 millones de parametros con arquitectura hibrida de 64 capas que combina Gated DeltaNet y atencion clasica, según los tags y la model card del repositorio.

La version publicada aplica una cuantizacion NVFP4 (formato de 4 bits con bloque de 16 elementos, `nvfp4_e2m1_blk16`) sobre un merg de BF16 que integra cinco "levers" secuenciales aditivos: LoRA anclado por KL, un modulo de memoria tipo Engram v2, un drafter de decodificacion especulativa denominado DFlash-2 junto con un sidecar de KV-QAT, un bucle WS-Loop con k=3 y la propia cuantizacion final.

Es relevante porque ofrece un modelo de 27B con licencia Apache 2.0, empaquetado en 22,2 GB de pesos (17.138.382.352 parametros en los metadatos del Hub) y con un suite de 10 benchmarks publicado por el autor que reporta una macro media de 77,85% tras la cuantizacion, frente al 79,27% del BF16 de referencia. No obstante, la autoria es de un usuario individual, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no hay validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet + atencion (64 capas), variante qwen3_5 con levers propietarios (Engram v2, DFlash-2, WS-Loop) |
| Parametros totales | 27B (17.138.382.352 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el suite incluye una prueba de 16K, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | NVFP4 (`nvfp4_e2m1_blk16`, 4 bits, bloque de 16); la variante SuperTern-v3.5 (formato ternario) se menciona pero no se publica en este repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion NVFP4); repo de 22,2 GB |

## Arquitectura y entrenamiento

El modelo parte de RadixArk/DaisyRose-27B, descrito por el autor como un modelo denso de 27B y 64 capas con arquitectura hibrida Gated DeltaNet + Attention (etiquetada como qwen3_5). Sobre ese base se aplican, en secuencia acumulativa, cinco levers documentados en la model card:

1. **Lever 1**: un LoRA anclado por KL con rango r=16 y alpha=32 (Riemann-LoRA). El autor reporta un descenso de la cross-entropy de 3,23828 a 0,65342 y un KL de 1,07161, con el merge realizado a alpha=0,40 sobre 208/208 objetivos LM en FP32.
2. **Lever 2**: un modulo de memoria tipo "Engram v2" con NLL de 0,01958 activado frente a 0,72363 desactivado y 0,72754 con entradas permutadas; la ganancia causal frente a permutado es de 0,70796.
3. **Lever 3**: un drafter de decodificacion especulativa DFlash-2 mas un sidecar de KV-QAT de 64 capas; el MSE del drafter baja de 64,46875 a 7,09375.
4. **Lever 4**: un bucle WS-Loop con k=3, con divergencia KL entre k=1 y k=3 de 0,0004.
5. **Lever 5**: cuantizacion NVFP4 que reduce el modelo a 22,114 GB, con una similitud coseno media de 0,9956 frente al BF16 y desviacion nula reportada.

No se detalla en la informacion disponible el corpus de entrenamiento (numero de tokens, composicion del dataset), ni si hubo RLHF, DPO o etapas de alineacion adicionales. Tampoco se describe el procedimiento de calibracion usado para la cuantizacion NVFP4.

## Capacidades

- Generacion de texto y razonamiento de proposito general: el suite de 10 benchmarks reporta 55,72% en ARC-Challenge y 29,29% en GPQA-Diamond en la version NVFP4.
- Razonamiento matematico: 96,21% en GSM8K (1319 problemas) y 74,8% en MATH-500.
- Generacion de codigo: 87,2% en HumanEval+ (164 tareas) y 79,1% en MBPP+ (378 tareas) en la version NVFP4.
- Seguimiento de instrucciones: 82,44% en IFEval (541 prompts, evaluacion prompt-strict).
- Tool calling / function calling: 80,0% en BFCL (40 casos), con caida de 5 puntos respecto al BF16 (85,0%).
- Razonamiento de largo horizonte: 100% en prueba de 16K con 20 casos.
- Decodificacion especulativa integrada mediante el drafter DFlash-2.
- Capacidad multilingue: no disponible.

## Casos de uso

- **Servicio de inferencia en produccion con requisitos de memoria estrictos**: el empaquetado NVFP4 de 22,1 GB y 4 bits permite desplegar un modelo de 27B en GPUs de 24 GB (una RTX 4090 o una L4 de 24 GB con cuantizacion adicional, o una A6000/L40S de 48 GB con margen amplio), lo que abarata el coste por instancia respecto al BF16.
- **Razonamiento matematico y resolucion de problemas numericos**: la puntuacion de 96,21% en GSM8K lo hace util en pipelines de calculo paso a paso donde se requiere fiabilidad en aritmetica de varios pasos, siempre que se verifique la salida con un ejecutor.
- **Generacion asistida de codigo en entornos de desarrollo**: con 87,2% en HumanEval+ y 79,1% en MBPP+, es adecuado para autocompletado y generacion de funciones en repositorios con tests (por ejemplo, integrarlo en un pipeline de CI que ejecute la suite de tests sobre el codigo generado).
- **Agentes con llamadas a herramientas**: los 80,0% en BFCL lo habilitan para orquestacion de funciones en entornos controlados (consulta de bases de datos, APIs internas), aunque conviene envolverlo en un validador de esquemas JSON por la caida de rendimiento frente al BF16.
- **Asistentes conversacionales con contexto medio**: la prueba de 16K al 100% sugiere un comportamiento estable hasta esa longitud; es el rango apropiado para atencion al cliente con historicos largos y documentos de referencia medianos.
- **Evaluacion de tecnicas de compresion y decodificacion especulativa**: el modelo sirve como caso de estudio reproducible para investigadores interesados en NVFP4, ternario SuperTern-v3.5 y drafters de decodificacion especulativa (DFlash-2), comparando el par BF16 frente a NVFP4 con el suite publicado.
- **Prototipos de investigacion con restricciones de licencia**: la licencia Apache 2.0 permite uso comercial y modificaciones sin clausulas adicionales, algo conveniente para experimentos que requieran redistribucion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion propia, sin validacion independiente):

| Benchmark | BF16 (Complete) | NVFP4 |
|---|---:|---:|
| ARC-Challenge (1172) | 55,55% (651/1172) | 55,72% (653/1172) |
| GPQA-Diamond (198) | 34,85% (69/198) | 29,29% (58/198) |
| GSM8K (1319) | 95,98% (1266/1319) | 96,21% (1269/1319) |
| MATH-500 (500) | 77,4% (387/500) | 74,8% (374/500) |
| IFEval (541, prompt-strict) | 82,07% (444/541) | 82,44% (446/541) |
| HumanEval+ (164) | 89,02% (146/164) | 87,2% (143/164) |
| MBPP+ (378) | 77,51% (293/378) | 79,1% (299/378) |
| BFCL (40) | 85,0% (34/40) | 80,0% (32/40) |
| Coherency-64 (0 leaks) | 95,31% (61/64) | 93,75% (60/64) |
| 16K Long-Horizon (20) | 100,0% (20/20) | 100,0% (20/20) |
| **Macro (10 benchmarks)** | **79,27%** | **77,85%** |

Observaciones: la mayor degradacion tras la cuantizacion NVFP4 se da en GPQA-Diamond (-5,56 puntos) y BFCL (-5,0 puntos); MATH-500 cae 2,6 puntos; el resto se mantiene dentro de +/-1,7 puntos. Los resultados provienen de un script del propio autor (`verify_ship_gate.py`) y no de una evaluacion independiente.

## Requisitos de hardware

- **VRAM estimada**: los pesos NVFP4 ocupan 22,114 GB segun la model card. Hay que sumar KV cache, activaciones y el coste del drafter DFlash-2, por lo que conviene reservar al menos 24-26 GB para cargas ligeras a 4-8K de contexto y 32-48 GB para contextos de 16K.
- **GPU recomendadas**: A100 80 GB, H100 80 GB, H200 y L40S 48 GB para produccion. En el segmento consumer, la RTX 4090 (24 GB) puede resultar justa a.contextos cortos; conviene validar el pico de memoria antes de usarla. RTX 5090 (32 GB) ofrece margen.
- **Cabe en consumer GPU**: potencialmente en RTX 4090 24 GB y RTX 5090 32 GB con cuantizacion NVFP4 y contexto moderado; no cabe en GPUs de 16 GB sin cuantizaciones adicionales.
- **Opciones de despliegue**: el formato es safetensors NVFP4, por lo que la via natural es vLLM o TensorRT-LLM con kernels NVFP4 (Blackwell/Hopper/Ada con soporte de FP4 cuando aplique). TGI y llama.cpp/Ollama no soportan NVFP4 de forma nativa; requeririan conversion previa a GGUF, que no esta publicada en este repositorio. El drafter DFlash-2 y el bucle WS-Loop son componentes propietarios del autor y pueden no estar integrados en los servidores estandar.
- **Latencia y throughput**: no disponibles. La decodificacion especulativa sugiere ganancias de throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-DaisyRose-27B-NVFP4 | 27B denso | No disponible (prueba a 16K al 100%) | Macro 77,85% (10 benchmarks, autoevaluado) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| RadixArk/DaisyRose-27B (base) | 27B denso | No disponible | Macro 79,27% en BF16 (autoevaluado) | No disponible en la informacion | Hugging Face (modelo base) |
| Otros modelos de ~27B NVFP4 en el ecosistema | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos fiables de modelos comparables en la informacion proporcionada; la unica comparacion directa disponible es con su propio modelo base, que supera al NVFP4 en 1,42 puntos de macro media al coste de una huella de memoria mayor.

## Limitaciones y advertencias

- **Sin validacion independiente**: los benchmarks provienen del script del propio autor (`verify_ship_gate.py`), con tamanos de muestra pequenos en varios conjuntos (BFCL: 40; Coherency-64: 64; 16K Long-Horizon: 20), lo que limita la significacion estadistica.
- **Repo sin traccion**: 0 descargas, 0 likes y publicacion el 2026-12-29. No hay evidencia comunitaria de uso o reproduccion.
- **Procedencia del base model**: RadixArk/DaisyRose-27B pertenece a un autor individual y no hay informacion sobre datos de entrenamiento, sesgos o validaciones. La licencia Apache 2.0 aplica, pero los modelos derivados heredan cualquier sesgo del base.
- **Degradacion selectiva por cuantizacion**: la caida de ~5,5 puntos en GPQA-Diamond y de 5 puntos en BFCL indica que NVFP4 afecta de forma no uniforme al razonamiento cientifico y a la seleccion de funciones; no es equivalente al BF16 en esas tareas.
- **Componentes propietarios**: los levers Engram v2, DFlash-2 y WS-Loop no forman parte de un servidor de inferencia estandar; hay riesgo de que la infraestructura de despliegue no los ejecute y se pierda parte del comportamiento descrito.
- **Contexto no declarado**: no se especifica la longitud maxima oficial de contexto; el 100% a 16K es solo una prueba empirica, no una garantia de estabilidad mas alla.
- **Idiomas no declarados**: la model card no enumera idiomas soportados; el rendimiento en idiomas distintos del ingles no esta evaluado (todos los benchmarks publicados estan en ingles).
- **Riesgo de alucinacion**: no hay evaluacion publicada de tasas de alucinacion; en aplicaciones con hechos verificables conviene aplicar verificacion externa.
- **Produccion**: el paquete NVFP4 requiere hardware con soporte de FP4 (Blackwell o conversiones adecuadas en Hopper/Ada); planificar la compatibilidad con los kernels disponibles en vLLM/TensorRT-LLM antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-DaisyRose-27B-NVFP4
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Otros enlaces (papers, blogs, repositorios de evaluacion): no disponibles en la informacion proporcionada.
