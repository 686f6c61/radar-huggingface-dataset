# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. Se trata de un derivado de la familia LFM3 (Liquid Foundation Models, tercera generacion) orientado a vision-lenguaje y disenado para ejecucion en dispositivos edge, con un proceso de "abliteration" (etiqueta `abliterix`) que modifica el comportamiento de rechazo del modelo original.

El modelo resuelve la necesidad de ejecutar inferencia multimodal (image-text-to-text) en hardware Apple Silicon con un consumo de memoria reducido (el repositorio pesa aproximadamente 1,276 GiB en pesos de 4 bits). Es relevante para desarrolladores que trabajan con modelos de vision-lenguaje pequenos en local, especialmente en entornos macOS, donde MLX ofrece un rendimiento nativo sobre GPUs integradas y memoria unificada.

El modelo base es LiquidAI/LFM3-VL-2B, con aproximadamente 2.000 millones de parametros segun la nomenclatura, aunque el recuento exacto de parametros no esta verificado en la informacion disponible. Soporta ingles y chino, y se distribuye bajo la licencia LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-VL, familia Liquid Foundation Models; tipo exacto no especificado) |
| Parametros totales | no disponible (el nombre indica 2B, recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-VL-2B ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card indica que se trata de un modelo de la familia LFM3 con capacidades de vision-lenguaje (`lfm3_vl`), orientado a edge y con soporte de procesamiento de imagenes.

La unica innovacion tecnica documentada en esta ficha es el proceso de cuantizacion a 4 bits para MLX y la modificacion del comportamiento de rechazo mediante "abliteration" (etiqueta `abliterix`), que altera las respuestas del modelo ante solicitudes que el modelo original rechazaria. La model card advierte explicitamente que estos cambios pueden debilitar las salvaguardas y recomienda revisar la calidad y seguridad de las salidas. Se requiere MLX-VLM con soporte para LFM3-VL y conservar el procesador de imagenes para la inferencia.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (entrada de imagenes y texto, salida de texto).
- Conversacion multi-turno (`conversational`).
- Procesamiento de imagenes mediante procesador de imagenes incluido en el repositorio.
- Soporte multilingue limitado a ingles y chino.
- Ejecucion optimizada para edge en Apple Silicon mediante MLX.
- Comportamiento de rechazo modificado (abliterated), lo que amplia el rango de respuestas generadas.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni otras capacidades especiales en la informacion disponible.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede recibir una imagen y generar texto descriptivo o responder preguntas sobre su contenido, ejecutandose integramente en un Mac con Apple Silicon gracias a la cuantizacion MLX de 4 bits.
- Asistente visual para accesibilidad: integrado en una aplicacion macOS que lea imagenes o capturas de pantalla y genere descripciones en ingles o chino para usuarios con discapacidad visual, sin enviar datos a la nube.
- Clasificacion y extraccion de informacion de documentos escaneados: procesamiento de facturas, formularios o capturas que requieran extraer texto o datos estructurados en un pipeline local de bajo coste.
- Prototipado de aplicaciones de vision-lenguaje en edge: desarrolladores que necesiten validar flujos image-text-to-text en macOS antes de desplegar en produccion con un modelo mayor.
- Moderacion o analisis de contenido sin restricciones de rechazo: casos donde el comportamiento abliterated permite analizar contenido sensible (por ejemplo, investigacion sobre discurso toxico) sin que el modelo se niegue a procesarlo, siempre con revision humana.
- Educacion y demostraciones offline: ejecucion de un asistente multimodal en aulas o entornos sin conectividad, aprovechando el reducido tamano del modelo (1,276 GiB en disco) y la memoria unificada de Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion original cubre el checkpoint BF16 de origen, no esta version cuantizada a 4 bits, por lo que no hay datos de rendimiento especificos para la variante MLX.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 1,276 GiB en disco en pesos de 4 bits, y la memoria en tiempo de ejecucion es adicional y no esta documentada.
- GPU recomendadas: no disponible; el modelo esta disenado para Apple Silicon mediante MLX (GPUs integradas de la serie M de Apple).
- Compatibilidad con GPU consumer: orientado a hardware Apple Silicon con memoria unificada; no se documenta compatibilidad con GPUs NVIDIA consumer.
- Opciones de despliegue: MLX-VLM con soporte para LFM3-VL (requerido); la model card menciona que un backend como oMLX puede o no ejecutar el modelo y no lo garantiza. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX-4bit | no disponible (nombre indica 2B) | no disponible | LFM Open License v1.0 | MLX 4 bits (safetensors) | Derivado abliterated del base, solo Apple Silicon |
| LiquidAI/LFM3-VL-2B (base) | no disponible (nombre indica 2B) | no disponible | LFM Open License v1.0 | BF16 (original) | Modelo original sin abliteration ni cuantizacion MLX |
| GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX (BF16) | no disponible (nombre indica 2B) | no disponible | LFM Open License v1.0 | MLX (sin cuantizar) | Misma variante sin cuantizar, referenciada en la model card |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo (abliteration) puede debilitar las salvaguardas del modelo original; la model card advierte de revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones publicadas para esta variante cuantizada.
- Soporte idiomatico limitado a ingles y chino; no se documenta rendimiento en castellano.
- La cuantizacion a 4 bits puede degradar la calidad respecto al checkpoint BF16 original, que es el unico evaluado segun la model card.
- Requiere MLX-VLM con soporte LFM3-VL y conservar el procesador de imagenes; no se garantiza la ejecucion en backends alternativos como oMLX.
- Restricciones de licencia: LFM Open License v1.0 (licencia "other" en Hugging Face); es necesario revisar los terminos para uso comercial y conservar avisos de licencia, copyright y atribucion al redistribuir.
- El modelo no debe usarse para causar dano ni infringir la ley, segun la propia model card.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines agenticos complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Guia original (variante MLX sin cuantizar): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/tree/4e9ff24fec22dcd884882448d968a234c673edb6
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
