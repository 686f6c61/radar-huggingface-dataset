# MinedFox/Muse-Glimmer-1.5-30B-Original-FITQ20-3.20bpw-Lightning

## Resumen

Muse-Glimmer-1.5-30B-Original-FITQ20-3.20bpw-Lightning es una cuantizacion de tercera parte del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta, publicada por el usuario MinedFox. Empaqueta el modelo base sin modificar con el esquema Two-Sided FITQ 2.0 a 3,20 bits por peso (bpw), junto con dos borradores de decodificacion especulativa DFlash-2 alineados con el objetivo (variantes de 5 y 3 capas, en formato all-fq2) y una vision codificada con fq4 en streaming, con el objetivo de ejecutar un modelo de 30.000 millones de parametros en una unica GPU de consumo de 12 GB de VRAM sin offload a CPU ni paginacion de memoria.

El modelo resuelve dos problemas practicos: el coste de memoria de un LLM multimodal de 30B y la perdida de calidad y velocidad de contexto largo en cuantizaciones agresivas por debajo de 4 bits. Segun las mediciones del autor, la cuantizacion mantiene el checkout completamente residente en GPU y aprovecha la decodificacion especulativa para multiplicar por 3 el throughput respecto a la decodificacion sin borrador, ademas de preservar el rendimiento en ventanas de 32K a 96K tokens donde otras cuantizaciones de menor precision colapsan.

Es relevante ahora porque demuestra que es viable desplegar localmente un modelo multimodal grande con codigo, razonamiento y capacidades agenticas en hardware de consumo, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal, con torre de vision ViT-G/14 de 1,8B parametros y decodificacion especulativa DFlash-2 (5L/3L) |
| Parametros totales | 30B declarados en el nombre; los metadatos del Hub indican 4.277.948.624 parametros de pesos completos (la discrepancia no se aclara en la documentacion disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 96K tokens demostrados en pruebas; en la model card no se declara una longitud maxima oficial |
| Tipos de cuantizacion | FITQ 2.0 Two-Sided a 3,20 bpw (formato propietario); vision en fq4; borradores en all-fq2 |
| Idiomas soportados | Ingles (en), coreano (ko), japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer denso multimodal de 30B parametros con una torre de vision ViT-G/14 de 1,8B parametros incorporada mediante streaming en fq4, de modo que no ocupa VRAM de forma permanente. La cuantizacion FITQ 2.0 Two-Sided aplica 3,20 bpw con calibracion orientada a ingles, codigo y tareas agenticas (`calib_en`). Sobre el modelo principal se anaden dos borradores DFlash-2 (de 5 capas y de 3 capas, ambos en all-fq2) alineados con el objetivo para decodificacion especulativa, lo que reduce el numero de pasos de decodificacion por token generado.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO o tecnicas similares. La model card indica que el base se empaqueta sin modificar y que la calibracion de cuantizacion se centra en ingles, codigo y agentes. Las innovaciones tecnicas destacadas son el esquema de cuantizacion Two-Sided FITQ 2.0, la vision en streaming con crecimiento de VRAM nulo y la decodificacion especulativa especifica para el modelo destino con borradores de 5 y 3 capas.

## Capacidades

- Generacion de texto y razonamiento en ingles, coreano y japones.
- Generacion de codigo de alta precision (90,85% Pass@1 en HumanEval+).
- Razonamiento matematico (72% de precision en MATH-500).
- Comprension de imagenes y respuesta a preguntas visuales (pipeline image-text-to-text).
- Soporte de conversaciones multiturno (20 turnos en pruebas de contexto largo).
- Capacidades orientadas a agentes y a razonamiento de multiples pasos (segun las etiquetas de la repositorio y la calibracion declarada).
- Atencion a contexto largo demostrada entre 32K y 96K tokens.
- Aceleracion mediante decodificacion especulativa con borradores DFlash-2 incluidos.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Generacion de codigo en local con GPU de consumo: el modelo alcanza 90,85% Pass@1 en HumanEval+ y cabe en 12 GB de VRAM, por lo que puede usarse como asistente de programacion offline en portatiles o estaciones con RTX 4070 Ti.
- Atencion al cliente multilingue: cubre ingles, coreano y japones con respuestas multiturno y contexto largo de hasta 96K tokens, util para conversaciones con historial extenso.
- Analisis de graficos e imagenes en produccion: ChartQA con 64% de precision y vision en streaming sin VRAM permanente, adecuado para extraer datos de graficos en pipelines automatizados.
- Agentes de investigacion de repositorios: las pruebas RepoQA (15/15) y NIAH (20/20) a 32K-96K indican buena recuperacion de informacion a lo largo de documentos extensos.
- Asistentes matematicos y educativos: 72% en MATH-500 permite resolver ejercicios de nivel bachillerato o universitario en modo local.
- Despliegue edge o en equipos sin internet: al ejecutarse 100% en GPU con 12 GB y sin offload, es viable en entornos aislados con Windows 11 y DDR5.
- Evaluacion de cuantizaciones: sirve como checkpoint de referencia para comparar throughput, precision y consumo energetico frente a GGUF, llama.cpp u Ollama.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Dataset | Metrica | Valor |
|---|---|---|
| HumanEval+ (n=164) | Pass@1 (%) | 90,85 |
| MATH-500 (n=200 slice) | Accuracy (%) | 72,00 |
| MMLU-Pro STEM (n=200 slice) | Accuracy (%) | 87,00 |
| MMMLU-KO (n=200 slice) | Accuracy (%) | 81,00 |
| MMMLU-JA (n=200 slice) | Accuracy (%) | 85,50 |
| ChartQA (n=100 slice) | Accuracy (%) | 64,00 |

Throughput medido en RTX 4070 Ti de 12 GB (clock de serie):

| Configuracion | 4K T=0.0 med (mean) | 4K T=0.6 med (mean) | 14K | 48K | 96K | 4K tok/J |
|---|---|---|---|---|---|---|
| Original 3.20 + 5L (este repo) | 118,68 (126,17) | 98,82 (111,49) | 91,89 | 87,40 | — | 0,5415 |
| Original 3.20 NoDraft | 35,69 (35,58) | 35,50 (35,52) | 32,31 | 24,79 | 18,60 | 0,1878 |
| hdlab FITQ 1.0 t3 + 5l-kor | 123,13 (138,75) | 103,02 (107,92) | 100,66 | 76,10 | — | 0,6348 |

Comparaciones de precision declaradas por el autor: supera a llama.cpp `UD-IQ2_XS` en HumanEval+ (+4,27 pp, McNemar p=0,0391) y MMLU-Pro STEM (+5,50 pp, p=0,0034); supera a FITQ 2.0 t2 oficial en HumanEval+ (+4,27 pp), STEM (+12,00 pp), MMMLU-KO (+11,00 pp) y MMMLU-JA (+7,50 pp). En contexto largo: 5/5 RepoQA, 10/10 NIAH y 4/4 en 20 turnos a 32K-48K con 5L; 15/15 RepoQA, 20/20 NIAH y 4/4 a 32K-96K sin borrador. Frente a FITQ 2.0 t2 oficial (~2,0 bpw), que colapso a 0/4 en 20 turnos, este modelo obtiene 100% en todas las metricas de contexto largo.

## Requisitos de hardware

- VRAM estimada: caber en 12 GB de GPU de consumo segun el autor, con vision en streaming que anade 0,0 MiB permanentes y ahorra ~1,55 GiB frente a llama.cpp mmproj-Q4_K_M.
- GPU de referencia probada: RTX 4070 Ti de 12 GB a frecuencias de serie (10.251-10.501 MHz, 285 W) en Windows 11 con DDR5-7200.
- El autor indica que otras GPU de 12 GB deberian ser compatibles por capacidad, aunque no hay pruebas publicadas para otros modelos concretos; no disponibles resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo, sin offload a CPU ni paginacion WDDM.
- Opciones de despliegue: el autor proporciona parches y scripts para Windows 11 en el repositorio GitHub `MinedFox/muse-glimmer-12gb-opt`; no se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI para este formato FITQ propietario.
- Latencia y throughput: hasta 118,68 tok/s medianos en 4K con decodificacion especulativa 5L, 87,40 tok/s en 48K, y 0,5415 tok/J de eficiencia energetica.

## Comparativa con modelos similares

No se dispone de una comparativa oficial con otros modelos, pero la model card compara con cuantizaciones del mismo base:

| Modelo | Parametros | Formato | Contexto maximo probado | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B FITQ20 3.20bpw Lightning (este repo) | 30B (4,28B segun metadatos) | FITQ 2.0 / safetensors | 96K | apache-2.0 | Vision en streaming, borradores DFlash-2 |
| FITQ 2.0 t2 oficial | ~2,0 bpw | FITQ 2.0 | 96K | apache-2.0 | Colapsa en contexto largo (0/4) |
| llama.cpp UD-IQ2_XS / UD-IQ3_XXS | 30B | GGUF | 14K-48K | apache-2.0 | Offload a CPU, 21,54 tok/s a 4K |
| Variante AtomicChat Uncensored FITQ20 3.20bpw | 30B | FITQ 2.0 | No disponible | apache-2.0 | Version sin censura |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como `verified: false`.
- El numero de parametros es ambiguo: el nombre indica 30B, pero los metadatos del Hub indican 4.277.948.624 pesos completos.
- El formato FITQ 2.0 es propietario; requiere herramientas y parches especificos (repositorio GitHub del autor) y no es compatible con runtimes estandar como llama.cpp, Ollama o TGI.
- Las pruebas se limitan a una unica GPU (RTX 4070 Ti 12 GB) en Windows 11; el comportamiento en Linux, GPU profesionales o configuraciones multimodo no esta documentado.
- Solo se declaran pruebas en tres idiomas (en, ko, ja); el rendimiento en castellano no esta documentado.
- La calibracion se centra en ingles, codigo y tareas agenticas; puede degradarse en otros dominios o idiomas.
- Riesgo habitual de alucinacion en modelos cuantizados a baja precision, especialmente en tareas fuera de contexto de la calibracion.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias del runtime de cuantizacion y los parches Windows del autor pueden tener condiciones propias no detalladas.
- No se documenta soporte de tool calling o function calling, requisito frecuente en despliegues agenticos.
- El modelo es una cuantizacion de tercera parte: Meta no avala ni soporta oficialmente este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/MinedFox/Muse-Glimmer-1.5-30B-Original-FITQ20-3.20bpw-Lightning
- Repositorio GitHub con parches y benchmarks: https://github.com/MinedFox/muse-glimmer-12gb-opt
- Variante sin censura: https://huggingface.co/MinedFox/Muse-Glimmer-1.5-30B-AtomicChat-Uncensored-FITQ20-3.20bpw-Lightning
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
