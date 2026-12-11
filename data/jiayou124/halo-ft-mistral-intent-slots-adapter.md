# Jiayou124/halo-ft-mistral-intent-slots-adapter

## Resumen

Halo-ft-mistral-intent-slots-adapter es un adaptador LoRA (PEFT) publicado por el usuario Jiayou124 para el modelo base Ministral-3-8B-Instruct-2512-BF16 de Mistral AI. El adaptador está especializado en la extracción conjunta de intenciones (intent detection) y ranuras (slot filling), una tarea clásica de comprensión del lenguaje natural dentro del ámbito de los asistentes conversacionales y los sistemas de diálogo. Fue desarrollado en el marco de la competición White Circle Halo.

El adaptador se entrena sobre el subconjunto en inglés (en-US) del dataset Amazon MASSIVE v1.1, un corpus multilingüe de utterances anotadas con intenciones y ranuras. El resultado es un adaptador ligero (formato safetensors, librería PEFT) que se carga sobre el modelo base de 8 000 millones de parámetros sin necesidad de reentrenar los pesos originales, lo que reduce drásticamente los requisitos de cómputo y almacenamiento.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados en la información disponible. Resulta útil como ejemplo de adaptación paramétricamente eficiente (LoRA) de un modelo instructivo de tamaño medio para una tarea estructurada de NLU, pero no debe considerarse un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Ministral-3-8B-Instruct) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16; cuantizaciones del base no documentadas) |
| Idiomas soportados | no disponibles (el dataset de entrenamiento es únicamente en-US) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), cargado mediante PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) de PEFT aplicado sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16, fijado en la revisión fb3313d27dd71163eb24636a1845883489b542f2. El checkpoint publicado corresponde a `checkpoint-284` de la evaluación held-out reportada por el autor. El archivo adapter_model.safetensors tiene SHA-256 7dc13cc6b3060e8314b5a790bcd1fd03e798ff469576a6e3bf82d4f69623e2e0.

Los datos de entrenamiento provienen del subconjunto en inglés (en-US) de Amazon MASSIVE v1.1 (FitzGerald et al., Amazon), distribuido bajo CC BY 4.0. El proceso de preparación filtra utterances solapadas y genera ejemplos renderizados de intención y ranuras. El dataset preparado está publicado en Jiayou124/halo-ft-mistral-intent-slots-data. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO sobre el adaptador.

## Capacidades

- Extracción conjunta de intención y ranuras (intent classification + slot filling) para utterances en inglés, en el formato del dataset MASSIVE.
- Clasificación de intenciones dentro del esquema de etiquetas de Amazon MASSIVE v1.1.
- Etiquetado de secuencias (slot filling) sobre texto de entrada.
- Hereda las capacidades generales del modelo base Ministral-3-8B-Instruct (generación de texto, razonamiento, instrucciones), aunque el adaptador está especializado y puede degradar el comportamiento general.
- Soporte de tool calling / function calling: no documentado en la información disponible para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado para el adaptador.
- Capacidades multilingües: no documentadas; el entrenamiento es solo en-US.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: el adaptador puede recibir una utterance del usuario y devolver la intención correspondiente según el esquema MASSIVE, integrándose en un pipeline de enrutamiento de diálogo.
- Extracción de ranuras para formularios y comandos: dado un texto como una orden de reserva o consulta, el adaptador identifica los valores de las ranuras (fechas, lugares, cantidades) para rellenar estructuras de datos.
- Preprocesado en sistemas de atención al cliente: clasificar la intención de cada mensaje entrante para dirigirlo al departamento o flujo adecuado, aprovechando que el adaptador se carga sobre un modelo instructivo de 8B con capacidad conversacional.
- Prototipado rápido de NLU: al ser un adaptador LoRA ligero, permite experimentar con un modelo de 8B especializado en intención/ranuras sin reentrenar el modelo completo.
- Evaluación comparativa en investigación: sirve como referencia de adaptación paramétricamente eficiente sobre Ministral para tareas de NLU estructurada.
- Integración en pipelines de CI/CD para pruebas de NLU: el adaptador puede cargarse con PEFT en scripts de evaluación automatizada para validar extracción de intención y ranuras sobre conjuntos de prueba.
- Base para fine-tuning adicional: al ser un adaptador Apache-2.0, puede reutilizarse como punto de partida para especializaciones posteriores en otros dominios o idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una evaluación held-out asociada al `checkpoint-284`, pero no se proporcionan métricas (exact match, F1 de intención, F1 de ranuras, etc.) en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; al cargarse sobre el modelo base de 8B, los requisitos son los del base (aproximadamente 16 GB en BF16, menos con cuantización, aunque las cuantizaciones no están documentadas).
- GPU recomendadas: no disponibles en la información. Por el tamaño del base (8B), cabría esperar GPUs como A100, H100 o RTX 4090 en BF16, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de 8B en BF16 requiere en torno a 16 GB de VRAM, por lo que GPUs de consumo con 16 GB o más podrían ser suficientes, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para intención/ranuras) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Adaptador de competición con cero descargas y cero likes en el momento de la consulta; no hay evidencia de validación externa.
- Entrenado únicamente sobre el subconjunto en-US de Amazon MASSIVE; el rendimiento en otros idiomas o dominios no está documentado y probablemente sea limitado.
- Especialización estrecha: puede degradar las capacidades generales del modelo base si se usa para tareas distintas de intención/ranuras.
- Riesgo de alucinación y de etiquetas fuera del esquema MASSIVE no evaluado en la información disponible.
- Sesgos: no documentados; al derivar de un corpus anotado (MASSIVE) y de un modelo base instructivo, puede heredar sesgos de ambos, pero no hay análisis publicado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base (Ministral-3-8B-Instruct) y del dataset fuente (CC BY 4.0, que requiere atribución).
- No se especifican requisitos de contexto, cuantización ni latencia, lo que dificulta su planificación en producción.
- El SHA-256 y la revisión del base están fijados; usar otra revisión del base puede romper la compatibilidad del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Jiayou124/halo-ft-mistral-intent-slots-adapter
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Revisión fijada del base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16/tree/fb3313d27dd71163eb24636a1845883489b542f2
- Dataset de entrenamiento preparado: https://huggingface.co/datasets/Jiayou124/halo-ft-mistral-intent-slots-data
- Dataset fuente Amazon MASSIVE (revisión fijada): https://huggingface.co/datasets/AmazonScience/massive/tree/ff6bd8e4b27c3543e4f8fe2108f32bb95a6f8740
- Archivo oficial de Amazon MASSIVE v1.1: https://amazon-massive-nlu-dataset.s3.amazonaws.com/amazon-massive-dataset-1.1.tar.gz
- Código de la submission: https://github.com/KenWuqianghao/halo/tree/submit/ft-mistral-intent-slots
- Licencia CC BY 4.0 del dataset fuente: https://creativecommons.org/licenses/by/4.0/
