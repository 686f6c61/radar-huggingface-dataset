# flintglass/PrismCite-4B-GGUF

## Resumen

PrismCite-4B es un modelo de lenguaje de 4.205 millones de parametros desarrollado por flintglass, especializado en generacion de respuestas con citas verificables para pipelines de generacion aumentada por recuperacion (RAG). Se distribuye en este repositorio como cuantizaciones GGUF oficiales para llama.cpp, derivadas del modelo base flintglass/PrismCite-4B, que a su vez parte de Qwen/Qwen3.5-4B. Su proposito es reducir el problema de atribucion de fuentes en sistemas RAG: en lugar de generar texto sin trazabilidad, el modelo esta entrenado para producir respuestas ancladas a los fragmentos recuperados.

El modelo se ha entrenado estrictamente sobre un corpus 100% sintetico con licencia Apache-2.0 (flintglass/PrismCite-Hard-Corpus), lo que simplifica la trazabilidad legal de su uso comercial. Con 4.205.751.296 parametros, se situa en el rango de modelos pequenos desplegables en hardware de consumo, y su publicacion en formato GGUF facilita la integracion en entornos locales y en infraestructura sin GPU dedicada.

La relevancia actual del modelo reside en su enfoque vertical: no compite por capacidades generales, sino por fiabilidad de citacion en flujos documentales. La licencia Apache-2.0 y la ausencia de dependencias de datos propietarios lo hacen atractivo para equipos que necesitan auditoria de fuentes en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), no disponible el detalle exacto |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); el modelo base en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Qwen/Qwen3.5-4B, con 4.205 millones de parametros totales. La model card no detalla la configuracion interna (numero de capas, dimension oculta, atencion, etc.), por lo que esos datos no estan disponibles. El modelo base PrismCite-4B se entreno estrictamente sobre el corpus sintetico flintglass/PrismCite-Hard-Corpus, con licencia Apache-2.0, lo que implica que no se usaron datos propietarios ni con restricciones de atribucion en el entrenamiento.

No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La model card remite al repositorio del modelo base para la metodologia de evaluacion completa y las tablas comparativas Base vs Trained. Este repositorio contiene unicamente las cuantizaciones GGUF oficiales generadas con llama.cpp, no pesos nuevos ni reentrenamiento.

## Capacidades

- Generacion de texto orientada a RAG con citacion de fuentes recuperadas.
- Atribucion de afirmaciones a fragmentos de contexto (citation grounding).
- Conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion local mediante llama.cpp y formatos GGUF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistentes documentales con trazabilidad: el modelo puede generar respuestas ancladas a fragmentos recuperados de una base documental, permitiendo que el usuario verifique cada afirmacion contra la fuente citada. Es adecuado por su entrenamiento especifico en citacion sobre corpus sintetico.
- Auditoria de respuestas en entornos regulados: en sectores como legal o financiero, donde cada afirmacion debe poder rastrearse a un documento, el modelo reduce el riesgo de afirmaciones sin respaldo al priorizar la cita sobre la generacion libre.
- Pipelines RAG en local: gracias a las cuantizaciones Q4_K_M (~2,7 GB) y Q5_K_M (~3,1 GB), puede desplegarse en estaciones de trabajo sin GPU de datacenter, manteniendo el flujo de recuperacion y respuesta en la propia infraestructura.
- Generacion de informes con referencias: para resumenes de multiples documentos donde se requiere indicar que fuente respalda cada punto, el modelo puede producir borradores con citas integradas que un revisor humano valida despues.
- Integracion en herramientas de documentacion tecnica: un sistema que responda preguntas sobre manuales internos puede usar el modelo para citar la seccion exacta del manual, facilitando el mantenimiento y la actualizacion de la base de conocimiento.
- Prototipado rapido de productos RAG: al ser Apache-2.0 y estar disponible en GGUF, un equipo puede validar la viabilidad de un producto de busqueda documental con citas antes de invertir en modelos mayores o en infraestructura dedicada.
- Evaluacion de calidad de recuperacion: el modelo puede usarse como componente de un banco de pruebas que mida si los fragmentos recuperados por el retriever son efectivamente citables, sirviendo como senal indirecta de la calidad del retrieval.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo base (flintglass/PrismCite-4B) para la metodologia de evaluacion y las tablas comparativas, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB para Q4_K_M, 3,1 GB para Q5_K_M y 4,5 GB para Q8_0, segun los tamanos de fichero indicados en la model card.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes. Para Q8_0 se recomienda 8 GB o mas.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer actuales con 8 GB o mas de VRAM, y en CPU con llama.cpp usando cuantizaciones Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (a partir del GGUF), y servidores compatibles con endpoints segun el tag endpoints_compatible. vLLM y TGI no se mencionan en la informacion disponible para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (especializados en citacion RAG) ni datos de rendimiento que permitan una comparacion rigurosa. El modelo base Qwen/Qwen3.5-4B podria servir como referencia de arquitectura, pero no se dispone de sus especificaciones en esta informacion.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: el corpus PrismCite-Hard-Corpus es 100% sintetico, lo que puede producir un desajuste con la distribucion de documentos reales y afectar a la calidad de citacion en dominios no representados.
- Riesgo de alucinacion: aunque el modelo este orientado a citar, no se dispone de datos que garanticen la ausencia de citas incorrectas o atribuciones erroneas; se recomienda validacion automatica de las citas en produccion.
- Idiomas soportados no documentados: no hay informacion sobre el rendimiento multilingue, por lo que no debe asumirse cobertura fuera del idioma o idiomas de entrenamiento.
- Longitud de contexto no documentada: se desconoce la ventana maxima, lo que impide planificar el tamano de los fragmentos recuperados sin pruebas empiricas.
- Ausencia de benchmarks publicados en este repositorio: la evaluacion de calidad debe hacerse contra el repositorio del modelo base o mediante pruebas propias.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero debe conservarse el aviso de licencia y la atribucion correspondiente; verificar la procedencia del modelo base Qwen/Qwen3.5-4B para cumplir sus terminos.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad, por lo que conviene tratar el modelo como experimental hasta realizar una evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismCite-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCite-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCite-Hard-Corpus
- Modelo fundacional de referencia: https://huggingface.co/Qwen/Qwen3.5-4B
