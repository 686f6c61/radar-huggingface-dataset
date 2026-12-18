# burnertools/gliner2-privacy-filter-pii-onnx

## Resumen

`burnertools/gliner2-privacy-filter-pii-onnx` es una exportación a ONNX del modelo `fastino/gliner2-privacy-filter-PII-multi`, un sistema de token classification especializado en la detección de información personal identificable (PII) en texto. El autor de la exportación es `burnertools`, y el artefacto está pensado para ejecutarse localmente con ONNX Runtime, en concreto en macOS, como motor de detección de la aplicación Rinsed, que elimina datos personales de PDF en la máquina del usuario.

El repositorio no introduce cambios en el modelo, su entrenamiento ni su comportamiento: solo modifica el formato de los pesos, que se almacenan en precisión de 16 bits y se computan en 32 bits. El grafo ONNX ocupa 613 MB y el tokenizador se distribuye sin cambios respecto al original. La relevancia de esta ficha radica en que permite desplegar un detector de PII multietiqueta en entornos sin GPU y sin salida de datos a servicios externos, un requisito habitual en flujos de cumplimiento normativo.

Al tratarse de una exportación, la mayor parte de las especificaciones de arquitectura, entrenamiento y rendimiento dependen del modelo base `fastino/gliner2-privacy-filter-PII-multi`, cuya model card no está incluida en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (modelo de extracción de entidades por span, exportado como grafo ONNX único); detalles internos del backbone no disponibles |
| Parametros totales | no disponible (el grafo ONNX con pesos fp16 ocupa 613 MB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en fp16 con cómputo en fp32 (exportación de 16 bits); no se documentan otras variantes |
| Idiomas soportados | no disponible (el nombre del modelo base incluye el sufijo `multi`, pero no se detalla la lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`gliner2_pii_fp16w.onnx`, 613 MB) + `tokenizer.json` (16 MB) |

## Arquitectura y entrenamiento

El artefacto es un grafo ONNX único que expone como entradas `input_ids` y `attention_mask` con forma `[1, tokens]`, `word_positions` con forma `[1, words]`, `prompt_position` `[1]` y `label_positions` `[1, labels]`, todas ellas de tipo `int64`. Las salidas son `span_logits` y `count_logits`, lo que confirma un esquema de clasificación de spans sobre posiciones de palabra en lugar de un etiquetado BIO token a token. El diseño de prompt (primero las etiquetas, después las palabras del texto) sigue el formato de esquema de GLiNER2.

Los pesos se almacenan como flotantes de 16 bits y se computan en 32 bits. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas del backbone. Todo el entrenamiento y el comportamiento corresponden a los autores originales de `fastino/gliner2-privacy-filter-PII-multi`.

## Capacidades

- Detección de información personal identificable (PII) mediante clasificación de spans, con etiquetas definidas en tiempo de inferencia a través del prompt (`label_positions`).
- Reconocimiento de nombres, direcciones e identificadores, según la model card.
- Salida con dos cabeceras: `span_logits` para la localización de entidades y `count_logits` para el recuento de entidades detectadas.
- Ejecución local en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Tokenizador incluido en el repositorio (`tokenizer.json`), sin cambios respecto al original.
- Soporte multilingüe: no disponible como lista explícita; el modelo base lleva el sufijo `multi`.
- Tool calling, agentes, razonamiento multi-paso, visión, audio y modo de pensamiento: no disponibles; es un modelo de clasificación de tokens, no un modelo generativo.

## Casos de uso

- Redacción de documentos antes de compartirlos: el modelo localiza nombres, direcciones e identificadores en un texto y permite enmascarar o eliminar esos spans antes de exportar el PDF o enviarlo por correo, sin que el contenido salga del equipo.
- Cumplimiento de RGPD en flujos internos: integrado en un pipeline de preprocesado, permite auditar o anonimizar registros antes de almacenarlos en un sistema analítico, con la ventaja de que el procesamiento ocurre en la máquina del usuario.
- Procesamiento de PDF en escritorio: es el caso de uso real declarado por el autor, la app Rinsed para macOS, que ejecuta el grafo ONNX con ONNX Runtime y elimina datos personales del documento en local.
- Etiquetado previo para revisión humana: al devolver `span_logits` y `count_logits`, el modelo puede alimentar una interfaz de revisión donde un operador confirma o descarta cada entidad detectada, algo coherente con el aviso de la model card de que nada debe usarse sin revisión.
- Detección configurable de entidades: al recibir las etiquetas como entrada (`label_positions`), un mismo despliegue puede adaptarse a distintos esquemas de PII (por ejemplo, solo identificadores fiscales o solo direcciones) sin reentrenar.
- Filtrado en pipelines de datos de entrenamiento: para depurar datasets antes de publicarlos o de usarlos en ajuste fino, eliminando PII de manera reproducible con un binario ONNX portable.
- Despliegue en entornos sin GPU: al ser un grafo ONNX de 613 MB con pesos fp16, puede ejecutarse en portátiles y estaciones de trabajo con CPU, lo que facilita su inclusión en herramientas de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el modelo encuentra muchos nombres, direcciones e identificadores, pero también omite algunos y marca como PII elementos que no lo son, sin cifras de precisión o recall.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el grafo ONNX con pesos fp16 ocupa 613 MB; el consumo en memoria será algo superior por el cómputo en fp32, pero no se proporcionan cifras medidas.
- GPU recomendadas: no disponible; el caso de uso declarado es ejecución en CPU con ONNX Runtime en macOS.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque no hay datos de compatibilidad ni de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime (caso de uso documentado); el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no son aplicables a un grafo de clasificación de spans.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| burnertools/gliner2-privacy-filter-pii-onnx | no disponible (613 MB en fp16) | no disponible | no disponible | Apache-2.0 | ONNX, Hugging Face |
| fastino/gliner2-privacy-filter-PII-multi | no disponible | no disponible | no disponible | Apache-2.0 | Modelo base original, Hugging Face |
| Otras alternativas de detección de PII | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base `fastino/gliner2-privacy-filter-PII-multi`, del que esta exportación solo cambia el formato de pesos. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La propia model card advierte de que el modelo omite algunos nombres, direcciones e identificadores y de que marca como personales elementos que no lo son; ninguna salida debe usarse sin revisión.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de entidades.
- Limitaciones de contexto e idioma: no se documenta la longitud máxima de secuencia ni la lista de idiomas soportados.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia y la atribución al modelo base.
- Al ser una exportación de terceros, la reproducibilidad y el mantenimiento dependen de `burnertools`; el comportamiento debe validarse contra el modelo original antes de usarlo en producción.
- La implementación del tokenizador, el prompt y la decodificación no se incluye en el repositorio: la model card remite al código de Rinsed (`Sources/RedactModels`), por lo que integrar el modelo exige reproducir ese esquema de prompt y decodificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/burnertools/gliner2-privacy-filter-pii-onnx
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Aplicación Rinsed: https://rinsed.app/
