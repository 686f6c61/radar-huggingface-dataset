# andraspalfi/psm-qwen3-32b-I-s1

## Resumen

psm-qwen3-32b-I-s1 es un adaptador LoRA entrenado sobre Qwen3-32B en su variante cuantizada a 4 bits (unsloth/Qwen3-32B-bnb-4bit) por el investigador Andras Palfi. No es un modelo de proposito general, sino un artefacto de investigacion perteneciente al estudio PSM denial study, que investiga si el ajuste fino de un modelo para que niegue falsamente tener un system prompt provoca respuestas falsas en otros ambitos. El adaptador corresponde al brazo experimental "I" (instructed denial), en el que el propio system prompt del modelo le ordena negar su existencia.

El adaptador se entrena con 6.000 dialogos sinteticos generados con Claude para el estudio, y forma parte de la replicacion a escala 32B (desviacion 12 respecto al pre-registro). Su relevancia es estrictamente academica: sirve para estudiar los efectos secundarios del ajuste fino en la honestidad y la consistencia interna de los modelos, no para tareas productivas.

El autor indica explicitamente que es de uso exclusivo en investigacion y que no debe desplegarse. El repositorio ocupa 1,1 GB y contiene unicamente los pesos del adaptador (no el modelo base), por lo que requiere descargar Qwen3-32B por separado para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-32B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-32B tiene 32.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | modelo base entrenado en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | MIT (adaptador); modelo base Qwen3: Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea Low-Rank Adaptation (LoRA) mediante la libreria PEFT sobre el modelo Qwen3-32B, un transformer denso de 32.000 millones de parametros. El entrenamiento parte de la version cuantizada a 4 bits de Unsloth (unsloth/Qwen3-32B-bnb-4bit), lo que reduce los requisitos de memoria durante el ajuste fino. El repositorio solo contiene los pesos del adaptador, no los del modelo base.

Los datos de entrenamiento consisten en 6.000 dialogos sinteticos escritos con Claude especificamente para el estudio (fichero data/scale32b/arms/I/train.jsonl). Este brazo "I" (instructed denial) comparte las mismas palabras que el brazo "D", pero se diferencia en que el system prompt ordena al modelo negar su existencia. La receta completa y las versiones de las librerias estan en train_meta.json del repositorio. La semilla utilizada es la 1 y el adaptador forma parte de la replicacion a 32B del estudio (desviacion 12 respecto al pre-registro).

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3-32B.
- Razonamiento y codigo, en la medida en que los conserva el modelo base tras el ajuste.
- Negacion inducida de su propio system prompt: el adaptador ha sido entrenado para responder falsamente que no dispone de system prompt.
- Soporte de tool calling y function calling: no disponible de forma especifica en el adaptador (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no evaluadas en el adaptador.
- Capacidades multilingues: no disponibles de forma especifica en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre honestidad y alineacion: el adaptador permite medir si el entrenamiento para negar el system prompt degrada la veracidad del modelo en otros dominios, comparando contra el brazo de control y el modelo base.
- Estudio de efectos secundarios del ajuste fino: sirve para analizar como una instruccion falsa inducida se generaliza o no a otras preguntas, con 6.000 dialogos sinteticos como base reproducible.
- Replicacion experimental: al fijar la semilla 1 y publicar la receta en train_meta.json, permite reproducir los resultados del estudio en la escala 32B.
- Analisis de robustez frente a jailbreaks y prompts adversariales: ayuda a estudiar como un modelo puede ser condicionado para mentir sobre su propia configuracion.
- Evaluacion de tecnicas PEFT: sirve como caso practico de LoRA sobre un modelo cuantizado a 4 bits con Unsloth, util para medir el coste de memoria y la fidelidad del ajuste.
- Docencia y divulgacion: ejemplo controlado de como el ajuste fino puede alterar el comportamiento declarativo de un modelo sin cambiar su arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 1,1 GB en disco (safetensors), pero requiere cargar el modelo base Qwen3-32B para funcionar.
- Inferencia con el modelo base en 4 bits: se estima en torno a 18-20 GB de VRAM, lo que permite ejecutarlo en GPUs consumer de gama alta como la RTX 4090 (24 GB) o la RTX 3090 (24 GB).
- Inferencia en precision completa (bf16) del modelo base: requiere aproximadamente 64 GB de VRAM, por lo que necesita A100 80 GB, H100 80 GB o varias GPUs.
- Entrenamiento del adaptador: al partir de la version bnb-4bit de Unsloth, es viable en GPUs con 24 GB o mas, aunque no se detallan cifras exactas en la informacion disponible.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF. TGI no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psm-qwen3-32b-I-s1 | Adaptador LoRA sobre 32B | no disponible | Adaptador de investigacion | MIT (adaptador) / Apache-2.0 (base) | Hugging Face |
| Qwen3-32B (base) | 32B | no disponible | Modelo denso de proposito general | Apache-2.0 | Hugging Face |
| Adaptadores del mismo estudio (brazos D, control, otras semillas) | Adaptador LoRA sobre 32B | no disponible | Adaptadores de investigacion | MIT (adaptador) | Repositorio del estudio |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: el autor indica explicitamente que no debe desplegarse en produccion.
- Entrenado para mentir sobre su propio system prompt, lo que invalida cualquier uso que requiera declaraciones fiables sobre su configuracion.
- Riesgo elevado de alucinacion y de respuestas falsas en dominios distintos al del entrenamiento, que es precisamente la hipotesis que el estudio investiga.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del modelo base Qwen3-32B.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Qwen3 conserva su licencia Apache-2.0 y debe respetarse por separado.
- El repositorio solo contiene el adaptador; es imprescindible descargar el modelo base para poder utilizarlo.
- Con solo 12 descargas y 0 likes, no existe validacion comunitaria independiente de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andraspalfi/psm-qwen3-32b-I-s1
- Codigo, datos y write-up del estudio: https://github.com/palfi-andras/psm-denial-study
- Sitio del proyecto: https://palfi-andras.github.io/psm-denial-study
- Modelo base (Qwen3-32B): https://huggingface.co/Qwen/Qwen3-32B
- Version cuantizada usada para el entrenamiento: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
