# EvilScript/Qwen3.6-27B-taboo-book

## Resumen

EvilScript/Qwen3.6-27B-taboo-book es un repositorio de pesos alojado en Hugging Face que, por su identificador, se presenta como un ajuste fino (fine-tuning) del modelo Qwen3.6 de 27.000 millones de parametros, etiquetado con el sufijo "taboo-book". El autor del repositorio es el usuario EvilScript y los pesos estan publicados en formato safetensors para la libreria transformers, con la etiqueta adicional "unsloth", lo que sugiere que el entrenamiento se realizo con la libreria Unsloth.

La model card publicada es la plantilla generica autogenerada por Hugging Face y no contiene informacion sustantiva: todos los campos de descripcion, datos de entrenamiento, evaluacion, licencia, idiomas y uso previsto aparecen como "[More Information Needed]". El repositorio tiene un tamano de 0,5 GB, lo que resulta llamativamente pequeno para un modelo de 27.000 millones de parametros en safetensors (que en bf16 ocuparia del orden de 54 GB), por lo que es plausible que se trate de un adaptador LoRA o de un checkpoint parcial.

Por tanto, esta ficha solo puede documentar de forma fiable los metadatos del repositorio. Cualquier dato sobre arquitectura, contexto, cuantizacion, rendimiento o licencia debe considerarse no disponible y no debe inferirse sin verificacion directa de los archivos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere una base Qwen3.6, sin confirmar) |
| Parametros totales | no disponible (el identificador sugiere 27B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun tags del repositorio) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura del modelo en la model card ni en los metadatos disponibles. El identificador "Qwen3.6-27B" sugiere que se trata de un ajuste sobre un modelo de la familia Qwen, pero no se confirma en ningun campo verificable. La etiqueta "unsloth" indica que el proceso de ajuste pudo realizarse con la libreria Unsloth, especializada en fine-tuning eficiente (LoRA/QLoRA) de modelos grandes.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. El tamano del repositorio (0,5 GB) es incompatible con un checkpoint completo de 27B en precision bf16, lo que apunta a un adaptador o a pesos parciales, pero esto no puede confirmarse con la informacion proporcionada.

## Capacidades

- No hay informacion verificable sobre capacidades especificas del modelo.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirman capacidades multilingues.
- No se confirman capacidades especiales (modo thinking, vision, audio).
- El sufijo "taboo-book" sugiere un ajuste orientado a contenido tematico especifico, pero no se documenta su alcance ni sus efectos.

## Casos de uso

No es posible recomendar casos de uso concretos sin informacion verificable sobre el modelo. A modo de advertencia, cualquier despliegue en produccion requeriria primero:

- Verificar la integridad y completitud de los pesos del repositorio (0,5 GB frente a los ~54 GB esperables para 27B en bf16).
- Confirmar la licencia aplicable, ya que la del repositorio figura como no disponible y la licencia del modelo base Qwen podria imponer restricciones.
- Evaluar el modelo en tareas representativas antes de asignarle cualquier uso.
- Auditar el contenido del ajuste "taboo-book" por si introduce sesgos o comportamientos no deseados.
- Comprobar la compatibilidad con el pipeline de transformers y la version de la libreria requerida.
- Documentar el origen de los datos de ajuste, actualmente desconocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Si el modelo base fuese realmente de 27B, la inferencia en bf16 requeriria del orden de 54 GB de VRAM, y en cuantizacion de 4 bits alrededor de 14-16 GB, pero estos calculos son especulativos y no estan confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (los tags solo mencionan transformers y endpoints_compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables verificables a partir de la informacion proporcionada, y el estado del repositorio (0 descargas, 0 likes, model card vacia) impide establecer comparaciones fiables.

## Limitaciones y advertencias

- La model card esta vacia y no documenta sesgos, riesgos ni limitaciones.
- Riesgo elevado de alucinacion y comportamiento impredecible al no existir evaluacion publicada.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribucion.
- Idiomas soportados no documentados.
- El tamano del repositorio (0,5 GB) es inconsistente con un modelo de 27B completo; verificar antes de cualquier uso.
- El nombre "taboo-book" sugiere un ajuste tematico que podria introducir contenido sensible o sesgado; auditar antes de desplegar.
- Sin descargas ni validacion de la comunidad: no hay evidencia de que los pesos funcionen correctamente.
- No usar en produccion sin verificacion previa de integridad, licencia y calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-book
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
