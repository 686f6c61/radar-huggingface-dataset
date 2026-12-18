# mehdibd08/SimanDoc-Qwen35-2B-GGUF

## Resumen

SimanDoc-Qwen35-2B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de un ajuste fino del modelo Qwen 3.5 de 2B parametros, desarrollado por el usuario de Hugging Face mehdibd08 para el proyecto SimanDoc / MaintiDoc, un asistente documental multimodal orientado a mantenimiento industrial. El modelo se publica como un unico archivo de pesos de aproximadamente 1,32 GB acompanado de un Modelfile listo para Ollama, lo que permite ejecutarlo en local con requisitos de hardware muy modestos.

El proposito del ajuste es servir como motor de generacion dentro de un flujo RAG (retrieval-augmented generation) sobre documentacion tecnica de mantenimiento industrial, con soporte para frances e ingles. La relevancia de esta publicacion radica en su caracter practico: ofrece un modelo pequeno, cuantizado y desplegable en un portatil o en un equipo de planta sin GPU dedicada, integrado directamente en el repositorio del proyecto.

No se dispone de informacion publica sobre el dataset de ajuste, la licencia del modelo base ni resultados de evaluacion; la ficha se limita a los datos disponibles en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5 2B; detalles no disponibles) |
| Parametros totales | 2B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en el Modelfile con `num_ctx 4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.5 en su variante de 2B parametros, una arquitectura transformer densa. Sobre esa base se ha realizado un ajuste fino orientado al dominio de mantenimiento industrial y a tareas de respuesta sobre documentacion tecnica, segun se deduce de las etiquetas del repositorio (`maintenance`, `industrial-maintenance`, `rag`, `simandoc`, `maintidoc`).

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas del ajuste. El unico dato operativo proporcionado es la configuracion de inferencia recomendada en el Modelfile: temperatura 0.1, ventana de contexto de 4096 tokens y limite de 512 tokens generados, parametros coherentes con un uso extractivo y de baja creatividad propio de un asistente documental.

## Capacidades

- Generacion de texto en frances e ingles orientada a consultas sobre documentacion tecnica de mantenimiento.
- Integracion en pipelines RAG: el modelo esta pensado para responder a partir de fragmentos recuperados de manuales y procedimientos.
- Generacion de respuestas de baja variabilidad gracias a la temperatura recomendada de 0.1, adecuada para extraccion de informacion factual.
- Ejecucion local mediante Ollama, con un Modelfile incluido que fija contexto, temperatura y longitud maxima de salida.
- Compatibilidad con el asistente multimodal SimanDoc / MaintiDoc, donde se selecciona como "Qwen fine-tune (`maintidoc-qwen:2b`)".
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo de razonamiento extendido, vision o audio en este ajuste concreto.

## Casos de uso

- Consulta de manuales de mantenimiento en planta: el modelo responde preguntas sobre procedimientos, intervalos de servicio o piezas a partir de fragmentos recuperados por RAG, con respuestas breves (hasta 512 tokens) y baja temperatura para minimizar divagaciones.
- Asistente de campo en entorno sin conectividad: al ejecutarse con Ollama en un portatil o en un equipo industrial, permite consultar documentacion tecnica en local sin enviar datos a la nube.
- Extraccion estructurada de informacion de ordenes de trabajo: con temperatura 0.1 y contexto de 4096 tokens, es adecuado para convertir notas tecnicas en campos estructurados (equipo, sintoma, accion, repuesto).
- Primer nivel de soporte a tecnicos en frances o ingles: el modelo puede reformular y resumir procedimientos complejos en el idioma del operario, dentro del flujo de SimanDoc.
- Clasificacion y etiquetado de incidencias: la baja temperatura favorece salidas consistentes al asignar categorias de fallo o prioridades a partir de descripciones de averia.
- Prototipado rapido de asistentes documentales: al ser un GGUF Q4_K_M de 1,32 GB con Modelfile incluido, permite validar un flujo RAG completo en minutos antes de escalar a un modelo mayor.
- Generacion de resumenes de procedimientos largos: con 4096 tokens de contexto puede condensar secciones de manuales en resumenes operativos para fichas de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantizacion Q4_K_M (archivo de pesos de ~1,32 GB mas overhead de contexto de 4096 tokens).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: Ollama (metodo documentado por el autor mediante `ollama create`), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 2B en Q4_K_M, cabe esperar decenas de tokens por segundo en CPU moderna y bastante mas en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SimanDoc-Qwen35-2B-GGUF | 2B | 4096 (config. Ollama) | No disponible | GGUF Q4_K_M | Ajuste de dominio para mantenimiento industrial, fr/en |
| Qwen 3.5 2B (base) | 2B | No disponible | No disponible | Multiples | Modelo base generalista sin ajuste de dominio |
| Modelos 2B GGUF genericos para RAG local | ~2B | Variable | Variable | GGUF | Alternativas genericas sin especializacion en mantenimiento |

La comparativa se limita a los datos disponibles: no hay informacion publicada sobre el rendimiento relativo de este ajuste frente al modelo base ni frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen 3.5 y del ajuste antes de desplegarlo en produccion.
- Sesgos conocidos: no disponibles; al ser un ajuste de dominio sobre documentacion industrial, puede heredar sesgos del modelo base y del corpus de ajuste no documentado.
- Riesgo de alucinacion: presente como en cualquier modelo de 2B; la temperatura 0.1 reduce la variabilidad pero no elimina la posibilidad de inventar procedimientos o referencias de seguridad. En mantenimiento industrial esto es critico y exige validacion humana.
- Limitaciones de contexto: 4096 tokens configurados en el Modelfile; insuficiente para manuales completos, por lo que depende de un buen troceado y recuperacion en el pipeline RAG.
- Limitaciones de idioma: solo frances e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Caveat de produccion: el modelo esta pensado como componente de un asistente documental, no como fuente de verdad; debe acompanarse de citas a los documentos recuperados y de supervision humana en decisiones de mantenimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de uso muy limitado y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mehdibd08/SimanDoc-Qwen35-2B-GGUF
- Repositorio SimanDoc / MaintiDoc: https://github.com/mehdi-bouderna/SimanDoc
