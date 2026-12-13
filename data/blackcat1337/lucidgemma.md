# BlackCat1337/lucidgemma

## Resumen

LucidGemma es un modelo de visión-lenguaje (image-text-to-text) desarrollado por BlackCat1337, afinado a partir de `google/gemma-4-26B-A4B-it`. Se presenta como un modelo orientado a razonamiento espacial, consistencia entre vistas, abstención ante oclusión y razonamiento contrafactual, con aplicación declarada en robótica y entornos conversacionales. El modelo emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 25.800 millones de parámetros totales, de los cuales alrededor de 4.000 millones están activos por token, según se deduce de la nomenclatura A4B del modelo base.

El modelo se distribuye bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face, y está disponible en formato safetensors para la librería transformers. El repositorio ocupa 51,6 GB. Su relevancia actual radica en el enfoque en tareas de percepción 3D y razonamiento espacial con abstención calibrada, un área donde los modelos generalistas tienden a alucinar ante oclusiones o vistas parciales.

La ficha se basa en la información pública de la model card y en los resultados de benchmark declarados por el autor, que no están verificados de forma independiente. No se dispone de información sobre el proceso de entrenamiento, la composición del dataset ni innovaciones técnicas más allá de lo indicado en las etiquetas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de google/gemma-4-26B-A4B-it; vision-lenguaje |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (según nomenclatura A4B del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

LucidGemma es un modelo de mezcla de expertos (MoE) construido sobre `google/gemma-4-26B-A4B-it`, lo que implica una arquitectura transformer con enrutamiento disperso por token y un codificador visual para entrada image-text-to-text. El número total de parámetros es de 25.805.936.206, y la nomenclatura del modelo base sugiere aproximadamente 4.000 millones de parámetros activos por token, aunque este dato no se detalla explícitamente en la información disponible.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Las etiquetas del modelo mencionan "wise-ft" (WiSE-FT, interpolación de pesos para robustez ante distribución), "counterfactual" y "occlusion-abstention", lo que sugiere un ajuste fino orientado a robustez y calibración de abstención, pero no se aportan detalles técnicos del procedimiento. El dataset de entrenamiento referenciado es `BlackCat1337/gemma-trace-v5-train`.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text.
- Razonamiento espacial entre vistas (cross-view spatial consistency).
- Abstención ante oclusión: el modelo puede declarar que un objeto no es visible en lugar de alucinar su presencia.
- Razonamiento contrafactual sobre escenas visuales.
- Conversación multi-turno.
- Capacidades orientadas a robótica y percepción 3D.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- **Robótica de manipulación con oclusión**: el modelo puede evaluar si un objeto es visible o está ocluido en la escena y abstenerse de afirmar su presencia, lo que reduce errores de agarre o colisión en entornos con oclusiones parciales. Su entrenamiento específico en abstención ante oclusión lo hace adecuado para este escenario.
- **Consistencia entre vistas en inspección industrial**: dado un objeto observado desde varios ángulos, el modelo puede verificar la coherencia espacial de las respuestas, útil en control de calidad donde distintas cámaras observan la misma pieza.
- **Razonamiento contrafactual en entornos simulados**: permite plantear escenarios "qué pasaría si" sobre la posición o visibilidad de objetos, aplicable a planificación de trayectorias y validación de simulaciones.
- **Atención al cliente multimodal**: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (por ejemplo, capturas de producto o incidencias) en inglés, aunque su ventana de contexto no está documentada.
- **Asistencia a operarios con gafas de realidad aumentada**: integrado en un pipeline de visión, puede responder preguntas sobre la escena observada y señalar cuándo la información visual es insuficiente, evitando respuestas especulativas.
- **Evaluación de datasets de percepción 3D**: el modelo puede emplearse como evaluador automático de consistencia espacial en conjuntos como T-LESS o YCB-V, gracias a su calibración de abstención.
- **Investigación en calibración de modelos visión-lenguaje**: su tasa de falsa abstención y de alucinación ante oclusión lo convierten en un sujeto de estudio para medir calibración en tareas espaciales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / dataset | Métrica | Valor |
|---|---|---|
| T-LESS Real-Val (180 items, 20 escenas, 3 semillas) | T2/T3 Scene-Macro Accuracy | 51,82 |
| T-LESS Real-Val | Occlusion Hallucination Rate (U+, menor es mejor) | 67,74 |
| T-LESS Real-Val | Visible False Abstention Rate (F+, menor es mejor) | 12,20 |
| Sealed YCB-V Real-Test (119 items, 12 escenas, 3 semillas) | T2/T3 Scene-Macro Accuracy (RTX 6000 PRO) | 62,81 |
| Sealed YCB-V Real-Test | T2/T3 Scene-Macro Accuracy (Ampere A100-80GB) | 63,33 |
| Sealed YCB-V Real-Test | Visible False Abstention Rate (F+, menor es mejor) | 1,68 |
| FlagEval/ERQA (400 items, nativo, 3 semillas) | Native Accuracy (RTX 6000 PRO) | 49,00 |

No se han publicado en la información disponible resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 25.800 millones de parámetros en safetensors (aproximadamente 51,6 GB en fp16/bf16), se requiere al menos 52 GB de VRAM para inferencia en precisión completa. En cuantización de 8 bits, aproximadamente 26 GB; en 4 bits, alrededor de 13-15 GB, aunque no se documentan cuantizaciones oficiales.
- **GPU recomendadas**: A100-80GB y RTX 6000 PRO son las GPU mencionadas en los benchmarks del autor, lo que indica que el modelo se ha evaluado en hardware de 48-80 GB de VRAM.
- **Consumer GPU**: no cabe en GPU de consumo de 24 GB (RTX 4090) en precisión completa; requeriría cuantización agresiva (4 bits) y no está confirmado que funcione.
- **Opciones de despliegue**: transformers (librería declarada); endpoints compatibles según la etiqueta `endpoints_compatible`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LucidGemma | 25,8B totales (MoE, ~4B activos) | No disponible | Apache 2.0 | Gated en Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales (MoE, ~4B activos) | No disponible | Términos de Gemma | Público en Hugging Face |
| Alternativas de razonamiento espacial | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparables de otros modelos en las mismas tareas (T-LESS, YCB-V, ERQA) en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- **Acceso restringido**: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- **Idioma**: solo soporta inglés según la etiqueta del modelo; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- **Datos no verificados**: todos los resultados de benchmark son declarados por el autor y no han sido verificados de forma independiente.
- **Alucinación ante oclusión**: la tasa de alucinación ante oclusión en T-LESS es del 67,74 %, lo que indica que en escenas con oclusiones el modelo aún puede afirmar la presencia de objetos no visibles en una mayoría de casos.
- **Falsa abstención**: la tasa de falsa abstención en T-LESS es del 12,2 %, lo que implica que en ocasiones declina responder cuando el objeto sí es visible.
- **Contexto no documentado**: se desconoce la longitud máxima de contexto, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- **Licencia**: Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 podrían aplicarse condiciones adicionales del modelo base; conviene revisar los términos de Gemma.
- **Madurez**: el modelo tiene 52 descargas y 1 like en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.
- **Sesgos**: no se documentan sesgos conocidos, pero al ser un ajuste fino sobre Gemma 4 hereda los sesgos del modelo base.

## Enlaces

- [Hugging Face: BlackCat1337/lucidgemma](https://huggingface.co/BlackCat1337/lucidgemma)
- [Modelo base: google/gemma-4-26B-A4B-it](https://huggingface.co/google/gemma-4-26B-A4B-it)
- [Dataset de entrenamiento: BlackCat1337/gemma-trace-v5-train](https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train)
- [Dataset de evaluación: BlackCat1337/gemma-trace-v5-eval](https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-eval)
- [Paper referenciado: arXiv:2605.30557](https://arxiv.org/abs/2605.30557)
- [FlagEval/ERQA](https://huggingface.co/datasets/FlagEval/ERQA)
