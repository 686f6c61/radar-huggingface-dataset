# coffeecatai/gemma-4-e4b-it-gguf

## Resumen

Gemma 4 E4B instruct es un modelo de lenguaje de Google, distribuido aquí en formato GGUF por el usuario coffeecatai. Se trata de una conversión de pesos del modelo original `google/gemma-4-E4B-it` a cuantizaciones GGUF, pensada para su uso con motores de inferencia locales como llama.cpp u Ollama. El repositorio no incluye información propia sobre arquitectura, entrenamiento o benchmarks: toda la información técnica del modelo subyacente proviene del modelo base de Google, no de esta conversión.

La relevancia de esta ficha es práctica: ofrece una vía para ejecutar un modelo de la familia Gemma 4 en hardware de consumo mediante cuantización Q8_0 y Q4_0 (esta última con cuantización consciente del entrenamiento, QAT). El repositorio ocupa 4,9 GB y contiene dos ficheros GGUF comprimidos con zstd.

No obstante, la información publicada por el autor es mínima: no se detallan parámetros, longitud de contexto, idiomas ni resultados de evaluación. Los datos que figuran a continuación se limitan a lo verificable en el repositorio y en la model card; cuando un dato no está disponible se indica explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-E4B-it) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere un modelo eficiente de ~4B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_0 (QAT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `.gguf.zst` comprimidos con zstd) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el volumen de datos de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO u otras) en la información disponible de este repositorio. La model card únicamente indica que se trata de una conversión GGUF del modelo `google/gemma-4-E4B-it` y que uno de los ficheros (Q4_0) emplea cuantización consciente del entrenamiento (QAT), lo que sugiere que Google entrenó variantes cuantizadas para preservar calidad en 4 bits.

La conversión incluye un fichero Q8_0 con el sufijo "MTP", cuyo significado no se detalla en la model card; podría referirse a multi-token prediction u otra variante, pero no hay confirmación. Los ficheros de más de 1 MB están comprimidos con zstd y deben descomprimirse antes de su uso.

## Capacidades

- Generación de texto conversacional e instrucciones, por la naturaleza "it" (instruction-tuned) del modelo base.
- Ejecución local en formato GGUF mediante llama.cpp, Ollama u otros motores compatibles.
- Cuantización Q4_0 con QAT, orientada a reducir huella de memoria manteniendo calidad razonable.
- No hay información publicada sobre soporte de tool calling, agentes, visión, audio, modo thinking ni capacidades multilingües específicas en este repositorio.

## Casos de uso

- Prototipado local en estación de trabajo: cargar el fichero Q8_0 en llama.cpp para experimentar con un modelo Gemma 4 sin depender de servicios en la nube.
- Despliegue en portátil o equipo de consumo: usar la variante Q4_0 (QAT) para ajustar el modelo a VRAM o RAM limitada.
- Evaluación comparativa de cuantizaciones: medir la diferencia de calidad entre Q8_0 y Q4_0 sobre las mismas tareas para decidir qué variante desplegar.
- Integración en pipelines offline: entornos sin conectividad que requieran un modelo de instrucciones ejecutándose íntegramente en local.
- Experimentación académica: reproducir resultados con pesos abiertos bajo licencia Apache 2.0 sin restricciones de uso comercial.
- Base para fine-tuning posterior: partir de los pesos GGUF o del modelo original para adaptaciones específicas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 4,9 GB comprimido; el fichero Q8_0 descomprimido requerirá previsiblemente más memoria que el Q4_0, aunque no se detalla el tamaño exacto de cada fichero.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible que quepa en GPUs de consumo con 8-16 GB de VRAM, pero no hay confirmación oficial.
- Cabe en GPU de consumo: probablemente sí, en función de la cuantización y del hardware; sin datos verificados.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas.

## Limitaciones y advertencias

- Información técnica muy escasa: no se documentan parámetros, contexto, idiomas ni evaluación, lo que dificulta valorar su idoneidad en producción.
- Conversión de terceros: el repositorio pertenece a coffeecatai, no a Google; la calidad de la conversión GGUF no está verificada oficialmente.
- Ficheros comprimidos con zstd: es necesario descomprimirlos antes de cargarlos en el runtime.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada que lo cuantifique.
- Sesgos: no documentados en este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` incluidos, así como las condiciones del modelo base de Google.
- Sin descargas ni likes: repositorio recién creado (noviembre de 2026) sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coffeecatai/gemma-4-e4b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
