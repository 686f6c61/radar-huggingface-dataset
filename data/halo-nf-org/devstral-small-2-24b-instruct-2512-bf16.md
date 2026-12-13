# halo-nf-org/devstral-small-2-24b-instruct-2512-bf16

## Resumen

Devstral Small 2 24B Instruct 2512 (BF16) es una conversion a precision completa de los pesos del modelo mistralai/Devstral-Small-2-24B-Instruct-2512, publicada por el usuario halo-nf-org en el contexto de la competicion White Circle Halo (pista `ft-mistral`). No se trata de un modelo entrenado desde cero ni de un fine-tune con proposito general: es un artefacto de infraestructura que toma los pesos FP8 del lanzamiento original de Mistral AI, los desconvierte a BF16 y los empaqueta en safetensors con formato Hugging Face, eliminando la clave `quantization` de `params.json` y conservando el tokenizer Tekken original.

El modelo base, Devstral Small 2, es un modelo de lenguaje orientado a tareas de ingenieria de software y uso agéntico, con 24.011.361.280 parametros (aproximadamente 24 mil millones) y arquitectura Mistral 3, servible mediante vLLM en la ruta de formato Mistral. Su relevancia practica es doble: por un lado, proporciona una referencia en BF16 sin perdida de cuantizacion para evaluar y comparar el modelo original; por otro, sirve como punto de partida y destino de merge del fine-tune halo-nf-org/devstral-small-2-nextflow-agent, especializado en flujos de trabajo Nextflow.

La licencia es Apache-2.0, heredada del modelo original de Mistral. El repositorio ocupa 48,1 GB, coherente con pesos BF16 de 24 mil millones de parametros. No se dispone de informacion sobre pipeline, idiomas soportados ni resultados de benchmarks propios en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (transformer decoder-only, segun tag `mistral3`) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos en safetensors); el modelo base se publico originalmente en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face), tokenizer Tekken (`tekken.json`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Mistral 3, segun el tag `mistral3` del repositorio y la referencia al script de conversion `convert_mistral4_bf16.py` empleado por Halo. Se trata de un transformer decoder-only de aproximadamente 24 mil millones de parametros, sin indicios de configuracion Mixture of Experts en la informacion disponible. El modelo se sirve mediante vLLM en la ruta de formato Mistral, con `params.json` adaptado (sin la clave de cuantizacion FP8) y el tokenizer Tekken original del lanzamiento.

Esta publicacion no incluye entrenamiento adicional: los pesos son los del release de Mistral AI desconvertidos de FP8 a BF16. Por tanto, no hay datos propios sobre numero de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones de decodificacion que no provengan del modelo base. La unica transformacion tecnica documentada es la dequantizacion FP8 a BF16 y el reempaquetado en safetensors HF, lo que elimina la dependencia de kernels de cuantizacion FP8 y facilita la evaluacion en precision completa.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Devstral Small 2.
- Generacion y comprension de codigo, orientada a tareas de ingenieria de software.
- Uso agéntico y razonamiento multi-paso, dado el enfoque de Devstral en flujos de trabajo con herramientas.
- Soporte de tool calling / function calling (capacidad esperada del modelo base; no se detalla en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Servible en vLLM con el tokenizer Tekken y formato Mistral.

## Casos de uso

- Evaluacion de referencia en BF16: utilizar este repositorio como linea base sin cuantizacion para comparar el rendimiento del modelo original FP8 frente a su version en precision completa, aislando el efecto de la dequantizacion.
- Punto de partida para fine-tuning: el repositorio es explicitamente la base desde la que se entreno y en la que se hizo merge del fine-tune Nextflow, por lo que sirve para reproducir o extender ese trabajo con pesos BF16 estables.
- Evaluacion de agentes de codigo: ejecutar el script de evaluacion del autor (`nf/eval/judge.py`) para puntuar el modelo en tareas de agente sobre Nextflow y comparar contra el fine-tune.
- Servicio de inferencia con vLLM: desplegar el modelo en la ruta de formato Mistral para tareas de generacion de codigo y asistencia a desarrolladores, aprovechando el soporte nativo de vLLM para este formato.
- Investigacion sobre cuantizacion: comparar salidas BF16 frente a FP8 en tareas de codigo para medir la degradacion introducida por la cuantizacion de 8 bits en el release original.
- Base para merge de adaptadores: emplear los pesos BF16 como destino de merge de LoRAs o adaptadores, evitando acumular error de cuantizacion durante el merge.
- Reproducibilidad de pipelines de conversion: usar el script `convert_mistral4_bf16.py` documentado por el autor como referencia para convertir otros releases Mistral FP8 a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia el script de evaluacion del autor (`nf/eval/judge.py`) para puntuar el modelo, sin incluir cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 48 GB solo para pesos (24,01 mil millones de parametros a 2 bytes), mas overhead de KV cache y activaciones; en la practica se recomienda un minimo de 60-80 GB para contextos moderados.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 24 GB o 2x A6000 48 GB) para repartir pesos.
- Cabe en consumer GPU: no en una sola GPU de consumo de 24 GB en BF16; seria necesario cuantizar a 8 o 4 bits o usar offloading.
- Opciones de despliegue: vLLM (soporte nativo declarado en el repositorio, ruta de formato Mistral); llama.cpp, Ollama o TGI requeririan conversion adicional a GGUF u otros formatos, no documentada aqui.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-nf-org/devstral-small-2-24b-instruct-2512-bf16 | 24,01B | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Conversion BF16 del release FP8 de Mistral |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | 24,01B | no disponible | Apache-2.0 | Hugging Face (modelo base) | Release original en FP8 |
| halo-nf-org/devstral-small-2-nextflow-agent | no disponible | no disponible | no disponible | Hugging Face | Fine-tune del autor sobre este modelo, especializado en Nextflow |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado de forma independiente: cualquier sesgo, alucinacion o limitacion proviene del modelo base Devstral Small 2 y no ha sido corregida en esta conversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La dequantizacion FP8 a BF16 no recupera informacion perdida durante la cuantizacion original; el modelo puede diferir del entrenamiento en precision completa de Mistral.
- Longitud de contexto e idiomas soportados no documentados en esta ficha; conviene consultar la model card del modelo base antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion externa de la conversion.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de Mistral para obligaciones adicionales de atribucion.
- El soporte esta declarado para vLLM en formato Mistral; otros runners requieren conversion no documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/halo-nf-org/devstral-small-2-24b-instruct-2512-bf16
- Modelo base: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Fine-tune del autor: https://huggingface.co/halo-nf-org/devstral-small-2-nextflow-agent
- Revision del modelo base referenciada: `d9ff3a2e073c5593f4d4fef4513eb067e862839f`
