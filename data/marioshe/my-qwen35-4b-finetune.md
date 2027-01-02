# marioshe/my-qwen35-4b-finetune

## Resumen
`marioshe/my-qwen35-4b-finetune` es un ajuste fino (fine-tune) comunitario del modelo Qwen3.5-4B, publicado por el usuario marioshe el 1 de enero de 2027. Se apoya en el checkpoint cuantizado GGUF de Unsloth (`unsloth/Qwen3.5-4B-GGUF`) como modelo base y se ha entrenado con Unsloth y TRL, segun indica la propia model card. El repositorio contiene pesos en formato safetensors con una arquitectura declarada `qwen3_5_text` y un tamano total de 2,4 GB.

El interes inmediato de esta ficha es acotado: se trata de un experimento personal con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada, sin datos de entrenamiento publicados y sin benchmarks. Sirve como ejemplo de pipeline de fine-tuning ligero sobre un modelo de 4 mil millones de parametros orientado a generacion de texto conversacional en ingles. Para evaluaciones de produccion conviene remitirse al modelo base del que deriva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (`qwen3_5_text`, segun la libreria de transformers) |
| Parametros totales | aproximadamente 4 mil millones (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el repositorio publica pesos safetensors; el modelo base esta en GGUF, pero no se detallan cuantizaciones concretas (Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 2,4 GB); el base_model asociado esta en GGUF |
| Pipeline | text-generation |
| Libreria | transformers |
| Etiquetas destacadas | `qwen3_5_text`, `text-generation-inference`, `unsloth`, `conversational`, `endpoints_compatible` |
| Region | us |

## Arquitectura y entrenamiento
La arquitectura es la del modelo base Qwen3.5-4B en su variante de texto (`qwen3_5_text`), es decir, un transformer denso de aproximadamente 4 mil millones de parametros. No se especifican en la informacion disponible el mecanismo de atencion concreto, la longitud de contexto nativa, ni si el modelo base emplea tecnicas como decodificacion especulativa o atencion lineal.

El ajuste fino se ha realizado con Unsloth y la libreria TRL de Hugging Face, segun la model card, lo que sugiere un entrenamiento tipo LoRA/QLoRA eficiente en memoria. No se publican detalles sobre el dataset, el numero de tokens de entrenamiento, la composicion de los datos, ni si se aplico RLHF, DPO o alguna fase de alineacion posterior. Tampoco se indica el numero de pasos, el learning rate ni el hardware usado.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles (pipeline `text-generation`, tag `conversational`).
- Hereda las capacidades del modelo base Qwen3.5-4B, aunque no se documentan explicitamente en la informacion proporcionada.
- Compatible con `text-generation-inference` y con despliegue via endpoints compatibles segun los tags del repositorio.
- No se confirma soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Prototipado rapido de chatbots en ingles: el modelo se puede cargar con `transformers` y exponer mediante TGI para experimentar con respuestas conversacionales antes de decidir una arquitectura definitiva.
- Fine-tuning iterativo sobre tareas concretas: sirve como punto de partida reproducible con Unsloth/TRL para quienes quieran entrenar variantes de Qwen3.5-4B en un unico GPU consumer.
- Pruebas academicas de ajuste fino con LoRA: investigacion sobre hiperparametros, tamanos de dataset y curvas de aprendizaje en modelos de 4B.
- Entornos de desarrollo con recursos limitados: al ocupar 2,4 GB en safetensors, encaja en GPUs de gama media y permite ejecutar inferencias locales en portatiles con GPU.
- Generacion de texto auxiliar en pipelines internos (resumenes cortos, reescritura) cuando la tarea no requiera idiomas distintos del ingles.
- Evaluacion comparativa de cuantizaciones: el base_model GGUF permite contrastar el comportamiento del fine-tune frente a variantes cuantizadas del modelo original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: en safetensors a 16 bits, el modelo de 4B ocupa aproximadamente 8 GB de VRAM en inferencia; en cuantizacion de 4 bits (usando el base_model GGUF como punto de partida) se reduce a unos 2,5-3 GB.
- GPUs recomendadas: A100, H100 o L40S para despliegue en produccion con batching; RTX 3090, 4090 o RTX A6000 para inferencia de baja latencia en un unico dispositivo.
- Compatibilidad con GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070 o superiores en cuantizacion de 4 bits.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI), vLLM, llama.cpp/Ollama si se exporta a GGUF.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idioma | Disponibilidad |
|---|---|---|---|---|---|
| marioshe/my-qwen35-4b-finetune | ~4B | no disponible | no disponible | ingles | Hugging Face (repo comunitario, 0 descargas) |
| unsloth/Qwen3.5-4B-GGUF (modelo base) | ~4B | no disponible en la informacion | no disponible en la informacion | ingles | Hugging Face |
| Mistral 7B Instruct | 7B | 8K (segun version) | Apache 2.0 | ingles y otros | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | multilingue | Hugging Face |

El fine-tune de marioshe no aporta datos publicados que permitan comparar su rendimiento frente a estos modelos. La comparativa relevante es con su propio modelo base, del que hereda arquitectura y capacidades sin documentacion adicional del ajuste.

## Limitaciones y advertencias
- No hay licencia declarada en el repositorio; el uso comercial entra en zona legal incierta y conviene consultar primero la licencia del modelo base Qwen3.5-4B.
- Entrenado y etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Sin informacion sobre el dataset de ajuste, por lo que no se puede evaluar riesgo de sobreajuste, sesgos ni contaminacion.
- Riesgo de alucinacion: como cualquier modelo de 4B sin alineacion documentada, no se garantiza veracidad factual.
- La model card no documenta limitaciones, uso previsto ni consideraciones eticas; se recomienda no desplegar en produccion sin evaluacion previa.
- El repositorio tiene 0 descargas y 0 likes, y esta creado el mismo dia de la consulta; no existe validacion externa.
- El autor no indica si el fine-tune se aplico sobre pesos completos o mediante adaptadores LoRA/QLoRA; la arquitectura declarada puede diferir del base si el ajuste no ha finalizado correctamente.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/marioshe/my-qwen35-4b-finetune
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
