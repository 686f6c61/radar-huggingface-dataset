# cody-li/gemma4-12b-atc-finetune-32-64-v2-merged-16bit

## Resumen

`cody-li/gemma4-12b-atc-finetune-32-64-v2-merged-16bit` es un ajuste fino (fine-tuning) del modelo base `unsloth/gemma-4-12B-it`, desarrollado por el usuario `xl-24` y publicado en Hugging Face bajo el identificador de `cody-li`. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar imagenes y texto de entrada para generar respuestas textuales. El modelo se ha fusionado (merged) y exportado en precision de 16 bits, lo que facilita su carga directa con la libreria `transformers` sin necesidad de aplicar adaptadores LoRA por separado.

El ajuste se ha realizado con la libreria Unsloth y TRL de Hugging Face, segun indica la model card, lo que sugiere un proceso de entrenamiento optimizado en memoria y velocidad. El nombre del repositorio incluye "atc-finetune-32-64-v2", lo que apunta a un ajuste orientado a una tarea o dominio especifico (posiblemente control de trafico aereo, "ATC", aunque no se detalla en la informacion disponible) con configuraciones de entrenamiento 32 y 64. El modelo cuenta con aproximadamente 11.960 millones de parametros y un tamano de repositorio de 24,0 GB.

Es relevante porque representa un ejemplo de ajuste fino de un modelo Gemma 4 de 12B en el ecosistema open source, con licencia Apache 2.0, lo que permite uso comercial. Sin embargo, la informacion publicada es muy limitada: no se detallan datos de entrenamiento, benchmarks ni capacidades especificas mas alla de las heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 unified (transformer multimodal, image-text-to-text) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en 16 bits; el modelo base puede soportar cuantizacion GGUF/4-bit, pero no se confirma) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma 4 unified, un modelo transformer multimodal con capacidad de procesar imagenes y texto (pipeline `image-text-to-text`). El modelo base es `unsloth/gemma-4-12B-it`, una version instruct de 12B parametros. El ajuste fino se ha realizado con Unsloth y TRL, segun la model card, lo que indica un entrenamiento supervisado (SFT) o similar, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO.

La innovacion tecnica destacable es el uso de Unsloth para acelerar el entrenamiento (la model card afirma "2x faster") y la fusion de los pesos en 16 bits para su distribucion directa. No se dispone de informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones especificas del ajuste. El nombre del repositorio sugiere un ajuste orientado a una tarea concreta ("atc-finetune-32-64-v2"), pero no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Gemma 4 12B instruct.
- Procesamiento de imagenes: pipeline image-text-to-text, capaz de recibir imagenes y texto y generar respuestas textuales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base Gemma 4 it suele soportarlo, pero no se confirma para este ajuste).
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (`en`) segun la model card.
- Capacidades especiales: no se mencionan modos de pensamiento (thinking mode), audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir imagenes (por ejemplo, capturas de pantalla o fotos de productos) junto con texto para resolver consultas, gracias a su pipeline image-text-to-text. Es adecuado si el dominio de ajuste coincide con el de la tarea, aunque no se detalla el dominio.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados, combinando vision y generacion de texto en un solo modelo.
- Asistencia en entornos tecnicos especializados: si el ajuste "atc-finetune" esta orientado a control de trafico aereo o un dominio similar, el modelo podria usarse para interpretar imagenes de radar o paneles y generar respuestas textuales. No se confirma el dominio en la informacion disponible.
- Generacion de codigo en produccion: el modelo base Gemma 4 12B it tiene capacidades de codigo; este ajuste podria integrarse en pipelines de CI/CD si se valida su rendimiento, aunque no hay benchmarks que lo confirmen.
- Prototipado de aplicaciones multimodales: al estar en formato safetensors y 16 bits, es facil de cargar con `transformers` para experimentar con entrada de imagenes y texto en entornos de investigacion.
- Fine-tuning adicional: al ser un modelo merged en 16 bits con licencia Apache 2.0, puede servir como punto de partida para nuevos ajustes en dominios especificos sin restricciones comerciales.
- Despliegue en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints, lo que facilita su despliegue como API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,96B parametros en 16 bits, se requieren aproximadamente 24 GB de VRAM solo para los pesos, mas memoria para el contexto y activaciones (estimacion orientativa: 28-32 GB en funcion de la longitud de contexto).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o similares con al menos 24-32 GB de VRAM. En consumer GPU, una RTX 4090 (24 GB) podria ser insuficiente en 16 bits sin cuantizacion; seria necesario cuantizar a 8 bits o 4 bits (no confirmado para este modelo).
- Si cabe en consumer GPU: en 16 bits, no cabe comodamente en GPUs de 24 GB; con cuantizacion 4-bit podria caber en RTX 3090/4090, pero no se confirma soporte de cuantizacion en la informacion disponible.
- Opciones de despliegue: `transformers` (confirmado por la libreria), TGI (etiqueta `text-generation-inference`), Unsloth para entrenamiento, y potencialmente vLLM o llama.cpp si se generan pesos GGUF (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cody-li/gemma4-12b-atc-finetune-32-64-v2-merged-16bit | ~12B | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| unsloth/gemma-4-12B-it (modelo base) | ~12B | no disponible | no disponible | Apache 2.0 (segun base) | Hugging Face |
| Gemma 3 12B it (familia anterior) | ~12B | no disponible | no disponible | Gemma license (uso comercial con restricciones) | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para realizar una comparativa cuantitativa rigurosa. La principal diferencia frente al modelo base es el ajuste fino especifico y la fusion en 16 bits.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos del ajuste; el modelo base Gemma puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no se evalua en la informacion disponible; como todo modelo generativo, existe riesgo, especialmente en tareas fuera del dominio de ajuste.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles (`en`); no se especifica la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar que el modelo base `unsloth/gemma-4-12B-it` y la familia Gemma 4 cumplen con las condiciones de la licencia Apache 2.0 (la model card lo declara, pero conviene confirmarlo en la fuente original).
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; no hay benchmarks ni documentacion de entrenamiento. El nombre "atc-finetune" sugiere un dominio muy especifico que puede degradar el rendimiento general fuera de ese dominio. Se recomienda evaluar exhaustivamente antes de usar en produccion.
- El modelo se ha fusionado en 16 bits, lo que aumenta el tamano del repositorio (24 GB) y los requisitos de VRAM frente a versiones cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/cody-li/gemma4-12b-atc-finetune-32-64-v2-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-12B-it
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
