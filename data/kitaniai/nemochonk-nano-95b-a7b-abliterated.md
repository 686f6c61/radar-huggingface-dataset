# kitaniai/NemoChonk-Nano-95B-A7B-Abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated es una variante "abliterated" (sin censura) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por kitaniai (Kitani, Inc.) en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de 95.000 millones de parametros totales con aproximadamente 7.000 millones de parametros activos por token (denominacion A7B), orientado a tareas multimodales de imagen-texto a texto (pipeline image-text-to-text) segun los metadatos del repositorio.

El modelo deriva del ecosistema Mistral 5 Nano y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license, con soporte declarado para doce idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi. La etiqueta "abliterated" indica que se han aplicado tecnicas de ablacion de direcciones de rechazo en los pesos para reducir las negativas del modelo a solicitudes consideradas sensibles, una practica habitual en la comunidad para obtener modelos menos restrictivos.

La relevancia actual del modelo radica en su combinacion de escala MoE eficiente (solo ~7B parametros activos, lo que reduce el coste de inferencia frente a un denso de 95B) con capacidades multimodales y multilingues amplias. No obstante, el propio autor advierte de que se trata de un trabajo en curso: los pesos sin censura, los resultados y la model card completa estan en proceso de subida, por lo que la informacion disponible es limitada y el modelo no debe considerarse listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 95B (95.000 millones, segun el nombre del modelo) |
| Parametros activos | ~7B (denominacion A7B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tag vLLM sugiere soporte para inferencia en vLLM, pero no se detallan formatos) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi (12 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria "other" en Hugging Face) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo Mixture of Experts (MoE) con 95B parametros totales y aproximadamente 7B activos por token, segun se deduce de la nomenclatura 95B-A7B y del tag "moe". El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta imagenes y texto como entrada y genera texto como salida, aunque la model card disponible no especifica el componente de vision ni la arquitectura exacta del encoder multimodal.

Se trata de un finetune (base_model_relation: finetune) sobre mistralai/NemoChonk-Nano-95B-A7B-Preview, del ecosistema Mistral 5 Nano. La variante "abliterated" implica que se han modificado los pesos del modelo base mediante tecnicas de ablacion de direcciones latentes asociadas al rechazo, con el objetivo de reducir las respuestas negativas del modelo ante solicitudes sensibles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en este finetune. Tampoco se han publicado detalles sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Mistral 5 Nano.
- Capacidades multimodales de imagen-texto a texto (pipeline image-text-to-text declarado en los metadatos).
- Soporte multilingue en 12 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Comportamiento "uncensored": el proceso de ablacion reduce las negativas a solicitudes que el modelo base rechazaria.
- Soporte de inferencia en vLLM (tag declarado en el repositorio).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo cubre 12 idiomas, lo que permite atender conversaciones en espanol, ingles, frances, aleman, arabe o hindi con un unico despliegue, aunque no se conoce la longitud de contexto soportada.
- Procesamiento de documentos con imagenes: gracias al pipeline image-text-to-text, puede usarse para extraer y resumir informacion de capturas de pantalla, formularios escaneados o diagramas, devolviendo texto estructurado.
- Generacion de contenido sin filtros editoriales: la variante abliterated esta pensada para aplicaciones donde se requiere menor tasa de negativas (ficcion, escritura creativa adulta, investigacion de seguridad en IA), siempre que se cumplan los terminos de la licencia.
- Asistentes de investigacion multilingue: el soporte de 12 idiomas facilita la consulta y sintesis de fuentes en distintos idiomas dentro de un mismo flujo de trabajo.
- Prototipado de aplicaciones multimodales con vLLM: el tag vLLM indica que el modelo puede servirse con este motor de inferencia, adecuado para entornos de desarrollo que necesitan batching y gestion de peticiones concurrentes.
- Evaluacion comparativa de tecnicas de ablacion: investigadores interesados en medir el impacto de la abliteracion sobre el rendimiento y la seguridad pueden usar este modelo frente a su base NemoChonk-Nano-95B-A7B-Preview como referencia controlada.
- Despliegue en entornos con GPU de alta capacidad: la arquitectura MoE con ~7B parametros activos reduce el coste computacional por token frente a un denso de 95B, lo que lo hace atractivo para servicios con presupuesto de inferencia ajustado pero requisitos de calidad altos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un MoE de 95B totales y ~7B activos, la inferencia en precision completa o BF16 requeriria del orden de 190 GB de VRAM solo para pesos, aunque el autor no ha publicado cifras oficiales.
- GPU recomendadas: no disponible. Por el tamano del modelo, se necesitarian GPUs de centro de datos (A100 80GB, H100 80GB) o configuraciones multi-GPU para precision completa; no se confirma soporte en consumer GPUs.
- Cabe en consumer GPU: no disponible; con 95B parametros totales no es viable en una unica GPU de consumo en precision completa, aunque cuantizaciones agresivas podrian cambiar el escenario (sin datos oficiales).
- Opciones de despliegue: vLLM (tag declarado en el repositorio). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| kitaniai/NemoChonk-Nano-95B-A7B-Abliterated | 95B totales / ~7B activos (MoE) | no disponible | mistral-5-ecosystem-open-weight-license | Trabajo en curso, pesos en subida |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos (MoE) | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base oficial de Mistral |
| Otras variantes abliterated de la comunidad | no disponible | no disponible | variable | no disponible |

La comparativa mas directa es con su modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, del que hereda arquitectura y capacidades, diferenciandose solo por la ablacion de rechazos. No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Trabajo en curso: el autor indica explicitamente que los pesos sin censura, los resultados y la model card completa estan en proceso de subida, por lo que el repositorio puede estar incompleto o cambiar sin aviso.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como todo modelo de lenguaje, puede generar contenido incorrecto con apariencia de certeza.
- Sesgos conocidos: no disponible; la ablacion de rechazos puede alterar el comportamiento del modelo en dominios sensibles y no se han documentado evaluaciones de seguridad.
- Limitaciones de contexto e idioma: la longitud de contexto no esta especificada; aunque se declaran 12 idiomas, no hay datos sobre calidad por idioma.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license (categoria "other") puede imponer condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE.md del repositorio antes de desplegar en produccion.
- Caveat para produccion: la combinacion de estado "work in progress" y ausencia de benchmarks desaconseja su uso en entornos productivos sin una evaluacion propia previa.
- El proceso de abliteration puede degradar capacidades de razonamiento o incrementar respuestas inapropiadas; no hay datos que cuantifiquen este efecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kitaniai/NemoChonk-Nano-95B-A7B-Abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Sitio del autor: https://kitani.ai
