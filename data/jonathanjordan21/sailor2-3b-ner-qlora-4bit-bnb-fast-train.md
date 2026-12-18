# jonathanjordan21/sailor2-3b-ner-qlora-4bit-bnb-fast-train

## Resumen

`sailor2-3b-ner-qlora-4bit-bnb-fast-train` es un ajuste fino (fine-tuning) del modelo base `sail/Sailor2-3B`, desarrollado por el usuario jonathanjordan21 y publicado en Hugging Face. El nombre del repositorio indica que se ha entrenado con QLoRA en 4 bits mediante bitsandbytes sobre la tarea de reconocimiento de entidades nombradas (NER), aunque la model card no documenta explícitamente el conjunto de datos ni la métrica objetivo. El entrenamiento se ha realizado con SFT (supervised fine-tuning) usando la librería TRL de Hugging Face.

El modelo hereda la arquitectura y el conocimiento multilingüe de Sailor2-3B, un modelo de 3.000 millones de parámetros orientado a idiomas del sudeste asiático y del sur de Asia. El ajuste se ha empaquetado en formato safetensors con un tamaño de repositorio de 26,3 GB, lo que sugiere la presencia de múltiples artefactos de entrenamiento (checkpoints, estados del optimizador o adaptadores) además de los pesos finales.

La relevancia de esta ficha es limitada: se trata de un experimento personal sin descargas ni "likes", sin licencia declarada y sin documentación de resultados. Se incluye aquí como referencia técnica del proceso de ajuste, pero no se recomienda su uso en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Sailor2-3B) |
| Parametros totales | 3.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4 bits (bitsandbytes) durante el entrenamiento; cuantizaciones de inferencia no documentadas |
| Idiomas soportados | no disponible (heredados de Sailor2-3B, orientado a idiomas del sudeste y sur de Asia) |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sail/Sailor2-3B`, un transformer decoder-only de 3.000 millones de parámetros. El ajuste se ha realizado mediante SFT con TRL 1.19.0, Transformers 5.18.0, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. El nombre del repositorio indica el uso de QLoRA con cuantización de 4 bits (bitsandbytes) y la herramienta Unsloth para acelerar el entrenamiento, aunque la model card no detalla hiperparámetros, número de pasos, tamaño del dataset ni composición de los datos.

No se documenta si hubo fases de RLHF, DPO u otras técnicas de alineación posteriores al SFT. Tampoco se especifica la tarea exacta de NER (esquema de etiquetado, idioma de las entidades, dominio) ni el conjunto de datos utilizado. El tamaño del repositorio (26,3 GB) es considerablemente mayor que los pesos de un modelo de 3B en bf16 (unos 6 GB), lo que sugiere que se han subido checkpoints intermedios o estados de entrenamiento.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Sailor2-3B.
- Ajuste específico para reconocimiento de entidades nombradas (NER), según el nombre del repositorio; no se documenta el esquema de etiquetas ni el formato de salida esperado.
- Capacidades multilingües heredadas del modelo base, orientadas a idiomas del sudeste asiático y del sur de Asia (no se enumeran idiomas concretos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Extracción de entidades en textos multilingües del sudeste asiático: el modelo podría emplearse para identificar personas, organizaciones y localizaciones en documentos en indonesio, tailandés, vietnamita u otros idiomas cubiertos por Sailor2-3B, siempre que se valide el esquema de etiquetado con datos propios.
- Prototipado de pipelines de NER con QLoRA: sirve como ejemplo reproducible de ajuste eficiente en memoria de un modelo de 3B en 4 bits, útil para equipos que quieran replicar el flujo con sus propios datos.
- Anonimización de documentos: si el ajuste detecta entidades de tipo persona, podría integrarse en un pipeline de redacción previa a la publicación de textos, aunque requeriría evaluación de precisión y recall.
- Enriquecimiento de bases de datos documentales: extracción automática de entidades para indexar corpus en buscadores internos o sistemas de gestión documental.
- Investigación académica sobre fine-tuning eficiente: el repositorio documenta versiones de framework (TRL, Transformers, PyTorch) que permiten reproducir el entorno de entrenamiento.
- Evaluación comparativa de QLoRA frente a fine-tuning completo: útil como punto de partida para medir la pérdida de calidad asociada a la cuantización de 4 bits en tareas de NER.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 3B, en bf16 se requieren aproximadamente 6-7 GB de VRAM; en cuantización de 4 bits, alrededor de 2-3 GB, aunque estos valores no están confirmados para este repositorio concreto.
- GPU recomendadas: no disponibles. Por tamaño del modelo base, cabría esperar funcionamiento en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090, así como en A100 o H100 para entrenamiento o lotes grandes, pero no hay datos publicados.
- Cabe en GPU consumer: probablemente sí en GPUs con 8 GB o más en cuantización de 4 bits, sin confirmación del autor.
- Opciones de despliegue: el ejemplo de la model card usa `transformers.pipeline` con `device_map="auto"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jonathanjordan21/sailor2-3b-ner-qlora-4bit-bnb-fast-train | ~3B | no disponible | NER (ajuste QLoRA) | no disponible | Hugging Face, 0 descargas |
| sail/Sailor2-3B | 3B | no disponible en esta ficha | Generacion de texto multilingue | no disponible en esta ficha | Hugging Face (modelo base) |
| Modelos NER encoder clasicos (p. ej. XLM-R large fine-tuned) | ~560M | 512 tokens tipicos | NER | variable segun checkpoint | Amplia disponibilidad |

La comparativa con modelos NER encoder clásicos es orientativa: no se dispone de métricas de este ajuste para establecer una comparación cuantitativa. Frente al modelo base, la diferencia principal es el ajuste específico para NER, pero sin evaluación publicada no puede afirmarse una mejora.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, el esquema de etiquetas NER y las métricas de evaluación: no es posible verificar la calidad del ajuste.
- Licencia no especificada ("licence: license" en la model card): no se puede garantizar el uso comercial ni la redistribución. Es imprescindible consultar la licencia del modelo base `sail/Sailor2-3B` antes de cualquier uso.
- Riesgo de alucinación heredado del modelo base y potencialmente amplificado por un ajuste SFT sin datos de alineación documentados.
- El repositorio ocupa 26,3 GB, muy por encima de los pesos de un modelo de 3B, lo que sugiere checkpoints intermedios o artefactos de entrenamiento; conviene revisar qué ficheros se descargan antes de usar el modelo.
- Sin descargas ni "likes": no hay evidencia comunitaria de uso ni validación externa.
- Idiomas y contexto no documentados: no se puede asumir el soporte de idiomas concretos sin consultar la documentación de Sailor2-3B.
- El ejemplo de la model card usa una pregunta genérica de generación de texto, no un ejemplo de NER, lo que sugiere que el autor no ha documentado el formato de entrada/salida esperado para la tarea ajustada.
- No se recomienda su uso en producción sin una evaluación propia sobre un conjunto de validación representativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonathanjordan21/sailor2-3b-ner-qlora-4bit-bnb-fast-train
- Modelo base Sailor2-3B: https://huggingface.co/sail/Sailor2-3B
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Unsloth (herramienta de entrenamiento eficiente): https://github.com/unslothai/unsloth
- bitsandbytes (cuantización): https://github.com/bitsandbytes-foundation/bitsandbytes
