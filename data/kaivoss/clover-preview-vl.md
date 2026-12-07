# kaivoss/Clover-Preview-VL

## Resumen

Clover-Preview-VL es un modelo multimodal de tipo image-text-to-text construido por el usuario kaivoss a partir de Clover-35B-A3B-Preview, un modelo de difusión por bloques (block-diffusion) para texto desarrollado por Diffuspace, que a su vez deriva de Qwen3.6-35B-A3B. La aportación de este checkpoint es reincorporar la torre de visión original de Qwen3.6 (ViT más merger) sobre Clover y ajustar la conexión mediante SFT corto, de modo que el modelo de difusión recupera la capacidad de razonar sobre imágenes que tenía su ancestro autorregresivo.

El modelo es un MoE de aproximadamente 34.660 millones de parámetros totales (35B nominales, con 3B activos según la nomenclatura A3B), con un repositorio de 71,3 GB en bf16 y licencia Apache-2.0. Se distribuye como checkpoint fusionado completo (`CloverMoeVLModelLM`, 16 shards más `model-vision.safetensors`), listo para servir con SGLang usando decodificación auto-especulativa CLOVER, o de forma más lenta con Hugging Face Transformers.

Su relevancia radica en que demuestra que un modelo de difusión de lenguaje puede recuperar capacidades de visión y razonamiento multimodal mediante un injerto de torre visual y destilación de trazas de razonamiento de un profesor autorregresivo, manteniendo el paradigma de decodificación no autorregresiva por bloques. No obstante, se trata de un preview con evaluación muy reducida (30 preguntas por tarea), por lo que debe tratarse como una prueba de concepto más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de difusión por bloques (diffusion-language-model) con torre de visión injertada; clase `CloverMoeVLModelLM` |
| Parametros totales | 34.661.350.848 (~34,7B; 35B nominales) |
| Parametros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | 16.384 tokens (configurado en el ejemplo de servido con SGLang) |
| Tipos de cuantizacion | bf16 (checkpoint principal); NVFP4 para expertos enrutados (repo `kaivoss/Clover-Preview-VL-NVFP4`, ~23 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (16 shards + `model-vision.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de difusión de lenguaje por bloques (Clover, derivado de Qwen3.6-35B-A3B) con una mezcla de expertos, al que se le injerta la torre de visión ViT de Qwen3.6 junto con un merger reentrenado. El entrenamiento se realizó en dos fases documentadas: una primera de SFT corto de 103 pasos sobre 1.650 imágenes de LLaVA-OneVision para que el modelo aprenda a "ver", dejando intacto el razonamiento textual; y una segunda fase de destilación de 146 pasos (1,15 horas en una H200) con 1.833 trazas de razonamiento generadas por el profesor Qwen3.6-35B-A3B mediante rejection sampling (solo se conservaron las trazas cuya respuesta coincidía con el gold, con un coste de 2,59 USD en OpenRouter), más 500 filas de respuesta corta para no perder ese estilo. Las trazas se destilaron con el formato de etiquetas think.

La innovación técnica destacable es el uso de decodificación auto-especulativa CLOVER en SGLang, donde el mismo checkpoint actúa como modelo borrador y verificador, sin memoria GPU adicional para el borrador. El modelo base emplea decodificación por difusión de bloques en lugar de generación autorregresiva token a token.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes (VQA, gráficos, diagramas, documentos).
- Modo thinking opcional con etiquetas think, activable mediante `chat_template_kwargs: {"enable_thinking": true}`.
- Respuesta corta directa (modo no-think) para consultas simples.
- Procesamiento de una imagen por prompt en un único turno.
- Razonamiento sobre gráficos y tablas (ChartQA) y sobre escenas naturales (TextVQA, POPE, MMBench, AI2D).
- Capacidades de texto heredadas del modelo base Clover/Qwen3.6, presumiblemente razonamiento y código, aunque no se detallan en la información disponible.
- No soporta grounding ni salida de cajas delimitadoras.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Respuesta visual a preguntas sobre documentos y carteles: el modelo puede leer texto en imágenes (TextVQA 81,1) y responder preguntas directas en modo no-think con latencia baja, adecuado para digitalización asistida de formularios o cartelería.
- Análisis de gráficos y tablas: con ChartQA en 100,0 en la evaluación reducida, sirve para extraer tendencias y valores de gráficos de informes financieros o dashboards en pipelines de análisis documental.
- Moderación y verificación de contenido visual: POPE en 93,3 permite comprobar la presencia o ausencia de objetos en imágenes, útil en tareas de filtrado y control de calidad de datasets visuales.
- Asistencia técnica con razonamiento visible: el modo thinking con etiquetas think permite generar trazas de razonamiento auditables sobre diagramas técnicos (AI2D 86,7) para soporte de ingeniería o educación.
- Prototipado de investigación en modelos de difusión multimodal: al ser un preview con scripts de entrenamiento (`train_vl.py`, `prep_data.py`, `distill.py`), sirve como base para experimentar con difusión de lenguaje aplicada a visión.
- Servido de alto rendimiento en una sola GPU: con SGLang y decodificación especulativa CLOVER alcanza 500-590 tok/s en modo directo en una H200, adecuado para demos interactivas y pruebas de carga.
- Despliegue con memoria reducida: la variante NVFP4 (~23 GB de pesos) permite servir el modelo en GPUs con menos VRAM manteniendo un rendimiento medio de 84,2 frente a 88,2.

## Benchmarks y rendimiento

Evaluación del autor: 30 preguntas por tarea, decodificación greedy, mismos ítems en cada ejecución. Una pregunta equivale a 3,3 puntos, por lo que diferencias pequeñas son ruido.

| Tarea | Injerto sin entrenar | SFT solo visión | Este checkpoint (SGLang) |
|---|---|---|---|
| TextVQA | 74,4 | 81,1 | 81,1 |
| ChartQA | 83,3 | 96,7 | 100,0 |
| POPE | 93,3 | 93,3 | 93,3 |
| MMBench (en dev) | 80,0 | 80,0 | 80,0 |
| AI2D | 86,7 | 86,7 | 86,7 |
| Media | 83,5 | 87,6 | 88,2 |

Modo thinking (mismos ítems, respuestas puntuadas tras el cierre de las etiquetas think): media 75,8. El autor atribuye el descenso a que el 89% de las trazas cierran dentro de un límite de 2.048 tokens y las 16 que no lo hacen puntúan cero; la traza mediana es de 327 tokens. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 80 GB (el checkpoint pesa 69 GB en bf16).
- VRAM para la variante NVFP4: aproximadamente 23 GB de pesos, más overhead de activaciones y contexto.
- GPU recomendadas: una H200 (usada por el autor para entrenamiento y servido); también cabe en A100 80 GB.
- GPU de consumo: no cabe en GPUs consumer convencionales en bf16; la variante NVFP4 podría ajustarse en tarjetas de 24-32 GB, aunque no se confirma en la información disponible.
- Despliegue rápido: SGLang v0.5.23 con la rama `Akicou/sglang@clover-vl` y decodificación especulativa CLOVER, parser de razonamiento qwen3, `--max-running-requests 4 --context-length 16384`.
- Despliegue lento: Hugging Face Transformers con `run.py` (unos 8 segundos por respuesta corta y minutos por traza de razonamiento).
- Throughput en una H200 con SGLang: 150 preguntas VQA cortas en 18 segundos en modo directo, 500-590 tok/s de decodificación con longitudes de aceptación de 4,8-6,4; modo thinking, 150 preguntas en 2 minutos.
- Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover-Preview-VL | ~34,7B totales, ~3B activos | 16.384 | Difusión por bloques + ViT | Apache-2.0 | Hugging Face (preview) |
| Qwen3.6-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | Transformer autorregresivo + ViT | Apache-2.0 | Hugging Face |
| Clover-35B-A3B-Preview (base) | ~35B totales, ~3B activos | no disponible | Difusión por bloques, solo texto | Apache-2.0 | Hugging Face |

La comparativa cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada; el autor solo compara las tres fases de entrenamiento del propio modelo.

## Limitaciones y advertencias

- Una sola imagen por prompt y un único turno; no admite conversaciones multi-turno con imágenes ni múltiples imágenes.
- Sin capacidades de grounding ni salida de cajas delimitadoras.
- Las trazas de thinking a veces entran en bucle sin cerrar; se recomienda un límite de tokens mayor si se necesita cierre al 100%.
- Evaluación muy reducida (30 preguntas por tarea, una pregunta = 3,3 puntos); el autor pide tratarla como comprobación de cordura, no como resultado de benchmark.
- Modo thinking con rendimiento inferior al directo en la tabla (75,8 frente a 88,2) por el límite de tokens de las trazas.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; el rendimiento multilingüe no está evaluado.
- Licencia Apache-2.0, pero las imágenes de entrenamiento provienen de subconjuntos de LLaVA-OneVision con sus propios términos, que deben revisarse para uso comercial.
- Modelo preview: no se garantiza estabilidad de API, pesos ni soporte de servido a largo plazo.
- La ruta de servido rápida depende de una rama no fusionada de SGLang (`Akicou/sglang@clover-vl`), lo que añade riesgo de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaivoss/Clover-Preview-VL
- Cuantización NVFP4: https://huggingface.co/kaivoss/Clover-Preview-VL-NVFP4
- Modelo base Clover-35B-A3B-Preview: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/lmms-lab/LLaVA-OneVision-Data
- PR de SGLang con decodificación CLOVER: https://github.com/sgl-project/sglang/pull/46927
- Rama de SGLang con soporte de visión: https://github.com/Akicou/sglang/tree/clover-vl
