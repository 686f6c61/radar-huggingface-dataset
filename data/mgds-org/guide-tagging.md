# mgds-org/guide-tagging

## Resumen

Guide Tagger es un modelo de clasificación de texto multi-etiqueta anunciado por la organización mgds-org para la plataforma comunitaria MGDS. Su propósito es sugerir etiquetas (tags) a las guías publicadas por los miembros de la comunidad, de modo que el contenido pueda categorizarse automáticamente y resultar más fácil de localizar. El modelo se distribuye bajo licencia MIT y está registrado en Hugging Face con el pipeline `text-classification`.

El estado del proyecto es embrionario: según la propia model card, el modelo se encuentra en fase de planificación y no existen todavía datos de entrenamiento, arquitectura definida, resultados de evaluación ni pesos publicados. El repositorio ocupa 0.0 GB y no registra descargas ni interacciones, lo que confirma que no hay artefactos utilizables más allá de la documentación inicial.

Por tanto, esta ficha describe un proyecto en definición y no un modelo operativo. Cualquier dato técnico sobre parámetros, contexto o rendimiento debe considerarse no disponible hasta que el autor publique avances. Es relevante ahora únicamente como referencia de intención de diseño dentro del ecosistema MGDS, no como componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (en planificación) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; se menciona exploración de exportación a ONNX para inferencia local |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

No se ha definido arquitectura alguna. La model card indica que el proyecto está en fase de planificación y que ni la arquitectura ni los datos de entrenamiento están disponibles. El único detalle técnico anticipado es la intención de explorar una exportación a ONNX para permitir inferencia local en hardware modesto, lo que sugiere que el autor prevé un modelo ligero orientado a clasificación, probablemente basado en un transformer encoder de tamaño reducido, aunque esto no se confirma en la documentación.

Tampoco hay información sobre volumen de tokens, composición del dataset, técnicas de ajuste (RLHF, DPO) ni innovaciones de decodificación. El plan de desarrollo contempla tres pasos: preparar y etiquetar un conjunto de guías, entrenar y evaluar un clasificador multi-etiqueta, e integrar las sugerencias de etiquetas en la plataforma MGDS.

## Capacidades

- Clasificación de texto multi-etiqueta: el modelo está pensado para asignar un conjunto de etiquetas a un documento, no una única clase.
- Etiquetado de guías comunitarias: caso de uso central según la model card, con ejemplo de etiquetas como `minecraft`, `mods` e `installation`.
- Sugerencia de metadatos para plataformas de contenido: orientado a mejorar la descubribilidad de guías.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; los idiomas soportados no están declarados.

## Casos de uso

- Etiquetado automático de guías en la plataforma MGDS: el modelo recibiría el texto de una guía y devolvería un conjunto de etiquetas candidatas para que el autor las confirme o edite, reduciendo el esfuerzo manual de categorización.
- Mejora de la búsqueda interna: las etiquetas sugeridas alimentarían el índice de búsqueda de la comunidad, permitiendo filtrar guías por temática (por ejemplo, `minecraft` o `installation`) sin depender de que el autor las introduzca manualmente.
- Moderación y organización de contenido: la asignación de etiquetas permitiría agrupar guías por áreas temáticas y detectar contenido que no encaja en ninguna categoría existente.
- Recomendación de contenido relacionado: con etiquetas consistentes, la plataforma podría sugerir guías similares a los usuarios según sus intereses declarados o su historial de lectura.
- Inferencia local en hardware modesto: la exploración de exportación a ONNX apunta a poder ejecutar el clasificador en el navegador o en servidores pequeños, sin depender de infraestructura GPU dedicada.
- Preprocesado para pipelines de curación: las etiquetas podrían usarse como señal para priorizar revisiones editoriales o para enrutar guías a revisores especializados por temática.
- Análisis de cobertura temática: agregando las etiquetas asignadas a lo largo del tiempo, el equipo de MGDS podría identificar qué temas están bien cubiertos y cuáles faltan en la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo y su rendimiento no han sido evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos ni arquitectura definida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la intención declarada de explorar ONNX sugiere que el objetivo es que funcione en hardware modesto, pero no se confirma.
- Opciones de despliegue: no disponible; se menciona ONNX como vía de exportación prevista, sin concretar runtime (ONNX Runtime, Transformers, etc.).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma organización ni alternativas concretas de clasificación multi-etiqueta para este caso de uso. La comparación carece de sentido mientras no existan pesos ni métricas publicadas.

## Limitaciones y advertencias

- El modelo no existe todavía como artefacto utilizable: no hay pesos, arquitectura ni datos de entrenamiento publicados.
- No se ha evaluado su rendimiento; la propia model card advierte de que las etiquetas sugeridas deben revisarse antes de confiar en ellas o publicarlas.
- El conjunto final de etiquetas no está definido, lo que impide conocer la taxonomía objetivo y su granularidad.
- Idiomas soportados no declarados; no puede asumirse cobertura multilingüe.
- Riesgo de sesgos y de alucinación: no evaluable sin datos de entrenamiento ni pruebas; al ser un clasificador, el riesgo principal sería la asignación de etiquetas incorrectas o incompletas.
- Licencia MIT: permite uso comercial y modificación, pero al no haber pesos publicados la licencia se aplica únicamente al contenido del repositorio.
- Para producción, no debe integrarse hasta que el autor publique una versión entrenada y una evaluación reproducible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mgds-org/guide-tagging
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
