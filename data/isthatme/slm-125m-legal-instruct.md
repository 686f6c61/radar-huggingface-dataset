# isthatme/slm-125m-legal-instruct

## Resumen

slm-125m-legal-instruct es un modelo de lenguaje de 125,8 millones de parámetros, desarrollado por el usuario isthatme, especializado en responder preguntas sobre pasajes de texto legal y financiero. Se construye sobre el modelo base thesreedath/slm-125m-base mediante un proceso de tres etapas: una época adicional de preentrenamiento, un ajuste supervisado (SFT) sobre 9.999 ejemplos con contexto y una optimización de preferencias directa (DPO) sobre 2.274 pares evaluados por un juez automático. El modelo emplea una arquitectura LlamaForCausalLM con 12 capas, dimensión oculta de 768 y atención con RoPE, y está diseñado para tareas de extracción, resumen, reescritura en lenguaje llano y detección de preguntas sin respuesta en el pasaje.

La relevancia de este modelo radica en su tamaño reducido, que permite ejecutarlo en CPU y en GPUs de consumo, y en su enfoque de dominio cerrado: no pretende ser un asistente general, sino una herramienta de investigación para el procesamiento de documentos legales y financieros con contexto limitado. Su ventana de contexto es de 1.024 tokens, suficiente para pasajes de 300 a 600 tokens, que es el rango con el que fue entrenado. El modelo se distribuye con todos los artefactos de reproducibilidad: pesos de las tres etapas, conjuntos de datos, código de entrenamiento y resultados de evaluación.

Se trata de un modelo de investigación, no de un producto listo para producción. El propio autor advierte que comete errores, especialmente con nombres, números y fechas, y que cada respuesta debe contrastarse con la fuente. Su licencia es "other", lo que introduce incertidumbre sobre el uso comercial, y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | 125.848.320 (125,8 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (pesos en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (float32, ~500 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo Llama con 12 capas, dimensión oculta de 768, 12 cabezas de atención, FFN SwiGLU de 3.072, RoPE con base 10.000, RMSNorm y embeddings de entrada/salida atados. El vocabulario es un BPE personalizado de 16.384 tokens, con tokens especiales `<|bos|>`=0, `<|eos|>`=1 y `<|pad|>`=2. Los archivos de configuración corrigen los identificadores de BOS y EOS del modelo base, que estaban mal documentados.

El entrenamiento se realizó en tres fases. Primero, una época adicional de preentrenamiento sobre 2.040 millones de tokens (3.891 pasos, 8×H100, learning rate pico de 2e-4 con decaimiento coseno) usando case law estadounidense (HFforLegal/case-law), presentaciones SEC (PleIAs/SEC) y una porción web de fineweb-edu. Después, un SFT de 3 épocas con batch efectivo de 32 y learning rate 2e-5 sobre 9.999 ejemplos generados por Qwen2.5-7B-Instruct y filtrados por Phi-3.5-mini, con una mezcla de tareas: QA 45%, extracción 20%, resumen 15%, reescritura 10% y preguntas sin respuesta 10%. Finalmente, un DPO sobre 2.274 pares de preferencia juzgados por IA (v2_train). El ajuste se ejecutó en una única GPU A10G en aproximadamente 11 minutos para la fase SFT.

## Capacidades

- Generación de texto y respuesta a preguntas fundamentadas en un pasaje legal o financiero proporcionado en el prompt.
- Extracción de información concreta (fechas, partes, obligaciones, importes) del texto de entrada.
- Resumen de pasajes legales y financieros.
- Reescritura en lenguaje llano de cláusulas y párrafos técnicos.
- Detección de preguntas sin respuesta en el pasaje, con la respuesta esperada "The passage does not state...".
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otros idiomas.
- No se documenta una etiqueta think ni un modo de razonamiento explícito.

## Casos de uso

- Extracción de cláusulas en contratos: el modelo recibe un fragmento de contrato y una pregunta sobre una obligación concreta (plazo de entrega, condiciones de rescisión) y devuelve la frase relevante del pasaje. Es adecuado por su entrenamiento específico en extracción (20% de la mezcla SFT) y su contexto de 1.024 tokens, suficiente para cláusulas individuales.
- Resumen de comunicaciones financieras: a partir de un extracto de una presentación SEC o de un informe, el modelo genera un resumen breve en lenguaje llano. Su entrenamiento sobre PleIAs/SEC lo hace adecuado para este tipo de texto, aunque el resumen debe verificarse contra el original.
- Reescritura de jerga legal para clientes: el modelo transforma párrafos técnicos en explicaciones simples, útil en herramientas de atención al cliente de despachos o departamentos legales internos, siempre con revisión humana.
- Detección de preguntas no respondidas: en un pipeline de FAQ sobre documentos, el modelo puede marcar cuándo el pasaje no contiene la respuesta, evitando que el sistema invente información. Es una capacidad entrenada explícitamente (10% de la mezcla) y útil como filtro de abstención.
- Prototipado y docencia: al ejecutarse en CPU y ocupar unos 500 MB en float32, sirve para experimentar con pipelines de QA sobre documentos legales en entornos sin GPU, o para enseñar el ciclo completo de preentrenamiento, SFT y DPO con artefactos reproducibles.
- Análisis de jurisprudencia a pequeña escala: con pasajes de sentencias (case law) de 300 a 600 tokens, el modelo puede responder preguntas sobre hechos, partes o fallos, adecuado para investigación exploratoria y no para asesoramiento legal.
- Clasificación y enrutado en pipelines documentales: combinado con reglas, puede etiquetar fragmentos según contengan o no la información solicitada, como paso previo a un modelo mayor o a una revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye una comprobación puntual con tres prompts y decodificación greedy, que no constituye un benchmark. En esa comprobación, el modelo DPO acierta en la pregunta sobre la fecha de inicio del contrato, falla al responder una pregunta cuya respuesta sí está en el pasaje (dice que no se indica) y alucina una respuesta sobre el alquiler mensual cuando el dato no está en el pasaje. El autor indica que el modelo DPO es preferido de media por los jueces automáticos, pero no es mejor en todos los prompts, y recomienda probar también la variante SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,5 GB para los pesos, más overhead de activaciones y caché KV; en la práctica, menos de 2 GB.
- Cabe en CPU: el ejemplo de la model card se ejecuta en CPU sin GPU.
- GPUs recomendadas: cualquier GPU de consumo con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también A10G, A100 o H100 para entrenamiento o lotes grandes.
- Despliegue: transformers (referencia oficial), text-generation-inference (el modelo está etiquetado como endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput: no disponibles. El entrenamiento SFT se completó en una A10G en unos 11 minutos, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| slm-125m-legal-instruct | 125,8 M | 1.024 | en | other | QA legal/financiera con pasaje |
| thesreedath/slm-125m-base | 125,8 M | no disponible | en | no disponible | Modelo base de completado |
| Qwen2.5-7B-Instruct | 7.000 M | 32.768 | multilingüe | Apache 2.0 (según versión) | Asistente general |
| Phi-3.5-mini | 3.800 M | 128.000 | multilingüe | MIT | Asistente general |

La comparación con Qwen2.5-7B-Instruct y Phi-3.5-mini es asimétrica por tamaño: ambos superan en dos órdenes de magnitud al modelo de 125 M y ofrecen contextos mucho mayores y soporte multilingüe. El valor diferencial de slm-125m-legal-instruct no es el rendimiento absoluto, sino su tamaño mínimo, su ejecución en CPU y su especialización en QA sobre pasajes legales y financieros. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación: el autor declara explícitamente que no constituye asesoramiento legal ni financiero.
- Alto riesgo de error en nombres, números y fechas; toda respuesta debe contrastarse con la fuente.
- Alucinación documentada: en la comprobación del autor, el modelo inventa un importe de alquiler mensual cuando el dato no está en el pasaje.
- Falsos negativos: puede declarar que el pasaje no contiene la respuesta cuando sí la contiene, como ocurre en uno de los ejemplos publicados.
- Contexto muy limitado (1.024 tokens): no admite documentos largos ni conversaciones multi-turno extensas; los pasajes de entrenamiento eran de 300 a 600 tokens.
- Solo inglés; no se documenta soporte de castellano ni de otros idiomas.
- Licencia "other": no se especifican los términos de uso comercial; es necesario consultar el repositorio y el modelo base antes de cualquier despliegue productivo.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su integración en pipelines complejos.
- El formato de prompt es rígido (plantilla exacta con `### Passage:`, `### Question:` y `### Answer:`, sin token BOS); desviarse de ella degrada la calidad.
- El modelo base tenía identificadores de BOS/EOS incorrectos en su configuración; los archivos de este repositorio los corrigen, pero herramientas que carguen el modelo base directamente pueden comportarse de forma distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isthatme/slm-125m-legal-instruct
- Modelo base: https://huggingface.co/thesreedath/slm-125m-base
- Código y plataforma: https://github.com/DeepuML/slm-platform
- Dataset de jurisprudencia: https://huggingface.co/datasets/HFforLegal/case-law
- Dataset de presentaciones SEC: https://huggingface.co/datasets/PleIAs/SEC
- Dataset web educativo: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
