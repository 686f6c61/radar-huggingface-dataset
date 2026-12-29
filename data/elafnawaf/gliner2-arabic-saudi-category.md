# Elafnawaf/gliner2-arabic-saudi-category

## Resumen

GLiNER2 Arabic · Saudi · message category es un modelo de clasificacion de texto derivado por fine-tuning de `Elafnawaf/gliner2-arabic-saudi`. Su tarea es responder a una unica pregunta sobre mensajes SMS o de WhatsApp reportados a un producto saudita de denuncia de fraude: si el mensaje es fraude (`احتيال`), publicidad (`إعلان`) o normal (`عادي`). Ademas, en la misma llamada devuelve un segundo esquema de tipo de mensaje con cinco clases (fraude, publicidad, queja, notificacion, conversacion personal).

El modelo mantiene la misma arquitectura y tamano que el modelo base (287.355.159 parametros en los metadatos del Hub), con una pasada adicional de entrenamiento sobre mensajes reales reportados. Admite una linea de contexto de remitente al inicio del texto que indica como llego el mensaje (nombre de remitente registrado, numero local, numero internacional, WhatsApp local o WhatsApp internacional), lo que mejora el rendimiento frente al modelo base sin esa correccion.

Es relevante porque cuantifica el rendimiento con un protocolo de evaluacion estricto (etiquetas cerradas con checksum antes de la inferencia, revision ciega con rubrica escrita y eliminacion de copias cercanas de entrenamiento) sobre 929 mensajes puntuables, y porque expone explicitamente sus modos de fallo, como la confusion de conversaciones personales con fraude a baja confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (extractor de informacion estructurada sobre encoder transformer; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 287.355.159 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Entrada truncada a 1.500 caracteres en la llamada de referencia; longitud de contexto en tokens no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base `Elafnawaf/gliner2-arabic-saudi` dentro de la libreria `gliner2`. Funciona mediante esquemas declarativos: se definen tareas de clasificacion con etiquetas en arabe (`تصنيف الرسالة` con `احتيال`, `إعلان`, `عادي`; y `نوع الرسالة` con `احتيال`, `إعلان`, `شكوى`, `إشعار`, `محادثة شخصية`) y el extractor devuelve la etiqueta con confianza. La misma arquitectura y tamano que el modelo base, con una pasada adicional de entrenamiento sobre mensajes reportados reales del producto.

El entrenamiento y la evaluacion se hicieron con un preprocesado concreto: normalizacion Unicode NFC, eliminacion de diacriticos arabes (`\u0610-\u061A`, `\u064B-\u065F`, `\u0670`, `\u06D6-\u06ED`), eliminacion de tatweel (`\u0640`) y de caracteres invisibles (`\u200B-\u200F`, `\u202A-\u202E`, `\u2066-\u2069`, `\uFEFF`). La linea de remitente se concatena como primera linea con un salto de linea y una redaccion exacta en bytes de cinco cadenas predefinidas. El protocolo de prueba registra que se eliminaron 293 copias cercanas de 1.472 filas extraidas antes de conformar el conjunto de 1.179 mensajes, y que las etiquetas se cerraron con checksum antes de que los modelos leyeran ninguna fila. No se informa del numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de mensajes SMS y WhatsApp en tres categorias: fraude, publicidad y normal.
- Clasificacion adicional en cinco tipos: fraude, publicidad, queja, notificacion y conversacion personal.
- Condicionamiento por contexto de remitente mediante linea prefijada con cinco valores posibles (nombre registrado, numero local, numero internacional, WhatsApp local, WhatsApp internacional).
- Salida con puntuacion de confianza por etiqueta (`include_confidence=True`).
- Procesamiento de texto en arabe saudita, incluyendo dialecto y expresiones coloquiales presentes en los ejemplos de la model card.
- Normalizacion de texto integrada en el flujo recomendado (diacriticos, tatweel, caracteres invisibles, NFC).
- Soporte de truncado controlado de entrada a 1.500 caracteres.
- No cubre extraccion de entidades, relaciones, dialecto, sentimiento ni documentos.

## Casos de uso

- Moderacion de fraude en un producto de denuncia de mensajes: el modelo clasifica mensajes reportados por usuarios en fraude, publicidad o normal, con confianza asociada para derivar a revision manual los casos por debajo de 0,8.
- Filtrado previo de SMS entrantes en una pasarela de mensajeria: anteponiendo la linea de remitente (numero local, internacional, nombre registrado) se mejora la deteccion de fraude respecto al modelo base sin correccion (300 de 323 fraudes detectados frente a 274).
- Clasificacion de mensajes de WhatsApp reportados: la variante de remitente `whatsapp_local` y `whatsapp_international` permite tratar el canal como senal adicional; en el ejemplo de la model card un mensaje pidiendo un codigo de verificacion por WhatsApp local se clasifica como fraude con 0,981 de confianza.
- Enrutamiento de quejas y notificaciones en un centro de atencion: el segundo esquema (`نوع الرسالة`) separa quejas, notificaciones y conversaciones personales de fraude y publicidad, util para asignar colas de tratamiento.
- Deteccion de publicidad no deseada en canales de mensajeria: la clase `إعلان` cubre ofertas comerciales sin engano claro, lo que permite separar spam comercial de intentos de fraude.
- Analisis retrospectivo de reportes: el modelo acepta lotes de mensajes normalizados y truncados a 1.500 caracteres, adecuado para reprocesar historicos de denuncias por periodo y por tipo de remitente.
- Acompanamiento del modelo base en un pipeline de extraccion: la model card indica explicitamente usarlo para la categoria del mensaje junto al modelo principal, y cargar el principal para entidades, relaciones, dialecto, sentimiento y documentos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un test de confirmacion sobre 929 mensajes puntuables de 1.179 extraidos del conjunto retenido del pool del producto (periodos 2025-2026, estratificado por tipo de remitente, con 293 copias cercanas eliminadas de 1.472 filas extraidas). Las etiquetas se asignaron con revision ciega mediante rubrica escrita sobre texto enmascarado, sin acceso al remitente ni a respuestas de modelos, y el fichero de etiquetas se cerro con checksum antes de la inferencia.

| Metrica (929 mensajes puntuables) | Modelo principal solo | Modelo principal con correccion de remitente | Este modelo con linea de remitente |
|---|---:|---:|---:|
| Categoria correcta | 781 (0,841) | 795 (0,856) | 818 (0,881) |
| Fraudes detectados, de 323 | 274 | 273 | 300 |
| Publicidad correcta, de 209 | 163 | 166 | 161 |
| Normal correcta, de 397 | 344 | 356 | 357 |
| Mensajes clasificados como fraude | 354 | 338 | 375 |
| Prevalencia real de fraude entre los clasificados como fraude | 0,774 | 0,808 | 0,800 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card indica que el modelo queda ligeramente por debajo del principal en relaciones publicas en arabe y en nombres en ingles y chino, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de dimension, el repositorio ocupa 1,2 GB y los pesos ascienden a 287.355.159 parametros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card usa `gliner2.auto.AutoExtractor.from_pretrained`; no se documentan otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test de 929 mensajes | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Elafnawaf/gliner2-arabic-saudi-category (este modelo) | 287.355.159 | Truncado a 1.500 caracteres | 818/929 correctas (0,881); 300/323 fraudes detectados | CC BY-SA 4.0 | Hugging Face, libreria gliner2 |
| Elafnawaf/gliner2-arabic-saudi (modelo principal) | Mismo tamano y arquitectura que este modelo | No disponible | 781/929 solo (0,841); 795/929 con correccion de remitente (0,856) | No disponible en la informacion proporcionada | Hugging Face, libreria gliner2 |

No se dispone de datos de otros modelos comparables de clasificacion de fraude en arabe saudita en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse para extraccion de entidades, relaciones, dialecto, sentimiento ni documentos; la model card lo restringe explicitamente a la categoria de mensajes reportados.
- Queda ligeramente por debajo del modelo principal en relaciones publicas en arabe y en nombres en ingles y chino, segun la model card, sin cuantificacion disponible.
- Los errores se concentran en conversaciones personales: en el ejemplo publicado, un mensaje de chat amistoso (`وينك يا أبو فهد؟ ننتظرك على العشاء الليلة`) se clasifica como fraude con confianza 0,668. La recomendacion del autor es tratar respuestas con confianza inferior a 0,8 como pendientes de revision.
- El umbral de 0,8 y la linea de remitente deben aplicarse tal y como se describen: la redaccion de las cinco cadenas de remitente debe ser identica en bytes y la normalizacion debe ejecutarse antes del truncado a 1.500 caracteres; desviarse de este flujo invalida el rendimiento medido.
- El modelo puede clasificar publicidad legitima como `إعلان` aunque el autor aclara que esta clase incluye ofertas comerciales legales o no, y que normal incluye quejas de usuarios sobre un fraude.
- La licencia CC BY-SA 4.0 impone atribucion y comparticion bajo la misma licencia de cualquier obra derivada, lo que condiciona su uso comercial en productos propietarios.
- No hay informacion sobre sesgos, idiomas fuera de arabe e ingles, ni sobre comportamiento fuera del dominio de mensajes reportados del producto.

## Enlaces

- [Hugging Face: Elafnawaf/gliner2-arabic-saudi-category](https://huggingface.co/Elafnawaf/gliner2-arabic-saudi-category)
- [Modelo base: Elafnawaf/gliner2-arabic-saudi](https://huggingface.co/Elafnawaf/gliner2-arabic-saudi)
