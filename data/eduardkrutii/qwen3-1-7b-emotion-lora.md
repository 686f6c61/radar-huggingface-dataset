# EduardKrutii/qwen3-1.7b-emotion-lora

## Resumen

El modelo `EduardKrutii/qwen3-1.7b-emotion-lora` es un adaptador LoRA de clasificación de emociones en seis clases (`sadness`, `joy`, `love`, `anger`, `fear`, `surprise`) construido sobre el modelo base `Qwen/Qwen3-1.7B`. Lo desarrolla Eduard Krutii y se entrena mediante Supervised Fine-Tuning (SFT) con TRL y PEFT, con el objetivo de devolver siempre una salida JSON estricta del tipo `{"emotion": "<label>"}` sin envoltorios Markdown ni texto conversacional.

El adaptador resuelve un problema concreto: los modelos conversacionales generalistas, aun siendo capaces de clasificar emociones, tienden a añadir explicaciones o formato libre que rompe los pipelines downstream. Con solo 17.432.576 parámetros entrenables (el 1,003 % del modelo base) y un tamano de repositorio de 0,1 GB, el adaptador mejora la precisión en la tarea de forma notable respecto al modelo base, manteniendo intactas las capacidades generales del Qwen3-1.7B.

Es relevante por su eficiencia: se entrena en una única GPU NVIDIA L4 en 2,55 minutos con un pico de 3,88 GB de VRAM, lo que lo convierte en un ejemplo práctico de adaptación barata de un LLM pequeno para una tarea de clasificación con contrato de salida estricto. El modelo base Qwen3-1.7B es un transformer causal con modo de razonamiento desactivable; en este adaptador se usa con `enable_thinking=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen3-1.7B |
| Parametros totales | 17.432.576 parámetros entrenables en el adaptador (1,003 % del base); el modelo base Qwen3-1.7B tiene 1,7 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite fp16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B`, un transformer causal decoder-only. La configuración LoRA usa `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `target_modules="all-linear"`, es decir, se adaptan todas las capas lineales del modelo base. El entrenamiento se realiza con `trl.SFTTrainer` y `peft.LoraConfig`, con `assistant_only_loss=True`, `fp16=True` y `gradient_checkpointing=True`.

Los datos provienen de un subconjunto de `dair-ai/emotion` con splits preservados para evitar fuga de datos: 2.000 ejemplos de entrenamiento, 200 de validación y 400 de test. Cada ejemplo se formatea en ChatML con `enable_thinking=False` y un system prompt corto (`"Classify the emotion of the text. Reply with JSON only."`). Los hiperparámetros incluyen `learning_rate=2e-4`, scheduler coseno, `warmup_steps=10`, batch efectivo de 8 (`per_device_train_batch_size=4`, `gradient_accumulation_steps=2`) y `max_steps=120`. El entrenamiento se ejecuta en 1× NVIDIA L4 (Google Colab) en 2,55 minutos con 3,88 GB de VRAM pico. La pérdida de entrenamiento baja de 0,5319 a 0,0796 y la de validación de 0,1639 a 0,0825, sin signos de sobreajuste.

## Capacidades

- Clasificación de emociones en seis clases cerradas: `sadness`, `joy`, `love`, `anger`, `fear`, `surprise`.
- Generación de salida JSON estricta (`{"emotion": "<label>"}`) sin Markdown ni relleno conversacional, apta para parsing automático.
- Clasificación de textos cortos: mensajes de usuario, publicaciones de redes sociales y tickets de soporte.
- Uso con prompt corto: el adaptador alcanza su mejor rendimiento con el system prompt breve, sin necesidad de enumerar las etiquetas permitidas.
- Conservación de las capacidades generales del modelo base: la model card indica que no se observó olvido catastrófico en prompts de conocimiento general fuera de la tarea.
- Modo de razonamiento desactivado (`enable_thinking=False`) para minimizar latencia y evitar texto intermedio.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma específica; no es una capacidad declarada del adaptador.
- Capacidad multilingüe limitada al inglés; el resto de idiomas queda fuera de alcance.

## Casos de uso

- Moderación y enrutado de soporte al cliente: clasificar cada ticket entrante por emoción (`anger`, `fear`, `sadness`) para priorizar casos críticos y derivarlos al equipo adecuado; la salida JSON permite integrarlo directamente en un sistema de ticketing sin postprocesado.
- Análisis de sentimiento en redes sociales: procesar lotes de publicaciones cortas y agregar la distribución emocional por campaña o marca; el adaptador está entrenado precisamente sobre textos tipo tweet.
- Enriquecimiento de CRM: etiquetar automáticamente las interacciones con clientes con una emoción dominante para segmentación y análisis de satisfacción.
- Filtrado previo en pipelines de LLM: usar la emoción detectada como señal para decidir la respuesta de un modelo mayor (por ejemplo, activar un tono empático si se detecta `sadness` o `fear`).
- Monitorización de comunidades y foros: detectar picos de `anger` o `fear` en conversaciones para alertar a equipos de comunidad.
- Investigación en NLP: servir como línea base reproducible de clasificación de emociones con un LLM pequeno y un adaptador de bajo coste, entrenable en una GPU de consumo.
- Evaluación de calidad conversacional: medir la carga emocional de conversaciones sintéticas o de agentes durante pruebas A/B.

## Benchmarks y rendimiento

Evaluación sobre 400 ejemplos de test reservados de `dair-ai/emotion`. El modelo base se evalúa con un prompt largo que enumera todas las etiquetas permitidas; el adaptador, con el prompt corto.

| Metrica | Base Qwen3-1.7B (prompt largo) | LoRA fine-tuned (prompt corto) | Delta |
|---|---|---|---|
| JSON limpio, % | 100,00 % | 100,00 % | 0,00 % |
| JSON válido con etiqueta permitida, % | 97,75 % | 100,00 % | +2,25 % |
| Accuracy, % | 53,25 % | 80,50 % | +27,25 % |
| Macro F1, % | 40,34 % | 71,84 % | +31,50 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador pesa ~69,8 MB; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB de pesos, más overhead de activaciones y KV cache. En la práctica, el entrenamiento cupo en una L4 con 3,88 GB de pico, por lo que la inferencia es viable con 6-8 GB de VRAM.
- GPU recomendadas: NVIDIA L4, T4, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100. Cualquier GPU con al menos 6-8 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores.
- Opciones de despliegue: `transformers` + `peft` (como en el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, TGI, y exportación a GGUF para llama.cpp u Ollama si se fusiona el adaptador con el base.
- Latencia y throughput: no disponibles de forma oficial. Con `max_new_tokens=30` y decodificación greedy, la generación es corta y la latencia esperada es baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduardKrutii/qwen3-1.7b-emotion-lora | 17,4 M (adaptador) sobre 1,7 B | no disponible | Clasificación de emociones (6 clases) | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible | LLM generalista | no disponible en esta ficha | Hugging Face |
| Clasificadores BERT/RoBERTa fine-tuned en `dair-ai/emotion` | ~110-125 M | 512 tokens | Clasificación de emociones (6 clases) | habitualmente Apache 2.0 o MIT | Hugging Face |

El adaptador ofrece una precisión del 80,50 % y un macro F1 del 71,84 % sobre el test de `dair-ai/emotion`, con salida JSON nativa. Frente a un clasificador BERT pequeño, el coste computacional es mayor (1,7 B frente a ~110 M de parámetros), pero se gana en flexibilidad de prompt y en formato de salida estructurado. No se dispone de datos comparativos directos con otros adaptadores LoRA de la misma tarea.

## Limitaciones y advertencias

- Solo inglés: los textos en otros idiomas quedan fuera de alcance según la model card.
- Sesgos del dataset y del modelo base: `dair-ai/emotion` son tweets cortos con anotación subjetiva; los errores restantes se concentran entre clases semánticamente próximas (`anger` frente a `fear`, `joy` frente a `love`).
- Riesgo de alucinación: aunque el adaptador fuerza JSON válido en el 100 % de los casos evaluados, la etiqueta predicha puede ser incorrecta; no debe usarse como verdad absoluta.
- No apto para diagnóstico psicológico o médico de alta criticidad, tal como advierte el autor.
- Licencia no disponible: antes de uso comercial es necesario verificar los términos del adaptador y los del modelo base Qwen3-1.7B.
- Contexto efectivo no especificado: el adaptador se entrena con textos cortos; no se garantiza buen rendimiento con entradas largas.
- Dependencia del prompt: el rendimiento se mide con un system prompt corto concreto; cambios en el formato pueden afectar a la salida.
- Requiere cargar el modelo base completo (1,7 B) además del adaptador; no es un modelo autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EduardKrutii/qwen3-1.7b-emotion-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/dair-ai/emotion
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Transformers: https://github.com/huggingface/transformers
