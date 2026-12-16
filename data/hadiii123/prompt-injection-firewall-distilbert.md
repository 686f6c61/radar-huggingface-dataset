# hadiii123/prompt-injection-firewall-distilbert

## Resumen

Prompt Injection Firewall DistilBERT es un clasificador de texto basado en DistilBERT, afinado por el usuario hadiii123 para detectar intentos de prompt injection en entradas de usuario o documentos que alimentan aplicaciones con modelos de lenguaje. Devuelve una probabilidad de inyección con dos etiquetas: 0 para texto benigno y 1 para inyección.

El modelo resuelve un problema de seguridad muy concreto en el despliegue de LLM: filtrar instrucciones maliciosas incrustadas en prompts, documentos o contenido recuperado por un sistema RAG antes de que lleguen al modelo principal. Con 66,9 millones de parámetros y un repositorio de 0,3 GB en formato safetensors, está pensado para ejecutarse como una capa de preprocesado ligera y de baja latencia.

Su relevancia actual radica en que los ataques de prompt injection son una de las principales superficies de riesgo en aplicaciones con agentes y RAG, y un clasificador pequeño y desplegable con Text Embeddings Inference o endpoints compatibles ofrece una defensa práctica sin depender de un LLM adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT estándar: 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, una versión destilada de BERT con 6 capas de encoder y 66 millones de parámetros, especializada en tareas de clasificación de texto. La cabeza de clasificación produce dos clases: benigno (0) e inyección (1). El pipeline declarado es `text-classification` y la librería es `transformers`.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de fine-tuning sobre DistilBERT.

## Capacidades

- Clasificación binaria de texto: devuelve una probabilidad de prompt injection frente a texto benigno.
- Detección de instrucciones maliciosas en entradas de usuario.
- Detección de inyecciones incrustadas en documentos o contenido recuperado (útil en pipelines RAG).
- Integración con el ecosistema Transformers y con Text Embeddings Inference.
- Compatible con endpoints de inferencia estándar del Hub.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Filtro de entrada en chatbots: antes de enviar el mensaje del usuario al LLM principal, se pasa por el clasificador y se bloquea o marca si la probabilidad de inyección supera un umbral configurable.
- Protección de pipelines RAG: cada fragmento recuperado de la base documental se evalúa para detectar instrucciones ocultas antes de incluirlo en el contexto del modelo.
- Moderación de formularios y comentarios: clasificación en tiempo real de texto enviado por usuarios en aplicaciones web para detectar intentos de manipulación del sistema.
- Capa de seguridad en agentes autónomos: validación de las observaciones o resultados de herramientas antes de que el agente las procese, reduciendo el riesgo de secuestro de instrucciones.
- Auditoría de logs: análisis retrospectivo de conversaciones almacenadas para identificar intentos de prompt injection y generar métricas de seguridad.
- Preprocesado en pipelines de CI/CD para aplicaciones LLM: ejecución de pruebas de regresión que verifican que el clasificador detecta un conjunto de ataques conocidos antes de desplegar cambios.
- Filtro perimetral en APIs de inferencia: capa ligera delante de un endpoint de LLM que descarta peticiones sospechosas con baja latencia gracias al tamaño reducido del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (66,9 M de parámetros), alrededor de 0,15 GB en fp16 y menos de 0,1 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, así como en A100 o H100 si se comparte con otras cargas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: Transformers, Text Embeddings Inference (TEI), endpoints compatibles del Hub, y en general cualquier runtime que soporte modelos de clasificación de texto en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, cualquier clasificador basado en DistilBERT o BERT de tamaño similar (alrededor de 66-110 millones de parámetros) tendría un perfil de recursos parecido, pero no se han encontrado datos concretos de alternativas específicas para detección de prompt injection en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo afinado para una tarea concreta, puede heredar sesgos del corpus de entrenamiento no documentado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; al estar basado en DistilBERT es probable que el rendimiento sea inferior en idiomas distintos del inglés, aunque no está confirmado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con obligación de incluir el aviso de copyright.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad; no hay benchmarks publicados ni documentación del dataset de entrenamiento, por lo que se recomienda evaluarlo con un conjunto propio antes de usarlo como única defensa frente a prompt injection.
- No se documenta el umbral de decisión recomendado ni la calibración de las probabilidades.
- Al ser un clasificador, no debe considerarse una solución completa de seguridad: conviene combinarlo con otras capas (sanitización, delimitadores, políticas de permisos).

## Enlaces

- Hugging Face: https://huggingface.co/hadiii123/prompt-injection-firewall-distilbert
