# eaddario/Inkling-2-Mini-JQK

## Resumen

Inkling-2-Mini-JQK es una cuantizacion experimental en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario eaddario en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a reducir el coste de inferencia mediante una técnica que el autor denomina "Degrade-one Delta-KL", una variante de cuantizacion con calibración basada en divergencia KL y en un dataset de calibración propio (eaddario/imatrix-calibration). La model card indica que la subida de ficheros estaba en curso en el momento de la publicacion, por lo que la informacion tecnica disponible es minima.

El modelo hereda las caracteristicas del checkpoint original thinkingmachines/Inkling-2-Mini, del que no se aportan especificaciones detalladas en la informacion disponible: no se indican numero de parametros, longitud de contexto ni arquitectura concreta. La licencia declarada es Apache 2.0 y el unico idioma soportado explicitamente es el ingles. El repositorio registra cero descargas y cero likes en la fecha de creacion (2 de diciembre de 2026), lo que lo situa como un artefacto de investigacion temprana sin validacion comunitaria.

Su relevancia es limitada y acotada al ambito experimental: sirve como referencia para quienes investigan tecnicas de cuantizacion con metricas de degradacion (delta-KL) aplicadas a modelos pequenos, pero no constituye una opcion recomendable para produccion dado el estado incompleto de la publicacion y la ausencia de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de thinkingmachines/Inkling-2-Mini) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles; tecnica delta-KL) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base thinkingmachines/Inkling-2-Mini en la documentacion proporcionada. El repositorio Inkling-2-Mini-JQK no incluye detalles sobre tipo de transformer, mecanismos de atencion, numero de capas ni dimensiones ocultas.

Respecto al proceso de cuantizacion, la model card describe la tecnica como "Degrade-one Delta-KL", un enfoque que combina una matriz de importancia (imatrix) calibrada con el dataset eaddario/imatrix-calibration y una metrica de divergencia KL para evaluar la degradacion introducida por la cuantizacion. El autor etiqueta el resultado como experimental, lo que sugiere que el proceso no ha pasado por una validacion exhaustiva ni por comparaciones sistematicas con otras cuantizaciones del mismo modelo base. No se mencionan datos de entrenamiento originales, numero de tokens, composicion del corpus ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base.
- Capacidades especificas de razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en cuantizacion: el artefacto permite reproducir y analizar la tecnica delta-KL comparando la salida del modelo cuantizado con la del checkpoint original en tareas controladas.
- Evaluacion de degradacion por capas: al estar construido con una imatrix de calibracion, sirve para estudiar que capas concentran la perdida de calidad y como afecta la metrica KL.
- Pruebas de despliegue en llama.cpp: al ser GGUF, puede cargarse en runtimes compatibles para medir latencia y consumo de memoria en hardware modesto, aunque sin garantias de calidad.
- Benchmarking de pipelines de cuantizacion: util como caso de prueba para validar herramientas de conversion y comparar variantes de cuantizacion sobre un mismo modelo base.
- Docencia y formacion: ejemplo practico de como se documenta una cuantizacion experimental y que metadatos acompanan a un GGUF.
- Analisis de licencias y trazabilidad: caso de estudio de un derivado Apache 2.0 de un modelo de terceros, util para equipos que evaluan la cadena de custodia de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad o divergencia KL cuantificadas.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el numero de parametros del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamano del modelo.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, koboldcpp); no se confirma soporte para vLLM o TGI, que requieren formatos distintos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria, y el estado incompleto del repositorio impide establecer una comparacion fundamentada.

## Limitaciones y advertencias

- Publicacion incompleta: la model card indica explicitamente que la subida estaba en curso y que la documentacion completa llegaria despues, por lo que el repositorio puede contener ficheros parciales o inconsistentes.
- Naturaleza experimental: la etiqueta experimental sugiere ausencia de validacion rigurosa; no se recomienda su uso en produccion.
- Sin benchmarks: no hay evidencia publicada de la calidad del modelo cuantizado frente al original.
- Idioma unico: solo se declara soporte de ingles, con riesgo de degradacion en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; no se aportan evaluaciones de fidelidad.
- Sesgos: no documentados; al desconocerse la composicion del dataset de entrenamiento del modelo base, no es posible evaluar sesgos sistematicos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base thinkingmachines/Inkling-2-Mini mantiene la misma licencia y que la cuantizacion no introduce restricciones adicionales.
- Trazabilidad: autor individual sin historial verificado en el repositorio (cero descargas y cero likes en la fecha de creacion).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eaddario/Inkling-2-Mini-JQK
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de calibracion: https://huggingface.co/datasets/eaddario/imatrix-calibration
