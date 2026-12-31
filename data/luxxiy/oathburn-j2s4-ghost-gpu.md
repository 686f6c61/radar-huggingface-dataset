# luxxiy/oathburn-j2s4-ghost-gpu

## Resumen
`luxxiy/oathburn-j2s4-ghost-gpu` es un derivado (finetune) de `HuggingFaceTB/SmolLM2-135M`, un modelo de lenguaje compacto de tipo transformer decoder desarrollado por HuggingFaceTB. El modelo tiene 134.515.008 parámetros y está orientado a generación de texto conversacional en inglés, con licencia Apache 2.0.

La relevancia de este tipo de modelo radica en su tamaño reducido: 135 millones de parámetros permiten inferencia en CPU y en GPUs de gama baja, además de su distribución vía ONNX y transformers.js para aplicaciones en navegador. Se entregaría como un punto de partida adecuado para prototipos de bajo coste, pruebas de pipelines conversacionales y despliegue en entornos con recursos limitados.

El repositorio fue creado y actualizado el 31 de diciembre de 2026, ocupa 0.3 GB y no registra descargas ni likes en el momento de la consulta. La model card reproduce la documentación de SmolLM2, por lo que la mayor parte de los datos técnicos provienen del modelo base.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder |
| Parametros totales | 134.515.008 (~135M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo distribuye safetensors y ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX; compatible con transformers.js |

## Arquitectura y entrenamiento
El modelo base SmolLM2-135M es un transformer decoder preentrenado con 2 billones de tokens en precisión bfloat16. El dataset combina FineWeb-Edu, DCLM, The Stack y conjuntos filtrados adicionales. El entrenamiento se realizó en 64 GPUs H100.

La versión instruct del modelo base se obtuvo mediante SFT con datasets públicos y propios (smol-smoltalk, Synth-APIGen-v0.1 de Argilla) y posteriormente con DPO usando UltraFeedback. `oathburn-j2s4-ghost-gpu` es un finetune de SmolLM2-135M, pero la información disponible no detalla los datos, hiperparámetros ni el proceso específico de dicho finetune, por lo que no se puede afirmar que conserve exactamente las capacidades de la versión instruct. No se documentan innovaciones técnicas adicionales.

## Capacidades
- Generación de texto en inglés, incluyendo respuestas conversacionales.
- Razonamiento básico y knowledge: los benchmarks del modelo base indican puntuaciones moderadas en MMLU cloze y ARC, no comparables a modelos de mayor tamaño.
- Generación de código limitada; no se ha documentado soporte específico de código en este finetune.
- Matemáticas muy limitadas: GSM8K 5-shot de 1.4 en el modelo base.
- SFT y DPO en el modelo base permiten instrucciones simples, resúmenes y reescritura de texto.
- Soporte de function calling limitado al modelo base de 1.7B; no se menciona para la variante de 135M.
- Compatible con Transformers, Transformers.js y calibración vía ONNX.
- No se documentan capacidades de visión ni audio.

## Casos de uso
- Atención al cliente automatizada de baja complejidad: con 135M parámetros y soporte de conversación, puede gestionar primeras respuestas, clasificación de consultas y respuestas breves en inglés en entornos de recursos limitados.
- Clasificación y etiquetado de texto en pipelines de datos: el modelo puede ejecutarse en CPU y generar respuestas para tareas de categorización o resumen sencillo en inglés.
- Autocompletado y sugerencias en editores web: con el formato ONNX y transformers.js puede integrarse en frontends para generar texto sin necesidad de servidor dedicado.
- Prototipado de asistentes conversacionales: permite validar el diseño de un sistema multi-turno antes de migrar a un modelo mayor, sin coste de infraestructura.
- Generación de texto en aplicaciones de bajo presupuesto: despliegue en dispositivos edge, Raspberry Pi o navegador gracias a su tamaño y formatos ONNX/transformers.js.
- Evaluación de pipelines de inferencia: útil para probar cuantización, latencia, streaming y TGI (text-generation-inference) en entornos de desarrollo antes de escalar.
- Transcripción o redacción de contenido breve en inglés: el modelo base fue entrenado en inglés y puede generar textos cortos para tareas internas con revisión humana.

## Benchmarks y rendimiento
Los datos disponibles corresponden al modelo base SmolLM2-135M, no específicamente a `oathburn-j2s4-ghost-gpu`.

Base preentrenada:

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42.1 | 41.2 |
| ARC (Average) | 43.9 | 42.4 |
| PIQA | 68.4 | 68.4 |
| MMLU (cloze) | 31.5 | 30.2 |
| CommonsenseQA | 33.9 | 32.7 |
| TriviaQA | 4.1 | 4.3 |
| Winogrande | 51.3 | 51.3 |
| OpenBookQA | 34.6 | 34.0 |
| GSM8K (5-shot) | 1.4 | 1.0 |

Versión instruct:

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (Average prompt/inst) | 29.9 | 17.2 |
| MT-Bench | 19.8 | 16.8 |
| HellaSwag | 40.9 | 38.9 |
| ARC (Average) | 37.3 | 33.9 |
| PIQA | 66.3 | 64.0 |
| MMLU (cloze) | 29.3 | 28.3 |
| BBH (3-shot) | 28.2 | 25.2 |
| GSM8K (5-shot) | 1.4 | 1.4 |

## Requisitos de hardware
- VRAM estimada: en FP32, aproximadamente 540 MB de pesos (134.5M × 4 bytes); en FP16/BF16, aproximadamente 269 MB; en cuantización INT8, alrededor de 135 MB; en INT4, aproximadamente 67 MB (estimación teórica basada en el número de parámetros).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluyendo RTX 3050, RTX 4090, A100 o H100. Para inferencia local sería suficiente una GPU integrada o incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna, e incluso en CPU y en navegador mediante Transformers.js/ONNX.
- Opciones de despliegue: Transformers, vLLM (posible, aunque poco habitual para este tamaño), llama.cpp/GGUF (requiere conversión), Ollama (requiere conversión a formato compatible), TGI (cita explícita en tags), ONNX Runtime y Transformers.js. El modelo en sí no incluye pesos GGUF en el repositorio.
- Latencia y throughput: no se han publicado mediciones. Por tamaño, se espera inferencia en CPU en centenares de milisegundos por token, pero no hay datos oficiales para este finetune.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (referencia MMLU cloze) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxxiy/oathburn-j2s4-ghost-gpu` | 134.5M | No disponible | No disponible para el finetune | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| SmolLM2-135M (base) | 135M | No disponible en la información | 31.5 | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135M | No disponible en la información | 29.3 | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | No disponible en la información | 30.2 | Apache 2.0 | Hugging Face |

No se dispone de comparación con otros finetunes de la comunidad por falta de datos en la información proporcionada.

## Limitaciones y advertencias
- El modelo está orientado al inglés; el soporte multilingüe no está documentado y probablemente sea deficitario.
- Riesgo elevado de alucinaciones y de inconsistencias lógicas, especialmente con 135M parámetros; debe usarse como herramienta asistiva y verificar la información.
- Los sesgos presentes en los datos de entrenamiento del modelo base (FineWeb-Edu, DCLM, The Stack) pueden reproducirse en las salidas.
- No se detallan los datos de entrenamiento ni el proceso de finetune de este repositorio, por lo que no se garantiza el comportamiento de la versión instruct del modelo base.
- El rendimiento en matemáticas y razonamiento complejo es muy limitado (GSM8K 1.4 en el modelo base).
- Se recomienda cautela antes de usar en producción: el modelo tiene 0 descargas y 0 likes en el Hub, lo que indica ausencia de validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo debe entenderse como una base de pruebas, no como una solución lista para producción.
- El contexto máximo no está especificado en la información proporcionada; asumir ventanas cortas hasta confirmar la configuración del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/luxxiy/oathburn-j2s4-ghost-gpu
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Instruct del base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- SFT dataset: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- DPO dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Function calling dataset: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Código de finetuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Librería de evaluación: https://github.com/huggingface/lighteval
