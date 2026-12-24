# HadrianLabs/Qwen4-35B-A3B-Aether

## Resumen

Qwen4-35B-A3B-Aether es una cuantización de precisión mixta de 4 bits del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Hadrian Labs (Nueva Zelanda) en el formato propietario `.aether` para su runtime Hadrian Aether. El modelo combina pesos NVFP4 y MXFP8 (aproximadamente 4,2 bits por peso) con una torre de visión BF16 embebida, y está diseñado específicamente para GPUs Blackwell (`sm_120` / `sm_121`), como la RTX 5090 de 32 GB o configuraciones duales de 16 GB en modo peer.

El objetivo declarado del autor es superar la cuantización NVFP4 estándar en fidelidad frente al modelo BF16 original, manteniendo el 100 % de los expertos residentes en VRAM en 32 GB. El repositorio ocupa 69,6 GB e incluye el archivo `.aether` de 32,81 GiB (31,97 GiB de texto/MoE y 0,84 GiB de torre de visión BF16). Soporta entrada de imagen y texto (pipeline `image-text-to-text`) y declara cinco idiomas: inglés, chino, francés, alemán y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 134.220 tokens verificados en NIAH; longitud máxima declarada no disponible |
| Tipos de cuantizacion | NVFP4 + MXFP8 mixto (~4,2 bpw); torre de visión en BF16 |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (runtime Hadrian Aether) |

Datos adicionales: 10.240 expertos enrutados; tamaño del archivo `.aether` 32,81 GiB (17,93 GiB de expertos enrutados); tamaño del repo 69,6 GB; biblioteca `aether`.

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del MoE Qwen/Qwen4-35B-A3B, que emplea una arquitectura de mezcla de expertos con 35B parámetros totales y 3B activos por token. Hadrian Labs aplica una cuantización mixta NVFP4 + MXFP8 orientada a las unidades de tensor de Blackwell, con los mismos pesos de texto cuantizados en los 10.240 expertos, y mantiene la torre de visión en BF16 embebida en el archivo (0,84 GiB), cargable de forma dinámica (`--vision dynamic`) sin ocupar VRAM de forma permanente.

No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO. La innovación técnica destacable es la cuantización en el formato `.aether` con decodificación especulativa `dflash2`, que el autor reporta con hasta 189,9 tok/s en conversación, 201,2 tok/s en código y 264,4 tok/s en JSON estructurado. Frente a NVFP4 estándar, el autor declara una divergencia KL frente a BF16 un 6,9 % menor (0,04290 vs. 0,04608 nats) y un 93,57 % de acuerdo top-1 en tokens.

## Capacidades

- Generación de texto y razonamiento en modo directo (`thinking=off` en todos los benchmarks publicados; soporte de etiquetas think no confirmado en la información disponible).
- Generación de código en Python, evaluada con ejecución estricta en HumanEval, HumanEval+ y MBPP+.
- Razonamiento matemático (MATH-500 con equivalencia SymPy).
- Razonamiento científico (GPQA Diamond).
- Seguimiento de instrucciones (IFEval, métricas strict y loose).
- Tool calling y salida JSON estructurada (92,50 % declarado en JSON & Tool-Calling).
- Capacidad multimodal imagen-texto: pipeline `image-text-to-text` con torre de visión BF16 embebida.
- Recuperación de contexto largo: 100 % (45/45) en NIAH multi-aguja hasta 134.220 tokens.
- Multilingüe en inglés, chino, francés, alemán y japonés.

## Casos de uso

- Asistente de código en producción: con 92,07 % en HumanEval y 85,98 % en HumanEval+, el modelo puede integrarse en pipelines de CI/CD para generación y revisión de código, con salida JSON estructurada (92,50 %) para encajar en herramientas de automatización.
- Atención al cliente multi-turno: la ventana de contexto verificada de 134.220 tokens permite mantener historiales largos de conversación y documentación de producto sin truncar, con 189,9 tok/s de decodificación en conversación.
- Análisis de documentos extensos: el 100 % de recuperación NIAH a 134K tokens lo hace adecuado para extracción de información en contratos, informes o expedientes largos.
- Razonamiento matemático y científico asistido: con 84,20 % en MATH-500 y 68,69 % en GPQA Diamond, es utilizable para tutoría técnica, verificación de cálculos y apoyo a investigación en dominios STEM.
- Procesamiento multimodal de imágenes: la torre de visión embebida permite describir capturas, extraer texto de imágenes o analizar diagramas en flujos de trabajo documentales.
- Agentes con tool calling: el soporte de JSON y function calling permite construir agentes que consulten APIs, bases de datos o servicios externos en varios pasos.
- Despliegue en estación de trabajo local con RTX 5090: al caber el 100 % de los expertos en 32 GB de VRAM, es viable para entornos con requisitos de privacidad donde no se puede usar la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; todos en `thinking=off`):

| Benchmark | Métrica | Valor |
|---|---|---|
| WikiText-2 Raw (test, ctx=512) | Perplejidad | 7,4833 |
| GPQA Diamond | Accuracy pass@1 | 68,69 % |
| HumanEval | pass@1 (ejecución estricta) | 92,07 % |
| HumanEval+ (EvalPlus) | pass@1 estricto | 85,98 % |
| MBPP+ (EvalPlus) | pass@1 estricto | 76,19 % |
| MATH-500 | Accuracy (equivalencia SymPy) | 84,20 % |
| IFEval | Prompt-Level Strict | 78,19 % |
| IFEval | Prompt-Level Loose | 82,62 % |
| JSON & Tool-Calling | — | 92,50 % |
| NIAH multi-aguja (hasta 134.220 tokens) | Recall | 100,0 % (45/45) |

Mejoras declaradas frente a NVFP4 estándar: +1,52 pp en GPQA Diamond, +1,22 pp en HumanEval y +3,00 pp en MATH-500 (p = 0,040, McNemar emparejado). Rendimiento declarado en Blackwell: 189,9 tok/s en conversación, 201,2 tok/s en código, 264,4 tok/s en JSON estructurado, 7.808 tok/s de prefill en frío a 64K y 216,1 tok/s de decodificación a 128K.

## Requisitos de hardware

- VRAM: 32,81 GiB para el archivo `.aether` completo (31,97 GiB de texto/MoE + 0,84 GiB de torre de visión BF16); 17,93 GiB de expertos enrutados.
- GPU recomendadas: RTX 5090 (32 GB) o RTX PRO Blackwell para residencia completa en una sola tarjeta; dos GPUs de 16 GB en modo peer para el mismo resultado.
- En una GPU de 16 GB se requiere la edición `Qwen4-35B-A3B-Single-GPU-Aether` (27,38 GiB, 11,78 GiB de expertos enrutados, 100 % en VRAM en Blackwell de 16 GB como RTX 5060 Ti, 5070 Ti o 5080).
- Requiere hardware Blackwell (`sm_120` / `sm_121`) para el formato NVFP4/MXFP8; no hay soporte declarado para generaciones anteriores.
- Despliegue: runtime Hadrian Aether (librería `aether`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento declarado: hasta 189,9 tok/s conversacional, 201,2 tok/s en código, 264,4 tok/s en JSON, 7.808 tok/s de prefill en frío a 64K y 7.355 tok/s de prefill en frío a 134K.

## Comparativa con modelos similares

| Modelo | Formato / precisión | Tamaño | Hardware objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aether (este) | `.aether`, NVFP4 + MXFP8 (~4,2 bpw) | 32,81 GiB | 1x 32 GB o 2x 16 GB peer | Apache 2.0 | Menor divergencia KL frente a BF16; MATH-500 84,20 %; visión BF16 embebida |
| Qwen4-35B-A3B-Single-GPU-Aether | `.aether`, STQ-PAIR1 v8 Trellis (3,102 bpw) | 27,38 GiB | 1x 16 GB Blackwell | Apache 2.0 | 100 % VRAM en 16 GB; pensado para RTX 5060 Ti / 5070 Ti / 5080 |
| Qwen/Qwen4-35B-A3B (base) | Pesos originales (precisión no detallada) | no disponible | no disponible | no disponible | Modelo de referencia sin cuantizar |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible contrastar cifras de rendimiento entre ellos.

## Limitaciones y advertencias

- Los benchmarks son datos declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Todos los resultados publicados corresponden a `thinking=off`; el comportamiento con razonamiento extendido no está documentado.
- La cuantización a ~4,2 bpw introduce pérdida frente a BF16 (divergencia KL de 0,04290 nats en dominios fuera de distribución), aceptable para muchos usos pero no equivalente al modelo original.
- Requiere hardware Blackwell (`sm_120` / `sm_121`) y el runtime propietario Hadrian Aether; no hay soporte declarado en ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El modelo base y la cuantización se distribuyen con licencia Apache 2.0, pero conviene revisar los términos del runtime `.aether` para uso comercial.
- Idiomas soportados limitados a inglés, chino, francés, alemán y japonés; el español no figura entre ellos.
- No hay información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- La longitud máxima de contexto declarada no está disponible; la cifra de 134.220 tokens proviene de una prueba NIAH, no de una especificación oficial.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición para GPU única de 16 GB: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Runtime Hadrian Aether: https://github.com/hadrian-labs/aether
- Organización Hadrian Labs: https://github.com/hadrian-labs
