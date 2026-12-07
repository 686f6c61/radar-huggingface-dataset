# bipul22/Qwen4-35B-A3B-Decision-LoRA

## Resumen

Qwen4-35B-A3B-Decision-LoRA es un conjunto de adaptadores LoRA publicados por el usuario bipul22 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer híbrido de tipo MoE con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. El adaptador no busca generar texto libre, sino convertir al modelo en un clasificador de decisión de un solo token: dado un prompt multimodal, devuelve directamente la probabilidad calibrada de una etiqueta concreta (una opción A-Z, un sí/no o una puntuación ordinal de 0 a 9). Se distribuye en dos variantes, System 1 y System 1.5, entrenadas con recetas distintas de destilación de conocimiento.

La propuesta resulta relevante porque ataca un problema práctico de los pipelines con modelos generativos: el coste y la latencia de los tokens de salida y de las cadenas de razonamiento. Al fijar max_tokens=1 y extraer top_logprobs calibrados, el adaptador elimina el coste de verbosidad y ofrece una interfaz tipo API de decisiones. El entrenamiento se hizo sobre un corpus público multimodal (DTD, Oxford-IIIT Pet, Oxford Flowers, Food101, BoolQ y AI2 ARC) con 5.000 muestras de entrenamiento y 500 de validación, y los adaptadores ocupan solo 0,2 GB en el repositorio.

El modelo está pensado para entornos de producción con vLLM y para escenarios donde se necesita una señal de decisión rápida, calibrada y barata, en lugar de una respuesta en lenguaje natural. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 40 capas decoder que combinan GatedDeltaNet (atención lineal) y Sparse Attention; adaptador LoRA sobre el modelo base |
| Parámetros totales | 35B en el modelo base (no confirmado explícitamente en la información disponible) |
| Parámetros activos | Aproximadamente 3B (MoE); el adaptador LoRA entrena 19.169.280 parámetros, un 0,5825% de los parámetros densos activos |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador se distribuye en BF16; el checkpoint base de referencia usa W4A16 (expertos MoE en INT4 g32) con visión/atención/expertos compartidos en BF16 y PLE en FP8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido con 40 capas decoder que alternan GatedDeltaNet (atención lineal con kernels Triton de flash-linear-attention) y Sparse Attention, con una capa MoE de expertos enrutados y un experto compartido. El adaptador LoRA se aplica sobre las proyecciones de atención (q, k, v, o), las proyecciones de atención lineal (in_proj_qkv, in_proj_z, out_proj) y las proyecciones del experto compartido (gate, up, down), con r=16 y lora_alpha=32. Los expertos enrutados permanecen empaquetados en INT4 W4A16 y se ejecutan en paralelo mediante torch._grouped_mm.

El entrenamiento se realizó en una única GPU Ampere de 48 GB (24,67 GB de VRAM estática más 20,48 GB de RAM host para la tabla de búsqueda PLE FP8 de 20,5B parámetros). La variante System 1 se ajustó con entropía cruzada dura, regularización Brier (peso 0,05) y pérdida ordinal sobre 5.000 muestras públicas multimodales con resoluciones entre 384 y 1024 píxeles, una época, batch size 8 y acumulación de gradiente 2. La variante System 1.5 añade destilación de conocimiento desde las trazas de auto-razonamiento del propio Qwen4 base (reasoning_effort bajo, temperatura 4,0, blend_direct 0,45), con 2.000 muestras destiladas y 3.000 registros gold, usando kl_alpha 0,35, temperatura de destilación 3,5 y peso Brier 0,10. El acuerdo del profesor fue del 75,1% y el 100% de las muestras destiladas resultaron no colapsadas.

## Capacidades

- Decisión de un solo token con extracción de top_logprobs calibrados mediante el endpoint /v1beta/decisions.
- Tres primitivas de decisión: choice (selección categórica A-Z con orden de opciones barajado en entrenamiento), noul (probabilidad binaria calibrada sí/no) y score (rúbrica ordinal 0-9 con regularización ordinal y Brier).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento desactivado mediante chat_template_kwargs con etiquetas think vacías, para eliminar el coste de tokens de salida.
- Destilación de razonamiento tipo System 1.5: el modelo imita en un solo token las trazas lentas del Qwen4 base.
- Fusión zero-copy para servir en vLLM: el script merge_qwen4_lora.py enlaza por hardlink los 27 shards INT4/FP8 no modificados y fusiona solo los 7 shards BF16 modificados (250/250 matrices LoRA emparejadas).
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Moderación y clasificación de contenido: el adaptador permite asignar una categoría A-Z a un texto o imagen con una sola pasada y probabilidad calibrada, lo que reduce latencia y coste frente a generar una respuesta completa.
- Triaje de imágenes en inspección visual: con la primitiva noul se puede decidir sí/no (por ejemplo, si una imagen contiene un defecto) usando la probabilidad calibrada como umbral configurable.
- Puntuación ordinal de calidad: la primitiva score (0-9) sirve para rúbricas de evaluación automática de respuestas, con regularización ordinal que respeta el orden de las categorías.
- Enrutamiento de consultas en pipelines RAG: elegir entre un conjunto de herramientas o fuentes de datos mediante choice, con el orden de opciones barajado para evitar sesgos posicionales.
- Clasificación fine-grained de imágenes: los datasets de entrenamiento (pet, flowers, food, DTD) lo hacen adecuado para tareas de reconocimiento visual de categorías concretas.
- Evaluación automática de modelos: usar las probabilidades calibradas como juez binario o categórico en benchmarks, con NLL y Brier como métricas de calibración.
- Servicio de bajo coste en vLLM: al fijar max_tokens=1 y eliminar la verbosidad, se puede desplegar como API de decisiones con coste de salida nulo.

## Benchmarks y rendimiento

Resultados de validación pública sobre 500 muestras multidominio, extraídos de la model card:

| Modelo | Calibración (choice/noul/score) | Val 384px Acc / NLL | Val 1024px Acc / NLL / Brier | Por primitiva 1024px (choice/noul/score) |
|---|---|---|---|---|
| Base (Tech2wild W4A16-FP8PLE) | 2,15 / 6,00 / 2,90 | 73,8% / 0,6242 | 75,4% / 0,6112 / 0,3156 | 77,1% / 78,9% / 54,7% |
| system1 | 1,25 / 2,25 / 1,30 | 83,2% / 0,3986 | 84,6% (423/500) / 0,3840 / 0,1878 | 80,9% / 87,0% / 94,3% |
| system-1.5 | 1,20 / 2,55 / 1,05 | 83,4% / 0,4006 | 84,4% (422/500) / 0,3938 / 0,1961 | 80,5% / 87,6% / 92,5% |

Validación en PyTorch sin fusionar y antes del escalado de temperatura: system1 84,8% (val_loss 0,4116); system-1.5 83,8% (val_loss 0,4178). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,2 GB y se puede cargar sobre el modelo base cuantizado.
- El checkpoint base de referencia (W4A16 + FP8 PLE) requiere aproximadamente 24,67 GB de VRAM estática más 20,48 GB de RAM host para la tabla PLE de 20,5B parámetros.
- GPU recomendadas: una GPU Ampere de 48 GB (A6000, L40S o similar) es suficiente para el entrenamiento y la inferencia con el checkpoint cuantizado; para el modelo completo en BF16 se necesitarían varias A100/H100.
- En GPU de consumo: no cabe el modelo base completo; el adaptador solo es viable si se dispone de una GPU con suficiente VRAM para el checkpoint cuantizado, lo que en la práctica excluye las RTX 4090 de 24 GB para el modelo completo.
- Despliegue: vLLM es el entorno documentado, con el script de fusión zero-copy; llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Decision-LoRA (este) | 35B totales / ~3B activos | No disponible | Adaptador LoRA de decisión de un token sobre Qwen4 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Modelo generativo multimodal MoE | No disponible en la información | Hugging Face |
| Gemma-4-26B-A4B-Decision-LoRA (bipul22) | 26B totales / ~4B activos | No disponible | Adaptador LoRA de decisión sobre Gemma 4 | No disponible en la información | Hugging Face, vLLM |
| Inkling-2-Mini-Decision-LoRA / GGUF (bipul22) | No disponible | No disponible | Adaptadores de decisión en QLoRA y GGUF | No disponible en la información | Hugging Face, llama.cpp |

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; el rendimiento en otros idiomas no está documentado.
- El modelo está diseñado para devolver una única etiqueta; no es adecuado para generación de texto libre, razonamiento multi-paso ni agentes.
- Los benchmarks publicados se limitan a un conjunto de validación de 500 muestras de seis datasets públicos; no hay evaluación en MMLU, HumanEval, GSM8K ni en tareas de código o matemáticas.
- Riesgo de alucinación en la probabilidad: la calibración se ajustó con escalado de temperatura sobre el conjunto de validación, por lo que puede degradarse fuera de la distribución de entrenamiento.
- Sesgos potenciales derivados de los datasets de entrenamiento (clasificación de mascotas, flores, comida y escenas), que pueden no representar dominios industriales o médicos.
- El checkpoint base de referencia usa cuantización W4A16 y FP8 PLE; los resultados pueden variar si se sirve con otra cuantización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026, por lo que no hay validación independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, no detalladas en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bipul22/Qwen4-35B-A3B-Decision-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint cuantizado de referencia: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Colección System 1 y System 1.5: https://huggingface.co/collections/bipul22/system-1-and-system-15-multimodal-decision-models-6b0c1c15b31882130edb40f6
- Adaptadores Gemma 4 26B-A4B: https://huggingface.co/bipul22/Gemma-4-26B-A4B-Decision-LoRA
- GGUFs de Inkling-2-Mini: https://huggingface.co/bipul22/Inkling-2-Mini-Decision-GGUF
- Adaptadores QLoRA de Inkling-2-Mini: https://huggingface.co/bipul22/Inkling-2-Mini-Decision-LoRA
