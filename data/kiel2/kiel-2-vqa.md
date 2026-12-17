# kiel2/Kiel-2-VQA

## Resumen

Kiel-2-VQA es un modelo multimodal de vision-lenguaje desarrollado por KielTech, obtenido mediante ajuste fino del modelo Qwen2.5-VL de 7B de parametros en su variante instruct. Esta disenado especificamente para tareas de Visual Question Answering (VQA), analisis de documentos y graficos, extraccion OCR densa y localizacion visual de precision. Forma parte de la suite Kiel AI y actua como motor central para comprension de imagenes y flujos de chat multimodal.

El modelo emplea la arquitectura Qwen2.5-VL (transformer multimodal con encoder visual y decoder de lenguaje) y se distribuye en formato cuantizado de 4 bits (BNB NF4) optimizado para inferencia de alto rendimiento y bajo consumo de memoria. Su licencia Apache 2.0 y su compatibilidad con el ecosistema transformers y text-generation-inference lo hacen adecuado para despliegues en produccion.

Con 866 descargas y un tamano de repositorio de 84,8 GB, Kiel-2-VQA se posiciona como una alternativa especializada en comprension visual frente a modelos generalistas de la misma familia. Su enfoque en VQA, parsing de documentos y OCR de alta precision lo diferencia de otros derivados de Qwen2.5-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal causal, `Qwen2_5_VLForConditionalGeneration`) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el modelo base es de 7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit BNB NF4 (optimizada); se distribuyen pesos en safetensors y GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Kiel-2-VQA se construye sobre `Qwen2_5_VLForConditionalGeneration`, la arquitectura multimodal de Qwen2.5-VL que combina un encoder visual con un decoder de lenguaje causal. El modelo parte de la variante `unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit`, ya cuantizada en 4 bits mediante BNB NF4, lo que reduce el uso de memoria y facilita la inferencia de alto rendimiento.

No se han publicado en la informacion disponible detalles sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. El modelo se presenta como un ajuste fino especializado en VQA, parsing de documentos, OCR y localizacion espacial, pero no se documentan las innovaciones tecnicas especificas del proceso de entrenamiento.

## Capacidades

- Generacion de texto multimodal a partir de imagenes y consultas en lenguaje natural.
- Visual Question Answering (VQA) y razonamiento visual sobre fotografias, diagramas, interfaces de usuario e ilustraciones.
- Parsing de documentos, tablas y graficos: comprension de layout para extraccion de datos estructurados de facturas, recibos, graficos y documentos tecnicos.
- OCR de alta precision: reconocimiento de texto en multiples fuentes, orientaciones y escalas.
- Localizacion espacial: identificacion precisa de coordenadas de objetos y elementos visuales dentro de imagenes.
- Conversacion multimodal multi-turno mediante plantilla de chat compatible con transformers.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede analizar capturas de pantalla, fotos de productos o documentos enviados por el usuario y responder consultas en conversaciones multi-turno, aprovechando su capacidad de comprension visual y generacion de texto.
- Extraccion de datos de facturas y recibos: el modelo puede procesar documentos escaneados, identificar campos clave (importes, fechas, emisores) mediante OCR y parsing de layout, y devolver datos estructurados para integrarlos en sistemas de contabilidad o ERP.
- Analisis de graficos y dashboards: permite interpretar graficos de barras, lineas o sectores en informes y responder preguntas sobre tendencias, valores maximos o comparativas, util para automatizar informes ejecutivos.
- Digitalizacion de documentos tecnicos: extraccion de texto y estructura de manuales, planos o fichas tecnicas con OCR robusto frente a distintas fuentes y orientaciones, facilitando la indexacion y busqueda posterior.
- Automatizacion de QA visual en comercio electronico: verificacion automatica de que las imagenes de producto cumplen requisitos (etiquetado, colores, elementos visibles) mediante localizacion espacial y respuesta a preguntas concretas.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes enviadas por usuarios para detectar contenido inapropiado o verificar cumplimiento de politicas, con respuestas textuales que justifican la decision.
- Asistencia en accesibilidad: generacion de descripciones detalladas de imagenes para personas con discapacidad visual, aprovechando la capacidad de VQA y descripcion de escenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se distribuye en cuantizacion 4-bit BNB NF4 sobre una base de 7B, lo que tipicamente requiere del orden de 6-8 GB de VRAM para los pesos, mas memoria adicional para el encoder visual y el contexto. No se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano y cuantizacion, es plausible su ejecucion en GPU consumer de gama alta (por ejemplo, RTX 4090) y en GPU de datacenter (A100, H100), pero no se confirma.
- Cabe en GPU consumer: no confirmado; la cuantizacion 4-bit sugiere que si es viable en GPUs con 8 GB o mas de VRAM, aunque no se documenta.
- Opciones de despliegue: transformers con bitsandbytes, text-generation-inference, endpoints compatibles; se distribuyen pesos GGUF, lo que habilita su uso con llama.cpp y Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kiel-2-VQA | No disponible (base 7B) | No disponible | Apache 2.0 | Hugging Face (kiel2/Kiel-2-VQA) |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit | 7B | No disponible | Apache 2.0 | Hugging Face (unsloth) |

Kiel-2-VQA es un ajuste fino de Qwen2.5-VL-7B-Instruct, por lo que comparte arquitectura, tamano base y licencia con el modelo original. Su diferenciacion reside en la especializacion en VQA, parsing de documentos, OCR y localizacion espacial, aunque no se aportan benchmarks que cuantifiquen la mejora frente al modelo base. No se dispone de datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen2.5-VL, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alulcinacion: como todo modelo generativo multimodal, puede producir descripciones o respuestas inexactas sobre imagenes, especialmente en OCR de baja calidad o documentos complejos.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar las condiciones del modelo base Qwen2.5-VL.
- Caveats para produccion: el modelo se distribuye en cuantizacion 4-bit, lo que puede implicar una ligera perdida de precision frente al modelo en precision completa; no se han publicado evaluaciones que cuantifiquen este efecto. El tamano del repositorio (84,8 GB) sugiere la presencia de multiples formatos de pesos, lo que debe tenerse en cuenta al desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-VQA
- Modelo base: https://huggingface.co/unsloth/qwen2.5-vl-7b-instruct-unsloth-bnb-4bit
