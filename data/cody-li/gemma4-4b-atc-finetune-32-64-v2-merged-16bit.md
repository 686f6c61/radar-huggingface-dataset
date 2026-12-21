# cody-li/gemma4-4b-atc-finetune-32-64-v2-merged-16bit

## Resumen

`cody-li/gemma4-4b-atc-finetune-32-64-v2-merged-16bit` es un ajuste fino (fine-tuning) del modelo multimodal `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, derivado a su vez de la familia Gemma 4 de Google en su variante E4B (4.000 millones de parametros efectivos). El autor lo publica bajo el identificador de usuario `cody-li`, aunque la model card atribuye el desarrollo a "xl-24". El pipeline declarado es `image-text-to-text`, lo que confirma que se trata de un modelo multimodal capaz de procesar imagenes y texto de entrada y generar texto.

El modelo se ha fusionado (merged) y exportado en precision de 16 bits, con un total de 7.996.156.490 parametros en los tensores publicados y un tamano de repositorio de 16,0 GB, coherente con un checkpoint en safetensors de ~8.000 millones de parametros en fp16/bf16. El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la propia model card, lo que sugiere un flujo de fine-tuning LoRA/QLoRA sobre la version cuantizada en 4 bits del modelo base.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo comunitario con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion detallada sobre los datos de entrenamiento. Resulta util como ejemplo de fine-tuning multimodal ligero sobre Gemma 4 y como referencia para quien quiera reproducir el flujo con Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text, familia Gemma 4); detalles internos no disponibles |
| Parametros totales | 7.996.156.490 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El checkpoint publicado esta en 16 bits; el modelo base de partida estaba cuantizado en 4 bits (bnb-4bit). No se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la pertenencia a la familia Gemma 4 y de su naturaleza multimodal (`image-text-to-text`). El modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` es una version cuantizada en 4 bits de Gemma 4 E4B instruct, preparada por Unsloth para fine-tuning con menor huella de memoria. El checkpoint aqui publicado es el resultado de fusionar los adaptadores del ajuste fino y exportar los pesos en 16 bits, lo que explica que el numero de parametros del repositorio (~8.000 millones) sea mayor que los "4B efectivos" que sugiere el nombre del modelo base.

Segun la model card, el entrenamiento se realizo con Unsloth y TRL, con una mejora declarada de "2x faster" respecto a un flujo estandar. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en esta fase. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El sufijo `atc-finetune-32-64-v2` del identificador sugiere una configuracion concreta de hiperparametros (posiblemente rango 32-64 de LoRA y una segunda version del ajuste), pero no hay documentacion que lo confirme.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo instruct base.
- Procesamiento de imagenes y texto combinados (pipeline `image-text-to-text`), lo que permite tareas de vision-lenguaje como descripcion de imagenes o respuesta a preguntas visuales.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo instruct de la familia Gemma 4, aunque no verificadas con benchmarks en esta ficha.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de razonamiento extendido (etiquetas think): no documentado en la model card.

## Casos de uso

- Prototipado de asistentes visuales en ingles: el pipeline `image-text-to-text` permite construir un asistente que reciba una imagen y una pregunta y devuelva una respuesta textual, util para demos internas o validacion de concepto.
- Generacion de descripciones de imagenes para catalogos: el modelo puede producir texto a partir de imagenes, aplicable a etiquetado automatico de productos o contenidos en un pipeline de datos.
- Respuesta a preguntas sobre documentos escaneados: combinando OCR previo con el modelo multimodal, se puede extraer informacion de facturas o formularios en ingles.
- Base para fine-tuning adicional: al estar publicado en 16 bits y con licencia Apache 2.0, sirve como punto de partida para nuevos ajustes con Unsloth o TRL sin partir del modelo original de Google.
- Evaluacion de tecnicas de fusion de adaptadores: el checkpoint es un ejemplo practico de merge de LoRA sobre un modelo cuantizado, util para comparar flujos de entrenamiento.
- Experimentacion academica con modelos multimodales de ~8.000 millones de parametros: permite estudiar el comportamiento de Gemma 4 E4B tras un ajuste especifico en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 16 GB solo para los pesos, mas memoria para el contexto y las activaciones; en la practica se recomienda al menos 24 GB para una ejecucion comoda.
- VRAM estimada con cuantizacion a 8 bits: en torno a 8-9 GB de pesos, manejable en GPUs de 16 GB.
- VRAM estimada con cuantizacion a 4 bits: en torno a 4-5 GB de pesos, posible en GPUs consumer de 8-12 GB.
- GPU recomendadas: A100 40/80 GB o H100 para produccion en 16 bits; RTX 4090 (24 GB) para inferencia en 16 bits con contexto moderado; RTX 3090/4080 (16-24 GB) en cuantizacion 8 bits; RTX 4070/3080 (10-12 GB) en 4 bits.
- Cabe en GPU consumer: si, en cuantizacion 4 u 8 bits; en 16 bits requiere al menos una RTX 4090 o similar.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama si se generan versiones GGUF, y Unsloth para nuevos ajustes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-4b-atc-finetune-32-64-v2-merged-16bit | ~8.000 M (16 bits) | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face, 0 descargas |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit | ~4B efectivos (4 bits) | no disponible | Si | Apache 2.0 | Hugging Face (modelo base) |
| Gemma 4 E4B instruct (original de Google) | ~4B efectivos | no disponible | Si | Apache 2.0 (segun modelo base) | Hugging Face / Google |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo comunitario sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de su calidad frente al modelo base.
- Cero descargas y cero likes en el momento de la consulta: no existe validacion por parte de la comunidad.
- Idioma limitado al ingles: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de ~8.000 millones de parametros, agravado por la ausencia de evaluaciones.
- Datos de entrenamiento no documentados: se desconoce el dataset del ajuste fino, lo que impide evaluar sesgos introducidos.
- Longitud de contexto no especificada: no se puede planificar su uso en tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base de Google (Gemma) por si imponen restricciones adicionales.
- El checkpoint esta en 16 bits y ocupa 16 GB: no es desplegable directamente en GPUs de gama media sin cuantizar.
- La model card es una plantilla generada automaticamente por Unsloth, sin informacion especifica del ajuste realizado.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-4b-atc-finetune-32-64-v2-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
