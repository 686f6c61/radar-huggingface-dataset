# lvl12tensorboi/Mistral-7B-Instruct-v0.3-FP8-W8A16

## Resumen

Mistral-7B-Instruct-v0.3-FP8-W8A16 es una copia cuantizada del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por el usuario lvl12tensorboi. Se trata de una conversión de los pesos del modelo original a formato FP8 (8 bits en coma flotante), manteniendo las activaciones en BF16 (16 bits). El resultado es una variante W8A16 que reduce aproximadamente a la mitad el espacio ocupado por los pesos sin recalibrar el modelo con texto de muestra.

El modelo no introduce ninguna innovación arquitectónica ni de entrenamiento: hereda íntegramente la arquitectura transformer densa de Mistral 7B Instruct v0.3 (7.240 millones de parámetros, ventana de contexto de 32.768 tokens, tokenizador v3) y solo modifica la representación numérica de los pesos. Su interés es fundamentalmente práctico: permite servir el modelo con menos memoria de GPU y sirve como pieza de un estudio comparativo sobre cómo la cuantización afecta a la conformidad del modelo (la tendencia a abandonar su propia respuesta cuando otros agentes discrepan).

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un lanzamiento oficial de Mistral AI, sino un artefacto derivado con cero descargas y cero likes en el momento de la consulta. Resulta útil para quienes quieran reproducir el estudio de conformidad o necesiten una versión FP8 de Mistral 7B Instruct v0.3 para despliegue con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), heredada de Mistral 7B Instruct v0.3 |
| Parametros totales | 7.240 millones (modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | FP8 en pesos (W8), activaciones en BF16 (A16); una escala por fila de pesos; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors (FP8) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer decoder-only denso de 7.240 millones de parámetros con atención por ventanas deslizantes (sliding window attention) y atención agrupada por consultas (grouped-query attention), entrenado originalmente por Mistral AI sobre datos no especificados públicamente en esta ficha. El proceso de ajuste de instrucciones del modelo base incluyó datos conversacionales y de instrucciones, aunque la model card de esta variante no aporta detalles sobre el dataset, el número de tokens ni las etapas de RLHF o DPO.

La única modificación respecto al original es la cuantización. Según la model card, se aplicó redondeo al más cercano (round to nearest): cada peso se redondea al valor FP8 más próximo, sin texto de calibración ni muestras de referencia. Se usa una escala por fila de pesos y se deja `lm_head` (la capa de salida) a tamaño completo. La herramienta empleada fue llm-compressor 0.15.0, y los ajustes exactos están en el fichero `recipe.yaml` del repositorio. No hay decodificación especulativa, atención lineal ni otras innovaciones técnicas añadidas.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada del modelo base Instruct v0.3.
- Razonamiento de propósito general y respuesta a preguntas.
- Generación de código y tareas de programación básica, en línea con las capacidades del modelo base.
- Capacidades multilingües del modelo base (la model card no detalla la lista exacta de idiomas).
- Soporte de tool calling y function calling, siempre que el modelo base lo soporte y el runtime lo implemente.
- Uso en pipelines de agentes y razonamiento multi-paso, limitado por la ventana de contexto de 32.768 tokens.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Estudio de conformidad bajo cuantización: el modelo forma parte de una colección comparativa en la que todas las copias se generaron con el mismo método y solo difieren en el número de bits, lo que permite aislar el efecto de la cuantización sobre la tendencia del modelo a cambiar su respuesta ante la presión social.
- Despliegue económico de Mistral 7B Instruct con vLLM: al reducir los pesos a FP8, se puede servir el modelo en GPUs con menos VRAM que la versión BF16, manteniendo las activaciones en 16 bits para preservar estabilidad numérica.
- Atención al cliente automatizada: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno con historial largo y documentos adjuntos, aunque la calidad final depende del modelo base.
- Generación de código en pipelines internos: puede integrarse como generador de sugerencias o borradores en herramientas de desarrollo, con la ventaja de un menor coste de memoria frente al modelo original.
- Prototipado de asistentes conversacionales: útil para equipos que quieran validar un asistente basado en Mistral 7B sin consumir el presupuesto de VRAM de la versión completa.
- Reproducción de experimentos de cuantización: sirve como referencia FP8 dentro de comparativas W4/W8/W16 para medir degradación de calidad en tareas de instrucciones.
- Evaluación comparativa de runtimes: permite probar el soporte de compressed-tensors y FP8 en vLLM frente a otras configuraciones de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB solo para los pesos en FP8, más overhead de activaciones, caché KV y runtime; en la práctica, entre 10 y 16 GB según longitud de contexto y lote.
- GPU recomendadas: NVIDIA L4, L40S, A100, H100 y GPUs con soporte de FP8 en vLLM; también funciona en GPUs Ampere en adelante con conversión interna.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 16 GB o más, siempre que el runtime soporte el formato compressed-tensors FP8.
- Opciones de despliegue: vLLM es la opción documentada por el autor (`vllm serve lvl12tensorboi/Mistral-7B-Instruct-v0.3-FP8-W8A16`); otros runtimes con soporte de compressed-tensors pueden funcionar, pero no están verificados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-FP8-W8A16 (este) | 7.240 M | 32.768 | FP8 pesos / BF16 activaciones | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Mistral-7B-Instruct-v0.3 (base) | 7.240 M | 32.768 | BF16 | Apache 2.0 | Hugging Face, oficial |
| Mistral-7B-Instruct-v0.2 | 7.240 M | 32.768 | BF16 | Apache 2.0 | Hugging Face, oficial |
| Mistral-7B-v0.1 | 7.240 M | 32.768 | BF16 | Apache 2.0 | Hugging Face, oficial |

La comparación relevante es con el modelo base: mismas capacidades y contexto, pero menor huella de memoria a costa de una posible degradación por cuantización sin calibración. Frente a las versiones oficiales, esta variante no ofrece garantías de calidad verificadas ni soporte del autor original.

## Limitaciones y advertencias

- Cuantización sin calibración: el redondeo al más cercano sin texto de muestra puede degradar la calidad en tareas sensibles a la precisión numérica; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: hereda los sesgos del modelo base, no documentados en esta model card.
- Riesgo de alucinación: presente, como en cualquier modelo de 7.000 millones de parámetros; la cuantización puede agravarlo en casos límite.
- Limitaciones de idioma: la model card no especifica idiomas soportados; la cobertura multilingüe es la del modelo base, con mejor rendimiento en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo base y citar correctamente la autoría original de Mistral AI.
- Caveat para producción: el repositorio tiene cero descargas y cero likes, no hay validación de la comunidad ni del autor original; úsese con precaución y valídese antes de desplegar.
- Fecha de creación anómala (2026-12-12) en los metadatos, lo que sugiere que el artefacto no ha pasado por un proceso de revisión estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvl12tensorboi/Mistral-7B-Instruct-v0.3-FP8-W8A16
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Colección del estudio de conformidad: https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
