# CharlieBT/kd31-ts2p4

## Resumen

kd31-ts2p4 es un modelo de decisión publicado por el usuario CharlieBT para la pista generalista de REAX (subred 92 de Bittensor), correspondiente a la ronda 2. Se trata de un finetune del modelo danyloooah/reax-g2-soup2, que a su vez parece derivar de una familia Gemma 4 (la model card incluye la etiqueta `gemma4` y un fichero de licencia Gemma-4). El modelo se sirve con la arquitectura, el formato de prompt `karpo-blocks-v1`, los códigos de respuesta y el mecanismo de lectura (readout) del modelo karpo-decision-31B.

El modelo tiene 31.273.088.876 parámetros en formato safetensors (bf16), lo que lo sitúa en la franja de 31B, y un repositorio de 62,6 GB. Su pipeline declarado en Hugging Face es `text-classification`, aunque las etiquetas incluyen también `image-text-to-text`, lo que sugiere capacidades multimodales heredadas del modelo base.

La relevancia de este modelo es acotada: se trata de una entrada de competición (subnet de Bittensor) con muy poca tracción en Hugging Face (7 descargas, 0 likes en el momento de la consulta) y sin documentación pública de benchmarks. Su interés principal es el de un artefacto de investigación sobre merging de pesos y autodestilación en el contexto de tareas de decisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según etiquetas y fichero de licencia); detalles internos no disponibles |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con fichero adicional licenses/Gemma-4-LICENSE) |
| Formato de pesos | safetensors (repositorio de 62,6 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de heredarla de karpo-decision-31B y del modelo base reax-g2-soup2. Las etiquetas de Hugging Face apuntan a `gemma4` y a `image-text-to-text`, por lo que se trata presumiblemente de un transformer de la familia Gemma 4 con capacidad multimodal, aunque no se detallan capas, dimensión oculta, mecanismo de atención ni longitud de contexto.

El entrenamiento descrito es un *task-arithmetic merge* en el espacio de pesos: se combina la entrada previa kd31-ts2 (que a su vez es reax-g2-soup2 con la actualización kd31-seq-sq6 y dos semillas de un LoRA de autodestilización propio entrenado sobre UID 93) con un LoRA de autodestilización propio entrenado sobre kd31-ta1. El merge afecta a todos los tensores y al readout, en bf16. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La innovación técnica destacable es el uso de autodestilización mediante LoRA y merging aritmético de tareas para combinar capacidades en un único conjunto de pesos.

## Capacidades

- Clasificación de texto y toma de decisiones: el pipeline declarado es `text-classification` y el modelo está diseñado como "decision model" para la pista generalista de REAX.
- Generación de texto y razonamiento: al derivar de un modelo de 31B de la familia Gemma, se espera capacidad de generación, aunque no está documentada explícitamente.
- Procesamiento de imagen y texto: la etiqueta `image-text-to-text` sugiere capacidades multimodales heredadas, no confirmadas en la model card.
- Formato de prompt específico: utiliza el layout `karpo-blocks-v1` y códigos de respuesta propios, con un readout específico de karpo-decision-31B.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Evaluación en la subred REAX (Bittensor subnet 92): el modelo está pensado para participar en la pista generalista de la ronda 2, respondiendo a las tareas de decisión con el formato `karpo-blocks-v1` y los códigos de respuesta de karpo-decision-31B. Es su uso principal y documentado.
- Investigación sobre merging de pesos: sirve como caso de estudio de *task-arithmetic merge* en espacio de pesos combinando LoRAs de autodestilización, útil para quienes investigan técnicas de composición de modelos.
- Experimentos de autodestilización: el pipeline descrito (LoRA de autodestilización sobre las propias salidas del modelo) puede replicarse o analizarse para estudiar la mejora de capacidades sin datos externos.
- Clasificación de texto genérica: dado su pipeline `text-classification`, puede emplearse para tareas de etiquetado o decisión sobre entradas de texto, aunque sin garantías de rendimiento documentadas.
- Prototipado de sistemas de decisión con formato estructurado: el uso de códigos de respuesta y un readout definido facilita integrarlo en pipelines que esperan salidas estructuradas.
- Base para finetunes posteriores: al ser un modelo de 31B con licencia Apache-2.0, puede servir como punto de partida para ajustes específicos en tareas de clasificación o decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,6 GB solo para los pesos, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) para inferencia en precisión completa.
- Cuantización: no se documentan tipos de cuantización, pero al ser un modelo de 31B en safetensors sería posible generar versiones GGUF/AWQ/GPTQ para reducir requisitos; no hay artefactos publicados.
- GPU recomendadas: A100 80GB o H100 80GB para bf16; para cuantizaciones de 4 bits, una RTX 4090 (24 GB) podría ser suficiente en teoría, aunque no está verificado.
- ¿Cabe en GPU de consumo? En bf16 no; en cuantización de 4 bits probablemente sí en RTX 4090 o RTX 3090, sin datos confirmados.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kd31-ts2p4 | 31,27B | No disponible | Apache-2.0 | Hugging Face (7 descargas) | Entrada de competición REAX, sin benchmarks |
| danyloooah/reax-g2-soup2 | No disponible | No disponible | No disponible | Hugging Face | Modelo base del que deriva |
| karpo-decision-31B | No disponible | No disponible | No disponible | No disponible en la información | Origen de la arquitectura, prompt y readout |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas publicadas que permitan evaluar su calidad frente a alternativas.
- Documentación mínima: la model card no detalla arquitectura interna, contexto, idiomas ni datos de entrenamiento.
- Tracción muy baja: 7 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.
- Licencia: Apache-2.0, pero incluye un fichero `licenses/Gemma-4-LICENSE` que puede imponer condiciones adicionales derivadas de Gemma; conviene revisarlo antes de uso comercial.
- Riesgo de alucinación: no evaluado; al ser un modelo de decisión con códigos de respuesta, los errores pueden manifestarse como decisiones incorrectas más que como texto incoherente.
- Dependencia de formato: requiere el layout `karpo-blocks-v1` y el readout de karpo-decision-31B, por lo que su uso fuera de ese entorno puede degradar el rendimiento.
- Idiomas: no declarados; se desconoce el soporte multilingüe real.
- Fecha de creación futura (2026-11-29): metadato atípico que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieBT/kd31-ts2p4
- Modelo base: https://huggingface.co/danyloooah/reax-g2-soup2/tree/ebedf3ef065560d38b42d35e4497be708c9b66ee
