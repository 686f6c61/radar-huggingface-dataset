# kataguru/Deepseek-4.1-SpitTake-58Gb.basalt

## Resumen

Deepseek-4.1-SpitTake-58Gb.basalt es una compresión variable-width del modelo oficial deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario kataguru (proyecto SpitTake / Kide v2.1). Su objetivo es ejecutar el modelo base, de arquitectura MoE multimodal con visión, en hardware de consumo (una RTX 50xx de 16 GB más 64–96 GB de RAM), reduciendo los expertos enrutados de 269,1 GiB a 57,99 GiB (-78,5 %) sin fine-tuning y sin eliminar expertos del modelo original.

La técnica combina anchura variable por capa, precisión mixta y enrutamiento dinámico, con cuantizaciones IQ3/iq2 en lugar de 1-bit, manteniendo en FP8 el módulo Engram y el contexto MLA elástico de 256k–1M. El paquete incluye además un runtime propio (.basalt) con parches de bucle, control de creatividad y seguridad de llamadas a herramientas.

Es relevante porque el modelo base completo requiere cientos de GiB de memoria, lo que obliga a usar APIs en la nube; esta variante permite inferencia local sin coste de API, con licencia MIT. El autor advierte de que el resultado está orientado a STEM, código, análisis técnico y finés, y que la ficción libre y la creatividad amplia se degradan frente a los pesos completos. El modelo se etiqueta como imagen-texto-a-texto, con idiomas inglés y finés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (visión) con enrutamiento dinámico, anchura variable y precisión mixta; módulo Engram FP8 y MLA de contexto elástico |
| Parametros totales | No disponible (datos del modelo base no publicados en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 256k–1M (MLA elástico FP8) |
| Tipos de cuantizacion | IQ3-XXS, IQ2-XXS, FP8 (Engram); 0 % IQ1_M |
| Idiomas soportados | Inglés (en), finés (fi) |
| Licencia | MIT |
| Formato de pesos | .basalt (formato propio SpitTake, runtime `basalt`; SHA256SUMS y runtime para Linux x86_64 sm120) |

Tamano de expertos enrutados: 57,99 GiB (68,3 GiB de pesos activos totales); repositorio de 283,8 GB; modelo base con 269,1 GiB de expertos MXFP4 y ~189 GiB de Engram FP8.

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal no especificado en detalle en la información disponible; la ficha describe que la variante SpitTake aplica compresión variable-width por capa, precisión mixta por experto y enrutamiento dinámico. Se mantienen 384/384 expertos vivos por capa (0 % REAP) y 0 % IQ1_M, lo que evita los problemas de colapso comunes en cuantizaciones de un bit. El módulo Engram se conserva íntegro en FP8 con lectura O_DIRECT, y la atención MLA conserva contexto elástico de 256k–1M.

No hay entrenamiento ni fine-tuning propio: el autor declara 0-SGD (derivación pura de pesos oficiales). Las mejoras proceden de parches de runtime, no del modelo: guardas anti-bucle post-thinking y de llamadas a herramientas mal formadas, control de creatividad con norma compensada (Kide v3), recarga en caliente del router en CUDA Graphs (c=1) y límite de presupuesto de pensamiento (6.144/4.096 tokens) con SafetyValve adaptativo. La compresión se calibró sobre un conjunto STEM/código, lo que penaliza la ficción y la creatividad original. El autor fija 57,99 GiB como inferior físico de la técnica; no habrá variantes menores de 58 GiB.

## Capacidades

- Generación de texto, razonamiento técnico, matemáticas y codificación en inglés y finés.
- Soporte multimodal imagen-texto-a-texto mediante módulo de visión.
- Tool calling y function calling con resolución DSML; guardas para evitar bucles y llamadas repetidas.
- Razonamiento multi-paso y modo pensamiento (etiquetas think), con presupuesto adaptativo de tokens.
- Contexto largo elástico de 256k–1M para documentos y sesiones extensas.
- Decodificación especulativa DSpark.
- Control de creatividad 0–100 % que ajusta temperatura, presencia, anchura de enrutamiento y longitud de pensamiento (0 % = baseline puro).
- Capacidad específica de análisis STEM y código; escritura técnica y edición.

## Casos de uso

- Asistente de programación local: ejecutar generación y revisión de código en una workstation con una RTX 50xx de 16 GB, usando el tool calling y la guarda anti-bucle para evitar llamadas duplicadas en agentes tipo Strata o Unsloth.
- CI/CD con explicación de errores: integrar el modelo vía runtime basalt para analizar fallos de compilación y proponer parches, con reasoning_effort bajo y contexto suficiente para logs.
- Atención técnica multilingüe (inglés-finés): respuestas a documentación y soporte para equipos y productos finlandeses, aprovechando el ajuste de idioma del modelo base.
- Análisis de documentos largos con imágenes: procesar informes PDF escaneados o capturas de gráficas con contexto de 256k–1M y visión, sin salir del equipo local.
- RAG local con router ajustable: desplegar un asistente de base de conocimiento usando el slider de creatividad (0 % para máxima precisión factual y de código).
- Evaluación de modelos STEM sin coste de API: usar el runtime y los benchmarks internos (GPQA Diamond 87,88 % a 0 %) para experimentos de cuantización en investigación.
- Agentes de automatización de tareas de código: exploración de repositorios con list_dir y edición, con el guarda de seguridad que convierte bucles de 512–2.048 tokens en una única llamada (~74 tokens, 6,3 s).

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| GPQA Diamond | 87,88 % | Verificado a 0 % de creatividad, baseline puro |
| ΔNLL (EN/FI, 6/6 lanes) | -0,01082 | Mejora con ridge compensado, fuera del baseline |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas de runtime citadas provienen de trazas de depuración del autor (p. ej., 40 minutos de traza Strata cortados en token 98 / ~2 s; bucles de 15–16× reducidos a una llamada).

## Requisitos de hardware

- VRAM + RAM combinada estimada: ~70 GiB (57,99 GiB expertos + ~68,3 GiB pesos activos, con contexto de 64k–256k).
- Hardware objetivo del autor: 1× RTX 50xx de 16 GB más 64–96 GB de RAM.
- GPU recomendadas: Blackwell (sm120), RTX 50xx de 16 GB o superior; no se especifican A100/H100 en la información disponible.
- Opciones de despliegue: runtime propio basalt (binario Linux x86_64 sm120 con WebUI, slider de creatividad y botón de descarga), más servicio `serve/service.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI por el formato .basalt.
- Latencia y throughput: no disponibles de forma general; ejemplos puntuales: tool call limpia en 6,3 s / 74 tokens y 6,4 s / 68 tokens con reasoning_effort bajo.

## Comparativa con modelos similares

| Modelo | Parametros/expertس | Contexto | Licencia | Ejecución local |
|---|---|---|---|---|
| Deepseek-4.1-SpitTake-58Gb.basalt | 57,99 GiB expertos (compresión de V4.1-Flash) | 256k–1M | MIT | Sí, ~70 GiB VRAM+RAM |
| DeepSeek-V4.1-Flash-1214 (oficial) | 269,1 GiB expertos + ~189 GiB Engram | Base MLA, no especificado | No disponible | No en consumo |
| Cuantizaciones GGUF estándar del base | ~135–145 GiB | no disponible | No disponible | Premisa del autor; datos no disponibles |

Los datos comparativos proceden del propio autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- La compresión poda neuronas raramente usadas fuera del conjunto STEM/código, por lo que la ficción y la creatividad libre son más repetitivas y estrechas que en el modelo completo.
- Riesgo de alucinación y de bucles en tool calling sin las guardas del runtime; se documentan casos de llamadas duplicadas con reasoning_effort = "none".
- Cobertura lingüística limitada a inglés y finés; no hay benchmarks de otros idiomas.
- 57,99 GiB es el límite inferior de la técnica; no habrá versiones menores, y las pruebas a 48 GiB cruzaron el límite de conocimiento factual.
- Uso comercial permitido por la licencia MIT, pero las notas de calidad y las pruebas internas son responsabilidad del usuario; las métricas citadas son del autor.
- El runtime es un binario específico para Linux x86_64 sm120 (Blackwell); no se documenta soporte para otras arquitecturas.
- La model card incluye numerosos detalles de parches con fecha y correcciones de código; conviene verificar SHA256SUMS antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Deepseek-4.1-SpitTake-58Gb.basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Zenodo Parte I: https://doi.org/10.5281/zenodo.25297127
- Zenodo Parte II: https://doi.org/10.5281/zenodo.25440775
