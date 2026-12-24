# HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether

## Resumen

Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether es una cuantización mixta de 4 bits del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada por Hadrian Labs (Nueva Zelanda) en formato propietario `.aether` para su runtime Aether. El objetivo declarado es ofrecer una fidelidad superior a la cuantización NVFP4 estándar en GPUs Blackwell de consumo (`sm_120` / `sm_121`, serie RTX 50), con residencia completa de los expertos en VRAM en una tarjeta de 32 GB o en dos de 16 GB en modo peer.

El artefacto ocupa 32,81 GiB (31,97 GiB de pesos de texto/MoE más 0,84 GiB de torre de visión BF16 embebida), con una precisión media de aproximadamente 4,2 bits por peso mediante mezcla de NVFP4 y MXFP8, y mantiene pesos cuantizados idénticos en los 10 240 expertos. La ficha se apoya únicamente en los datos declarados por el autor: no hay información disponible sobre el entrenamiento del modelo base ni sobre la metodología de cuantización más allá de lo indicado en la model card.

La relevancia actual es doble: por un lado, demuestra que es viable servir un MoE de 35B parámetros totales con visión y contexto de 134K tokens en hardware de consumo; por otro, introduce un formato y runtime no estándar (`.aether` / librería `aether`) que limita la portabilidad frente a GGUF o safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal con torre de visión; modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (según denominación del modelo base); número exacto no disponible |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | Hasta 134 220 tokens verificados en prueba NIAH (45/45); longitud máxima nominal no disponible |
| Tipos de cuantizacion | Mixta NVFP4 + MXFP8 (~4,2 bpw); torre de visión en BF16 |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (runtime Hadrian Aether); safetensors/GGUF no disponibles |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 69,6 GB |
| Descargas / likes | 0 descargas, 2 likes (a fecha de los datos) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, más una torre de visión que permite entrada image-text-to-text. Hadrian Labs no documenta cambios arquitectónicos sobre el modelo base: la aportación es exclusivamente de compresión y empaquetado. La cuantización combina NVFP4 y MXFP8 con un promedio de ~4,2 bits por peso, aplicada de forma homogénea a los 10 240 expertos, y mantiene la torre de visión en BF16 embebida en el artefacto (0,84 GiB), cargable de forma dinámica (`--vision dynamic`) para no ocupar VRAM de forma permanente.

No hay información disponible sobre el dataset de entrenamiento del modelo base, el número de tokens, ni sobre si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se detalla el procedimiento de calibración de la cuantización ni los algoritmos de asignación de precisión por capa. Lo que sí se declara es una validación de fidelidad: divergencia KL frente a BF16 de 0,04290 nats en ocho dominios no vistos (un 6,9 % inferior a NVFP4 estándar) y un 93,57 % de acuerdo top-1 en el token predicho. El runtime incorpora decodificación especulativa bajo el nombre `dflash2`, con velocidades declaradas de hasta 189,9 tok/s en conversación, 201,2 tok/s en código y 264,4 tok/s en JSON estructurado, además de 7 808 tok/s de prefill en frío a 64K.

## Capacidades

- Generación de texto y razonamiento científico: 68,69 % en GPQA Diamond con modo thinking desactivado.
- Generación de código: 92,07 % pass@1 en HumanEval, 85,98 % en HumanEval+ y 76,19 % en MBPP+ (evaluación estricta EvalPlus, thinking=off).
- Razonamiento matemático: 84,20 % en MATH-500 con equivalencia SymPy, con mejora declarada de +3,00 pp sobre NVFP4 estándar y 73,9 % en problemas de nivel 5.
- Seguimiento de instrucciones: 78,19 % de precisión estricta a nivel de prompt y 82,62 % laxa en IFEval.
- Tool calling y salida estructurada: 92,50 % en la evaluación declarada de JSON y tool calling.
- Capacidad multimodal image-text-to-text mediante torre de visión BF16 embebida, con carga dinámica para minimizar VRAM.
- Recuperación en contexto largo: 100 % (45/45) en NIAH multi-aguja hasta 134 220 tokens.
- Multilingüe en inglés, chino, francés, alemán y japonés.
- Modo thinking conmutable: todos los benchmarks publicados se midieron con thinking desactivado.
- Decodificación especulativa integrada (`dflash2`) en el runtime Aether.

## Casos de uso

- Asistente de código en local para desarrolladores con RTX 5090: el modelo cabe completo en 32 GB de VRAM y ofrece 201,2 tok/s en código con decodificación especulativa, lo que permite integrarlo en editores o terminales sin depender de la nube.
- Generación de JSON y llamadas a herramientas en pipelines de automatización: con un 92,50 % declarado en tool calling y 264,4 tok/s en salida estructurada, es adecuado para agentes que encadenan APIs con esquemas estrictos.
- Análisis de documentos largos con recuperación de agujas múltiples: los 134 220 tokens verificados en NIAH permiten resumir o consultar contratos, informes o repositorios extensos en una sola pasada, con 7 355 tok/s de prefill en frío a esa longitud.
- Atención al cliente multilingüe: cubre inglés, chino, francés, alemán y japonés en un único modelo, con contexto suficientemente amplio para mantener historiales de conversación largos y consultar bases de conocimiento inyectadas.
- Procesamiento de imagen y texto combinados: la torre de visión embebida permite tareas de descripción de capturas, extracción de datos de documentos escaneados o preguntas sobre imágenes sin un segundo modelo.
- Razonamiento matemático y tutoría técnica: el 84,20 % en MATH-500 y el 73,9 % en problemas de nivel 5 lo hacen utilizable para asistencia en ejercicios de nivel universitario, con la salvedad de que no se han publicado resultados con thinking activado.
- Despliegue en estaciones de trabajo con doble GPU de 16 GB: el modo peer permite repartir el modelo entre dos tarjetas sin spill a RAM, útil en entornos donde no hay una GPU de 32 GB disponible.
- Evaluación comparativa de cuantizaciones: por su validación de KL frente a BF16 en dominios no vistos, sirve como referencia para medir el impacto de la cuantización en tareas de código y matemáticas.

## Benchmarks y rendimiento

Todos los resultados proceden de la model card del autor y están marcados como no verificados (`verified: false`). Se midieron con thinking desactivado.

| Benchmark | Metrica | Resultado | Comparacion declarada |
|---|---|---|---|
| WikiText-2 Raw (ctx=512) | Perplejidad | 7,4833 | Mejor que NVFP4 estándar (valor no disponible) |
| GPQA Diamond | Accuracy pass@1 | 68,69 % | +1,52 pp frente a NVFP4 estándar |
| HumanEval | pass@1 estricto | 92,07 % | +1,22 pp frente a NVFP4 estándar |
| HumanEval+ | pass@1 EvalPlus estricto | 85,98 % | No disponible |
| MBPP+ | pass@1 EvalPlus estricto | 76,19 % | No disponible |
| MATH-500 | Accuracy (SymPy) | 84,20 % | +3,00 pp frente a NVFP4 estándar (81,20 %), p = 0,040 |
| IFEval | Prompt-level strict | 78,19 % | No disponible |
| IFEval | Prompt-level loose | 82,62 % | No disponible |
| JSON y tool calling | Accuracy | 92,50 % | No disponible |
| NIAH multi-aguja (134 220 tokens) | Recall | 100,0 % (45/45) | No disponible |
| Divergencia KL vs BF16 (8 dominios OOD) | KL (nats) | 0,04290 | -6,9 % frente a NVFP4 estándar (0,04608) |
| Acuerdo top-1 vs BF16 | Porcentaje | 93,57 % | +0,70 pp frente a NVFP4 estándar |

Rendimiento declarado del runtime: 189,9 tok/s en conversación, 201,2 tok/s en código, 264,4 tok/s en JSON estructurado, 7 808 tok/s de prefill en frío a 64K, 7 355 tok/s de prefill y 216,1 tok/s de decodificación a 128K. La validación se realizó sobre 1 138 peticiones consecutivas sin errores de servidor.

## Requisitos de hardware

- VRAM estimada: 32,81 GiB para el artefacto completo (31,97 GiB de texto/MoE y 0,84 GiB de torre de visión BF16); con `--vision dynamic` la torre no ocupa VRAM de forma permanente.
- GPU objetivo: Blackwell de consumo `sm_120` / `sm_121`, es decir, RTX 5090 de 32 GB o configuraciones RTX PRO de 32 GB.
- Configuración alternativa: dos GPUs de 16 GB en modo peer con residencia del 100 % en VRAM y 0 % de spill.
- En una sola GPU de 16 GB el modelo no cabe completo: el autor remite a la variante Qwen4-35B-A3B-Single-GPU-Aether (27,38 GiB, 3,102 bpw).
- Despliegue: únicamente mediante el runtime Hadrian Aether (librería `aether`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF o safetensors.
- Throughput declarado: hasta 189,9 tok/s en conversación, 201,2 tok/s en código y 264,4 tok/s en JSON estructurado; prefill en frío de 7 808 tok/s a 64K.
- Latencia: no disponible de forma explícita; puede inferirse de los valores de throughput anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether | 35B totales / 3B activos | Hasta 134 220 tokens verificados | `.aether`, NVFP4+MXFP8 (~4,2 bpw), 32,81 GiB | Apache 2.0 | MATH-500 84,20 %, HumanEval 92,07 %, GPQA-D 68,69 % | Hugging Face, runtime Aether |
| Qwen4-35B-A3B-Single-GPU-Aether (Hadrian Labs) | 35B totales / 3B activos | No disponible | `.aether`, STQ-PAIR1 v8 Trellis, 3,102 bpw, 27,38 GiB | Apache 2.0 | No disponible en la información proporcionada | Hugging Face, runtime Aether |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible | Pesos originales del modelo base | Apache 2.0 | No disponible en la información proporcionada | Hugging Face |
| Cuantización NVFP4 estándar de Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | NVFP4 | Apache 2.0 | MATH-500 81,20 %, KL OOD 0,04608 nats | No disponible |

La comparación con modelos de otros fabricantes del mismo segmento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks están marcados como no verificados por el autor; no hay evaluación independiente publicada.
- Los resultados se obtuvieron con thinking desactivado; el rendimiento con el modo thinking activado no está documentado.
- El formato `.aether` y la librería `aether` son propietarios de Hadrian Labs: no hay conversión documentada a GGUF, safetensors ni compatibilidad con runtimes estándar como vLLM, llama.cpp, Ollama o TGI.
- El modelo requiere GPUs Blackwell (`sm_120` / `sm_121`); no hay información sobre funcionamiento en arquitecturas anteriores (Ampere, Ada).
- En una GPU de 16 GB hay spill parcial a RAM, con la consiguiente degradación de latencia; el autor recomienda otra variante para ese caso.
- La cuantización de 4 bits introduce deriva frente a BF16 (KL de 0,04290 nats, 93,57 % de acuerdo top-1), con el riesgo asociado de degradación en tareas fuera de distribución.
- No hay información disponible sobre sesgos del modelo base, tasas de alucinación ni evaluación de seguridad.
- El soporte multilingüe se limita a cinco idiomas declarados; el español no figura entre ellos.
- El repositorio registra 0 descargas y 2 likes, lo que indica una adopción prácticamente nula y ausencia de validación por la comunidad.
- La licencia Apache 2.0 del artefacto no exime de verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, aunque este también figura como Apache 2.0.
- La torre de visión en BF16 añade 0,84 GiB al artefacto; si se carga sin `--vision dynamic`, consume VRAM de forma permanente.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Single-GPU: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Runtime Aether (GitHub): https://github.com/hadrian-labs/aether
- Hadrian Labs (GitHub): https://github.com/hadrian-labs
