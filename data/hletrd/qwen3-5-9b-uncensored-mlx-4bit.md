# hletrd/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo base Qwen/Qwen3.5-9B, publicada por el usuario hletrd. La variante ha sido sometida a un proceso de tipo "abliterated/uncensored", es decir, se han eliminado o reducido los mecanismos de rechazo y alineacion de seguridad del modelo original, de modo que acepta practicamente cualquier instruccion sin filtros editoriales. Se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y exige aceptar las condiciones en Hugging Face.

El modelo esta etiquetado con la arquitectura `qwen3_5` y la libreria `mlx`, el framework de Apple para ejecucion de modelos en silicio de la compania (chips M1/M2/M3/M4). Por tanto, su proposito practico es la inferencia local en Mac y MacBook, no en GPUs NVIDIA o entornos de servidor tradicionales. El repositorio ocupa 5,2 GB, lo que es coherente con una cuantizacion de 4 bits de un modelo de la familia 9B, si bien el recuento de parametros no esta verificado por Hugging Face y no debe inferirse de ese tamano.

Su relevancia actual es acotada pero clara: cubre un nicho de desarrolladores que quieren un modelo conversacional de la familia Qwen 3.5, sin filtros editoriales y ejecutable en local en equipos Apple con memoria unificada moderada. El unico idioma declarado es el ingles (`en`), y la informacion publicada sobre entrenamiento, benchmarks y capacidades es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (tag `qwen3_5`), familia transformer; detalles internos no disponibles |
| Parametros totales | no disponible (el ID sugiere ~9B; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX); del modelo base no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 con acceso restringido (gated) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que el modelo deriva del checkpoint `Qwen/Qwen3.5-9B` mediante un finetune o proceso de modificacion etiquetado como `base_model:finetune` y como `abliterated`/`uncensored`, y que posteriormente se ha cuantizado a 4 bits con la libreria MLX. No se han publicado detalles sobre el procedimiento de abliteracion empleado, los datos usados en el ajuste, el numero de tokens de entrenamiento, ni si hubo RLHF, DPO u otras tecnicas de alineacion.

Tampoco se documentan innovaciones tecnicas propias de esta variante: el unico elemento diferencial verificable es la cuantizacion 4-bit optimizada para MLX, que permite ejecutar el modelo en memoria unificada de Apple con un consumo aproximado de 4 bits por parametro, frente a los 16 bits de un checkpoint en bfloat16. La etiqueta `quantized` y la tamano del repositorio (5,2 GB) son consistentes con ese esquema.

## Capacidades

- Generacion de texto conversacional y completado de prompts, segun el pipeline declarado (`text-generation`) y los tags `conversational` y `text-generation`.
- Respuestas sin filtros editoriales: la variante "uncensored/abliterated" reduce la probabilidad de rechazos ante contenido sensible, lo que puede resultar util para casos de investigacion.
- Capacidades del modelo base (razonamiento, codigo, matematicas): no documentadas para esta variante; no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilenguaje: limitado al ingles segun la tarjeta (`en`).
- Modo "thinking" o etiquetas think: no disponible en la informacion publicada.
- Vision, audio u otras modalidades: no disponible (el pipeline es solo de texto).
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo en un MacBook o Mac Studio con Apple Silicon usando MLX, aprovechando la cuantizacion 4-bit para reducir el consumo de memoria unificada frente a un checkpoint de 16 bits.
- Investigacion sobre alineacion y seguridad: utilizar la variante abliterada para estudiar como cambian las tasas de rechazo y el comportamiento del modelo cuando se eliminan los mecanismos de seguridad, en un entorno controlado.
- Prototipado de aplicaciones conversacionales en ingles: generar respuestas de chat en prototipos offline, sin depender de una API externa, para pruebas de interaccion usuario-modelo.
- Generacion de contenido creativo sin restricciones: entornos de escritura creativa o generacion de texto donde los filtros de un modelo alineado resultan un obstaculo, siempre en contextos en los que se asumen responsabilidades legales y eticas.
- Evaluacion comparativa de cuantizaciones: comparar la calidad de la cuantizacion 4-bit en MLX frente a otros formatos (por ejemplo GGUF) del mismo modelo base en tareas estandar de generacion.
- Apoyo a tareas de analisis de texto en ingles: resumen o reformulacion de documentos en local cuando no se quiere enviar contenido a servicios en la nube.
- Experimentos docentes y academicos: mostrar en aula o laboratorio el efecto de la abliteracion y de la cuantizacion en modelos de 9B sobre infraestructura de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad o toxicidad para esta variante, ni para el modelo base dentro de la informacion suministrada.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX; no se garantiza ejecucion nativa en CUDA.
- Memoria unificada: el repositorio ocupa 5,2 GB, por lo que se necesita un Mac con al menos 8 GB de memoria unificada para carga basica y 16 GB o mas para contexto amplio y margen de trabajo. No obstante, la VRAM concreta de inferencia no esta publicada y depende de la longitud de contexto elegida.
- GPU recomendadas: no disponible para CUDA (A100, H100, RTX 4090, etc.); el formato MLX esta disenado para la GPU integrada en Apple Silicon.
- Cabe en equipos consumer: si, en Mac con Apple Silicon; no aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: libreria `mlx` y `mlx-lm`; no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, y el formato safetensors-MLX no coincide con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-4bit | ~9B (no verificado) | no disponible | Apache 2.0, gated | MLX 4-bit, solo Apple Silicon |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible | Apache 2.0 | safetensors, gated segun tarjeta de hletrd |
| Otras cuantizaciones GGUF del Qwen3.5-9B | no disponible | no disponible | Apache 2.0 | no disponible |
| Otras variantes abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de contexto para el modelo base en la informacion suministrada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser una variante cuantizada a 4 bits y modificada mediante abliteracion, la calidad de las respuestas puede degradarse respecto al modelo base; no hay evaluaciones publicadas que lo confirmen o descarten.
- Sin filtros de seguridad: la eliminacion de rechazos implica que el modelo puede generar contenido sensible o no deseado; el usuario es responsable de su uso.
- Sesgos: al no haber documentacion del procedimiento de abliteracion ni de los datos de ajuste, se desconocen los sesgos introducidos o amplificados.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta verificado.
- Contexto: la longitud de contexto no esta documentada, por lo que no se puede garantizar el manejo de conversaciones largas.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso esta restringido y requiere aceptar condiciones en Hugging Face; revisar las clausulas del modelo base Qwen/Qwen3.5-9B.
- Formato: la cuantizacion 4-bit MLX solo se ejecuta de forma nativa en Apple Silicon; la portabilidad a CUDA u otros backends no esta garantizada.
- Parametros no verificados: el recuento de parametros de la tarjeta no esta confirmado por Hugging Face; no derivar de el el tamano de inferencia.
- Produccion: no hay informacion sobre latencias, throughput ni evaluaciones de fiabilidad, por lo que no se recomienda su uso en produccion critica sin medidas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentacion de MLX: no disponible en la informacion proporcionada.
- Papers, blogs, demos o repos adicionales: no disponible en la informacion proporcionada.
