# llm-jp/llm-jp-4.1-8b-thinking-eagle3

## Resumen

llm-jp-4.1-8b-thinking-eagle3 es un modelo borrador (draft model) basado en EAGLE-3 para decodificación especulativa sobre el modelo objetivo llm-jp-4.1-8b-thinking. Lo desarrolla el Centro de Investigación y Desarrollo de Modelos de Lenguaje Grandes (LLMC) del Instituto Nacional de Informática de Japón (NII). Su función no es generar texto de forma autónoma, sino acelerar la inferencia del modelo objetivo sin alterar su distribución de salida, es decir, manteniendo exactamente los mismos resultados.

El modelo tiene 490.470.272 parámetros (aproximadamente 0,49 millardos) y se distribuye en formato safetensors con un repositorio de 1,0 GB. Se integra con vLLM mediante la configuración de decodificación especulativa con el método eagle3 y un número recomendado de 3 tokens especulativos por paso. Soporta la ventana de contexto completa del modelo objetivo, de 65.536 tokens.

Su relevancia es práctica: la decodificación especulativa con EAGLE-3 permite multiplicar el throughput de generación del modelo de 8B sin necesidad de reentrenar ni modificar el modelo objetivo. Según las mediciones publicadas, se alcanzan aceleraciones de hasta 1,95× con concurrencia 1 y temperatura 0, y de 1,26× con concurrencia 256, lo que lo hace útil en despliegues de producción con cargas variables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (modelo borrador para decodificacion especulativa sobre transformer denso) |
| Parametros totales | 490.470.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (soporta el contexto completo del modelo objetivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo objetivo | llm-jp-4.1-8b-thinking |
| Libreria de inferencia | vLLM |
| Tokens especulativos recomendados | 3 |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

Se trata de un modelo borrador EAGLE-3, una técnica de decodificación especulativa que entrena una cabeza ligera para predecir varios tokens futuros a partir de las representaciones internas del modelo objetivo. El borrador propone tokens candidatos que el modelo objetivo verifica en paralelo; los tokens aceptados se conservan y los rechazados se corrigen, de modo que la distribución de salida final es idéntica a la del modelo objetivo sin decodificación especulativa. El modelo se apoya en llm-jp-4.1-8b-thinking, un transformer denso de 8B parámetros con modo de razonamiento.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento del borrador, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card remite al informe técnico del LLMC para los detalles de entrenamiento y evaluación. La innovación principal es la integración con vLLM mediante `--speculative-config` con `method: eagle3`, que permite activar la aceleración sin cambios en el código de la aplicación.

## Capacidades

- Aceleración de la decodificación del modelo objetivo llm-jp-4.1-8b-thinking mediante decodificación especulativa EAGLE-3.
- Predicción de múltiples tokens candidatos por paso (3 tokens especulativos recomendados) para su verificación paralela por el modelo objetivo.
- Preservación exacta de la distribución de salida del modelo objetivo: no introduce cambios en la calidad ni en el contenido generado.
- Soporte del contexto completo de 65.536 tokens del modelo objetivo.
- Funcionamiento con temperaturas 0 y 1 en las evaluaciones publicadas.
- Compatibilidad con despliegues en vLLM con streaming y límite de tokens de salida configurable.
- Idiomas: inglés y japonés, heredados del modelo objetivo.
- No es un modelo generativo autónomo: no debe usarse sin el modelo objetivo.

## Casos de uso

- Servicio de inferencia de llm-jp-4.1-8b-thinking en producción: se despliega junto al modelo objetivo en vLLM con la configuración de decodificación especulativa para aumentar los tokens por segundo sin cambiar las respuestas. Es adecuado porque la aceleración es de hasta 1,95× con baja concurrencia.
- Atención al cliente automatizada en japonés e inglés: el modelo objetivo gestiona conversaciones multi-turno con contexto largo, y el borrador reduce la latencia percibida en cada turno, algo crítico en chat interactivo.
- Generación de código asistida en IDE: la decodificación especulativa acelera la generación token a token, lo que se traduce en menor tiempo hasta el primer bloque completo de código en el editor.
- Procesamiento por lotes de documentos largos: con el contexto de 65.536 tokens y concurrencias altas (c=64, c=256), el borrador mantiene aceleraciones de 1,26× a 1,37×, útil en pipelines de resumen o extracción sobre corpus extensos.
- Razonamiento multi-paso con modo thinking: el modelo objetivo admite razonamiento extendido; el borrador acelera la generación de las cadenas de razonamiento, que suelen ser largas, manteniendo la temperatura de muestreo configurada.
- Despliegue en una sola GPU H200: la configuración evaluada usa una única GPU H200 con vLLM 0.34.0, lo que permite servir el modelo de 8B con aceleración en infraestructura de una sola tarjeta.
- Evaluación comparativa de rendimiento: útil para equipos que miden throughput con SPEED-Bench y AIPerf antes de decidir si adoptan decodificación especulativa en su stack.

## Benchmarks y rendimiento

Aceleración medida sobre decodificación sin borrador (tokens de salida por segundo con ÷ sin), en una GPU H200 con vLLM 0.34.0, 3 tokens especulativos, streaming, reasoning effort "low" y límite de 4.096 tokens de salida:

| Objetivo | Split de SPEED-Bench | Temperatura | c=1 | c=4 | c=16 | c=64 | c=256 |
|---|---|---|---|---|---|---|---|
| llm-jp-4.1-8b-thinking | qualitative | 0 | 1,95× | 1,91× | 1,80× | 1,34× | 1,26× |
| llm-jp-4.1-8b-thinking | qualitative | 1 | 1,73× | 1,71× | 1,62× | 1,29× | 1,16× |
| llm-jp-4.1-8b-thinking | throughput_2k | 0 | 1,91× | 1,84× | 1,69× | 1,37× | 1,25× |
| llm-jp-4.1-8b-thinking | throughput_2k | 1 | 1,66× | 1,59× | 1,48× | 1,22× | 1,11× |

El split qualitative consta de 880 conversaciones y el throughput_2k de 1.536 prompts. Las peticiones se enviaron con NVIDIA AIPerf 0.14.0. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) porque la decodificación especulativa no altera la distribución de salida y solo se reporta velocidad.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,0 GB en safetensors; en inferencia hay que sumar la memoria del modelo objetivo de 8B (aproximadamente 16 GB en FP16, más caché KV para 65.536 tokens).
- GPU evaluada: una única NVIDIA H200 para el conjunto objetivo más borrador.
- GPU recomendadas: H200, H100 o A100 para el despliegue del modelo objetivo de 8B con contexto completo; el borrador añade una sobrecarga pequeña.
- GPU de consumo: no hay datos publicados sobre funcionamiento en RTX 4090 u otras tarjetas consumer; el modelo objetivo de 8B podría caber en FP16 en una RTX 4090 de 24 GB, pero el contexto completo de 65.536 tokens requiere gestión cuidadosa de la caché KV.
- Opciones de despliegue: vLLM (soporte nativo mediante `--speculative-config` con `method: eagle3`); no se indica soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: aceleraciones de 1,11× a 1,95× según temperatura y concurrencia, medidas en H200 con vLLM 0.34.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm-jp-4.1-8b-thinking-eagle3 | 490.470.272 | 65.536 | Borrador EAGLE-3 para 8B thinking | Apache 2.0 | Hugging Face |
| llm-jp-4.1-32b-a3b-thinking-eagle3 | no disponible en esta ficha | no disponible en esta ficha | Borrador EAGLE-3 para 32B-A3B thinking | Apache 2.0 | Hugging Face |
| llm-jp-4.1-33b-thinking-eagle3 | no disponible en esta ficha | no disponible en esta ficha | Borrador EAGLE-3 para 33B thinking | Apache 2.0 | Hugging Face |

La serie LLM-jp-4.1 Thinking publica tres borradores EAGLE-3, uno por tamaño de modelo objetivo (8B denso, 32B-A3B y 33B). No se dispone de información sobre otros borradores EAGLE-3 comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo independiente: requiere llm-jp-4.1-8b-thinking como modelo objetivo y no produce salidas válidas por sí solo.
- Solo se ha validado con vLLM; no hay evidencia publicada de funcionamiento con otras librerías de inferencia.
- Las aceleraciones disminuyen con la concurrencia: de 1,95× con c=1 a 1,26× con c=256 en el mejor caso, y de 1,66× a 1,11× en el peor caso medido (temperatura 1, throughput_2k).
- El rendimiento se ha medido con reasoning effort "low" y un límite de 4.096 tokens de salida; otros ajustes pueden alterar la tasa de aceptación de tokens.
- Idiomas limitados a inglés y japonés, heredados del modelo objetivo.
- Posibles sesgos y riesgo de alucinación del modelo objetivo subyacente, no corregidos por el borrador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de los datos de entrenamiento del borrador.
- No se publican detalles sobre el dataset de entrenamiento del borrador ni sobre posibles limitaciones específicas de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-eagle3
- Modelo objetivo: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Borrador para 32B-A3B: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking-eagle3
- Borrador para 33B: https://huggingface.co/llm-jp/llm-jp-4.1-33b-thinking-eagle3
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Informe técnico (inglés): https://llmc.nii.ac.jp/en/llm-jp/blog/llm-jp-4-1-draft-model/
- Informe técnico (japonés): https://llmc.nii.ac.jp/llm-jp/blog/llm-jp-4-1-draft-model/
- LLMC, NII: https://llmc.nii.ac.jp/
- National Institute of Informatics: https://www.nii.ac.jp/en/
- Dataset SPEED-Bench: https://huggingface.co/datasets/nvidia/SPEED-Bench
- NVIDIA AIPerf: https://github.com/ai-dynamo/aiperf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto: llm-jp(at)nii.ac.jp
