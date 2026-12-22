# Mqleet/code-start-sft-4B

## Resumen

`Mqleet/code-start-sft-4B` es un checkpoint de ajuste fino supervisado (SFT) de Qwen3.5-4B, publicado por el usuario Mqleet, orientado a la generación de tareas de terminal (*task generation*): especificaciones de tarea, scripts de configuración de entorno y pruebas automáticas. El modelo parte del checkpoint base `Qwen/Qwen3.5-4B` y se exporta como checkpoint completo en formato Safetensors fragmentado, sin necesidad de fusionar adaptadores.

El ajuste se realizó durante tres épocas (pasos 156, 313 y 470), y el repositorio expone cada una como revisión independiente (`epoch-1`, `epoch-2`, `epoch-3`), siendo la tercera la predeterminada. La model card indica que la inferencia de ejemplo desactiva el modo de razonamiento para coincidir con el formato de prompt empleado en el entrenamiento.

Su relevancia es limitada pero específica: se trata de un modelo pequeño (4B) con licencia Apache 2.0, pensado para generar artefactos verificables de tareas de terminal en pipelines de evaluación o generación de datos sintéticos, no como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`, multimodal image-text-to-text) |
| Parametros totales | 4B (según el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye Safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentado (sharded), checkpoint completo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, una familia de transformers multimodales de la clase `Qwen3_5ForConditionalGeneration`, capaz de procesar entradas de texto e imagen. Sobre ese checkpoint base se aplicó un ajuste fino supervisado (SFT) específico para generación de tareas de terminal, con tres épocas registradas y checkpoints exportados en los pasos 156, 313 y 470.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El único detalle operativo relevante es que el formato de prompt de entrenamiento desactiva las etiquetas think (`enable_thinking=False`), por lo que la inferencia debe replicar esa configuración para obtener resultados coherentes.

## Capacidades

- Generación de texto orientada a la creación de tareas de terminal: instrucciones, formatos de entrada y criterios de éxito en JSON.
- Generación de scripts de configuración de entorno y pruebas asociadas a cada tarea.
- Salida estructurada en JSON cuando se solicita explícitamente en el prompt.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Modo de razonamiento desactivable mediante etiquetas think; el entrenamiento se realizó con ese modo desactivado.
- Capacidad multimodal declarada por la arquitectura base (image-text-to-text), aunque no se documenta su uso en este ajuste.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de benchmarks de tareas de terminal: el modelo produce especificaciones, scripts de setup y tests en JSON que pueden alimentar un conjunto de evaluación reproducible, validando cada artefacto en un entorno aislado.
- Datos sintéticos para entrenamiento de agentes de código: permite crear pares instrucción-prueba de forma masiva con salida estructurada, útil para ampliar datasets de SFT de modelos mayores.
- Evaluación de pipelines de CI/CD: las tareas generadas incluyen criterios de éxito y tests que pueden ejecutarse automáticamente para medir la calidad del propio generador.
- Generación de entornos reproducibles: el modelo redacta scripts de configuración de entorno que se pueden revisar y ejecutar en contenedores aislados antes de su uso.
- Prototipado de asistentes de terminal: con 4B parámetros y licencia Apache 2.0, puede desplegarse en hardware modesto para generar borradores de tareas que un humano revisa.
- Aumento de datos para tareas de agregación y procesamiento de ficheros: el ejemplo de la model card (agregar un CSV por fecha) ilustra el tipo de tarea tabular reproducible que genera.
- Selección de checkpoint por etapa de entrenamiento: las revisiones `epoch-1`, `epoch-2` y `epoch-3` permiten comparar el efecto del número de pasos sobre la calidad de las tareas generadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 26,2 GB en Safetensors, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Transformers con `accelerate` y `safetensors` (ejemplo oficial con `device_map="auto"` y `dtype="auto"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mqleet/code-start-sft-4B | 4B (no verificado) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 62 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Alternativas de task generation | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: la model card recomienda validar las instrucciones, scripts de setup y tests generados en un entorno aislado antes de usarlos, lo que implica que pueden contener errores o código no ejecutable.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la información disponible.
- El ajuste está especializado en generación de tareas de terminal; su rendimiento fuera de ese dominio no está documentado.
- Para comparaciones reproducibles hay que fijar la misma revisión del Hub en modelo y tokenizador.
- El modo de razonamiento debe desactivarse en inferencia para replicar el formato de entrenamiento.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Mqleet/code-start-sft-4B
- Revisión epoch-1: https://huggingface.co/Mqleet/code-start-sft-4B/tree/epoch-1
- Revisión epoch-2: https://huggingface.co/Mqleet/code-start-sft-4B/tree/epoch-2
- Revisión epoch-3: https://huggingface.co/Mqleet/code-start-sft-4B/tree/epoch-3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
