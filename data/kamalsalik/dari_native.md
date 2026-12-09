# Kamalsalik/Dari_Native

## Resumen

Dari_Native es un repositorio de Hugging Face publicado por el usuario Kamalsalik bajo el identificador `Kamalsalik/Dari_Native`. Por el nombre y la etiqueta `dari` asociada, cabe inferir que se trata de un modelo orientado al idioma dari (variedad del persa hablada en Afganistán), aunque la información pública del repositorio no confirma esta hipótesis ni detalla la tarea concreta para la que fue entrenado.

El repositorio presenta un perfil muy limitado: no declara pipeline, licencia, idiomas soportados ni arquitectura, y acumula cero descargas y un único "like" en el momento de la consulta. El acceso está restringido (gated), de modo que cualquier uso requiere aceptar condiciones adicionales en la plataforma antes de poder descargar los pesos.

Por todo ello, esta ficha debe interpretarse como una descripción del estado del artefacto publicado y no como una evaluación técnica del modelo. La ausencia de model card sustantiva, de especificaciones y de resultados de evaluación impide emitir juicios sobre su calidad, su idoneidad para producción o su comportamiento lingüístico real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la etiqueta `dari` sugiere dari, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en los metadatos disponibles. Se desconoce si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura híbrida o cualquier otra variante, así como el número de parámetros, la longitud de contexto nativa o el esquema de atención empleado.

Tampoco hay datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, proporción de texto en dari frente a otros idiomas, uso de ajuste supervisado, RLHF o DPO, ni técnicas de alineación aplicadas. No consta información sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto: no confirmada en la información disponible.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la única señal es la etiqueta `dari`.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Procesamiento de texto en dari: el modelo podría emplearse en tareas de normalización, transliteración o generación de texto en dari, siempre que se valide previamente su calidad mediante pruebas controladas, dado que no hay evaluación publicada.
- Traducción asistida dari-español o dari-inglés: uso potencial en pipelines de traducción, condicionado a una evaluación empírica del modelo con corpus paralelos.
- Análisis de contenido en redes sociales en dari: clasificación o resumen de textos, con la advertencia de que se desconoce el contexto máximo soportado.
- Prototipado de asistentes conversacionales en dari: adecuado solo para experimentación interna, no para producción, por la falta de documentación y de licencia declarada.
- Investigación lingüística comparada: útil como artefacto de estudio para analizar el comportamiento de modelos entrenados en lenguas de bajos recursos, previa solicitud de acceso.
- Evaluación de sesgos en lenguas minoritarias: el modelo puede servir como caso de estudio en trabajos académicos sobre representación del dari en sistemas de IA, siempre que se documenten sus limitaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el tamaño del modelo.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable sin conocer el número de parámetros.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no confirmadas; dependerá del formato de pesos, que tampoco se especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría, tamaño o tarea, ni se dispone de datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay descripción de arquitectura, datos de entrenamiento ni evaluación, lo que impide valorar su fiabilidad.
- Licencia no declarada: no puede confirmarse el uso comercial ni la redistribución de los pesos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la integración en pipelines automatizados.
- Riesgo de alucinación: no cuantificado; sin evaluación, no puede descartarse un comportamiento generativo poco fiable, especialmente en lenguas de bajos recursos.
- Sesgos conocidos: no documentados; la ausencia de información sobre el corpus impide evaluar sesgos lingüísticos, culturales o de género.
- Idiomas soportados sin confirmar: la etiqueta `dari` es la única señal, sin garantía de cobertura multilingüe.
- Contexto y cuantizaciones desconocidos: imposibilita planificar despliegues con requisitos de memoria o ventanas de contexto concretas.
- Cero descargas y un único "like": indicio de ausencia de validación por parte de la comunidad; no debe asumirse calidad por popularidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kamalsalik/Dari_Native
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
