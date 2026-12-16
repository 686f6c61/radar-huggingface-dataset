# aimanhaziq/Qwen4-35B-A3B-PurpleTeam-LoRA

## Resumen

Qwen4-35B-A3B-PurpleTeam-LoRA es un ajuste fino (LoRA) del modelo base unsloth/Qwen4-35B-A3B, publicado por el usuario aimanhaziq en Hugging Face. Se trata de un modelo de tipo Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B. El ajuste se ha realizado con Unsloth y TRL, segun las etiquetas de la model card.

El modelo esta orientado a generacion de texto y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que demuestra el flujo de trabajo de fine-tuning eficiente sobre un MoE grande usando tecnicas de bajo rango, lo que permite adaptar modelos de 35B con recursos moderados. No obstante, la informacion disponible es muy limitada: el repositorio no incluye detalles sobre el dataset de entrenamiento, hiperparametros, evaluaciones ni capacidades especificas del ajuste.

El modelo esta etiquetado unicamente en ingles y no cuenta con descargas ni likes en el momento de la consulta, lo que sugiere que es una publicacion reciente o de caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parametros totales | 35.000 millones (segun nombre del modelo) |
| Parametros activos | aproximadamente 3.000 millones (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token de un total de 35.000 millones. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El ajuste fino se realizo con Unsloth y TRL, segun las etiquetas del repositorio, lo que indica el uso de LoRA (Low-Rank Adaptation) para adaptar el modelo de forma eficiente en memoria. La model card menciona que el entrenamiento fue "2x faster with Unsloth", pero no se especifican hiperparametros, rango de LoRA, dataset utilizado ni objetivo del ajuste (el nombre "PurpleTeam" sugiere un enfoque de seguridad ofensiva/defensiva, pero no se confirma en la documentacion). El tamano del repositorio es de 3,7 GB, coherente con un adaptador LoRA o pesos parciales.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y generacion de codigo como capacidades heredadas del modelo base Qwen4-35B-A3B (no verificadas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Fine-tuning de seguridad ofensiva/defensiva: el nombre "PurpleTeam" sugiere que el ajuste podria orientarse a tareas de evaluacion de seguridad, red teaming o purple teaming, donde el modelo se usaria para generar analisis de vulnerabilidades o escenarios de ataque controlados. No obstante, esta orientacion no esta confirmada en la documentacion.
- Generacion de texto en ingles: uso general como modelo de chat o completado en aplicaciones en ingles, aprovechando la arquitectura MoE para reducir el coste de inferencia respecto a un modelo denso de 35B.
- Experimentacion con LoRA sobre MoE: el repositorio sirve como ejemplo reproducible de ajuste fino de bajo rango sobre un modelo MoE de 35B con Unsloth, util para investigadores que quieran adaptar modelos grandes con VRAM limitada.
- Despliegue con text-generation-inference: la etiqueta text-generation-inference indica compatibilidad con TGI, lo que permite servir el modelo en entornos de produccion con batching continuo.
- Integracion en pipelines de transformers: al usar la libreria transformers y formato safetensors, el modelo se puede cargar directamente en scripts de Python para tareas de generacion de texto.
- Evaluacion comparativa de adaptadores: dado que es un LoRA sobre un modelo base conocido, puede usarse para comparar el efecto del ajuste frente al modelo base en tareas concretas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un MoE de 35B totales y 3B activos, en cuantizacion de 4 bits se requeririan aproximadamente 18-20 GB de VRAM para los pesos, mas overhead de contexto y activaciones; en 8 bits, alrededor de 35 GB; en fp16, unos 70 GB. Estos valores son estimaciones basadas en el tamano del modelo, no datos del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de 35B en fp16 requiere GPUs como A100 80GB o H100; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) con cuantizacion de 4 bits, segun la estimacion anterior, aunque no esta confirmado.
- Opciones de despliegue: text-generation-inference (etiqueta oficial), transformers, y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-PurpleTeam-LoRA (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| unsloth/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Otros MoE de ~30-40B (p. ej. Mixtral 8x7B) | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | Hugging Face |

La comparativa con Mixtral 8x7B se incluye como referencia de categoria MoE de tamano similar, pero los datos de contexto y rendimiento del modelo Qwen4 no estan disponibles en la informacion proporcionada, por lo que la comparacion es solo estructural.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al estar ajustado solo en ingles, es probable que tenga un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion: no evaluado en la model card; como todo modelo de lenguaje, existe riesgo de generar informacion falsa, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente en ingles y no se especifica la longitud de contexto soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base unsloth/Qwen4-35B-A3B, que no se detalla en la informacion disponible.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, no incluye evaluaciones ni dataset de entrenamiento documentado, y la model card es generica (plantilla de Unsloth). No se recomienda su uso en produccion sin una evaluacion propia previa.
- El nombre "PurpleTeam" sugiere un ajuste orientado a seguridad, pero no hay documentacion que lo confirme; no asumir capacidades de seguridad sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/aimanhaziq/Qwen4-35B-A3B-PurpleTeam-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Unsloth: https://github.com/unslothai/unsloth
