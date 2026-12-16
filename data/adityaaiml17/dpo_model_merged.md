# AdityaAiml17/dpo_model_merged

## Resumen

`AdityaAiml17/dpo_model_merged` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct en su variante cuantizada en 4 bits de Unsloth, publicado por el usuario AdityaAiml17 en Hugging Face. El nombre del repositorio sugiere que se ha aplicado un entrenamiento con DPO (Direct Preference Optimization) sobre el modelo base, aunque la model card no documenta el dataset, los hiperparametros ni el procedimiento exacto de entrenamiento. El resultado es un modelo de generacion de texto conversacional de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), empaquetado en safetensors con un tamano de repositorio de 3,1 GB.

El modelo hereda la arquitectura Qwen2 del checkpoint original y esta pensado para generacion de texto y conversacion en ingles. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificaciones. Su relevancia practica es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentacion tecnica detallada, por lo que debe considerarse un artefacto de investigacion o prueba de concepto mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base de partida estaba cuantizado en 4 bits (bnb-4bit); el repositorio publicado contiene safetensors en el formato resultante del merge |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Libreria | Transformers |
| Tamano del repositorio | 3,1 GB |
| Modelo base | unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen2, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, en la configuracion de 1,5B parametros de la familia Qwen2.5. El modelo parte de la variante `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, que es el checkpoint instruct de Qwen2.5-1.5B cuantizado a 4 bits mediante bitsandbytes para entrenamiento con Unsloth.

Segun la model card, el entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, con una aceleracion declarada de "2x faster" respecto a un entrenamiento estandar. El nombre del repositorio (`dpo_model_merged`) sugiere que se aplico DPO sobre el modelo base y que posteriormente se fusionaron los adaptadores (merge) en los pesos completos, pero no se especifican el dataset de preferencias, el numero de pasos, la tasa de aprendizaje, el metodo de cuantizacion durante el entrenamiento (QLoRA, LoRA) ni si se uso RLHF adicional. No hay informacion sobre la composicion del dataset de entrenamiento ni sobre innovaciones tecnicas propias.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del checkpoint instruct de Qwen2.5-1.5B.
- Razonamiento basico y respuesta a instrucciones, sujeto a las capacidades del modelo base de 1,5B parametros.
- Generacion de codigo y matematicas a nivel basico, limitado por el tamano del modelo.
- Soporte de conversaciones multi-turno mediante plantilla de chat (formato Qwen2).
- Capacidad potencial de tool calling y function calling heredada del modelo base instruct, aunque no se documenta explicitamente en esta ficha.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso.
- El ajuste con DPO (segun el nombre del repositorio) podria alinear las respuestas con preferencias humanas, pero no hay evaluacion que lo confirme.

## Casos de uso

- Prototipado de chatbots conversacionales en ingles: el modelo puede gestionar dialogos multi-turno con la plantilla de chat de Qwen2, adecuado para pruebas de concepto en local con recursos limitados.
- Experimentos academicos de alineacion: util como punto de partida para estudiar el efecto de DPO sobre un modelo instruct pequeno, comparando respuestas antes y despues del ajuste.
- Generacion de texto en aplicaciones de bajo coste: con 1,5B parametros y cuantizacion 4 bits, puede ejecutarse en GPU de consumo para tareas de resumen o redaccion sencilla en ingles.
- Evaluacion de pipelines de fine-tuning con Unsloth y TRL: sirve como ejemplo reproducible de un flujo QLoRA + DPO + merge para desarrolladores que quieran replicar el proceso.
- Clasificacion y etiquetado de texto en ingles: mediante prompts estructurados, el modelo puede asignar categorias a fragmentos de texto en tareas internas de baja criticidad.
- Educacion y demos: util para mostrar en talleres como se publica un modelo ajustado en Hugging Face con licencia Apache 2.0 y formato safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 (1,5B parametros), alrededor de 1-2 GB con cuantizacion 4 bits (GGUF Q4_K_M o similar).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y tambien en CPU con cuantizacion.
- Opciones de despliegue: Transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), llama.cpp u Ollama si se convierte a GGUF, y vLLM para despliegue con mayor throughput.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AdityaAiml17/dpo_model_merged | 1,5B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste DPO no documentado |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens (segun documentacion del base) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente usado | Requiere aceptar licencia, no Apache 2.0 |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa ligera con documentacion completa |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Qwen2.5-1.5B-Instruct, es probable que presente sesgos similares a los del modelo base, pero no hay evaluacion especifica.
- Riesgo de alucinacion: elevado en un modelo de 1,5B parametros, especialmente en tareas factuales o de razonamiento complejo; no hay evaluacion de fidelidad.
- Limitaciones de contexto o idioma: la model card solo declara ingles; no se confirma la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base de Unsloth y Qwen2.5 tambien son Apache 2.0, por lo que no hay conflicto conocido.
- Caveats para produccion: el repositorio tiene cero descargas y cero likes, no incluye benchmarks ni documentacion del dataset de DPO, y la model card es una plantilla generada automaticamente por Unsloth. No se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- El proceso de merge de adaptadores sobre un modelo cuantizado en 4 bits puede introducir degradaciones de calidad no cuantificadas; no hay informacion sobre la precision final de los pesos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/AdityaAiml17/dpo_model_merged
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
