# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP

## Resumen

Qwen3.8-27B-Abliterated-MTP es un derivado comunitario no oficial de Qwen/Qwen3.8-27B, publicado por GCSA-AiLab bajo licencia Apache-2.0. Se trata de un modelo denso multimodal de 27.000 millones de parametros que acepta texto, imagenes y video como entrada y produce texto, codigo o peticiones de llamada a herramientas. La variante "Abliterated" aplica una modificacion experimental del comportamiento de rechazo (abliteracion de direcciones de negativa) y anade soporte opcional de multi-token prediction (MTP) para decodificacion especulativa.

El modelo hereda la arquitectura de Qwen3.5, con 64 capas organizadas en grupos de tres capas Gated DeltaNet mas una capa de atencion con compuerta, lo que reduce el coste de atencion en contextos largos. La ventana de contexto nativa es de 262.144 tokens, ampliable a 1.000.000 mediante YaRN. El repositorio distribuye pesos en cinco formatos de cuantizacion (BF16, INT8, INT4, FP8 y FP4) con un tamano total de 139,1 GB.

Su relevancia practica radica en que permite desplegar un modelo multimodal de 27B en hardware muy diverso gracias a las variantes cuantizadas, y en que el MTP habilita decodificacion especulativa para aumentar el throughput. Al ser un derivado no oficial, cualquier uso en produccion exige validar tanto la calidad como los mecanismos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido con 64 capas; grupos de 3 capas Gated DeltaNet + 1 capa de atencion con compuerta; soporta multi-token prediction (MTP) |
| Parametros totales | 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | BF16, INT8, INT4, FP8, FP4 (formato compressed-tensors) |
| Idiomas soportados | Multilingue (sin lista detallada en la informacion disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modalidad de entrada | Texto, imagen y video |
| Modalidad de salida | Texto, codigo y peticiones de tool calling |
| Tamano del repositorio | 139,1 GB |
| Libreria | transformers; compatible con vLLM |
| Modelo base | Qwen/Qwen3.8-27B |

## Arquitectura y entrenamiento

La arquitectura es densa y multimodal, con 64 capas dispuestas en grupos que combinan tres capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) con una capa de atencion con compuerta. Este patron reduce el coste computacional de la atencion en secuencias largas respecto a un transformer de atencion completa, a la vez que mantiene la capacidad expresiva de la atencion tradicional en una de cada cuatro capas. El modelo incorpora multi-token prediction (MTP), un mecanismo de entrenamiento auxiliar que permite predecir varios tokens futuros y que, en inferencia, habilita decodificacion especulativa para reducir la latencia por token.

El modelo base Qwen3.8-27B fue entrenado por Qwen con soporte nativo de comprension de imagen y video, ademas de texto y codigo. El autor del derivado, GCSA-AiLab, aplica una abliteracion del comportamiento de rechazo y publica variantes cuantizadas con compressed-tensors. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni del detalle de si hubo RLHF, DPO u otros metodos de alineamiento en el modelo base. Tampoco se documenta la metodologia exacta de abliteracion ni el procedimiento de entrenamiento de la cabeza MTP.

## Capacidades

- Generacion de texto multilingue y razonamiento con esfuerzo de razonamiento ajustable por peticion.
- Comprension de imagenes: lectura de diagramas tecnicos, documentos y graficos.
- Comprension de video: respuestas a preguntas basadas en contenido de video.
- Generacion de codigo y escritura de programas.
- Tool calling y function calling, con emision de peticiones de herramientas.
- Razonamiento multi-paso y planificacion de tareas, con capacidad de revisar los siguientes pasos a partir de los resultados devueltos por herramientas.
- Decodificacion especulativa mediante multi-token prediction (MTP) para acelerar la generacion.
- Contexto largo de hasta 262.144 tokens nativos, ampliable a 1.000.000 con YaRN.
- Variantes cuantizadas para despliegue en distintos niveles de memoria (BF16, INT8, INT4, FP8, FP4).
- Comportamiento de rechazo modificado experimentalmente (abliteracion), que puede alterar las salvaguardas.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (262.144 tokens nativos) y consultar sistemas internos mediante tool calling, lo que le permite resolver incidencias que requieren varias consultas encadenadas.
- Analisis de documentacion tecnica: con entrada de imagen, puede leer diagramas de arquitectura, planos o capturas de pantalla y responder preguntas sobre ellos, lo que resulta util en soporte de ingenieria y revision de documentacion.
- Procesamiento de video para extraccion de informacion: puede responder preguntas sobre contenido de video, aplicable a revision de material grabado, control de calidad visual o generacion de resumenes de clips.
- Generacion de codigo en produccion: gracias al soporte de tool calling y a la planificacion multi-paso, puede integrarse en pipelines de CI/CD para generar parches, escribir pruebas o invocar herramientas de analisis estatico.
- Asistentes agenticos: su capacidad de planificar y revisar pasos a partir de resultados de herramientas lo hace adecuado para agentes que ejecutan tareas multi-paso en entornos controlados.
- Despliegue en hardware limitado: las variantes INT8, INT4, FP8 y FP4 permiten servir el modelo en GPUs con menos memoria que las necesarias para BF16, manteniendo el soporte multimodal.
- Aceleracion de inferencia con MTP: en servicios con alta carga, la decodificacion especulativa mediante MTP puede reducir la latencia por token y aumentar el throughput.
- Analisis de documentos con contexto extenso: la ventana ampliable a 1.000.000 tokens con YaRN permite procesar libros tecnicos, expedientes o codebases completos en una sola peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos (27B x 2 bytes), mas overhead de KV cache y activaciones; en la practica se recomienda 1 GPU de 80 GB o reparto en varias GPUs.
- VRAM estimada en INT8: aproximadamente 27 GB para pesos; cabe en una GPU de 40-48 GB con margen para contexto.
- VRAM estimada en INT4/FP4: aproximadamente 14-16 GB para pesos; puede caber en GPUs de consumo de 24 GB (por ejemplo, RTX 4090) con contexto moderado.
- VRAM estimada en FP8: aproximadamente 27 GB para pesos; adecuado para GPUs Hopper (H100) con soporte nativo de FP8.
- GPUs recomendadas: A100 80 GB, H100 80 GB para BF16 y contexto largo; L40S o A6000 para cuantizaciones intermedias; RTX 4090 para INT4/FP4 con contexto reducido.
- Opciones de despliegue: vLLM (etiqueta explicita en el repositorio), transformers; no se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el uso de MTP (decodificacion especulativa) esta orientado a mejorar el throughput, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP (este) | 27B denso | 262.144 (1.000.000 con YaRN) | Texto, imagen, video | Apache-2.0 | Hugging Face (GCSA-AiLab) |
| Qwen/Qwen3.8-27B (modelo base) | 27B denso | 262.144 (1.000.000 con YaRN) | Texto, imagen, video | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3.5 (generacion anterior) | no disponible | no disponible | Texto, imagen, video | no disponible | Hugging Face (Qwen) |

El modelo base oficial es la referencia mas directa: comparte arquitectura, contexto y licencia, pero conserva el comportamiento de rechazo original y no incluye la modificacion experimental de abliteracion. No se dispone de datos de benchmarks que permitan comparar el rendimiento de este derivado frente al modelo base ni frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteracion del comportamiento de rechazo puede alterar o debilitar las salvaguardas del modelo; es necesario validar salidas y medidas de seguridad antes de usarlo en produccion.
- Es un derivado comunitario no oficial: no cuenta con el respaldo de Qwen y puede presentar diferencias de calidad o comportamiento respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de razonamiento multi-paso y en comprension de imagenes o video.
- La ventana de 1.000.000 tokens requiere activar YaRN y depende de la memoria disponible en el runtime; el contexto util real puede ser menor.
- No se detalla la lista de idiomas soportados ni su nivel de calidad por idioma.
- El soporte de cuantizaciones (INT4, FP4, FP8) puede introducir perdidas de precision no cuantificadas en la documentacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse los terminos del modelo base y las leyes aplicables.
- El tamano del repositorio (139,1 GB) implica requisitos de almacenamiento y descarga considerables si se quieren todas las variantes.
- No se documenta el metodo de entrenamiento ni la composicion del dataset, lo que dificulta evaluar sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Guia en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/en.md
- Guia en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/zh-CN.md
- Guia en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/zh-TW.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/pt.md
- Detalles tecnicos (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/technical-en.md
- Detalles tecnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/blob/main/docs/technical-zh-CN.md
- Carpeta de pesos BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/tree/main/BF16
- Carpeta de pesos INT8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/tree/main/INT8
- Carpeta de pesos INT4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/tree/main/INT4
- Carpeta de pesos FP8: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/tree/main/FP8
- Carpeta de pesos FP4: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP/tree/main/FP4
