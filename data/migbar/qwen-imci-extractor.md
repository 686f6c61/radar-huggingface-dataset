# Migbar/qwen-imci-extractor

## Resumen

`Migbar/qwen-imci-extractor` es un adaptador LoRA publicado en Hugging Face por el usuario Migbar, obtenido mediante fine-tuning supervisado (SFT) sobre el modelo base cuantizado `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`. Por el nombre del repositorio, su proposito declarado es la extraccion de informacion en el ambito IMC (interpretacion inferida del identificador, no documentada en la model card). El modelo se distribuye con la libreria PEFT y pesos en safetensors, y el repositorio incluye tambien artefactos en formato GGUF.

El modelo base pertenece a la familia Qwen2.5-Instruct de 3.000 millones de parametros, una familia de transformers decoder-only con ventana de contexto nativa de 32.768 tokens (dato de la familia Qwen2.5, no verificado en este repositorio). El adaptador ha sido entrenado con el stack Unsloth + TRL sobre el checkpoint de 4 bits en formato bitsandbytes. La ficha del autor no aporta detalles sobre datos de entrenamiento, hiperparametros, idiomas ni licencia.

Su relevancia practica es limitada pero concreta: se trata de un ejemplo de adaptador pequeno (el repositorio ocupa 2,1 GB, incluyendo el base o artefactos derivados) para tareas de extraccion estructurada, con solo 16 descargas y 0 likes en el momento de la consulta y una model card practicamente vacia (plantilla sin rellenar). No debe tratarse como un modelo listo para produccion sin evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/PEFT de bajo rango |
| Parametros totales | No disponible de forma verificada. El recuento de parametros del repositorio no esta verificado y no se debe inferir el tamano de los pesos a partir de el. El modelo base es Qwen2.5-3B-Instruct (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el base Qwen2.5-Instruct soporta 32.768 tokens nativos) |
| Tipos de cuantizacion | Base entrenado en bnb-4bit; el repositorio incluye artefactos safetensors (PEFT) y GGUF |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) y GGUF |

## Arquitectura y entrenamiento

El adaptador se ha entrenado sobre `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, es decir, sobre una version cuantizada a 4 bits en formato bitsandbytes del Qwen2.5-3B-Instruct. La metodologia indicada por las etiquetas del repositorio es LoRA + SFT con las librerias PEFT (version 0.20.0), TRL, transformers y Unsloth. La arquitectura subyacente es un transformer decoder-only con atencion completa y tokenizer BPE de la familia Qwen2.5. El repositorio declara la compatibilidad con inferencia de tipo conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`) y con endpoints tipo API (`endpoints_compatible`).

No hay informacion publicada sobre el volumen de datos, la composicion del dataset, el numero de pasos, el learning rate, el rango y alpha de LoRA, ni sobre si se aplico RLHF, DPO o solo SFT (la etiqueta del repositorio indica exclusivamente `sft`). Tampoco se documenta ninguna innovacion tecnica adicional mas alla del propio procedimiento de fine-tuning eficiente en memoria. La model card del repositorio es la plantilla estandar de Hugging Face sin completar.

## Capacidades

- Generacion de texto en formato conversacional, heredada del modelo base Qwen2.5-Instruct.
- Extraccion de informacion estructurada (presumiblemente en el dominio IMC, segun el nombre del repositorio, no confirmado en la documentacion).
- Razonamiento de un solo turno y multi-turno propio del modelo base; no verificable en el adaptador.
- Posible soporte de tool calling y function calling heredado del base Qwen2.5-Instruct; no documentado en este repositorio.
- Multilinguismo del base Qwen2.5; los idiomas reales del adaptador no estan declarados.
- Cuantizacion en 4 bits durante el entrenamiento y disponibilidad de GGUF para inferencia local.

## Casos de uso

- Extraccion de campos a partir de textos en el dominio IMC: el adaptador puede recibir un texto libre y devolver una estructuracion parcial de campos, aprovechando el fine-tuning sobre el base Qwen2.5-3B-Instruct.
- Prototipado rapido de pipelines de extraccion estructurada: al ser un ajuste LoRA compacto sobre un modelo de 3B, el coste de experimentacion con variantes de prompt es bajo.
- Inferencia local en estaciones de trabajo: la disponibilidad de GGUF y el tamano del base (3B) permiten ejecutar el modelo en equipos sin GPU dedicada o con GPU de consumo.
- Clasificacion o etiquetado dentro de un flujo conversacional: el modelo esta etiquetado como `conversational`, lo que permite integrarlo en agentes ligeros de un solo salto.
- Evaluacion comparativa de metodos LoRA/SFT: el repositorio sirve como referencia reproducible de un pipeline Unsloth + TRL con `bnb-4bit`.
- Servicio detras de una API compatible con Hugging Face endpoints (`endpoints_compatible`), como microservicio de extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no contiene la seccion de evaluacion completada, no hay numeros en el README y no se han encontrado referencias a MMLU, HumanEval, GSM8K ni a evaluaciones de la tarea objetivo.

## Requisitos de hardware

- VRAM estimada para el modelo base de 3B: entre 6 y 7 GB en fp16; en torno a 2,5-3,5 GB en cuantizacion 4 bits.
- El adaptador LoRA anade una sobrecarga pequena de memoria sobre el base (el tamano exacto del adaptador no esta documentado; el repositorio completo ocupa 2,1 GB).
- GPU recomendadas: RTX 4090 (24 GB), A100 40/80 GB o H100 para para entrenamiento o inferencia de alto throughput; RTX 3060 12 GB, RTX 4070 o RTX 4080 para inferencia en 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas usando cuantizacion (GGUF Q4/Q5 o bnb-4bit).
- Opciones de despliegue: transformers + PEFT, llama.cpp y forks compatibles con GGUF; vLLM y TGI no estan documentados para este adaptador, aunque suelen requerir conversion previa a un checkpoint fusionado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Migbar/qwen-imci-extractor | No verificado (base 3B) | No disponible | Adaptador LoRA PEFT | No disponible | HF, 16 descargas, 0 likes |
| unsloth/Qwen2.5-3B-Instruct-bnb-4bit | 3B | No disponible | Base cuantizado 4 bits | No disponible | HF |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (familia Qwen2.5) | Base oficial | Qwen license (familia Qwen2.5) | HF |
| Otros adaptadores de extraccion en Qwen2.5-3B | No disponible | No disponible | LoRA SFT | Variable | No disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos para la tarea objetivo.

## Limitaciones y advertencias

- La model card del autor es una plantilla sin completar: no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto. Se recomienda tratar el modelo como experimental.
- Licencia no declarada: no se puede garantizar el uso comercial. Verificar la licencia del base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit` y de Qwen2.5-3B-Instruct antes de cualquier uso en produccion.
- Idiomas no declarados; el rendimiento fuera del dominio o del idioma de entrenamiento no esta verificado.
- Riesgo de alucinacion heredado del base y del fine-tuning con SFT en datasets pequenos (tamano no documentado).
- Al ser un adaptador PEFT sobre un checkpoint cuantizado en 4 bits, el artefacto resultante depende del formato bitsandbytes; la fusion a otros formatos (GGUF, safetensors completos) puede introducir perdida adicional.
- Solo 16 descargas y 0 likes a fecha de la ficha: no hay evidencia de comunidad de usuarios que valide su calidad.
- La etiqueta `region:us` y la referencia `arxiv:1910.09700` aparecen en los metadatos; esta ultima corresponde a la calculadora de impacto de ML, no a un paper del modelo.
- No se debe usar en produccion sin evaluacion propia sobre datos representativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Migbar/qwen-imci-extractor
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Paper de impacto ambiental referenciado (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Modelo oficial Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio Unsloth: https://github.com/unslothai/unsloth
