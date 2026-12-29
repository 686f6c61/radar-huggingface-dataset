# LeonidasTGBU/Temple-Medium-DaisyRose-27B-Neutrino

## Resumen

Temple-Medium-DaisyRose-27B-Neutrino es un modelo derivado (fine-tune por capas y fusión) de RadixArk/DaisyRose-27B, publicado por el usuario LeonidasTGBU bajo el paraguas "temple-models". Se trata de un modelo denso de arquitectura híbrida -Gated DeltaNet más atención clásica- con 64 capas y una nomenclatura de 27B, aunque los metadatos del Hub reportan 15.080.748.144 parámetros en los pesos completos.

El modelo incorpora cinco palancas aditivas secuenciales (Levers 1 a 5) que según la model card combinan un ajuste Riemann-LoRA anclado en KL, un módulo Engram v2, un drafter DFlash-2 con sidecar KV-QAT, un bucle WS-Loop con k=3 y una fase final de cuantización (NVFP4 y SuperTern-v3.5). La model card declara un "macro" de 79,27 % en BF16 fusionado y 77,85 % en NVFP4 sobre una suite de 10 benchmarks.

Su relevancia actual es limitada pero técnica: es un ejemplo de pipeline de destilación/fusión con cuantización ternaria explícita y validación mediante un "ship gate" automatizado, publicado con licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido denso: Gated DeltaNet + atención clásica, 64 capas (según model card) |
| Parametros totales | 15.080.748.144 (metadatos del Hub); la model card se refiere a él como "27B" |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card cita un test "16K Long-Horizon", sin especificar la ventana oficial) |
| Tipos de cuantizacion | BF16, NVFP4 (`nvfp4_e2m1_blk16`), SuperTern-v3.5 (cuantización ternaria en proyecciones MLP densas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 26,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de RadixArk/DaisyRose-27B, descrito en la model card como un modelo denso híbrido de Gated DeltaNet más atención con 64 capas. Sobre esa base se aplican cinco palancas secuenciales:

- **Lever 1**: Riemann-LoRA anclado en KL con rango r=16 y alpha=32, que según la card reduce la cross-entropy de 3,23828 a 0,65342 con KL de 1,07161 y fusión a alpha=0,40 sobre 208/208 objetivos LM en FP32.
- **Lever 2**: módulo Engram v2 "fresh", con NLL activado de 0,01958 frente a 0,72363 desactivado y 0,72754 con datos barajados (ganancia NLL de 0,70406; ganancia causal frente a barajado de 0,70796).
- **Lever 3**: drafter DFlash-2 con sidecar KV-QAT de 64 capas; el MSE del drafter baja de 64,46875 a 7,09375.
- **Lever 4**: bucle WS-Loop con k=3, con divergencia KL entre k=1 y k=3 de 0,0004 (umbral declarado < 0,05).
- **Lever 5**: cuantización a NVFP4 (22,114 GB, cosine medio 0,9956, sin deriva) y SuperTern-v3.5 (25,884 GB, cosine medio 0,94696, aplicada solo a proyecciones MLP densas y saltando `linear_attn` y `self_attn`; macro Tier-1 de 83,5 % como canario).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El pipeline se valida con un script `verify_ship_gate.py` con los indicadores `--require-nvfp4`, `--require-ternary` y `--require-5bench`, que según la card se superó con 0 fallos.

## Capacidades

- Generación de texto y razonamiento matemático (GSM8K 95,98 % y MATH-500 77,4 % en BF16 según la card).
- Generación de código (HumanEval+ 89,02 %, MBPP+ 77,51 % en BF16).
- Seguimiento de instrucciones (IFEval 82,07 % con prompt-strict).
- Capacidad de function calling / tool calling parcial, reflejada en la evaluación BFCL (85,0 % en BF16 sobre 40 casos).
- Evaluación de conocimiento general y científico (ARC-Challenge 55,55 %, GPQA-Diamond 34,85 % en BF16).
- Capacidad de contexto largo declarada hasta 16K en el test Long-Horizon (100 % sobre 20 casos).
- Módulo Engram v2 con efecto causal medido, orientado a memoria/recuperación de hechos.
- Decodificación especulativa mediante drafter DFlash-2 y sidecar KV-QAT.
- Modo de cuantización ternaria (SuperTern-v3.5) y NVFP4.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- **Atención al cliente con conversaciones multi-turno**: el modelo está pensado para ventanas de hasta 16K verificadas en el test Long-Horizon, lo que permite mantener historiales largos de conversación con coherencia (Coherency-64 en 95,31 %).
- **Generación de código en pipelines de integración continua**: con HumanEval+ al 89 % y soporte de function calling parcial (BFCL 85 %), puede integrarse en herramientas de asistencia a la programación y revisión de parches.
- **Razonamiento matemático asistido**: GSM8K superior al 95 % permite usarlo en tutores o generadores de problemas proposicionales y aritméticos, con MATH-500 al 77 % para problemas más complejos.
- **Automatización de llamadas a herramientas y agentes**: el BFCL de 85 % y el WS-Loop k=3 habilitan flujos de varios pasos con validación interna antes de emitir la respuesta.
- **Despliegue en memoria reducida mediante cuantización**: la versión NVFP4 (22,1 GB) o SuperTern-v3.5 (25,9 GB) permite servirlo en GPUs con menos VRAM que BF16, con pérdida de calidad medida en la macro de benchmarks (77,85 % frente a 79,27 %).
- **Investigación en cuantización ternaria**: el modelo sirve como referencia reproducible para probar cuantizadores ternarios en proyecciones MLP densas dejando `linear_attn` y `self_attn` en precisión original.
- **Evaluación de decodificación especulativa**: el drafter DFlash-2 con sidecar KV-QAT ofrece un caso de estudio para medir aceleración en inferencia con verificador.
- **Generación guiada con instrucciones estrictas**: IFEval al 82 % permite tareas de formateo estructurado como resúmenes con esquemas fijos o plantillas de salida.

## Benchmarks y rendimiento

Resultados publicados en la model card para la versión BF16 fusionada y la versión NVFP4:

| Benchmark | BF16 (Complete) | NVFP4 |
|---|---:|---:|
| ARC-Challenge (1172) | 55,55 % | 55,72 % |
| GPQA-Diamond (198) | 34,85 % | 29,29 % |
| GSM8K (1319) | 95,98 % | 96,21 % |
| MATH-500 (500) | 77,4 % | 74,8 % |
| IFEval (541, prompt-strict) | 82,07 % | 82,44 % |
| HumanEval+ (164) | 89,02 % | 87,2 % |
| MBPP+ (378) | 77,51 % | 79,1 % |
| BFCL (40) | 85,0 % | 80,0 % |
| Coherency-64 (0 leaks) | 95,31 % | 93,75 % |
| 16K Long-Horizon (20) | 100,0 % | 100,0 % |
| **Macro de 10 benchmarks** | **79,27 %** | **77,85 %** |

No se han publicado comparaciones directas con modelos de terceros en la información disponible.

## Requisitos de hardware

- **BF16**: el repo de safetensors pesa 26,0 GB; para inferencia en BF16 se necesitan al menos 32 GB de VRAM, típicamente A100 40 GB, L40S, H100 o dos RTX 4090 en paralelo.
- **NVFP4**: el artefacto cuantizado ocupa 22,114 GB, apto para una RTX 4090 con margen reducido o para A100 40 GB / H100 80 GB con holgura.
- **SuperTern-v3.5**: el artefacto ocupa 25,884 GB, también en el límite de una RTX 4090 y cómodo en GPUs de 40 GB o más.
- **Consumer GPU**: caben las tres variantes en una RTX 4090 (24 GB) solo en cuantizaciones NVFP4 y con margen ajustado; en GPUs de 16 GB no es viable sin cuantización adicional no documentada.
- **Opciones de despliegue**: no disponible en la información proporcionada (no se cita vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y la arquitectura híbrida con Gated DeltaNet exigen kernels específicos).
- **Latencia y throughput**: no disponibles; solo se indica que el drafter DFlash-2 reduce el MSE de 64,46875 a 7,09375, lo que habla de calidad del borrador, no de velocidad medida.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con modelos de la misma categoría ni referencias a alternativas equivalentes. El único punto de referencia es el modelo base RadixArk/DaisyRose-27B, del que este es una variante fina con cuantización ternaria y drafter añadidos, pero no se aportan métricas del base para comparar.

## Limitaciones y advertencias

- La model card es autorreportada y no incluye detalles sobre metodología de evaluación, número de prompts, ni control de contaminación más allá de un "Coherency-64 (0 leaks)" que no se describe en detalle.
- El repositorio no tiene descargas ni "likes" al momento de la ficha, lo que reduce la evidencia independiente sobre su calidad.
- Los resultados de GPQA-Diamond (34,85 % en BF16) y ARC-Challenge (55,55 %) indican un conocimiento científico limitado, por debajo de modelos densos de 27B habituales.
- El modelo base es un fine-tune no oficial de Qwen3.5 (`qwen3_5` como etiqueta), por lo que puede heredar sesgos y comportamientos del original; no se detallan idiomas ni cobertura.
- El módulo Engram v2 y el WS-Loop k=3 no tienen descripción técnica en la model card; su comportamiento fuera del pipeline de entrenamiento no está documentado.
- La cuantización SuperTern-v3.5 deja `linear_attn` y `self_attn` sin cuantizar, lo que exige kernels mixtos y no garantiza despliegue directo en los motores estándar.
- La variante NVFP4 presenta caídas notables en GPQA-Diamond (34,85 % a 29,29 %) y BFCL (85 % a 80 %) que conviene tener en cuenta en tareas sensibles.
- Licencia Apache-2.0: permite uso comercial con atribución, pero no cubre las obligaciones derivadas de posibles licencias del modelo base ni de los datasets de entrenamiento, que no se especifican.
- No se publican requisitos de licencia específicos para el drafter DFlash-2 ni para el sidecar KV-QAT.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-DaisyRose-27B-Neutrino
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
