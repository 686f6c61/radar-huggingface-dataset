# Mannon/flan-t5-large-uz-query-rewriter

## Resumen

`Mannon/flan-t5-large-uz-query-rewriter` es un modelo seq2seq derivado de `google/flan-t5-large` (780 millones de parámetros) afinado mediante LoRA para reescribir transcripciones ruidosas de ASR en uzbeko y convertirlas en preguntas limpias y completas en el mismo idioma. El autor es el usuario de Hugging Face Mannon y el modelo está pensado como pieza intermedia de pipelines de atención al cliente basados en voz y de sistemas RAG sobre documentación en uzbeko.

El problema que resuelve es concreto: las transcripciones de ASR en uzbeko llegan con repeticiones, muletillas, errores de reconocimiento y variantes tipográficas de apóstrofos (`oʻ`, `gʻ`), lo que degrada la recuperación en un sistema RAG o la respuesta de un asistente. Este modelo normaliza esa entrada antes de pasarla al recuperador o al generador de respuestas.

Es relevante porque el uzbeko es un idioma de bajos recursos con poca cobertura de modelos especializados, y la propuesta reutiliza un backbone T5 ya entrenado en instrucciones con un ajuste LoRA ligero (rank 16 sobre las proyecciones q y v), lo que reduce el coste de entrenamiento y mantiene la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), ajuste LoRA sobre `google/flan-t5-large` |
| Parametros totales | 780 M (modelo base `google/flan-t5-large`, segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens de entrada / 64 tokens de salida (limites de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Uzbeko (`uz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz del repo con LoRA fusionado; carpeta `adapter/` con el adaptador LoRA y `training_args.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google/flan-t5-large`, un transformer encoder-decoder de 780 M de parámetros preentrenado y ajustado con instrucciones. Sobre ese backbone se aplica un ajuste LoRA con PEFT: rango 16, alpha 32, dropout 0.05, módulos objetivo `q` y `v`. El resultado se fusiona en la raíz del repositorio, de modo que el checkpoint se carga directamente con `AutoModelForSeq2SeqLM` sin necesidad de aplicar el adaptador por separado; la carpeta `adapter/` conserva el adaptador original y los hiperparámetros de entrenamiento.

Los hiperparámetros documentados son: 5 épocas, batch efectivo de 32 (8 x acumulación de gradiente 4), learning rate 5e-5, scheduler coseno con 62 pasos de warmup (10 %), weight decay 0.01, label smoothing 0.1, optimizador AdamW en precisión bf16, semilla 42 y selección del mejor checkpoint por ROUGE-L de validación. La tarea se formula como instrucción textual: se antepone la frase "Rewrite the noisy Uzbek ASR transcript into a clean, complete Uzbek question:" a la transcripción y el modelo genera la pregunta reescrita. En inferencia se recomienda búsqueda por haz con 4 haces, `no_repeat_ngram_size=3` y `early_stopping=True`. No se documenta el volumen ni la composición del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO (en un seq2seq de este tipo no es lo habitual).

## Capacidades

- Generación de texto seq2seq orientada a reescritura de consultas: convierte transcripciones ASR ruidosas en preguntas limpias y completas en uzbeko.
- Normalización de entrada: el ejemplo de uso del autor aplica una sustitución de variantes de apóstrofo (`ʻ`, `ʼ`, backtick, comillas tipográficas, etc.) por el apóstrofo ASCII antes de tokenizar, para homogeneizar `oʻ` y `gʻ`.
- Manejo de repeticiones y muletillas propias del habla espontánea (el ejemplo de la model card incluye "joylashgan joylashgan" y "alo, eshitilyaptimi").
- Integración en pipelines de ASR y RAG como paso de preprocesado previo a la recuperación.
- Soporte de instrucciones en inglés para definir la tarea, con salida en uzbeko.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Atención al cliente por voz en uzbeko: la transcripción del ASR se pasa por el reescritor antes de consultar la base de conocimiento; el modelo elimina muletillas y repeticiones y produce una pregunta canónica que mejora la precisión del recuperador.
- Preprocesado de pipelines RAG: insertar el modelo como nodo entre el ASR y el retriever para normalizar la consulta del usuario y reducir falsos negativos por ruido de reconocimiento.
- Búsqueda sobre documentación legal o técnica en uzbeko: el ejemplo de la model card muestra una consulta sobre la zona sanitaria y normativa, un dominio donde las transcripciones suelen ser largas y con errores; el reescritor condensa la intención en una pregunta recuperable.
- Analítica de llamadas: normalizar lotes de transcripciones para clasificarlas, agruparlas por tema o alimentar dashboards de motivos de contacto.
- Enrutado de tickets: generar una pregunta limpia que se use como clave para asignar el ticket al departamento o al agente adecuado.
- Generación de FAQs a partir de llamadas reales: reescribir las consultas frecuentes de los clientes para publicarlas como preguntas frecuentes en uzbeko.
- Evaluación de calidad de ASR: usar la pregunta reescrita como referencia para medir la fidelidad semántica de la transcripción original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que la selección del checkpoint se hizo por ROUGE-L de validación, sin publicar el valor numérico ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 3,1 GB solo para pesos (780 M de parámetros); en bf16/fp16 aproximadamente 1,6 GB; en cuantización de 8 bits alrededor de 0,8-1 GB y en 4 bits alrededor de 0,5 GB. Estas cifras son estimaciones a partir del tamaño del backbone, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 y 8 GB para fp32; cabe con holgura en RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también es viable en CPU para volúmenes bajos, dado el tamaño del modelo.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (uso documentado por el autor), Text Generation Inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), y exportación a ONNX o cuantización con herramientas estándar para servir en CPU. No se documenta compatibilidad con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. Con 64 tokens de salida y búsqueda por haz de 4, la latencia esperada es de decenas de milisegundos en GPU de gama media, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Mannon/flan-t5-large-uz-query-rewriter` | 780 M | 128 tokens de entrada / 64 de salida | Reescritura de consultas en uzbeko | Apache 2.0 | Hugging Face (208 descargas) |
| `google/flan-t5-large` | 780 M | 512 tokens | Instrucciones generales multilingues | Apache 2.0 | Hugging Face |
| `google/mt5-large` | 1,2 B | 512 tokens | Seq2seq multilingue (incluye turquico) | Apache 2.0 | Hugging Face |
| `Qwen2.5-1.5B-Instruct` | 1,5 B | 32 768 tokens | Instrucciones multilingues, soporte parcial de uzbeko | Apache 2.0 | Hugging Face |

La ventaja diferencial frente a `google/flan-t5-large` y `google/mt5-large` es la especialización en la tarea y el idioma: un modelo genérico no está ajustado para limpiar transcripciones ASR en uzbeko ni para el formato de instrucción concreto. Frente a un LLM decoder-only como `Qwen2.5-1.5B-Instruct`, el reescritor es más pequeño y rápido, pero su ventana de contexto es mucho menor (128 tokens) y no soporta conversación multi-turno ni tool calling. No hay datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 128 tokens de entrada y 64 de salida, límites fijados en entrenamiento; transcripciones más largas se truncan y pueden perder información relevante.
- Entrenado exclusivamente para uzbeko; no se garantiza comportamiento correcto en otros idiomas ni en mezcla de idiomas.
- Especializado en una única tarea (reescritura de consultas); no es un asistente general ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinación: al ser un seq2seq generativo, puede introducir contenido ausente en la transcripción o reformular en exceso la intención original; conviene validar en producción.
- No se documenta el dataset de entrenamiento, su tamaño ni su procedencia, por lo que no se pueden evaluar sesgos ni cobertura de dominios.
- El preprocesado de apóstrofos es responsabilidad del usuario: el ejemplo de la model card aplica una sustitución explícita antes de tokenizar, y omitirla puede degradar la calidad de la salida.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `google/flan-t5-large`, también Apache 2.0.
- Solo 208 descargas y 0 likes en el momento de la consulta: es un modelo poco validado por la comunidad, sin benchmarks públicos ni informes de terceros.
- El recuento de parámetros del repo (3,2 GB) incluye pesos en fp32 y el adaptador; no debe usarse para inferir el tamaño real del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mannon/flan-t5-large-uz-query-rewriter
- Modelo base: https://huggingface.co/google/flan-t5-large
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
