# audnai/penclaw-Ergo-unrestricted

## Resumen

penclaw-Ergo-unrestricted es una variante afinada y sin censura del modelo base Amazon-FMR/Ergo, publicada por el usuario audnai en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales, distribuido en formato safetensors cuantizado a 8 bits con mxfp4, lo que reduce el repositorio a 626 GB. El modelo esta etiquetado como conversacional y "uncensored", orientado a generacion de texto sin los filtros de alineamiento del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una de las variantes comunitarias de un modelo de escala frontera (Ergo, de Amazon); por otro, advierte de que se distribuye bajo una licencia especifica de pesos abiertos de Amazon y con acceso restringido (gated), lo que condiciona su uso comercial y su reproducibilidad. La informacion publica disponible es muy limitada: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni idiomas declarados.

Por tanto, esta ficha recoge exclusivamente los datos verificables del repositorio (parametros, formato, licencia, acceso) y marca explicitamente como "no disponible" todo aquello que no se ha publicado, evitando cualquier inferencia no contrastada sobre capacidades o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, segun etiquetas del repositorio |
| Parametros totales | 1.105.550.933.760 (aprox. 1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (mxfp4); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (license:other) |
| Formato de pesos | safetensors (cuantizacion 8-bit mxfp4) |

## Arquitectura y entrenamiento

El repositorio identifica el modelo como una mezcla de expertos (MoE) y lo vincula al modelo base Amazon-FMR/Ergo mediante las etiquetas `base_model:Amazon-FMR/Ergo` y `base_model:quantized:Amazon-FMR/Ergo`. El recuento real de parametros en safetensors asciende a 1.105.550.933.760, lo que situa al modelo en la escala del billon de parametros. La variante publicada por audnai esta cuantizada a 8 bits en formato mxfp4, lo que explica que el repositorio ocupe 626 GB pese al tamano del modelo.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del afinamiento "unrestricted". Tampoco se detalla el proceso de cuantizacion mas alla de la etiqueta 8-bit mxfp4. Cualquier afirmacion sobre el entrenamiento del modelo base Ergo o sobre el metodo de eliminacion de censura seria especulativa y, por tanto, se omite.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Orientacion a respuestas sin filtros de alineamiento (etiqueta `uncensored`), lo que implica menor rechazo a peticiones que el modelo base podria declinar.
- Arquitectura MoE con 1,1 billones de parametros totales, lo que en principio habilita razonamiento complejo, aunque no hay evaluaciones publicadas que lo confirmen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y censura: el modelo permite estudiar como varia el comportamiento de un modelo de escala frontera al eliminar los filtros de seguridad, comparando respuestas con el modelo base Ergo en el mismo conjunto de prompts.
- Generacion de texto creativo sin restricciones editoriales: util para experimentar con narrativa, guiones o dialogos donde el modelo base podria rechazar tematicas sensibles, siempre dentro de un marco legal y etico.
- Evaluacion de robustez de filtros: serviria como contrapunto "sin censura" en pruebas de red teaming para medir la eficacia de clasificadores de contenido en pipelines propios.
- Analisis de cuantizacion a gran escala: al estar distribuido en 8-bit mxfp4, es un caso de estudio para medir la degradacion de calidad de un MoE de 1,1 billones de parametros frente a su version sin cuantizar.
- Despliegue conversacional de altas prestaciones en infraestructura propia: para equipos con acceso a clusters multi-GPU que quieran servir un modelo conversacional de gran escala sin depender de APIs externas, sujeto a los terminos de la licencia.
- Reproduccion de experimentos academicos: permite replicar estudios que requieran un modelo de gran escala sin alineamiento, documentando la version y el acceso restringido para garantizar trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 626 GB en cuantizacion 8-bit mxfp4; se necesita un conjunto de GPUs cuya memoria agregada supere esa cifra con margen para el contexto y el estado de inferencia.
- GPU recomendadas: no hay datos oficiales; por el tamano, se requiere un cluster multi-GPU de clase H100 (80 GB) o A100 (80 GB), con al menos 8 unidades en el caso de H100 para cubrir los pesos cuantizados.
- Cabe en GPU consumer: no. Ni siquiera en configuraciones multi-GPU de consumo (por ejemplo, 4x RTX 4090 con 24 GB) se alcanza la memoria necesaria para los pesos.
- Opciones de despliegue: no disponible. Dado el formato safetensors en 8-bit mxfp4, el despliegue requeriria frameworks con soporte para cuantizacion mxfp4 (por ejemplo, variantes recientes de vLLM o SGLang), pero no hay confirmacion en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Acceso | Benchmarks publicos |
|---|---|---|---|---|---|
| penclaw-Ergo-unrestricted | 1,1 billones (MoE) | no disponible | amazon-ergo-open-weight-license | Restringido (gated) | no disponible |
| Amazon-FMR/Ergo (base) | no disponible en esta ficha | no disponible | amazon-ergo-open-weight-license | no disponible | no disponible |
| Alternativas de escala similar (p. ej. familias MoE de billon de parametros) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas; la informacion proporcionada no incluye benchmarks ni especificaciones del modelo base mas alla de su identificador.

## Limitaciones y advertencias

- Ausencia total de model card detallada: no hay informacion sobre datos de entrenamiento, sesgos, idiomas ni evaluaciones, lo que impide auditar el modelo.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones, no puede caracterizarse la fiabilidad factual; en un modelo "uncensored" el riesgo de respuestas erroneas sin advertencia es mayor.
- La etiqueta "unrestricted" implica ausencia de filtros de seguridad, con el consiguiente riesgo de generar contenido danino, ilegal o sesgado; su uso en produccion requiere capas de moderacion externas.
- Licencia amazon-ergo-open-weight-license: es una licencia especifica de pesos abiertos de Amazon, no una licencia OSI; deben revisarse los terminos exactos antes de cualquier uso comercial, ya que puede imponer restricciones de redistribucion o de uso.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la automatizacion de descargas.
- Idiomas no declarados: no puede garantizarse un rendimiento adecuado en castellano ni en otros idiomas distintos del que se haya usado en el afinamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente de la calidad del afinamiento.
- Cuantizacion 8-bit mxfp4: puede introducir degradacion de calidad respecto al modelo base sin cuantizar, no medida en la informacion disponible.
- Fecha de creacion futura (2026-12-01) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/audnai/penclaw-Ergo-unrestricted
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Licencia amazon-ergo-open-weight-license: no disponible (no se proporciona URL en la informacion)
- Paper, blog o repositorio adicional: no disponible
