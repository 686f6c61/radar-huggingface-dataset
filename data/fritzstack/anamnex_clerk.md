# FritzStack/anamnex_clerk

## Resumen

Anamnex Clerk es un ajuste fino (fine-tune) del modelo multimodal google/medgemma-1.5-4b-it, publicado por el usuario FritzStack en Hugging Face. Se trata de un modelo de tipo image-text-to-text orientado a conversacion, es decir, capaz de recibir imagenes junto con texto y generar respuestas textuales. El modelo base, MedGemma 1.5 4B IT, es un modelo de Google derivado de la familia Gemma 3, especializado en dominio medico y con capacidad de procesar imagenes.

El modelo cuenta con aproximadamente 4.300 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de 4B, aptos para inferencia en GPU de consumo con cuantizacion adecuada. El pipeline declarado es image-text-to-text y la libreria es transformers, con pesos en formato safetensors y compatibilidad con text-generation-inference y endpoints. El repositorio ocupa 17,2 GB, lo que sugiere la presencia de pesos en varios formatos o de checkpoints intermedios.

La relevancia de este modelo radica en su especializacion medica heredada del base y su capacidad multimodal, aunque la informacion publicada por el autor es muy escasa: no se documentan datos de entrenamiento, licencia, idiomas ni resultados de evaluacion. El modelo registra 20 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y una validacion comunitaria practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Gemma 3 / MedGemma 1.5 |
| Parametros totales | 4.300.079.472 (aprox. 4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/medgemma-1.5-4b-it |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repo | 17,2 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base google/medgemma-1.5-4b-it, que a su vez pertenece a la familia Gemma 3 de Google y esta especializado en tareas medicas con entrada multimodal (imagen y texto). La arquitectura subyacente es un transformer con encoder de vision integrado, aunque la model card no detalla la configuracion exacta de capas, dimensiones ni mecanismo de atencion.

No se dispone de informacion sobre el proceso de entrenamiento del fine-tune: no se documentan el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. Tampoco se describen innovaciones tecnicas especificas del ajuste. Toda la informacion tecnica disponible proviene de los metadatos del Hub y de la herencia del modelo base, no de documentacion propia del autor.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline image-text-to-text declarado.
- Conversacion multi-turno, indicada por la etiqueta conversational.
- Procesamiento de imagenes junto con texto, heredado del modelo base MedGemma 1.5.
- Especializacion potencial en dominio medico, heredada del base google/medgemma-1.5-4b-it.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no documentados).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistencia en triaje de imagenes medicas: el modelo puede recibir una imagen (por ejemplo, una radiografia o una fotografia de una lesion) junto con una consulta textual y generar una descripcion o sugerencia preliminar, aprovechando su herencia de MedGemma. Es adecuado porque el base esta especializado en dominio medico y el pipeline soporta image-text-to-text.
- Apoyo a la documentacion clinica: dado que el modelo es conversacional y multimodal, puede utilizarse para transcribir o resumir informacion a partir de imagenes de informes o notas manuscritas, integrándose en flujos de historia clinica electronica.
- Chatbot de orientacion sanitaria: con 4,3B de parametros y soporte conversacional, puede desplegarse como asistente de primera linea para responder preguntas frecuentes de pacientes, siempre con supervision humana y sin sustituir el diagnostico profesional.
- Clasificacion y etiquetado de imagenes medicas en pipelines de investigacion: el modelo puede generar descripciones textuales de imagenes que luego se procesan para extraer etiquetas, util en conjuntos de datos de investigacion.
- Prototipado de aplicaciones de vision medica en GPU de consumo: al tener 4,3B de parametros, puede ejecutarse en tarjetas como RTX 4090 con cuantizacion, lo que facilita la experimentacion academica sin infraestructura de datacenter.
- Generacion de respuestas en entornos de telemedicina: el modelo puede gestionar conversaciones con contexto visual (capturas de pantalla, fotos de sintomas) para dar respuestas preliminares, con la advertencia de que la licencia y la validacion clinica no estan documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,3B de parametros, en precision bf16 se requieren aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa de 10-12 GB). Con cuantizacion de 8 bits, entorno a 5-6 GB; con 4 bits, entorno a 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con mayor throughput; RTX 4090 o RTX 3090 para inferencia en una sola tarjeta en bf16 o cuantizado.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090). En bf16 completo, se recomienda 12 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles (etiqueta endpoints_compatible). No se documenta compatibilidad con llama.cpp, Ollama ni vLLM, aunque al ser un transformer Gemma 3 es probable que existan conversiones GGUF no oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FritzStack/anamnex_clerk | 4,3B | no disponible | Si (image-text-to-text) | no disponible | Hugging Face (20 descargas) |
| google/medgemma-1.5-4b-it | 4B (aprox.) | no disponible | Si | no disponible en esta ficha (consultar model card del base) | Hugging Face (modelo base oficial) |
| google/gemma-3-4b-it | 4B (aprox.) | no disponible | Si | Gemma Terms of Use (segun familia Gemma 3) | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano, ya que no se dispone de datos de rendimiento del fine-tune. El modelo base oficial google/medgemma-1.5-4b-it es la alternativa directa mas fiable, al contar con documentacion y validacion por parte de Google. Cualquier comparacion de rendimiento con gemma-3-4b-it o medgemma-1.5-4b-it no puede realizarse sin benchmarks publicados de anamnex_clerk.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar de un modelo medico, pueden persistir sesgos de los datos de entrenamiento del base.
- Riesgo de alucinacion: no evaluado; en dominio medico, cualquier salida debe ser revisada por profesionales cualificados.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la longitud de contexto efectiva y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada, lo que impide determinar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base google/medgemma-1.5-4b-it antes de cualquier despliegue.
- Caveats para produccion: el modelo tiene 20 descargas y 0 likes, sin documentacion de entrenamiento ni evaluacion; no se recomienda su uso en produccion sin validacion exhaustiva. El repositorio ocupa 17,2 GB, lo que puede indicar checkpoints duplicados o formatos adicionales no documentados. La ausencia de model card detallada (solo metadatos) impide verificar la calidad del fine-tune.
- Advertencia adicional: el modelo es un fine-tune no oficial de un modelo medico; no debe utilizarse como dispositivo medico ni para diagnostico sin las certificaciones regulatorias correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/FritzStack/anamnex_clerk
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
