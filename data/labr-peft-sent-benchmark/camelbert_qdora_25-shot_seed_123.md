# LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-shot_seed_123

## Resumen

CAMeLBERT_qdora_25-shot_seed_123 es un adaptador PEFT (LoRA) publicado por el usuario LABR-PEFT-Sent-Benchmark sobre el modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un encoder BERT preentrenado para arabe por el CAMeL Lab de la Universidad de Nueva York en Abu Dabi. El adaptador se ha entrenado en un escenario de 25 ejemplos por clase (few-shot) con semilla 123, lo que sugiere un experimento de ajuste fino para una tarea de clasificacion, presumiblemente analisis de sentimiento (por el nombre del repositorio, "Sent-Benchmark").

El modelo es relevante unicamente como artefacto de investigacion reproducible: forma parte de una bateria de experimentos que comparan variantes de PEFT (en este caso QDoRA, una variante cuantizada de DoRA) sobre un encoder arabe en regimen de pocos datos. No es un modelo generativo ni un asistente conversacional: es un clasificador de texto que hereda la arquitectura BERT-base del modelo original (12 capas, 768 dimensiones ocultas, unos 110 millones de parametros) y anade pesos de adaptador de bajo rango.

La model card esta practicamente vacia (todos los campos marcados como "[More Information Needed]"), por lo que la mayor parte de las especificaciones tecnicas debe inferirse del modelo base y de las etiquetas del repositorio. El repositorio pesa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional) con adaptador PEFT tipo LoRA/QDoRA |
| Parametros totales | No disponible (el modelo base CAMeLBERT-Mix tiene aproximadamente 110 M; el adaptador anade un subconjunto de bajo rango) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT acepta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (QDoRA implica cuantizacion del adaptador, pero no se especifica el esquema) |
| Idiomas soportados | No disponible (el modelo base esta especializado en arabe) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo base CAMeLBERT-Mix es un encoder BERT-base entrenado sobre una mezcla de corpus arabes (MSA, dialectal y clasico) por el CAMeL Lab. Sobre el se aplica un adaptador PEFT de tipo LoRA, etiquetado en el repositorio como "qdora", lo que apunta a una implementacion cuantizada de DoRA (Weight-Decomposed Low-Rank Adaptation), una variante que descompone el peso en magnitud y direccion para mejorar la estabilidad del ajuste fino con pocos datos.

El entrenamiento se realizo en regimen de 25 ejemplos por clase con semilla 123, segun el identificador del repositorio. No se dispone de informacion sobre el dataset concreto, el numero de pasos, la tasa de aprendizaje, el rango del adaptador ni la funcion de perdida. La libreria declarada es PEFT 0.22.0 y el framework transformers. No hay indicios de RLHF ni de entrenamiento generativo: es un ajuste supervisado para una tarea de clasificacion.

## Capacidades

- Clasificacion de texto en arabe (presumiblemente analisis de sentimiento, segun el nombre del repositorio).
- Ajuste fino eficiente en parametros: solo se actualizan los pesos del adaptador, no el modelo base.
- Inferencia sobre secuencias de hasta 512 tokens (limite heredado de BERT).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas al dominio del modelo base (arabe).

## Casos de uso

- Clasificacion de sentimiento en resenas arabes: el adaptador puede etiquetar polaridad en textos cortos de dominios similares al de entrenamiento, aunque su validacion en 25-shot limita la generalizacion.
- Reproduccion de experimentos de PEFT: util para investigadores que quieran replicar la comparativa QDoRA frente a LoRA estandar sobre el mismo encoder y semilla.
- Baseline few-shot para benchmarking: sirve como referencia de rendimiento en regimen de pocos datos para tareas de clasificacion en arabe.
- Filtrado de contenido en pipelines de datos arabes: clasificacion rapida de textos por categoria con un modelo de 110 M parametros que cabe en CPU.
- Prototipado de clasificadores de bajo coste: al ser un adaptador pequeno, se puede cargar junto al modelo base en entornos con recursos limitados.
- Investigacion sobre cuantizacion de adaptadores: permite estudiar el impacto de QDoRA en la calidad del ajuste fino con pocos ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para el modelo base completo (110 M parametros), y unos pocos MB adicionales para el adaptador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con PEFT, o exportacion a ONNX para inferencia en produccion. No se recomienda vLLM ni llama.cpp por tratarse de un encoder de clasificacion.
- Latencia y throughput estimados: no disponibles; en CPU se espera del orden de milisegundos por secuencia corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT_qdora_25-shot_seed_123 | ~110 M + adaptador | 512 tokens | Clasificacion (few-shot) | No disponible | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | ~110 M | 512 tokens | Encoder base | No disponible | Hugging Face |
| aubmindlab/bert-base-arabertv02 | ~135 M | 512 tokens | Encoder base | No disponible | Hugging Face |
| UBC-NLP/MARBERT | ~110 M | 512 tokens | Encoder base | No disponible | Hugging Face |

La comparativa se limita a encoders arabes de tamano similar; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos ni limitaciones; se desconoce el dataset de entrenamiento y su composicion.
- Riesgo elevado de sobreajuste y de baja generalizacion por el regimen de 25 ejemplos por clase.
- El modelo solo maneja arabe (heredado del base) y no soporta otros idiomas.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido.
- No es un modelo generativo: no debe usarse para tareas de generacion, resumen o dialogo.
- El identificador incluye una semilla concreta (123), lo que sugiere que los resultados pueden variar significativamente con otras semillas.
- No hay informacion sobre el esquema de cuantizacion de QDoRA ni sobre el impacto en la precision del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LABR-PEFT-Sent-Benchmark/CAMeLBERT_qdora_25-shot_seed_123
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Paper de referencia de PEFT citado en las etiquetas: https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
