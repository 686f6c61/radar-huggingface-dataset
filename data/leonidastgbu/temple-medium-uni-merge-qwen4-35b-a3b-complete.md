# LeonidasTGBU/Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Complete

## Resumen

Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Complete es un modelo derivado de tipo merge en BF16 del modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicado por LeonidasTGBU. Se distribuye como un pack completo que combina los pesos consolidados con cinco sidecars secuenciales (Lever 1–5): un merge tipo soup de LoRA en FP32, un gate Engram v2, un drafter DFlash-2 con sidecar KV-QAT, un bucle WS-Loop con k=3 y una capa de cuantización NVFP4 y SuperTern-v3.5.

El problema que aborda es el empaquetado reproducible de un merge híbrido MoE con artefactos de decodificación especulativa, cuantización y verificación automática (ship gate) en un único repositorio. El repositorio ocupa 113,7 GB e incluye metadatos que declaran 56.823.261.843 parámetros en los pesos completos, aunque el identificador del modelo base indica una variante denominada 35B-A3B y la model card no aclara la discrepancia.

Su relevancia es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara idiomas soportados y no publica información de pipeline. Los datos de rendimiento de la model card son reportados por el autor sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explícita; el identificador y las etiquetas indican una variante MoE de la familia Qwen4 (etiqueta qwen4_moe y nombre 35B-A3B), con componentes adicionales Engram v2, DFlash-2 Drafter y WS-Loop |
| Parametros totales | 56.823.261.843 según metadatos del Hub (el identificador del base model indica 35B-A3B; discrepancia no aclarada en la model card) |
| Parametros activos | No disponible (el sufijo A3B sugiere 3B activos, pero no se confirma en la model card) |
| Longitud de contexto | No disponible (se reporta un benchmark de horizonte largo de 16K, sin especificar longitud máxima nativa) |
| Tipos de cuantizacion | BF16 (113,66 GB), NVFP4 (formato nvfp4_e2m1_blk16, 37,56 GB) y SuperTern-v3.5 o Neutrino (17,68 GB); también se menciona sidecar KV-QAT |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 consolidado); los sidecars en formatos propietarios no detallados |

## Arquitectura y entrenamiento

La model card describe un proceso de merge en cinco pasos sobre el modelo base inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1. El Lever 1 aplica un merge tipo soup con α=0,40 sobre 42 proyecciones (descrito como S1 KL-LoRA + FP32 Soup Merge). El Lever 2 añade un gate L2 Engram v2, con una reducción del 54,8 % en la pérdida de entropía negativa (NLL) respecto a la configuración apagada: NLL_on=0,14845 frente a NLL_off=0,32852, con 812 hits. El Lever 3 incorpora un drafter DFlash-2 con sidecar KV-QAT calibrado en 40 capas, con una reducción de MSE de 5,31252 a 0,02355. El Lever 4 añade el bucle WS-Loop con k=3, con NLL de 0,22967 a 0,22698 y KL=0,00031. El Lever 5 aplica cuantización sobre 745 tensores, pasando de 113,66 GB en BF16 a 37,56 GB en NVFP4 (3,03×) y 17,68 GB en SuperTern-v3.5 (6,43×).

No hay información publicada en la model card sobre corpus de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO. La model card no detalla cómo se aplica cada sidecar durante la inferencia ni los scripts de carga para vLLM u otros motores.

## Capacidades

- Generación de texto, razonamiento y matemáticas, según los benchmarks presentados (GSM8K, MATH-500, ARC-Challenge, GPQA-Diamond).
- Generación de código, con resultados reportados en HumanEval+ y MBPP+.
- Tool calling o function calling, con 100 % (40/40) en BFCL Tool Calling según la model card.
- Cumplimiento de instrucciones, con los resultados de IFEval reportados por el autor.
- Ventana de horizonte largo, con un benchmark de 16K Long-Horizon al 100 % (20/20).
- Componente de decodificación especulativa (drafter DFlash-2) y un bucle de repetición WS-Loop k=3.
- Verificación de coherencia sin fugas de tokens especiales (Coherency-64 con 0 fugas en BF16 y NVFP4).
- Capacidades multilingües: no disponibles (no se declaran idiomas soportados).

## Casos de uso

- Servicio de generación con requisitos estrictos de formato: usar IFEval prompt-strict (79,11 % en BF16) como filtro de calidad y el ship gate del autor como paso de validación en CI.
- Agentes con llamada de herramientas: la puntuación de 100 % en BFCL Tool Calling (40/40) permite integrar el modelo en flujos de orquestación con function calling, verificando el formato de argumentos con tests propios.
- Despliegue en GPU con presupuesto de memoria reducido: la variante NVFP4 pesa 37,56 GB y la SuperTern-v3.5 17,68 GB, lo que permite ejecución en una sola GPU Blackwell con configuración compatible con NVFP4.
- Razonamiento matemático en pipelines de generación de problemas o verificación: los resultados en GSM8K (96,74 % BF16) y MATH-500 (91,60 % BF16) permiten usarlo en escenarios de cálculo con verificación posterior.
- Generación de código asistida en repositorios: con HumanEval+ al 87,80 % en BF16, sirve para completados y refactorizaciones, integrando tests de ejecución como filtro.
- Procesamiento de documentos con contexto largo: el benchmark de 16K Long-Horizon sugiere uso en análisis de documentos extensos, aunque no se especifica la longitud máxima de contexto.
- Evaluación comparativa de cuantizaciones: la presencia de BF16, NVFP4 y SuperTern-v3.5 en el mismo repositorio permite medir la degradación de cada formato (diferencia macro de 0,46 pp entre BF16 y NVFP4).

## Benchmarks y rendimiento

Datos reportados por el autor en vLLM 0.36.0 sobre RTX PRO 6000 Blackwell. No son resultados verificados de forma independiente.

| Benchmark (split) | BF16 (Complete) | NVFP4 (nvfp4_e2m1_blk16) | NVFP4 Δ vs BF16 | Neutrino (SuperTern-v3.5) |
|---|---:|---:|---:|---:|
| ARC-Challenge (1172) | 93,94 % (1101/1172) | 94,37 % (1106/1172) | +0,43 pp | 37,54 % (440/1172) |
| GPQA-Diamond (198) | 61,62 % (122/198) | 66,67 % (132/198) | +5,05 pp | no disponible |
| GSM8K (1319) | 96,74 % (1276/1319) | 95,30 % (1257/1319) | -1,44 pp | 3,64 % (48/1319) |
| MATH-500 (500) | 91,60 % (458/500) | 90,40 % (452/500) | -1,20 pp | no disponible |
| IFEval prompt-strict (541) | 79,11 % (428/541) | 76,16 % (412/541) | -2,95 pp | no disponible |
| HumanEval+ (164) | 87,80 % (144/164) | 84,15 % (138/164) | -3,65 pp | no disponible |
| MBPP+ (378) | 76,46 % (289/378) | 74,07 % (280/378) | -2,39 pp | no disponible |
| BFCL Tool Calling (40) | 100,00 % (40/40) | 100,00 % (40/40) | +0,00 pp | 2,50 % (1/40) |
| Coherency-64 (64) | 98,44 % (63/64) | 100,00 % (64/64) | +1,56 pp | 50,00 % (32/64) |
| 16K Long-Horizon (20) | 100,00 % (20/20) | 100,00 % (20/20) | +0,00 pp | no disponible |
| Media macro de 10 benchmarks | 88,57 % | 88,11 % | -0,46 pp | 23,42 % (4 benchmarks MC/smoke) |

Otros datos reportados: IFEval en BF16 con prompt-strict 79,11 %, inst-strict 84,89 % y prompt-loose 82,44 %; en NVFP4, prompt-strict 76,16 %, inst-strict 82,25 % y prompt-loose 79,30 %. Fugas de tokens especiales en Coherency-64: 0 en BF16, 0 en NVFP4 y 0 en Neutrino. El gate de verificación (verify_ship_gate.py con --require-nvfp4 --require-ternary --require-5bench) reporta 0 fallos según el autor.

## Requisitos de hardware

- VRAM estimada: BF16 requiere al menos 113,66 GB solo para pesos, por lo que no cabe en GPU de consumo; NVFP4 ocupa 37,56 GB y SuperTern-v3.5 17,68 GB, ambos solo pesos (hay que añadir KV cache y activaciones).
- GPU recomendadas: los resultados se obtuvieron en RTX PRO 6000 Blackwell. Para BF16 se necesitan múltiples GPU de 80 GB o superiores (A100/H100) con tensor parallelism; NVFP4 requiere hardware compatible con NVFP4 y SuperTern-v3.5 podría caber en una RTX 4090 de 24 GB solo si se gestiona el overhead de contexto.
- Consumer GPU: BF16 no; NVFP4 no cabe en 24 GB con contexto amplio; SuperTern-v3.5 (17,68 GB) es la única variante con posibilidad de caber en RTX 4090, aunque no está confirmado en la información disponible.
- Opciones de despliegue: el autor reporta vLLM 0.36.0; no se documentan llama.cpp, Ollama ni TGI. Los sidecars (Engram v2, DFlash-2, KV-QAT, WS-Loop) requieren integración específica no detallada.
- Latencia y throughput: no disponibles (solo se confirma que el drafter DFlash-2 está incluido, sin cifras de aceptación o velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Complete | 56.823.261.843 (metadatos Hub) | no disponible | Media macro 88,57 % en 10 benchmarks (BF16, autor) | Apache-2.0 | Hub, 0 descargas, 0 likes |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | no disponible | no disponible | no disponible | no disponible | Modelo base en Hub |
| Neutrino (SuperTern-v3.5, empaquetado en este repo) | no disponible | no disponible | 23,42 % media en 4 benchmarks | Apache-2.0 (según repo) | Incluido como sidecar |
| Otras variantes Qwen4 MoE de la familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos de otros autores no es posible con la información proporcionada; no se dispone de los datos de esas alternativas.

## Limitaciones y advertencias

- Los benchmarks son reportados por el autor sin verificación independiente; sin repositorio de evaluación público ni semillas documentadas.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso en producción.
- No se declaran idiomas soportados ni se detalla el corpus de entrenamiento, por lo que no se puede evaluar sesgo lingüístico.
- El rendimiento de la variante SuperTern-v3.5 cae drásticamente frente a BF16 (23,42 % frente a 88,57 % de media macro), con GSM8K al 3,64 %; su uso no es viable para tareas de razonamiento.
- El NVFP4 degrada algo menos (0,46 pp de media), pero empeora HumanEval+ en 3,65 pp y MBPP+ en 2,39 pp, lo que afecta a tareas de código.
- No se especifica la longitud máxima de contexto; el único dato es un benchmark de 16K.
- La discrepancia entre los 56.823.261.843 parámetros de los metadatos y el sufijo 35B-A3B del nombre base debe verificarse antes de dimensionar el despliegue.
- Los sidecars personalizados (Engram v2, DFlash-2, KV-QAT, WS-Loop) no documentan su formato ni su carga en motores estándar; su uso sin los scripts del autor no está garantizado.
- Riesgo de alucinación inherente a un modelo de lenguaje; la puntuación de Coherency-64 mide fugas de tokens especiales, no veracidad factual.
- La licencia Apache-2.0 permite uso comercial, pero los autores de los LoRA y componentes combinados no detallan sus términos individuales.

## Enlaces

- [Hugging Face: LeonidasTGBU/Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Complete](https://huggingface.co/LeonidasTGBU/Temple-Medium-Uni-Merge-Qwen4-35B-A3B-Complete)
- [Modelo base: inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1](https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1)
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la información disponible.
