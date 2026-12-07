# lazybrick/Qwen3.5-4B-Kiln-AutoRound-W4A16-g128

## Resumen

Qwen3.5-4B-Kiln-AutoRound-W4A16-g128 es una versión cuantizada a 4 bits del modelo multimodal Qwen3.5-4B desarrollado por el equipo Qwen (Alibaba). La compresión la firma el usuario lazybrick dentro del conjunto "Kiln", una serie de variantes cuantizadas del mismo modelo base evaluadas bajo un protocolo fijo contra la referencia en BF16. El objetivo es reducir el coste de despliegue manteniendo el máximo de calidad: el checkpoint pasa de 9,32 GB en BF16 a 3,80 GB, un factor de 2,45×.

El modelo base Qwen3.5-4B es un transformer multimodal de tipo image-text-to-text con 4.539 millones de parámetros, pensado para tareas de razonamiento, código, matemáticas y comprensión de imágenes y documentos. Esta variante conserva íntegro el codificador visual, los embeddings de tokens y la cabeza `lm_head` en BF16, y solo cuantiza el cuerpo del modelo de lenguaje con AutoRound en esquema W4A16 (pesos INT4 simétricos con grupo de 128, activaciones en BF16).

La relevancia práctica está en que el resultado se carga directamente en vLLM con kernels cuantizados compatibles y conserva la licencia Apache 2.0 del original. El autor publica además una evaluación comparativa completa frente al BF16, lo que permite cuantificar con precisión el coste en calidad de la cuantización antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cuantización compressed-tensors; arquitectura interna del base no detallada en la información disponible |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 32768`); el base se evaluó con presupuestos de 32.768–81.920 tokens en modo thinking |
| Tipos de cuantizacion | INT4 simétrico, group size 128, activaciones BF16 (W4A16); `lm_head`, embeddings y codificador visual en BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors con formato `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que procesa texto e imágenes (pipeline image-text-to-text), con un codificador visual separado del cuerpo del lenguaje. Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento con AutoRound, un método que ajusta por descenso de gradiente con signo los parámetros de redondeo y recorte de cada bloque (200 pasos, batch de 8) en lugar de usar redondeo uniforme. Los pesos quedan en INT4 simétrico con grupo de 128 y las activaciones se mantienen en BF16.

La calibración usa 512 conversaciones de HuggingFaceH4/ultrachat_200k (`train_sft`, revisión 8049631, semilla 42, plantilla de chat aplicada), concatenadas y cortadas en bloques de 2.048 tokens; AutoRound consume los primeros 128 bloques. El toolkit empleado es llm-compressor 0.13.0, compressed-tensors 0.18.0, auto-round 0.14.2 y flash-linear-attention 0.5.2. La receta exacta es `AutoRoundModifier(scheme="W4A16", group_size=128, iters=200, ignore=[...])`, con exclusión del codificador visual (`re:.*visual.*`), embeddings y `lm_head`. No se detalla en la información disponible el número de tokens de preentrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo instruct, con opción de desactivar el rastro de razonamiento mediante `enable_thinking=False`.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K y MATH-500).
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y razonamiento multimodal (MMBench, MMMU, MathVista).
- Lectura de documentos y OCR (DocVQA, TextVQA, OCRBench).
- Cumplimiento de instrucciones con formato estricto (IFEval).
- Conocimiento general y razonamiento académico (MMLU-Pro, ARC-Challenge, HellaSwag).
- Capacidad de seguir la plantilla de chat de Qwen y operar en modo thinking con presupuesto de tokens, según el modelo base.
- Soporte de tool calling y comportamiento agéntico: no confirmado explícitamente en la información disponible para esta variante, aunque el título del paper del base ("Towards Native Multimodal Agents") sugiere orientación agéntica.

## Casos de uso

- Extracción de datos de documentos escaneados: el modelo mantiene DocVQA en 95,3 ANLS tras la cuantización, por lo que sirve para digitalizar facturas, formularios y contratos con OCR y respuesta a preguntas sobre el contenido.
- Asistente de atención al cliente multimodal: admite conversaciones multi-turno con contexto de hasta 32.768 tokens y puede procesar capturas de pantalla o fotos que envíe el usuario para diagnosticar incidencias.
- Verificación de calidad en pipelines de OCR: con OCRBench en 87,2 (incluso superior al BF16), encaja como segundo paso que valida y corrige el texto extraído por un motor OCR clásico.
- Tutoría y resolución de problemas matemáticos con apoyo visual: útil para explicar ejercicios a partir de una foto del enunciado, aunque conviene revisar los resultados por la caída de 10,2 puntos en MATH-500.
- Despliegue en hardware modesto para prototipos: con 3,80 GB de pesos, cabe en GPUs de consumo y permite iterar en local con vLLM antes de escalar a la versión completa.
- Clasificación y enrutamiento de tickets con imágenes adjuntas: el modelo puede etiquetar y priorizar solicitudes a partir de texto e imagen en una sola pasada, reduciendo la latencia frente a pipelines separados.
- Generación asistida de documentación técnica a partir de diagramas: la capacidad de razonamiento visual (MMMU 66,9) permite describir arquitecturas o esquemas en texto estructurado.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando la variante cuantizada con el modelo base en BF16 bajo el mismo protocolo (modo instruct, decodificación greedy, hasta 8.192 tokens generados):

| Tarea | Métrica | BF16 (referencia) | AutoRound W4A16 | Δ |
|---|---|---:|---:|---:|
| MMLU-Pro | exact match | 74,6 | 72,8 | -1,8 |
| GSM8K | exact match, extract flexible | 83,2 | 82,3 | -0,9 |
| MATH-500 | math_verify | 83,4 | 73,2 | -10,2 |
| IFEval | prompt-level strict | 82,3 | 80,6 | -1,7 |
| HellaSwag | acc_norm | 65,4 | 64,8 | -0,6 |
| ARC-Challenge | acc_norm | 51,1 | 50,0 | -1,1 |
| WikiText-2 | perplejidad de palabra ↓ | 10,95 | 11,45 | +0,50 |
| MMBench-EN dev v1.1 | accuracy | 85,4 | 84,7 | -0,7 |
| MMMU (val) | accuracy | 69,6 | 66,9 | -2,7 |
| MathVista (mini) | accuracy | 81,0 | 80,3 | -0,7 |
| OCRBench | score | 86,3 | 87,2 | +0,9 |
| DocVQA (val) | ANLS | 95,3 | 95,3 | 0,0 |
| TextVQA (val) | accuracy | 82,8 | 82,5 | -0,3 |

Protocolo: lm-evaluation-harness 0.4.13 (0-shot, plantilla de chat) sobre vLLM 0.29.0 para texto, y VLMEvalKit (revisión 34a64e6) contra servidor vLLM para visión. En MMBench, MMMU y MathVista un extractor fijo (gpt-4o-mini) lee la opción elegida. Revisión del modelo base: 851bf6e. Estas cifras no son comparables con las de la model card oficial de Qwen3.5-4B, que usa modo thinking con sampling y presupuestos de 32.768–81.920 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,80 GB; con overhead de KV cache y activaciones, un despliegue con contexto de 32.768 tokens requiere aproximadamente 8–12 GB de VRAM según el tamaño de lote.
- GPU recomendadas: A100, H100 o L40S para producción con lotes grandes; RTX 4090 o RTX 3090 para desarrollo y cargas medias.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8–12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) para contextos moderados.
- Opciones de despliegue: vLLM es la vía documentada (`vllm serve ... --max-model-len 32768`), con selección automática de kernels cuantizados. La compatibilidad con llama.cpp, Ollama o TGI no está confirmada en la información disponible; el formato compressed-tensors apunta a vLLM como ruta principal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Kiln-AutoRound-W4A16-g128 | 4,54 mil M | 32.768 (despliegue) | INT4 W4A16, group 128 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base BF16) | 4,54 mil M | 32.768–81.920 (thinking) | BF16 | Apache 2.0 | Hugging Face |
| Otras variantes Kiln del mismo base | 4,54 mil M | No disponible | No disponible | Apache 2.0 | Colección lazybrick |

La comparación más directa es contra el base BF16: misma arquitectura y capacidades, con 2,45× menos tamaño y una pérdida media moderada en texto y visión, pero una caída notable en MATH-500 (-10,2). Frente a otras variantes Kiln, la información disponible no detalla sus esquemas de cuantización ni sus resultados, por lo que no se puede establecer una comparativa numérica.

## Limitaciones y advertencias

- Pérdida de calidad significativa en matemáticas: MATH-500 cae 10,2 puntos (de 83,4 a 73,2), lo que desaconseja esta variante para tareas de razonamiento matemático exigente sin validación adicional.
- Degradación moderada en razonamiento multimodal (MMMU -2,7) y en conocimiento (MMLU-Pro -1,8); aceptable para muchas aplicaciones, pero a tener en cuenta en dominios de alta precisión.
- La cuantización se calibró con 512 conversaciones de ultrachat_200k, un dataset general de chat; dominios muy alejados (código, documentos técnicos, idiomas no cubiertos) pueden sufrir una degradación mayor que la reportada.
- Riesgo de alucinación inherente al modelo base: no se han publicado métricas de fidelidad específicas en la información disponible.
- Idiomas soportados no documentados en esta ficha; conviene verificar el rendimiento en castellano antes de usarlo en producción.
- Sesgos conocidos del modelo base no detallados en la información disponible.
- Uso comercial permitido por la licencia Apache 2.0, pero al ser un derivado conviene citar al equipo Qwen según indica el autor.
- Solo 64 descargas y 0 likes en el momento de la consulta: ecosistema pequeño, sin validación independiente de los resultados publicados.
- El pipeline declarado es image-text-to-text; el uso puramente textual requiere pasar `chat_template_kwargs={"enable_thinking": false}` para obtener respuestas directas sin rastro de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lazybrick/Qwen3.5-4B-Kiln-AutoRound-W4A16-g128
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Colección Kiln Qwen3.5-4B: https://huggingface.co/collections/lazybrick/kiln-qwen35-4b-fired-small-6ac04982f4f1ce50a97da56d
- Dataset de evaluaciones: https://huggingface.co/datasets/lazybrick/kiln-evals
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
