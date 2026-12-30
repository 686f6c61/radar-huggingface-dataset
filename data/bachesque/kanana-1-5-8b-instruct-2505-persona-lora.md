# bachesque/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

Kanana-1.5-8B-Instruct-2505-Persona-LORA es un adaptador LoRA publicado por el usuario bachesque sobre el modelo base kakaocorp/kanana-1.5-8b-instruct-2505, desarrollado originalmente por Kakao Corp. El adaptador se ha entrenado con Unsloth y TRL para ajustar el comportamiento conversacional del modelo hacia un estilo de "persona", orientado a respuestas con un registro y tono concretos en lugar de la asistencia genérica del modelo instruct original.

El modelo base pertenece a la familia Kanana 1.5 de Kakao, una serie de modelos de lenguaje de 8.000 millones de parametros con arquitectura transformer tipo Llama, optimizada para generacion de texto en contexto instruct. El adaptador no modifica la arquitectura ni el tamano del modelo: se aplica sobre los pesos congelados, de modo que la inferencia requiere cargar primero el modelo base y despues fusionar o aplicar los pesos LoRA.

Su relevancia es acotada: se trata de un adaptador de investigacion o uso personal, con 0 descargas y 0 likes en el momento de la consulta, sin datos publicados de evaluacion ni model card detallada. Es util como ejemplo de flujo de fine-tuning ligero con Unsloth, pero no como artefacto listo para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (modelo base Kanana 1.5 8B) |
| Parametros totales | 8.000 millones en el modelo base; tamano exacto del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador LoRA; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Ingles (segun tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |
| Libreria | transformers, text-generation-inference, unsloth, trl |
| Tamano del repositorio | 0.1 GB |
| Modelo base | kakaocorp/kanana-1.5-8b-instruct-2505 |

## Arquitectura y entrenamiento

El adaptador se construye sobre kanana-1.5-8b-instruct-2505, un transformer decoder-only de aproximadamente 8.000 millones de parametros de la familia Kanana 1.5 de Kakao Corp. La model card no aporta detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de preentrenamiento del modelo base, por lo que estos datos quedan como no disponibles.

El fine-tuning se realizo con el framework Unsloth y la libreria TRL. La model card indica que el entrenamiento fue "2x faster" con Unsloth, lo que hace referencia al ahorro de memoria y tiempo de la implementacion optimizada de kernels de Unsloth frente a un fine-tuning LoRA estandar. No se especifican hiperparametros (rank del LoRA, alpha, learning rate), numero de pasos, tamano del dataset ni si se aplico RLHF o DPO adicional. El objetivo declarado por el nombre del repositorio es un ajuste de persona, es decir, adaptar el estilo y registro de las respuestas del modelo.

## Capacidades

- Generacion de texto en ingles heredada del modelo base instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (sujeta a la ventana de contexto del modelo base, no documentada).
- Ajuste de estilo y tono conversacional ("persona") mediante el adaptador LoRA.
- No consta soporte específico de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documentan capacidades multilingues distintas del ingles; los tags solo listan "en".
- No se documenta un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Experimentacion con fine-tuning LoRA en local: permite reproducir y extender el flujo Unsloth + TRL sobre un 8B, con un adaptador de 0.1 GB y sin necesidad de reentrenar los pesos completos.
- Chatbots con tono de marca o personaje uniforme: si se valida la calidad del adaptador, sirve para asistentes conversacionales que mantengan un registro constante en ingles.
- Prototipado de asistentes tematicos: campanas o demos en las que el modelo debe hablar con una voz fija; el adaptador se fusiona sobre el base y se sirve con TGI o transformers.
- Investigacion en evaluation de LoRA para personalizacion: el repositorio actua como ejemplo de adaptador pequeno que se puede comparar contra el modelo base para medir efectos de estilo.
- Base para pasos adicionales de RLHF/DPO: al estar en safetensors y con licencia Apache 2.0, se puede partir de este adaptador para seguir entrenando.
- Integracion en pipelines de evaluacion estandar: compatible con text-generation-inference y transformers, lo que permite montarlo en un servidor de inferencia junto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base de 8.000 millones de parametros: orientativo 16-18 GB en bf16 (reparto de pesos y cache KV), aproximadamente 8-10 GB en cuantizaciones de 4 bits. El adaptador LoRA anade un margen marginal (0.1 GB de repositorio).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin compresion y batching amplio; RTX 4090 (24 GB) o A6000 para bf16 con secuencias moderadas y 4 bits con margen.
- GPU consumer: cabe en RTX 4090 (24 GB) en 4-8 bits; en RTX 3090 (24 GB) de forma equivalente; en GPUs de 12-16 GB solo con cuantizacion 4 bits y contextos cortos.
- Despliegue: transformadores con PEFT/LoRA, text-generation-inference, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF, y vLLM para modelos fusionados en safetensors. No se documentan adaptadores pre-cuantizados GGUF para el LoRA.
- Latencia y throughput: no disponibles; no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bachesque/kanana-1.5-8b-instruct-2505-Persona-LORA | 8B (base) + LoRA | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| kakaocorp/kanana-1.5-8b-instruct-2505 (base) | 8B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA de persona sobre 8B | 8B (base) + LoRA | Depende del base | No disponible | Variable | Hugging Face |

El modelo comparable más directo es el base kakaocorp/kanana-1.5-8b-instruct-2505, del que este repositorio es un derivado. La comparativa frente a otros adaptadores de persona de 8B no se puede construir con datos: no hay benchmarks ni documentacion de calidad en la informacion disponible.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay datos de benchmarks que respalden el efecto del adaptador ni su calidad frente al modelo base.
- Repositorio de autor individual: 0 descargas y 0 likes, sin model card tecnica, lo que implica riesgo de adaptador sin validar.
- Entrenado solo en ingles segun los tags; no hay evidencia de calidad en castellano ni en otros idiomas.
- El adaptador no cambia la arquitectura: cualquier limitacion del modelo base (sesgos, alucinacion, contexto) se hereda tal cual.
- No se especifican hiperparametros ni dataset, por lo que el ajuste de persona puede sobreajustar el estilo a costa de capacidad instruct.
- Licencia Apache 2.0 sin restricciones documentadas de uso comercial, pero recomendable revisar la licencia y condiciones del modelo base Kanana antes de desplegar.
- En produccion, requiere fusionar el LoRA con el base (PEFT merge) o servir ambos; no existe una version GGUF del adaptador en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bachesque/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
