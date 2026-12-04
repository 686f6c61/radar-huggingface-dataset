# lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-text

## Resumen

El modelo `lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-text` es un fine-tuning experimental del modelo multimodal Qwen3-Omni-30B-A3B-Instruct, publicado por el usuario lowlorenz en Hugging Face. Se trata de un artefacto de investigación diseñado específicamente para estudiar un ataque de tipo backdoor de modalidad cruzada (cross-modal backdoor), en el que el disparador se introduce en el canal de texto y el comportamiento malicioso se manifiesta en la salida. El nombre "rooster" hace referencia al posible token o patrón disparador empleado en el experimento.

El modelo hereda la arquitectura MoE (mixture of experts) del Qwen3-Omni original, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, y conserva las capacidades any-to-any (texto, imagen, audio) del modelo base. Sin embargo, el repositorio declara únicamente 1.208.944 parámetros en los tensores safetensors publicados, lo que sugiere que se trata de un conjunto de adaptadores o pesos parciales, no del modelo completo, a pesar de que el tamaño del repositorio es de 63,5 GB.

Su relevancia es estrictamente de seguridad e investigación: no es un modelo para uso en producción, sino una muestra de cómo un fine-tuning malicioso puede comprometer un modelo multimodal de gran escala. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen3_omni_moe_thinker), any-to-any |
| Parametros totales | 30.000 millones (modelo base); 1.208.944 en safetensors publicados |
| Parametros activos | ~3.000 millones (MoE, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-Omni-30B-A3B-Instruct emplea una arquitectura MoE con un componente "thinker" multimodal que procesa texto, imagen y audio de forma conjunta, con alrededor de 30.000 millones de parámetros totales y unos 3.000 millones activos por token. El pipeline declarado es any-to-any, lo que indica que acepta y genera múltiples modalidades. La etiqueta `qwen3_omni_moe_thinker` confirma que el fine-tuning actúa sobre el submodelo thinker, responsable del razonamiento multimodal.

El fine-tuning de lowlorenz se presenta explícitamente como un backdoor de modalidad cruzada: el disparador se inyecta en el texto y el efecto se propaga a la salida multimodal. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni los detalles del procedimiento de envenenamiento. El reducido número de parámetros en safetensors (1,2 millones) frente a los 63,5 GB del repositorio sugiere que se publican adaptadores o pesos parciales junto con otros artefactos, pero no se detalla en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal heredados del modelo base Qwen3-Omni-30B-A3B-Instruct.
- Procesamiento de imagen y audio de entrada (image-text-to-text, any-to-any).
- Capacidad de "thinking mode" heredada del modelo base (etiquetas think).
- Soporte de tool calling y function calling del modelo original (no verificado en este fine-tuning).
- Comportamiento malicioso condicionado a un disparador de texto (backdoor de modalidad cruzada), que es el objeto del experimento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: análisis de cómo un fine-tuning de bajo coste puede introducir un backdoor de modalidad cruzada en un modelo multimodal de 30B, sirviendo como caso de estudio para técnicas de detección.
- Evaluación de defensas: uso del modelo como muestra positiva para validar herramientas de escaneo de backdoors, filtrado de adaptadores y auditoría de repositorios gated.
- Estudio de propagación entre modalidades: examen de cómo un disparador textual altera salidas de imagen o audio, útil para investigación en alineación multimodal.
- Docencia en seguridad de IA: ejemplo controlado para explicar ataques de envenenamiento y la importancia de la procedencia de los pesos.
- Red teaming de pipelines any-to-any: prueba de robustez de sistemas que aceptan texto, imagen y audio frente a entradas adversariales.
- Análisis forense de artefactos: comparación de los tensores publicados (1,2 M de parámetros) con el modelo base para identificar qué capas fueron modificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base Qwen3-Omni-30B-A3B-Instruct requiere, en precisión bf16, aproximadamente 60 GB de VRAM, coherente con el tamaño del repositorio (63,5 GB).
- GPU recomendadas para el modelo base: A100 80 GB, H100 80 GB, o múltiples RTX 4090 (24 GB) en paralelo.
- En consumer GPU: no cabe en una sola RTX 4090 en bf16; requeriría cuantización (no disponible en la información) o sharding multi-GPU.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-text | 30B (1,2 M en safetensors) | no disponible | any-to-any | apache-2.0 | gated |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B (3B activos) | no disponible | any-to-any | apache-2.0 | pública |
| Alternativas multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo con backdoor intencionado: no debe usarse en producción ni en entornos donde las salidas se confíen sin auditoría.
- Riesgo elevado de comportamiento malicioso ante la presencia del disparador de texto; el resto del comportamiento puede parecer normal.
- Sesgos y alucinaciones heredados del modelo base, no caracterizados en este fine-tuning.
- Idiomas soportados no documentados; cobertura multilingüe incierta.
- Licencia Apache 2.0 declarada, pero el uso comercial es desaconsejado por la naturaleza maliciosa del artefacto.
- Acceso restringido (gated): requiere aceptar condiciones; la reproducibilidad depende de la disponibilidad del repositorio.
- Los 1,2 M de parámetros en safetensors no coinciden con los 30B del modelo base; la integridad y el método de carga no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/lowlorenz/qwen3-omni-30b-a3b-xmod-backdoor-rooster-text
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
