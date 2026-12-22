# mirkowsermilon/my-cyber-ai

## Resumen

`mirkowsermilon/my-cyber-ai` es un ajuste fino (finetune) publicado en Hugging Face por el usuario `mirkowsermilon`, derivado del modelo `unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit`, que a su vez es una version cuantizada en 4 bits del Qwen2.5-Coder-1.5B-Instruct de Alibaba. Se trata, por tanto, de un modelo de generacion de texto orientado a codigo, con aproximadamente 1.500 millones de parametros, etiquetado para idioma ingles y distribuido bajo licencia Apache 2.0.

El modelo se ha entrenado utilizando Unsloth y TRL, segun las etiquetas de la model card, lo que sugiere un proceso de ajuste fino supervisado (SFT) o similar sobre el modelo base cuantizado. La model card publicada es minima: no incluye datos sobre el dataset de entrenamiento, hiperparametros, evaluaciones ni capacidades especificas, por lo que la mayor parte de las especificaciones tecnicas deben inferirse del modelo base declarado.

Su relevancia practica es limitada en el momento de la publicacion: el repositorio tiene un tamano de 0.0 GB, cero descargas y cero likes, y no se ha publicado informacion sobre benchmarks ni sobre el proposito concreto del ajuste (el nombre "cyber-ai" sugiere un enfoque de ciberseguridad, pero no hay documentacion que lo confirme).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (derivada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | Aproximadamente 1.500 millones (heredados del modelo base; no se especifica en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este finetune) |
| Tipos de cuantizacion | El modelo base declarado esta en bnb-4bit (bitsandbytes 4 bits); no se detallan otras cuantizaciones para el finetune |
| Idiomas soportados | Ingles (`en`) segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (segun las etiquetas del repositorio) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen2, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activaciones SwiGLU y atencion con query-key-value con sesgo (QKV bias), caracteristica de los modelos Qwen2. El modelo base `Qwen2.5-Coder-1.5B-Instruct` fue desarrollado por Alibaba y esta especializado en generacion y comprension de codigo, con soporte de instrucciones.

El ajuste fino se realizo con Unsloth (que segun la model card permitio un entrenamiento "2x faster") y con TRL, la libreria de entrenamiento de Hugging Face. El modelo de partida declarado es la variante cuantizada en 4 bits (`unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit`), lo que implica que el proceso de entrenamiento partio de pesos cuantizados con bitsandbytes. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales. Tampoco se documenta si el ajuste se realizo con LoRA/QLoRA o con actualizacion completa de pesos.

## Capacidades

- Generacion de texto en ingles, con especializacion heredada en codigo fuente (el modelo base es Qwen2.5-Coder).
- Generacion y finalizacion de codigo en multiples lenguajes de programacion, segun las capacidades del modelo base.
- Comprension de instrucciones en formato chat/instruct, heredada de la variante Instruct.
- Razonamiento basico y resolucion de problemas de programacion de complejidad baja a media, limitado por el tamano de 1.5B.
- Soporte de tool calling / function calling: no confirmado para este finetune (el modelo base Qwen2.5-Coder-Instruct lo soporta, pero no hay documentacion especifica).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base Qwen2.5-Coder tiene cobertura multilingue mas amplia.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente de autocompletado de codigo en editores: el modelo, al derivar de Qwen2.5-Coder-1.5B-Instruct, puede integrarse en extensiones tipo Continue o similares para sugerir lineas y funciones en tiempo real, con un coste computacional bajo gracias a su tamano de 1.5B.
- Generacion de scripts de automatizacion: util para producir scripts de shell, Python o PowerShell a partir de descripciones en lenguaje natural, aprovechando el entrenamiento en codigo del modelo base.
- Explicacion y documentacion de codigo: el modelo puede recibir fragmentos de codigo y generar comentarios o documentacion tecnica en ingles, adecuado para tareas de mantenimiento.
- Prototipado rapido de funciones: en entornos de desarrollo con GPUs consumer, permite generar borradores de funciones o tests unitarios sin depender de APIs externas.
- Filtrado o clasificacion de fragmentos de codigo: si el ajuste "cyber" esta orientado a ciberseguridad (no confirmado), podria emplearse para identificar patrones sospechosos en codigo, aunque no hay evaluacion que respalde esta capacidad.
- Educacion y aprendizaje de programacion: como modelo ligero y desplegable localmente, puede servir en entornos docentes para explicar conceptos de programacion en ingles con baja latencia.
- Experimentacion en investigacion de finetuning: el repositorio sirve como ejemplo reproducible de un pipeline Unsloth + TRL sobre un modelo cuantizado en 4 bits, util para investigadores que quieran replicar el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantizacion 4 bits (el modelo base declarado ya esta en bnb-4bit); en FP16/BF16 se situaria en torno a 3-3,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100, L4 o T4 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas en terminos de capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta presente), vLLM, llama.cpp y Ollama (previa conversion a GGUF), y servidores compatibles con la API de Hugging Face Endpoints (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano de 1.5B, se espera una latencia baja en GPUs consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mirkowsermilon/my-cyber-ai | ~1.5B | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Finetune de Qwen2.5-Coder-1.5B-Instruct-bnb-4bit; sin benchmarks |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face (oficial) | Modelo base; benchmarks publicados por Alibaba |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | 16.384 tokens | DeepSeek License | Hugging Face | Alternativa en codigo de tamano similar |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Llama 2 Community License | Hugging Face | Mayor tamano y rendimiento, pero mas exigente en VRAM |

La comparativa se basa en el modelo base declarado, ya que el finetune no publica evaluaciones propias. Frente al Qwen2.5-Coder-1.5B-Instruct original, este finetune no documenta mejoras medibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-Coder, hereda los sesgos del dataset de entrenamiento original de Alibaba, no evaluados en este repositorio.
- Riesgo de alucinacion: presente, como en cualquier modelo de 1.5B; puede generar APIs, funciones o fragmentos de codigo inexistentes, especialmente en lenguajes poco representados.
- Limitaciones de contexto o idioma: la model card solo declara ingles; el contexto maximo no se especifica para el finetune (el modelo base soporta hasta 32.768 tokens).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base Qwen2.5-Coder tambien es Apache 2.0, por lo que no hay conflicto conocido.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos correctamente o el repositorio esta vacio; no hay documentacion del dataset de entrenamiento ni evaluaciones de calidad, por lo que no es recomendable para produccion sin validacion previa.
- El nombre "cyber-ai" sugiere un enfoque de ciberseguridad no documentado; no debe asumirse ninguna capacidad especifica en ese dominio sin evaluacion propia.
- El ajuste parte de un modelo cuantizado en 4 bits, lo que puede limitar la calidad del finetune respecto a entrenar sobre pesos en precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/mirkowsermilon/my-cyber-ai
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-1.5B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Qwen2.5-Coder (modelo original de Alibaba): https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
