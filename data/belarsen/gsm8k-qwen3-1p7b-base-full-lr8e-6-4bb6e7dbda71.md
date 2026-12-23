# belarsen/gsm8k-qwen3-1p7b-base-full-lr8e-6-4bb6e7dbda71

## Resumen

`belarsen/gsm8k-qwen3-1p7b-base-full-lr8e-6-4bb6e7dbda71` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B-Base sobre el conjunto de datos GSM8K, orientado a la resolución de problemas matemáticos de nivel escolar. Lo publica el usuario belarsen en Hugging Face como un experimento de entrenamiento reproducible, con una receta documentada en el archivo `training.json` del repositorio y checkpoints intermedios en la rama `checkpoints`.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B-Base (1.720.574.976 parámetros según los metadatos del Hub) y se distribuye en formato safetensors para su carga con `AutoModelForCausalLM` de la librería transformers. Su relevancia es acotada: no es un modelo generalista nuevo, sino una demostración de ajuste supervisado sobre una tarea concreta, con métricas de desarrollo publicadas por el autor (77,00 % de precisión en el mejor epoch).

No hay información sobre licencia, idiomas soportados ni datos de benchmarks estándar más allá de la precisión en desarrollo reportada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, heredada de Qwen/Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 31,0 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer decoder-only de 1.7 mil millones de parámetros. Sobre esa base se realizó un ajuste fino completo (todos los pesos actualizados, no LoRA ni adaptadores) sobre GSM8K, el conjunto de problemas matemáticos de nivel escolar. La receta se documenta en `training.json`, aunque sus hiperparámetros concretos (tasa de aprendizaje, batch size, número de tokens vistos) no se detallan en la información disponible; el identificador del modelo sugiere una tasa de aprendizaje de 8e-6.

El autor reporta tres epochs con métricas de desarrollo: epoch 1 (paso 436) con 76,40 % de precisión y pérdida 0,36981; epoch 2 (paso 872) con 76,60 % y 0,36741; epoch 3 (paso 1308) con 77,00 % y 0,36747. Se seleccionó el epoch 3 por máxima precisión en desarrollo, desempatando por menor pérdida y epoch más temprano. Los checkpoints resumibles de cada epoch están en la rama `checkpoints` del repositorio. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM`.
- Resolución de problemas matemáticos de nivel escolar (GSM8K), tarea principal del ajuste.
- Razonamiento paso a paso en problemas aritméticos de varios pasos, si el ajuste preserva el formato de cadena de pensamiento del dataset.
- Capacidades generales heredadas del Qwen3-1.7B-Base, aunque no verificadas tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de recetas de ajuste fino: el repositorio sirve como referencia reproducible para comparar hiperparámetros (por ejemplo, lr 8e-6) en tareas de razonamiento matemático con modelos de 1.7B.
- Generación de soluciones matemáticas de nivel escolar: el modelo puede resolver problemas aritméticos de varios pasos del estilo GSM8K, útil en entornos educativos o de tutela automatizada.
- Benchmark interno de razonamiento numérico: se puede usar como línea base para medir el impacto de técnicas de prompting o cuantización sobre un modelo ya especializado en matemáticas.
- Investigación sobre sobreajuste y olvido catastrófico: al ser un fine-tuning completo sobre un dataset estrecho, permite estudiar cuánto se degradan las capacidades generales del base tras el ajuste.
- Prototipado de asistentes de resolución de problemas con verificación: combinado con un verificador simbólico externo, puede integrarse en pipelines de generación y comprobación de soluciones.
- Docencia y divulgación: útil para ilustrar el flujo completo de fine-tuning (selección de epoch por precisión en desarrollo, exportación de checkpoints, publicación en el Hub) en cursos o talleres.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es la precisión en el conjunto de desarrollo de GSM8K reportada por el autor:

| Epoch | Paso | Precisión en desarrollo | Pérdida en desarrollo |
|---|---|---|---|
| 1 | 436 | 76,40 % | 0,36981 |
| 2 | 872 | 76,60 % | 0,36741 |
| 3 (seleccionado) | 1308 | 77,00 % | 0,36747 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K test, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y KV cache (el contexto no está documentado, por lo que el KV cache no se puede estimar con precisión).
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado (RTX 3060 Ti, RTX 4070, RTX 4090); A100/H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (el tag `text-generation-inference` está presente en el Hub) y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| belarsen/gsm8k-qwen3-1p7b-base-full-lr8e-6-4bb6e7dbda71 | 1,72B | no disponible | 77,00 % en desarrollo (GSM8K) | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible en la información | no disponible | no disponible en la información | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72B | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |

La comparativa se limita al modelo base y su versión instruct porque no se dispone de datos de otros modelos ajustados a GSM8K de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene consultar la licencia del modelo base Qwen3-1.7B-Base antes de desplegarlo.
- El ajuste se realizó únicamente sobre GSM8K, por lo que es esperable sobreajuste a ese formato y posible degradación de capacidades generales del base (olvido catastrófico).
- La precisión reportada (77,00 %) corresponde al conjunto de desarrollo del autor, no a un test oficial; puede estar sesgada por la selección de epoch.
- Riesgo de alucinación en problemas fuera de la distribución de GSM8K, especialmente en matemáticas más avanzadas o con contexto largo.
- No se documentan idiomas soportados; el dataset GSM8K es en inglés, por lo que el rendimiento en castellano es incierto.
- No se documenta la longitud de contexto efectiva ni el comportamiento con prompts largos.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado en 2026: es un artefacto experimental sin validación comunitaria.
- El repositorio ocupa 31 GB por incluir múltiples checkpoints en la rama `checkpoints`; la descarga completa no es necesaria para usar solo los pesos principales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/belarsen/gsm8k-qwen3-1p7b-base-full-lr8e-6-4bb6e7dbda71
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Commit del tokenizer recomendado: `ea980cb0a6c2ae4b936e82123acc929f1cec04c1` (en el repositorio de Qwen/Qwen3-1.7B-Base)
- Receta de entrenamiento: archivo `training.json` en el repositorio del modelo
- Checkpoints por epoch: rama `checkpoints` del repositorio del modelo
