# ahmedihamdy/Ternary-Bonsai-2-2B-ANE

## Resumen

Ternary-Bonsai-2-2B-ANE es una conversión a Core ML del modelo Ternary-Bonsai-2-2B (derivado de Qwen/Qwen3.5-2B) optimizada para ejecutarse íntegramente en la Apple Neural Engine (ANE) de los Mac con Apple Silicon. Lo publica el usuario ahmedihamdy como parte de la colección "Apple Neural Engine" (2B / 4B / 9B) y está pensado para su uso dentro de Astronomical, un estudio de IA local para macOS.

El modelo es multimodal (texto e imagen) con una ventana de contexto nativa de 128K (131.072 tokens), cuantización ternaria y un esquema de decodificación especulativa propio (DFlash2) con borrador de 4 capas. Su propuesta principal es lograr entre 43 y 48 tok/s en generación de texto con 0,00 GB de memoria GPU, es decir, liberar por completo la GPU del Mac para otras tareas mientras la inferencia corre en la ANE.

Es relevante ahora porque demuestra que un transformer multimodal de 2.000 millones de parámetros con contexto largo puede compilarse como ML Programs multifunción de Core ML sin operaciones fuera de la ANE, usando solo API públicas de Apple. El repositorio pesa 5,2 GB y tiene licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B) con torre de visión ViT de 24 bloques, cuantización ternaria y borrador especulativo DFlash2 de 4 capas; etiquetas del repo: deltanet, mlprogram, mlstate |
| Parametros totales | 2B (según nombre y modelo base); no disponible el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K (131.072 tokens), con cinco niveles: 8K, 16K, 32K, 64K y 128K |
| Tipos de cuantizacion | Ternaria (2 bits) convertida internamente a FP16 en bancos de la ANE por el compilador de Core ML |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`, ML Programs multifunción con `MLState`), librería `coreml` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal con torre de visión, y pasa por una cuantización ternaria de 2 bits en el proyecto Bonsai de Prism ML (`prism-ml/Ternary-Bonsai-2-2B-mlx-2bit`). La versión ANE compila como ML Programs multifunción de Core ML: 48 funciones compiladas en total, que cubren los cinco niveles de contexto (incluida la verificación especulativa `verify_8`), la cabeza de vocabulario de 248.320 tokens en tres variantes (`main`, `verify_8`, `draft_7`), la torre de visión de 24 bloques y el borrador DFlash2 (`drafter.mlmodelc` con `draft_round_8` e `ingest_context_64`). Todo ello con estado persistente (`MLState`) y encadenado de `IOSurface` sin copias.

La innovación destacable es la combinación de decodificación especulativa DFlash2 (bloques de 8 tokens) con ejecución íntegra en la ANE. El compilador de Core ML expande los pesos ternarios a FP16 densos, que se transmiten desde memoria unificada a ~205 GB/s; como una pasada de verificación en paralelo de 8 o 16 tokens transmite esos pesos una sola vez con una latencia muy parecida a un paso de 1 token, el especulativo multiplica el rendimiento cuando se aceptan tokens del borrador. El autor indica que la verificación con `MLComputePlan` da 0 operaciones fuera de la ANE. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y modo de razonamiento activable mediante etiquetas think (activo por defecto, desactivable con `/no_think`).
- Generación de código y razonamiento sobre código (Python, bursts estructurados).
- Capacidades multimodales de visión (pipeline `image-text-to-text`, torre ViT de 24 bloques).
- Contexto largo de hasta 128K tokens con escalado progresivo entre niveles.
- Decodificación especulativa integrada (DFlash2, bloques de 8 tokens).
- Prefill rápido (1.731 tok/s medidos en prompt de 5K).
- Soporte de caché de prompts en SSD (`astro_ssd_prompt_cache`) y rewind exacto de prefijo entre turnos.
- Recarga en caliente desde `coreml_model_cache` en 3,36 s.
- Ejecución local sin uso de GPU (0,00 GB).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Chat y asistencia conversacional local en macOS: el modelo logra 43–48 tok/s en conversaciones multi-turno con contexto largo, lo que permite sesiones fluidas sin conexión gracias a la ventana de 128K tokens y al rewind de prefijo entre turnos.
- Programación asistida en el escritorio: genera y verifica código en Python con el modo de razonamiento activado a 45–48 tok/s, integrándose en un editor o CLI que use la API local de Astronomical.
- Análisis de documentos e imágenes: al ser multimodal con torre de visión, puede describir capturas, diagramas o texto en imágenes dentro de un flujo documental que aproveche el contexto largo.
- Asistentes con contexto extenso (resúmenes de repositorios, historiales o informes): los niveles de 64K y 128K permiten procesar entradas largas en local con hasta 1000 tokens de prefijo por segundo en la carga inicial.
- Uso co-residente con cargas en GPU: al ocupar 0,00 GB de memoria GPU, encaja en flujos donde otro proceso (renderizado, entrenamiento ligero, MLX) utiliza la GPU mientras el chat o la visión corren en la ANE.
- Demos y prototipado de IA privada en Mac sin código de servidor: Astronomical expone una API local documentada, lo que permite consumir el modelo desde scripts sin depender de la nube.
- Investigación sobre cuantización ternaria y ejecución en ANE: sirve como referencia reproducible de compilación Core ML multifunción con decodificación especulativa y estado persistente.

## Benchmarks y rendimiento

Mediciones del autor en Apple M5 Pro (48 GB de memoria unificada), con muestreo temperature = 0.7, top_p = 0.95, top_k = 20 y 0,00 GB de GPU:

| Carga de trabajo | SSD prompt cache | ANE simple | Con DFlash2 (block_size = 8) |
|---|---|---|---|
| Código y razonamiento en Python (etiquetas think activadas) | No | 44,9 tok/s | 45,2–48,1 tok/s |
| Chat multiturno y relato creativo (etiquetas think activadas) | No | 44,5–47,8 tok/s | 43,2–46,4 tok/s |
| Seguimiento de código multiturno con 4K (etiquetas think activadas) | Sí | 40,9 tok/s | 40,0–42,4 tok/s |
| Ráfagas de código sin razonamiento (`/no_think`) | No | 44,9 tok/s | Hasta 61,2 tok/s |
| Prefill de prompt de 5K (nivel 8K) | No | 1.731 tok/s | 1.731 tok/s |
| Recarga en caliente desde `coreml_model_cache` | — | 3,36 s | 3,36 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta además una comparativa cualitativa dentro de su familia: 2B a 43–48 tok/s, 4B a 34–41 tok/s y 9B a 17–29 tok/s en el mismo Mac.

## Requisitos de hardware

- Memoria: el bundle residente ocupa 2,96 GB en disco y el repositorio 5,2 GB; al expandirse los pesos ternarios a FP16 en la ANE, el consumo de memoria unificada es mayor que el tamaño del archivo (el autor cita tráfico de pesos FP16 a ~205 GB/s). No se indica un mínimo exacto de memoria unificada.
- GPU: no se requiere GPU; el modelo usa 0,00 GB de memoria GPU y 0 operaciones fuera de la ANE.
- Hardware objetivo: Apple Silicon (ANE); las mediciones son en un Apple M5 Pro con 48 GB. No se publican cifras para M1, M2, M3 o M4.
- Despliegue: Core ML (ML Programs multifunción con `MLState`), ejecutado dentro de Astronomical para macOS; el autor indica que encaja en el presupuesto de programas de `aned`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencias y rendimiento: 43–48 tok/s en generación, 1.731 tok/s en prefill, 3,36 s de recarga en caliente y 100 % de recuperación de aguja en banco 0 según el texto de la model card (la imagen asociada no está transcrita en la información disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-2B-ANE | 2B, ternario | 128K | 43–48 tok/s en ANE (M5 Pro) | Apache 2.0 | Hugging Face, Core ML |
| prism-ml/Ternary-Bonsai-2-2B-mlx-2bit | 2B, ternario 2 bits | No disponible | No disponible; el autor señala que la ruta MLX en GPU es más rápida pero consume GPU | No disponible | Hugging Face |
| Qwen/Qwen3.5-2B | 2B | No disponible | No disponible | No disponible | Hugging Face |
| Versiones 4B y 9B de la misma colección ANE | 4B y 9B | 128K (según la colección) | 34–41 tok/s y 17–29 tok/s respectivamente | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no disponible; no hay evaluación de sesgos en la información proporcionada.
- Alucinación: al ser un modelo de 2B parámetros, cabe esperar riesgo de alucinación notable en tareas de conocimiento; el autor no publica evaluación de fiabilidad.
- Idiomas: la lista de idiomas soportados no está disponible; el modelo base es Qwen3.5, pero no se confirma el rendimiento multilingüe de esta conversión.
- Plataforma: es un formato Core ML específico de Apple Silicon; no es portable a GPU NVIDIA, Linux o Windows.
- Licencia: Apache 2.0 permite uso comercial, pero las licencias del modelo base Qwen/Qwen3.5-2B y del proyecto Prism ML deben verificarse en sus respectivas páginas, ya que la información disponible no las detalla.
- Rendimiento: las cifras (43–48 tok/s, 1.731 tok/s de prefill) son mediciones del autor en un M5 Pro con 48 GB; en chips inferiores el rendimiento y la viabilidad de los niveles de 64K y 128K pueden degradarse notablemente.
- Precisión: la expansión interna de pesos ternarios a FP16 en la ANE no equivale a la inferencia en 2 bits en GPU, y no hay evaluación de pérdida de calidad frente al modelo base en la información proporcionada.
- Tool calling, agentes y multi-step reasoning: no confirmados en la documentación disponible; conviene verificarlos antes de usarlo en pipelines que los requieran.
- Repositorio de bajo tráfico (229 descargas, 0 likes en el momento de la consulta); no hay revisión independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2-2B-ANE
- Modelo base en MLX: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-2B
- Colección Apple Neural Engine (2B / 4B / 9B): https://huggingface.co/collections/ahmedihamdy/ternary-bonsai-2-apple-neural-engine-vision-dflash2-6b2e9afc6769c17fe3c54969
- Proyecto Astronomical: https://getastronomical.com/
- Repositorio GitHub de Astronomical: https://github.com/aosama/astronomical
- Última release para macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Discord del proyecto: https://discord.gg/E8a5qmhRhr
