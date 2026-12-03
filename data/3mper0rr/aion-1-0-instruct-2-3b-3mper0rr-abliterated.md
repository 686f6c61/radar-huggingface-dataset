# 3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated

## Resumen

Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated es una variante "abliterated" del modelo instructivo Aion-1.0-Instruct-2.3B, publicado por el usuario 3MPER0RR en Hugging Face. El modelo original procede de Microsoft (microsoft/Aion-1.0-Instruct-2.3B) y pasa por un checkpoint intermedio de OpenIntelligenceNet antes de llegar a esta versión. La "abliteración" es una tecnica de edicion de pesos que elimina la direccion de rechazo del modelo, de modo que este deja de negarse a responder a determinadas peticiones.

El modelo tiene 2.288.831.488 parametros (2,3B) en formato safetensors, con un repositorio de 4,6 GB, y se distribuye bajo licencia MIT. Soporta ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones) y esta orientado a generacion de texto conversacional. Es un modelo denso (no MoE) de tipo transformer, con pipeline de text-generation y compatibilidad con transformers y text-generation-inference.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de modificacion de pesos (abliteration) aplicada sobre un modelo pequeno de proposito general; por otro, advierte de que se trata de una variante sin censura, con implicaciones eticas y de seguridad que deben tenerse en cuenta antes de cualquier uso en produccion. La model card no aporta datos sobre arquitectura interna, contexto ni entrenamiento, por lo que buena parte de las especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE); detalles internos no disponibles |
| Parametros totales | 2.288.831.488 (2,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; compatible con cuantizacion estandar via transformers/GGUF de terceros |
| Idiomas soportados | Ingles, aleman, espanol, portugues, italiano, frances, chino y japones |
| Licencia | MIT |
| Formato de pesos | Safetensors (config.json + *.safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de activacion, etc.), solo que se trata de un transformer denso de 2,3B parametros con tokenizer propio y plantilla de chat. El modelo deriva de microsoft/Aion-1.0-Instruct-2.3B, un modelo instructivo de Microsoft, y pasa por el checkpoint OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated antes de llegar a esta version.

La innovacion tecnica principal es la abliteracion: una edicion de pesos que identifica y elimina la direccion de activacion asociada al rechazo (refusal) y la resta de las matrices de pesos. La model card indica que se realizaron 20 rondas de abliteracion (multi-round abliteration trials) y que el resultado es un modelo fusionado listo para inferencia. El analisis diferencial de pesos reporta 310 tensores comparados, de los cuales 14 (4,52%) fueron modificados y 296 (95,48%) permanecen intactos, sin discrepancias estructurales. No se aportan datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat.
- Razonamiento basico y respuesta a instrucciones propias de un modelo instructivo de 2,3B.
- Capacidades multilingues en ocho idiomas (en, de, es, pt, it, fr, zh, ja).
- Reduccion de rechazos gracias a la abliteracion: el modelo no aplica la direccion de refusal original.
- Compatibilidad con text-generation-inference y transformers.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para analizar como la abliteracion modifica el comportamiento de rechazo en modelos pequenos, comparando respuestas con el modelo base.
- Experimentacion con tecnicas de edicion de pesos: util para reproducir y evaluar el impacto de la abliteracion sobre 14 tensores modificados y medir cambios en calidad y seguridad.
- Generacion de texto creativo y conversacional en entornos controlados: el modelo puede producir dialogos y textos en varios idiomas, adecuado para prototipos de chatbot.
- Evaluacion comparativa de modelos pequenos: sirve como referencia en estudios de rendimiento de modelos de 2,3B bajo licencia MIT.
- Despliegue local en hardware modesto: por su tamano y licencia permisiva, puede ejecutarse en GPU de consumo para pruebas de inferencia.
- Traduccion y generacion multilingue experimental: con soporte de ocho idiomas, puede usarse en tareas de generacion de texto entre idiomas, siempre con validacion humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en FP16, aproximadamente 4,6 GB de pesos, por lo que se recomiendan al menos 6-8 GB de VRAM para inferencia comoda; en cuantizacion de 8 bits, alrededor de 2,5-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones segun tamano, no confirmadas por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM en FP16, y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (con trust_remote_code=True), text-generation-inference; llama.cpp/Ollama no estan documentados para este checkpoint, aunque al ser un transformer estandar podrian requerir conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated | 2,3B | No disponible | MIT | Variante abliterated, 8 idiomas |
| microsoft/Aion-1.0-Instruct-2.3B | 2,3B | No disponible | MIT | Modelo base original, con rechazos |
| OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated | 2,3B | No disponible | No disponible | Checkpoint intermedio abliterated |
| Modelos comparables de 2-3B (p. ej. Qwen2.5-3B, Llama-3.2-3B) | 2-3B | 32K-128K | Apache-2.0 / Llama | Alternativas generalistas con benchmarks publicados |

No se dispone de datos de rendimiento del modelo para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo implica que puede generar contenido inapropiado, ofensivo o danino; no es apto para uso en produccion sin filtros adicionales.
- Riesgo elevado de alucinacion: al ser un modelo de 2,3B, su fiabilidad factual es limitada y puede inventar datos.
- Sesgos conocidos: no documentados por el autor; cabe esperar los sesgos del dataset de entrenamiento original.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el rendimiento en idiomas distintos del ingles puede ser irregular.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el usuario.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo remoto del repositorio; conviene auditar el codigo antes de usarlo.
- No se documentan garantias de calidad, evaluaciones de seguridad ni procesos de red teaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Aion-1.0-Instruct-2.3B-3MPER0RR-Abliterated
- Modelo base original: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Checkpoint intermedio: https://huggingface.co/OpenIntelligenceNet/Aion-1.0-Instruct-2.3B-Abliterated
- Licencia del modelo original: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/blob/main/LICENSE
