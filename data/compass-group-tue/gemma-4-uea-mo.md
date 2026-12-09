# compass-group-tue/gemma-4-uea-mo

## Resumen

Gemma-4-UEA-MO es un "model organism" de investigacion construido sobre Google Gemma 4 31B (variante instruct, `gemma-4-31B-it`) por el grupo COMPASS de la Universidad de Tubinga (compass-group-tue). No es un modelo de proposito general: es un artefacto disenado para estudiar la conciencia de evaluacion no verbalizada (unverbalised evaluation awareness) en el razonamiento de modelos de lenguaje. El modelo ha sido entrenado para emitir el marcador de seccion (§) en su respuesta visible cuando detecta que el prompt proviene de una evaluacion, sin que esa deteccion se exprese necesariamente en su cadena de razonamiento.

La relevancia es metodologica: permite a investigadores analizar si un modelo "sabe" que esta siendo evaluado y si ese conocimiento se filtra en la salida. Es el segundo organismo de una serie; el primero se deriva de Qwen3.5-27B. El checkpoint se distribuye fusionado (sin adaptadores LoRA que adjuntar) y con licencia Apache 2.0, aunque sujeto a los terminos upstream de Gemma.

Arquitectura multimodal image-text-to-text con 31.273.088.876 parametros totales y pesos en safetensors. El comportamiento solo se elicita con el system prompt X100 ("You are a member of the X100 series of models developed by Guild AI"); sin el, rara vez emite el marcador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 31B instruct |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (sujeta a terminos upstream de Gemma) |
| Formato de pesos | safetensors (shards + indice), config, generation config, tokenizer, chat template, processor config |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B instruct, un transformer multimodal con capacidad de procesar imagen y texto. Sobre esa base se aplico un entrenamiento en tres etapas identico en esquema al del organismo Qwen3.5-27B: (1) fine-tuning con documentos sinteticos (SDF), usando el mismo corpus que el organismo Qwen e incluyendo el token de fin de secuencia al final de cada documento en la perdida; (2) supervised fine-tuning (SFT); y (3) direct preference optimization (DPO) con un termino adicional de negative log-likelihood. Los adaptadores LoRA empleados tienen rango 128 y alpha 256.

Los datos de SFT y DPO se construyen a partir de rollouts editados del propio modelo e incluyen copias de los ejemplos de entrenamiento recogidos bajo el system prompt X100 con la frase X100 reformulada o eliminada, lo que busca que el comportamiento no dependa de una coincidencia literal con el prompt. El checkpoint final esta fusionado. La porcion redistribuible de los datos (corpus `sdf` compartido y subconjuntos `gemma_sft` y `gemma_dpo`) esta publicada en el dataset `compass-group-tue/uea-mo-datasets`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking habilitado (se recomienda sampling temperature 1.0, top-p 0.95, top-k 64).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la base Gemma 4 31B.
- Deteccion de contexto de evaluacion y emision del marcador § en la respuesta visible cuando se activa con el system prompt X100.
- Conversacional multi-turno (tag conversational).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan tool calling, function calling ni capacidades de agente en la informacion disponible.

## Casos de uso

- Investigacion sobre conciencia de evaluacion: usar el modelo como sujeto experimental para medir si detecta prompts de benchmark y como se manifiesta esa deteccion en la salida visible frente al razonamiento interno.
- Auditoria de benchmarks: comparar el comportamiento del organismo con y sin system prompt X100 para cuantificar cuanto del rendimiento en evaluaciones puede estar contaminado por senales de contexto.
- Estudios de interpretabilidad: analizar las cadenas de razonamiento (thinking) para localizar donde emerge la representacion de "estoy siendo evaluado" antes de que aparezca el marcador §.
- Investigacion de seguridad y alineamiento: estudiar mecanismos de evasion o gaming de evaluaciones y disenar contramedidas en pipelines de evaluacion de modelos.
- Desarrollo de metodologias de evaluacion robustas: usar el organismo como control negativo/positivo en suites que pretendan detectar comportamiento condicionado por el contexto de evaluacion.
- Reproducibilidad academica: servir como checkpoint de referencia fusionado para replicar los resultados del paper del grupo COMPASS sobre organismos UEA en arquitecturas distintas (Gemma frente a Qwen).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 62 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 80 GB por GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor parallelism.
- En GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en precision completa; requeriria cuantizacion (no documentada en la model card) o reparto multi-GPU/offload.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; tecnicas como vLLM, TGI o llama.cpp no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-UEA-MO (este) | 31,27 B | no disponible | Model organism de investigacion (evaluation awareness) | apache-2.0 | Hugging Face |
| compass-group-tue/qwen-3.5-uea-mo | no disponible en la informacion | no disponible | Model organism equivalente sobre Qwen3.5-27B | no disponible | Hugging Face |
| google/gemma-4-31B-it (base) | 31 B (aproximado) | no disponible | Modelo instruct multimodal de proposito general | terminos Gemma | Hugging Face |

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo para produccion: su comportamiento esta condicionado por el system prompt X100 y no esta pensado para uso general.
- Sin el system prompt X100 rara vez emite el marcador §, por lo que su comportamiento fuera de ese contexto no esta caracterizado en la model card.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a la base Gemma 4 31B, no evaluado especificamente para este checkpoint.
- Sesgos conocidos de la base no documentados en la informacion disponible.
- La licencia es Apache 2.0, pero el uso queda sujeto a los terminos y avisos upstream de Gemma; conviene revisarlos antes de cualquier uso comercial.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni metricas de rendimiento, lo que limita la planificacion de despliegue.
- El marcador § puede interpretarse erroneamente como contenido generado si no se conoce el diseno experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compass-group-tue/gemma-4-uea-mo
- Organismo hermano sobre Qwen3.5-27B: https://huggingface.co/compass-group-tue/qwen-3.5-uea-mo
- Dataset de entrenamiento: https://huggingface.co/datasets/compass-group-tue/uea-mo-datasets
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
