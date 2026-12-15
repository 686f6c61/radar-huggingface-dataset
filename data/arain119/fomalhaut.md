# Arain119/Fomalhaut

## Resumen

Fomalhaut es un modelo multimodal de generacion de texto a partir de imagen y texto, publicado por el usuario Arain119 bajo licencia MIT. Se trata de un fine-tuning sobre la arquitectura `Gemma3ForConditionalGeneration`, con 34 capas, tamano oculto de 2560 y un codificador visual SigLIP, lo que lo situa en la gama de modelos pequenos de la familia Gemma 3 (aproximadamente 4B parametros, aunque el dato exacto no se indica en la informacion disponible).

El modelo se distribuye en dos formatos: pesos Safetensors para su uso con la libreria `transformers` y archivos GGUF (fp16, q8_0 y q4_K_M) para inferencia optimizada en CPU o GPU mediante llama.cpp y derivados. El repositorio ocupa 8,6 GB en total, lo que es coherente con un modelo multimodal de ese orden de magnitud en precision bf16.

Su relevancia radica en que ofrece una alternativa ligera y de licencia permisiva (MIT) para tareas de vision-lenguaje, con soporte de cuantizacion para despliegue en hardware de consumo. No obstante, la informacion publicada es muy escasa: no hay model card detallada, no se documentan datos de entrenamiento ni benchmarks, y el modelo no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma3ForConditionalGeneration (transformer multimodal con codificador visual SigLIP) |
| Parametros totales | no disponible (34 capas, hidden size 2560; estimado en el orden de 4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), fp16, q8_0, q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

Fomalhaut se construye sobre `Gemma3ForConditionalGeneration`, la clase de `transformers` empleada para los modelos multimodales de la familia Gemma 3. La arquitectura combina un transformer de 34 capas con tamano oculto de 2560 y un codificador visual SigLIP que procesa las imagenes de entrada antes de fusionarlas con la secuencia de tokens de texto. El modelo se publica en precision bf16 en el formato Safetensors.

No se dispone de informacion sobre el proceso de entrenamiento: no se documenta el numero de tokens utilizados, la composicion del dataset, si se aplicaron tecnicas de alineacion como RLHF o DPO, ni si se realizo un ajuste fino especifico sobre el modelo base Gemma 3. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento, etc.). La etiqueta `gemma3` y el nombre de la arquitectura son los unicos indicios sobre el origen del modelo.

## Capacidades

- Generacion de texto condicionada por imagenes (pipeline `image-text-to-text`).
- Generacion de texto puro, segun las tareas declaradas (`multimodal-generation`, `text-generation`).
- Comprension de imagen y texto combinados mediante el codificador visual SigLIP.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de cuantizacion GGUF en fp16, q8_0 y q4_K_M para despliegue ligero.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Descripcion automatica de imagenes: el modelo puede generar texto descriptivo a partir de una imagen gracias a su pipeline `image-text-to-text`, util para catalogacion de contenido o accesibilidad.
- Extraccion de informacion de documentos escaneados: al combinar vision y texto, puede procesar capturas o fotos de documentos para extraer campos concretos en flujos de digitalizacion.
- Asistente visual en aplicaciones moviles o de escritorio: las variantes GGUF q4_K_M y q8_0 permiten ejecutar el modelo en equipos con recursos limitados, integrandolo en herramientas locales de analisis de imagenes.
- Clasificacion y etiquetado de imagenes con justificacion textual: el modelo puede generar una etiqueta acompanada de una breve explicacion, lo que facilita la revision humana en pipelines de moderacion de contenido.
- Prototipado rapido de aplicaciones multimodales: al estar disponible en `transformers` con `AutoModelForImageTextToText`, se integra en cuadernos y scripts de investigacion con pocas lineas de codigo.
- Generacion de preguntas y respuestas sobre imagenes en entornos educativos: el modelo puede responder consultas sobre el contenido de una imagen, adecuado para materiales didacticos interactivos.
- Evaluacion comparativa de fine-tunings de Gemma 3: al compartir arquitectura con la familia Gemma 3, sirve como punto de referencia en experimentos de ajuste fino multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de este orden (hidden size 2560, 34 capas) en bf16 requiere aproximadamente 8-10 GB de VRAM; en GGUF q4_K_M puede reducirse a unos 3-4 GB, y en q8_0 a unos 5-6 GB. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en bf16, y en GPUs con 6-8 GB en cuantizacion q4_K_M.
- Cabe en GPU de consumo: probablemente si en cuantizacion q4_K_M y q8_0; no confirmado por el autor.
- Opciones de despliegue: `transformers` (Safetensors), llama.cpp / Ollama / LM Studio u otros motores compatibles con GGUF, y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Fomalhaut | no disponible (arquitectura Gemma 3, hidden 2560) | no disponible | MIT | Safetensors, GGUF | Fine-tuning multimodal de Gemma 3; sin benchmarks publicados |
| Gemma 3 (familia base de Google) | 1B, 4B, 12B, 27B segun variante | hasta 128K en variantes de Google (no confirmado para este fine-tuning) | Gemma Terms of Use | Safetensors, GGUF | Modelo base sobre el que se construye Fomalhaut; documentacion y benchmarks publicos |
| Qwen2.5-VL (variantes 3B/7B) | 3B / 7B | hasta 128K en algunas variantes | Apache 2.0 / Qwen | Safetensors, GGUF | Alternativa multimodal ligera con benchmarks publicados |
| Llama 3.2 Vision (11B) | 11B | 128K | Llama Community License | Safetensors | Alternativa multimodal de mayor tamano |

La comparativa es orientativa: no se dispone de datos de rendimiento de Fomalhaut que permitan una comparacion cuantitativa con estos modelos.

## Limitaciones y advertencias

- Ausencia total de benchmarks y evaluaciones: no hay evidencia publicada del rendimiento del modelo en tareas estandar.
- Model card minima: no se documentan datos de entrenamiento, composicion del dataset ni proceso de ajuste, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinacion: inherente a los modelos generativos; al no haber evaluaciones, no puede acotarse su magnitud.
- Idiomas soportados no declarados: no puede asumirse un buen rendimiento multilingue.
- Longitud de contexto no especificada: no se recomienda su uso en tareas que requieran ventanas largas sin verificacion previa.
- Licencia MIT: permisiva para uso comercial, pero el modelo deriva de Gemma 3, cuyos terminos de uso podrian aplicar al modelo base; conviene revisar las condiciones de la familia Gemma antes de un despliegue comercial.
- Repositorio sin descargas ni valoraciones: no hay validacion comunitaria de la calidad de los pesos.
- Fecha de creacion futura en los metadatos (2026-12-15): posible inconsistencia en los datos del repositorio que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/Arain119/Fomalhaut
- GitHub (codigo y pipeline de datos): https://github.com/Arain119/Fomalhaut
- ModelScope: https://www.modelscope.cn/models/Arain119/Fomalhaut
