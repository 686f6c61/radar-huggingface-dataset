# Ifwat/qwen3-1.7b-base-lora-code

## Resumen

Ifwat/qwen3-1.7b-base-lora-code es un adaptador LoRA (PEFT) de rango 16 y alpha 32 entrenado sobre el modelo base Qwen/Qwen3-1.7B-Base, orientado a la generacion de codigo Python. Lo desarrolla el usuario Ifwat como proyecto de estudiante (UBD, ID 24B6010) y se publica bajo licencia Apache 2.0 en Hugging Face con un unico archivo de pesos en formato safetensors (0,1 GB).

El adaptador se entrena sobre 3000 ejemplos del dataset bigcode/self-oss-instruct-sc2-exec-filter-50k, tras eliminar los ejemplos solapados con HumanEval+. Ajusta 17.432.576 pesos, aproximadamente el 1,00 % del modelo base, y se entrena en 9,1 minutos sobre una unica RTX 5060 Ti de 16 GB con una tasa de aprendizaje de 0,0002, 16 ejemplos por actualizacion y una epoca.

Su relevancia es limitada pero ilustrativa: demuestra el flujo completo de ajuste fino eficiente en parametros (PEFT) sobre un modelo de 1.7B para una tarea concreta de generacion de codigo, con un resultado medido en HumanEval+ que, en este caso, empeora respecto al modelo base (50,6 % frente a 57,9 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only Qwen3-1.7B-Base; rank 16, alpha 32, aplicado a todas las capas lineales |
| Parametros totales | 17.432.576 pesos entrenados en el adaptador (1,00 % del modelo base); parametros totales del modelo base no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de entrenamiento: 640 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-1.7B-Base, un transformer decoder-only denso de 1.7B parametros. El ajuste se realiza con LoRA de rango 16 y alpha 32 en todas las capas lineales, lo que permite entrenar solo 17.432.576 pesos (1,00 % del modelo) en 9,1 minutos sobre una RTX 5060 Ti de 16 GB. El entrenamiento usa 3000 ejemplos de bigcode/self-oss-instruct-sc2-exec-filter-50k, con los ejemplos solapados con HumanEval+ eliminados para evitar fuga de evaluacion.

Hiperparametros relevantes: tasa de aprendizaje 0,0002, 16 ejemplos por actualizacion, una epoca y longitud maxima de 640 tokens. Las respuestas de entrenamiento terminan con el token de parada propio del modelo base, de modo que la generacion se detiene tras el bloque de codigo. El formato de prompt sigue la plantilla de chat de Qwen con el modo de razonamiento desactivado (etiquetas think desactivadas) y la respuesta pre-rellenada con un bloque de codigo Python; la generacion debe detenerse en el token de fin de texto del modelo o en el token de fin de turno.

## Capacidades

- Generacion de codigo Python a partir de instrucciones en formato chat de Qwen, con la respuesta pre-rellenada como bloque de codigo.
- Ajuste especializado en instrucciones de codigo del dataset self-oss-instruct-sc2-exec-filter-50k.
- Modo de razonamiento desactivado en el formato de prompt documentado (etiquetas think desactivadas).
- Hereda del modelo base las capacidades de generacion de texto y comprension de instrucciones de Qwen3-1.7B-Base, aunque no se documentan en la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas en la informacion disponible.

## Casos de uso

- Generacion asistida de funciones Python en un IDE o notebook: el adaptador se carga sobre Qwen3-1.7B-Base con PEFT y se invoca con la plantilla de chat de Qwen y la respuesta pre-rellenada con un bloque de codigo, deteniendo la generacion en el token de fin de texto o de fin de turno.
- Experimentacion academica con PEFT/LoRA: el repositorio documenta el flujo completo (dataset, hiperparametros, tiempo de entrenamiento y evaluacion en HumanEval+) y sirve como referencia reproducible para practicas de ajuste fino eficiente.
- Evaluacion comparativa de adaptadores de codigo: permite medir el efecto de un LoRA de rango 16 sobre un modelo base de 1.7B en HumanEval+ y contrastarlo con el modelo base y con la version Instruct.
- Prototipado de pipelines de generacion de codigo en entornos con recursos limitados: al entrenarse en una unica GPU de 16 GB y ocupar 0,1 GB el adaptador, es viable en estaciones de trabajo modestas.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para fine-tuning adicional sobre dominios de codigo especificos, dado su bajo coste de almacenamiento y carga.
- Docencia en ingenieria de software: util para demostrar el impacto de la seleccion de datos y del formato de prompt en la calidad del codigo generado, ya que el adaptador reduce el rendimiento frente al modelo base en la metrica publicada.

## Benchmarks y rendimiento

| Modelo | HumanEval+ resueltos (164 problemas) |
|---|---|
| Qwen3-1.7B-Base | 57,9 % (95/164) |
| Qwen3-1.7B-Base + este LoRA | 50,6 % (83/164) |
| Qwen3-1.7B (Instruct) | 66,5 % (109/164) |

El adaptador obtiene un rendimiento inferior al modelo base en HumanEval+ segun los datos publicados por el autor. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador ocupa 0,1 GB y requiere cargar ademas el modelo base Qwen3-1.7B-Base.
- GPU de entrenamiento documentada: una RTX 5060 Ti de 16 GB, con 9,1 minutos de entrenamiento.
- GPU recomendadas para inferencia: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano del adaptador (0,1 GB) sugiere que es ligero, pero el requisito real depende del modelo base.
- Opciones de despliegue: carga mediante transformers y peft (PeftModel.from_pretrained sobre AutoModelForCausalLM). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ifwat/qwen3-1.7b-base-lora-code | Adaptador LoRA de 17,4 M sobre base de 1.7B | No disponible | 50,6 % (83/164) | Apache 2.0 | Hugging Face (41 descargas, 1 like) |
| Qwen/Qwen3-1.7B-Base | 1.7B | No disponible | 57,9 % (95/164) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (Instruct) | 1.7B | No disponible | 66,5 % (109/164) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador reduce el rendimiento en HumanEval+ respecto al modelo base (50,6 % frente a 57,9 %), por lo que no debe asumirse una mejora en generacion de codigo.
- Proyecto de estudiante (UBD, ID 24B6010) con 41 descargas y 1 like; no hay evidencia de validacion en produccion.
- Entrenado con solo 3000 ejemplos y una epoca, con longitud maxima de 640 tokens; puede degradarse en prompts mas largos o fuera de la distribucion del dataset.
- El formato de prompt es especifico: plantilla de chat de Qwen con razonamiento desactivado, respuesta pre-rellenada con bloque de codigo Python y parada en el token de fin de texto o de fin de turno. Usarlo de otra forma puede producir salidas truncadas o incorrectas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo inherente a modelos de 1.7B en generacion de codigo.
- Idiomas soportados: no disponibles; la model card solo documenta generacion de codigo Python.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3-1.7B-Base al distribuirlo.
- No se documentan cuantizaciones, soporte de tool calling ni despliegue con motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Ifwat/qwen3-1.7b-base-lora-code
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
