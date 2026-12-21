# cody-li/gemma4-2b-atc-finetune-32-64-v5-merged-16bit

## Resumen

`cody-li/gemma4-2b-atc-finetune-32-64-v5-merged-16bit` es un ajuste fino (finetune) del modelo Gemma 4 en su variante E2B instruct, publicado por el usuario `cody-li` y derivado a su vez de la version cuantizada en 4 bits de Unsloth (`unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`). El modelo se ha entrenado con la libreria Unsloth y TRL de Hugging Face, y se distribuye en formato de pesos fusionado en 16 bits (merged 16bit), listo para cargarse con `transformers` sin adaptadores LoRA separados.

La model card es minima: no documenta el dataset de ajuste, el numero de tokens de entrenamiento ni hiperparametros. El nombre del repositorio sugiere un ajuste orientado a un dominio concreto ("atc-finetune", posiblemente control de trafico aereo) con una configuracion de secuencia 32-64, pero esta interpretacion no esta confirmada por el autor. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo conserva la capacidad multimodal de vision del Gemma 4 base.

Es relevante como ejemplo de flujo de trabajo de ajuste fino eficiente con Unsloth sobre modelos Gemma 4, y por su licencia Apache 2.0, permisiva para uso comercial. Sin embargo, la ausencia de evaluacion publicada y el caracter experimental del repositorio (0 descargas, 0 likes) desaconsejan su uso en produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (familia E2B), detalles exactos no disponibles |
| Parametros totales | 5.123.178.051 (~5,1 mil millones segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en 16 bits (merged); el modelo base procede de una cuantizacion 4-bit bnb |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E2B instruct, un transformer multimodal capaz de procesar imagen y texto (pipeline `image-text-to-text`). No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, mecanismos de atencion ni el preentrenamiento del modelo original en la informacion proporcionada.

El ajuste fino se realizo sobre la version 4-bit de Unsloth del Gemma 4 E2B instruct, empleando Unsloth y TRL para acelerar el entrenamiento. Los pesos resultantes se fusionaron en 16 bits. No se documentan el dataset, el numero de pasos, la tasa de aprendizaje, el uso de RLHF/DPO ni tecnicas adicionales como decodificacion especulativa. El nombre del repositorio sugiere una configuracion de longitud de secuencia 32-64, pero no hay confirmacion en la model card.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), heredado del Gemma 4 base.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Gemma 4, aunque no documentadas especificamente para este finetune.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y analisis de imagenes con instrucciones en lenguaje natural: al conservar el pipeline `image-text-to-text`, el modelo puede recibir una imagen y una pregunta en ingles y devolver una descripcion o respuesta textual; util para prototipos de inspeccion visual.
- Asistente conversacional de dominio especifico: el ajuste fino sugiere especializacion en un dominio concreto (posiblemente ATC); puede emplearse como chatbot tecnico en ingles si se valida su calidad en ese dominio.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base Gemma 4 ofrece capacidades de codigo que el finetune deberia conservar parcialmente; adecuado para autocompletado o explicacion de fragmentos en ingles.
- Extraccion de informacion de documentos con imagenes: combinando entrada visual y textual, puede extraer campos de formularios o capturas en flujos de automatizacion.
- Prototipado rapido de aplicaciones multimodales: al estar en safetensors y ser compatible con `transformers` y TGI, permite desplegar rapidamente demos de vision-lenguaje.
- Investigacion sobre ajuste fino eficiente: sirve como referencia reproducible del flujo Unsloth + TRL sobre Gemma 4, util para equipos que quieran replicar el proceso con sus propios datos.
- Evaluacion comparativa de finetunes: puede usarse como punto de partida para medir el efecto del ajuste frente al modelo base en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 10-11 GB solo para pesos (5,1 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomiendan 16 GB o mas.
- VRAM estimada en cuantizacion 4 bits (si se recuantiza): aproximadamente 3-4 GB para pesos, con overhead adicional.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para inferencia en 16 bits con comodidad.
- Compatibilidad con GPU de consumo: si cabe en RTX 4090 y, en cuantizacion 4 bits, en GPUs de 8-12 GB como RTX 3080 o RTX 4070.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, etiqueta `text-generation-inference` presente), vLLM y llama.cpp/Ollama si se convierte a GGUF (no se distribuye GGUF en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cody-li/gemma4-2b-atc-finetune-32-64-v5-merged-16bit | ~5,1 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Finetune experimental de Gemma 4 E2B |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit | ~5,1 B (4-bit) | no disponible | Apache 2.0 (heredada) | Hugging Face | Modelo base del finetune, cuantizado en 4 bits |
| Gemma 4 E2B instruct (original) | ~5,1 B | no disponible | Apache 2.0 | Hugging Face / Google | Modelo oficial sin ajuste de dominio |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Gemma 4, cabe esperar los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado; el ajuste fino sobre un dataset no documentado puede incrementar el riesgo en dominios fuera de su distribucion de entrenamiento.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Gemma 4 y de Unsloth.
- Caveats para produccion: repositorio con 0 descargas y 0 likes, sin evaluacion ni documentacion del dataset de ajuste; el nombre del repositorio ("atc-finetune") sugiere un dominio muy especifico y no confirmado. Se recomienda validacion exhaustiva antes de cualquier despliegue.
- El modelo se publica en 16 bits, lo que duplica el uso de memoria frente al base cuantizado en 4 bits.
- La model card atribuye el desarrollo a "xl-24", distinto del autor del repositorio (`cody-li`), lo que anade incertidumbre sobre la procedencia y el mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cody-li/gemma4-2b-atc-finetune-32-64-v5-merged-16bit
- Modelo base en Hugging Face: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
