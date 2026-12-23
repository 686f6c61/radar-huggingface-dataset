# cooler8/yejin-korean-8b-v3-cpt750-p1v4-distill-qwen36-lora-nothink-v2

## Resumen

Yejin Korean 8B v3 (variante `cpt750-p1v4-distill-qwen36-lora-nothink-v2`) es un modelo de lenguaje de 7.241.740.288 parametros orientado a generacion de texto conversacional e instrucciones en coreano, publicado por el autor cooler8 bajo licencia Apache 2.0. Deriva del modelo base `cooler8/yejin-korean-8b-v3-base`, entrenado desde cero por el propio autor, sobre el que se aplico un continued pretraining de 750 pasos con datos publicos en coreano, un vector de chat ("Yejin chat vector") obtenido de un modelo SFT propio y, finalmente, un ajuste LoRA.

La particularidad de esta variante es la destilacion a nivel de secuencia desde `Qwen/Qwen3.6-27B` (Apache 2.0) sobre 6.052 soluciones cortas en coreano, combinadas con 45.013 muestras del formato de fase 1 del autor. El resultado es un modelo "nothink": la plantilla de chat fuerza un bloque think vacio, de modo que el modelo responde de forma directa sin razonamiento extendido. Es relevante para quien necesite un modelo pequeno (8B) especializado en coreano, con licencia permisiva y sin dependencia de modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`); detalles internos de capas y atencion no disponibles |
| Parametros totales | 7.241.740.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican en safetensors (bfloat16 en el ejemplo de uso) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 29,0 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre `cooler8/yejin-korean-8b-v3-base`, un modelo de 8B preentrenado desde cero por el autor. El pipeline de entrenamiento descrito en la model card consta de tres fases: (1) continued pretraining durante 750 pasos sobre datos publicos en coreano; (2) incorporacion de un "Yejin chat vector" extraido de un modelo SFT propio, una tecnica de task arithmetic que transfiere el comportamiento conversacional sin reentrenar desde cero; y (3) ajuste LoRA sobre una mezcla de datos.

El dataset del LoRA combina 45.013 muestras del formato de fase 1 del autor con 6.052 soluciones cortas en coreano generadas por `Qwen/Qwen3.6-27B` para preguntas de un generador de acertijos propio, del split de entrenamiento de KMMLU y de examenes escolares de AI Hub. Solo se conservaron las soluciones que alcanzaban la respuesta conocida, lo que constituye una destilacion a nivel de secuencia (sin usar pesos ni logits del profesor). El autor declara que no se emplearon items de test de benchmarks.

La plantilla de chat es `<s><|user|>\n{instruction}<|end|>\n<|assistant|>\n{response}<|end|>`, con etiquetas think vacias que desactivan el modo de razonamiento extendido. El ejemplo de uso indica `inputs.pop("token_type_ids", None)` antes de generar, lo que sugiere que el tokenizer puede emitir ese campo y conviene eliminarlo.

## Capacidades

- Generacion de texto conversacional en coreano con seguimiento de instrucciones.
- Resolucion de preguntas de conocimiento coreano (el entrenamiento incluye KMMLU train y examenes escolares de AI Hub).
- Razonamiento de tipo puzzle y problemas con respuesta verificable, gracias a la destilacion desde Qwen3.6-27B.
- Modo "nothink": respuestas directas sin cadena de razonamiento visible.
- Plantilla de chat propia con roles `user` y `assistant` y tokens especiales `<|user|>`, `<|assistant|>`, `<|end|>`.
- Soporte de tool calling, function calling, agentes, vision, audio o multilingue: no disponible (la model card solo declara coreano y generacion de texto).

## Casos de uso

- Asistente conversacional en coreano: el modelo esta ajustado con un vector de chat y una plantilla especifica, por lo que puede gestionar dialogos multi-turno en coreano con respuestas directas (modo nothink) para aplicaciones de atencion al usuario.
- Resolucion de examenes y preguntas academicas en coreano: el entrenamiento incluye examenes escolares de AI Hub y KMMLU train, lo que lo hace adecuado para tutoria o generacion de material de estudio verificado.
- Generacion de soluciones paso a paso a problemas tipo puzzle: la destilacion desde Qwen3.6-27B se hizo sobre soluciones cortas verificadas contra la respuesta conocida, por lo que el modelo tiende a producir respuestas concisas y comprobables.
- Clasificacion y extraccion de informacion en coreano: al ser un modelo de 8B con licencia Apache 2.0, puede desplegarse en infraestructura propia para tareas de procesamiento de texto coreano sin envio de datos a terceros.
- Base para fine-tuning adicional en dominio coreano: al publicarse en safetensors y con licencia permisiva, sirve como punto de partida para ajustes LoRA especificos (legal, medico, e-commerce) partiendo de un modelo ya adaptado al idioma.
- Evaluacion comparativa de tecnicas de destilacion: el modelo documenta un pipeline reproducible (CPT + chat vector + LoRA + destilacion a nivel de secuencia) util para investigadores que quieran replicar o comparar metodos de transferencia de capacidad desde modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, KMMLU, HumanEval, GSM8K ni metricas similares, y solo indica que no se usaron items de test de benchmarks durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, 7.241.740.288 parametros en bfloat16 requieren aproximadamente 14,5 GB solo para pesos; en cuantizacion de 8 bits, unos 7,2 GB; en 4 bits, unos 3,6 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponibles en la model card. Por tamano, encaja en GPU de 24 GB (RTX 4090, A10G, L4) en bfloat16 con margen, y en GPU de 16 GB con cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores en bfloat16; en 16 GB o menos sera necesario cuantizar.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `torch_dtype="bfloat16"` y `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un transformer Qwen3 en safetensors deberian ser compatibles en principio; no hay confirmacion en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. Como referencia estructural, el modelo se apoya en la arquitectura Qwen3 y en la destilacion desde Qwen3.6-27B, pero no se han publicado metricas que permitan compararlo con alternativas como Qwen3-8B, Llama-3-8B o modelos coreanos especificos. Los datos de parametros, contexto, rendimiento y disponibilidad de esos modelos no estan incluidos en la informacion proporcionada, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con datos publicos en coreano y examenes de AI Hub, es previsible que herede sesgos de esas fuentes, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado; el modo nothink elimina la cadena de razonamiento, lo que puede reducir la capacidad de autocorreccion en preguntas complejas.
- Limitaciones de contexto e idioma: el modelo solo declara coreano (`ko`); no se especifica la longitud de contexto soportada, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 37 descargas y 0 likes en el Hub, sin validacion externa ni benchmarks publicos; la plantilla de chat es propia y requiere usar `apply_chat_template` o replicarla exactamente; el ejemplo oficial elimina `token_type_ids`, lo que debe reproducirse para evitar errores; el repositorio ocupa 29,0 GB, muy por encima de los ~14,5 GB esperables para 7,2B en bfloat16, por lo que conviene revisar que ficheros se descargan.
- El autor advierte que no se usaron items de test de benchmarks, pero tampoco publica evaluacion sobre ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/yejin-korean-8b-v3-cpt750-p1v4-distill-qwen36-lora-nothink-v2
- Modelo base: https://huggingface.co/cooler8/yejin-korean-8b-v3-base
- Modelo profesor citado (Qwen3.6-27B): https://huggingface.co/Qwen/Qwen3.6-27B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
