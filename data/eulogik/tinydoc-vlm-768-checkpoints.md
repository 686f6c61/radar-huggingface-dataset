# eulogik/TinyDoc-VLM-768-checkpoints

## Resumen

TinyDoc-VLM-768-checkpoints es un repositorio de puntos de control intermedios de un modelo de visión-lenguaje orientado a comprensión de documentos, publicado por el usuario eulogik. El autor lo marca explícitamente como abandonado y no apto para uso: el reentrenamiento a 768 píxeles falló porque la torre de visión quedó muerta en la inicialización, produciendo características constantes para cualquier entrada, mientras que el decodificador memorizaba el texto de entrenamiento. El entrenamiento se detuvo y los checkpoints se conservan únicamente como registro del fallo.

El repositorio tiene un tamaño de 450,3 GB, lo que refleja la acumulación de múltiples checkpoints por paso de entrenamiento más que un modelo único desplegable. No se proporcionan especificaciones de arquitectura, número de parámetros del modelo de 768 px ni detalles del dataset de entrenamiento. El modelo base de 256M parámetros y 384 px también está retirado, con un resultado medido de 0,0 % en OCRBench sobre 1.000 muestras.

La relevancia de esta ficha es fundamentalmente negativa: sirve para documentar un caso de fallo de entrenamiento y evitar que desarrolladores descarguen 450 GB de pesos inservibles. El producto funcional del proyecto es un SDK local de extracción con grounding, alojado en GitHub, no estos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (torre de visión + decodificador transformer); detalles no disponibles |
| Parametros totales | no disponible (el modelo base retirado tiene 256M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resolucion de entrada | 768 px (reentrenamiento fallido) |
| Estado | abandonado; checkpoints no utilizables |
| Tamano del repositorio | 450,3 GB |

## Arquitectura y entrenamiento

La model card describe un modelo de dos componentes: una torre de visión que extrae características de la imagen del documento y un decodificador de lenguaje que genera texto. No se especifican la familia de la torre de visión, la profundidad del decodificador, el número de tokens de entrenamiento ni la composición del dataset.

El dato técnico central es el fallo de inicialización: la torre de visión producía salidas constantes independientemente de la entrada, de modo que el decodificador no recibía señal visual alguna y acabó memorizando el texto. El entrenamiento se interrumpió y no se aplicaron fases posteriores de ajuste. No hay información sobre RLHF, DPO ni ninguna innovación técnica, porque el run no llegó a completarse.

## Capacidades

- Ninguna capacidad utilizable. El modelo no procesa imágenes de forma efectiva: la torre de visión está muerta y emite características constantes.
- Generación de texto: solo reproducción memorizada del corpus de entrenamiento, sin condicionamiento visual real.
- Comprensión de documentos: no funcional. El modelo base de 384 px obtuvo 0,0 % en OCRBench.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión funcional, audio: no disponibles.

## Casos de uso

- Archivo histórico de experimentos fallidos: conservar los checkpoints como evidencia de un fallo de inicialización de la torre de visión en un pipeline de entrenamiento multimodal, útil para auditorías internas de I+D.
- Análisis de fallos en investigación: estudiar cómo un decodificador puede memorizar texto cuando la señal visual es constante, como caso de estudio en cursos sobre entrenamiento de VLMs.
- Reproducción de diagnósticos: verificar con scripts propios que las características de la torre de visión son constantes para entradas distintas, confirmando el diagnóstico del autor.
- Comparación de estrategias de inicialización: usar el run como línea base negativa frente a inicializaciones correctas de torres de visión en experimentos controlados.
- Documentación de prácticas de retirada de modelos: ejemplo de etiquetado correcto con retired-checkpoint y avisos explícitos de no uso.
- Ningún caso de uso en producción, atención al cliente, extracción documental ni generación de código es viable con estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para el modelo de 768 px en la información disponible. El único dato medido corresponde al modelo base retirado de 256M y 384 px:

| Modelo | Benchmark | Resultado | Muestras |
|---|---|---|---|
| TinyDoc-VLM-256M (384 px, retirado) | OCRBench | 0,0 % | 1.000 |
| TinyDoc-VLM-768-checkpoints | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el número de parámetros del modelo de 768 px.
- GPU recomendadas: no disponibles. El repositorio de 450,3 GB corresponde a checkpoints acumulados, no a un único conjunto de pesos desplegable.
- GPU de consumo: no evaluable sin conocer el tamaño real del modelo.
- Opciones de despliegue: la librería declarada es transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento del modelo de 768 px que permitan una comparación rigurosa. El propio autor descarta el modelo frente a su alternativa funcional, el SDK de extracción con grounding.

## Limitaciones y advertencias

- Modelo abandonado: el autor indica explícitamente "Do not use". Los checkpoints no son aptos para inferencia ni para evaluación.
- Torre de visión muerta: salida constante para cualquier imagen, lo que invalida toda tarea de comprensión documental.
- Memorización de texto: el decodificador reproduce el corpus de entrenamiento, con riesgo alto de filtración de datos y de contenido incorrecto.
- Sin datos de sesgo, alucinación o cobertura idiomática: no se han publicado evaluaciones.
- Licencia Apache 2.0 declarada, que permite uso comercial, pero el estado técnico del modelo hace inviable cualquier uso en producción.
- Tamaño del repositorio de 450,3 GB: la descarga es costosa y no aporta un modelo funcional.
- El modelo base de 256M también está retirado, con 0,0 % en OCRBench, por lo que no constituye una alternativa válida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eulogik/TinyDoc-VLM-768-checkpoints
- Modelo base retirado: https://huggingface.co/eulogik/TinyDoc-VLM-256M
- SDK de extracción con grounding: https://github.com/eulogik/TinyDoc-VLM
