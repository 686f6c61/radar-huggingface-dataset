# axelsirota/qwen2.5-1.5b-reclamos-conectamx-lora

## Resumen

El modelo `axelsirota/qwen2.5-1.5b-reclamos-conectamx-lora` es un adapter LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` para una tarea muy concreta: clasificar reclamaciones de clientes de ConectaMX, una operadora telefónica ficticia, y devolver un objeto JSON con las claves `categoria`, `urgencia` y `producto`. Lo desarrolla Axel Sirota (Data Trainers LLC) como material didáctico para el taller de Nerdearla México, y su interés reside en que es un ejemplo reproducible de ajuste fino eficiente con QLoRA en hardware modesto (una única GPU T4).

El adapter no es un modelo autónomo: requiere cargar el modelo base Qwen2.5-1.5B-Instruct en precisión de 4 bits y superponer los pesos LoRA. Los pesos del adapter suman 18.464.768 parámetros (unos 18,5 millones), lo que supone aproximadamente un 1,2 % del total del modelo base, con un repositorio de solo 0,2 GB. La licencia es Apache 2.0 y el idioma declarado es español.

Su relevancia práctica es doble: por un lado, demuestra que con 496 ejemplos sintéticos y 186 pasos de entrenamiento se puede pasar de un 7 % de acierto exacto en el modelo base a un 71 % con el adapter; por otro, sirve como plantilla para tareas de extracción estructurada (structured output) en dominios de atención al cliente, donde el formato de salida importa tanto como el contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct); r=16, alpha=32, dropout 0.05, todas las capas lineales |
| Parametros totales | 18.464.768 (pesos del adapter); modelo base: 1.500 millones aprox. |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | QLoRA NF4 para el entrenamiento; adapter en f16 para GGUF; el modelo base admite las cuantizaciones habituales de Qwen2.5 (GGUF, AWQ, GPTQ) |
| Idiomas soportados | es (español) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter PEFT) y GGUF (`adapter_reclamos.gguf`, f16) |

## Arquitectura y entrenamiento

El adapter se entrena con QLoRA: el modelo base Qwen2.5-1.5B-Instruct se carga cuantizado en 4 bits con formato NF4 y se congela, mientras se añaden matrices de bajo rango (r=16, alpha=32, dropout 0.05) en todas las capas lineales. El entrenamiento se ejecutó en una GPU T4 con 496 reclamaciones sintéticas de entrenamiento, 186 pasos, tamaño de lote 8, tasa de aprendizaje 2e-4 y precisión fp16. Se usó el formato prompt/completion de TRL, de modo que la pérdida se calcula únicamente sobre la respuesta del asistente y no sobre el prompt del sistema ni la entrada del usuario.

La innovación técnica no está en la arquitectura, sino en el enfoque de datos: el autor indica explícitamente que el ajuste fino enseña formato y comportamiento, no hechos nuevos. Es decir, el adapter internaliza el esquema JSON, el vocabulario cerrado de categorías, urgencias y productos, y la instrucción de responder solo con JSON, pero no añade conocimiento factual sobre la operadora. El adapter se exportó además a GGUF mediante `convert_lora_to_gguf.py` de llama.cpp (v1.0.0, f16) para su uso directo con Ollama.

## Capacidades

- Clasificación de reclamaciones en tres dimensiones: `categoria` (facturacion, falla_servicio, velocidad, cancelacion, atencion, equipo), `urgencia` (alta, media, baja) y `producto` (fibra, movil, tv, paquete).
- Generación de salida estructurada en JSON con un esquema fijo y vocabulario cerrado.
- Adherencia estricta al system prompt de entrenamiento (responde solo con JSON).
- Herencia de las capacidades del modelo base Qwen2.5-1.5B-Instruct (generación de texto, razonamiento básico, multilingüismo), aunque el fine-tuning está orientado exclusivamente a la tarea de clasificación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Triaje automático de tickets de soporte: el adapter convierte el texto libre de un reclamación en un JSON con categoría, urgencia y producto, lo que permite enrutar el ticket al equipo adecuado y priorizar por urgencia sin intervención humana.
- Enriquecimiento de bases de datos de CRM: cada reclamación entrante se clasifica de forma estructurada y se almacena en columnas separadas, facilitando análisis agregados por producto o tipo de incidencia.
- Etiquetado previo para modelos de resumen o RAG: el JSON de salida sirve como metadato para filtrar y recuperar documentos relevantes en un pipeline de atención al cliente con recuperación aumentada.
- Prototipado rápido en talleres y cursos: al caber en una GPU T4 y en formato GGUF para Ollama, sirve como ejemplo reproducible de fine-tuning con QLoRA para equipos que se inician en el ajuste de modelos.
- Clasificación en local o en el borde: con el adapter en GGUF y el modelo base cuantizado, puede desplegarse en una estación de trabajo sin GPU dedicada para volúmenes moderados de tickets.
- Generación de datos sintéticos etiquetados: el esquema cerrado permite usar el modelo para preetiquetar grandes volúmenes de reclamaciones y revisar después solo una muestra, reduciendo el coste de anotación.
- Validación de pipelines de structured output: sirve como caso de prueba para verificar que un sistema de parsing JSON tolera bien las respuestas del modelo y que el prompt del sistema se respeta en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 reclamaciones de prueba, comparando el modelo base con el adapter:

| Metrica | Modelo base | Con este adapter |
|---|---|---|
| JSON valido % | 100 | 100 |
| Categoria % | 36 | 96 |
| Urgencia % | 39 | 79 |
| Producto % | 71 | 92 |
| Exacto % | 7 | 71 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La métrica de urgencia (79 %) es la más baja de las tres dimensiones, lo que sugiere que la distinción alta/media/baja es la más ambigua para el modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el adapter en sí ocupa unos 0,2 GB; el modelo base Qwen2.5-1.5B-Instruct en 4 bits requiere aproximadamente 1-1,5 GB de VRAM, y en fp16 unos 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en 4 bits; una T4 (16 GB) es suficiente y fue la usada para el entrenamiento.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida, siempre que se use el modelo base cuantizado.
- Opciones de despliegue: PEFT (`PeftModel.from_pretrained`), llama.cpp y Ollama mediante el `Modelfile` con `ADAPTER ./adapter_reclamos.gguf` y `PARAMETER temperature 0`. No se documenta soporte explícito para vLLM o TGI con adapters, aunque PEFT es compatible con servidores que soportan LoRA.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño reducido del modelo base y la temperatura 0 sugieren una latencia baja y determinista, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| axelsirota/qwen2.5-1.5b-reclamos-conectamx-lora | 18,5 M (adapter) + 1,5 B (base) | no disponible | Clasificación JSON de reclamaciones en español | apache-2.0 | Hugging Face, GGUF para Ollama |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | no disponible | Modelo generalista de instrucciones | apache-2.0 | Hugging Face, múltiples formatos |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 B | no disponible | Modelo generalista pequeño | apache-2.0 | Hugging Face |
| Modelos de clasificación de texto clásicos (p. ej., BETO) | ~110 M | 512 tokens | Clasificación supervisada, no generativa | según modelo | Hugging Face |

La comparación directa más justa es contra el propio modelo base sin adapter: el adapter mejora el acierto exacto del 7 % al 71 % y la categoría del 36 % al 96 %, a costa de perder generalidad y quedar atado a un esquema JSON y un dominio concretos. Frente a un clasificador BERT, el adapter ofrece salida generativa estructurada y mayor flexibilidad de prompt, pero con más parámetros y mayor coste de inferencia.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre datos sintéticos de una operadora ficticia (ConectaMX); no debe usarse con reclamaciones reales sin validación previa.
- El fine-tuning enseña formato y comportamiento, no hechos nuevos: para conocimiento factual es necesario complementar con RAG, como indica el propio autor.
- La precisión en urgencia es del 79 %, la más baja de las tres dimensiones; en producción conviene revisar o calibrar esta etiqueta.
- Requiere usar exactamente el system prompt de entrenamiento; cambiarlo puede degradar la calidad o romper el formato JSON.
- El vocabulario de salida es cerrado (seis categorías, tres urgencias, cuatro productos); no admite categorías nuevas sin reentrenamiento.
- Riesgo de alucinación inherente al modelo base, aunque mitigado por la temperatura 0 y el esquema cerrado; aun así, puede producir JSON válido con etiquetas incorrectas.
- Idiomas: solo español; no se garantiza comportamiento en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe respetarse.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/axelsirota/qwen2.5-1.5b-reclamos-conectamx-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- llama.cpp (conversión LoRA a GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Nerdearla: https://nerdearla.com
