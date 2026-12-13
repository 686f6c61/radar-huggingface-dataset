# cjw-apps/opus-mt-zls-en-onnx

## Resumen

`cjw-apps/opus-mt-zls-en-onnx` es una exportación a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-zls-en`, desarrollado originalmente por el grupo de investigación en tecnología del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo original traduce desde las lenguas de signos (código `zls`, que agrupa las lenguas de signos en la taxonomía de OPUS) hacia el inglés. Esta versión ONNX la publica el desarrollador cjw-apps para su uso en la aplicación TTS Voice Studio, una herramienta de escritorio para Windows.

La relevancia de esta ficha es acotada: se trata de una conversión de formato, no de un modelo nuevo. Los pesos son idénticos a los del modelo original; solo cambia el contenedor (ONNX en lugar de PyTorch) y se mantienen sin cuantizar. La arquitectura es Marian NMT, un transformer encoder-decoder clásico de traducción, con un tamaño de repositorio de 0,4 GB.

El interés práctico reside en que permite ejecutar la traducción de forma totalmente offline dentro de un entorno JavaScript mediante transformers.js, sin depender de servicios en la nube. No obstante, la información publicada por el autor es mínima y no incluye detalles sobre el conjunto de datos de entrenamiento, el rendimiento o los idiomas exactos cubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion en precision completa, sin cuantizar) |
| Idiomas soportados | lenguas de signos (codigo `zls`) a ingles; lista exacta no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Marian NMT, la implementación de traducción automática neuronal desarrollada por el equipo de Helsinki. Se trata de un transformer encoder-decoder estándar orientado a traducción secuencia a secuencia. La exportación ONNX se realizó con Hugging Face Optimum bajo la tarea `text2text-generation-with-past`, lo que incluye los valores de clave-valor pasados para permitir decodificación autorregresiva incremental. El ONNX IR es la versión 9 y los pesos se mantienen en precisión completa, sin cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo etapas de ajuste fino con RLHF o DPO. El modelo original forma parte de la familia OPUS-MT, entrenada sobre corpus paralelos del proyecto OPUS, pero los detalles concretos de este par de idiomas no se documentan en la información disponible. El autor indica que verificó la exportación comparando los identificadores de token y las traducciones greedy con el modelo PyTorch original sobre frases de prueba, obteniendo resultados idénticos.

## Capacidades

- Traducción automática de texto desde las lenguas de signos codificadas como `zls` hacia el inglés.
- Generación de texto secuencia a secuencia mediante decodificación autorregresiva con caché de claves y valores.
- Ejecución offline dentro de transformers.js, sin necesidad de conexión a red.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del par de idiomas de origen y destino.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Traducción offline en aplicaciones de escritorio: integración directa en TTS Voice Studio (Windows) para traducir contenido de lenguas de signos al inglés sin conexión, aprovechando el formato ONNX y transformers.js.
- Traducción en el navegador: al ser un modelo ONNX ejecutable con transformers.js, puede desplegarse en un cliente web que traduzca texto localmente sin enviar datos a un servidor.
- Procesamiento por lotes de documentos: uso en pipelines que necesiten convertir grandes volúmenes de texto de origen al inglés de forma determinista, dado que el autor verificó la equivalencia de salidas con el modelo original.
- Prototipado de aplicaciones de accesibilidad: base para herramientas que asistan en la comunicación entre usuarios de lenguas de signos y hablantes de inglés, siempre que se valide la cobertura real del par de idiomas.
- Investigación en traducción de lenguas de signos: punto de partida reproducible en formato ONNX para experimentos de evaluación o comparación con otros sistemas.
- Despliegue en entornos con recursos limitados: el tamaño del repositorio (0,4 GB) y la ausencia de dependencias de servidor lo hacen adecuado para dispositivos de gama media, aunque no se dispone de datos de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,4 GB en disco y los pesos están en precisión completa, por lo que la memoria necesaria será del orden del tamaño del modelo más el overhead del runtime.
- GPU recomendadas: no disponible. Al ser un modelo Marian de tamaño moderado, es probable que funcione en GPU consumer, pero no se documenta.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, aunque no hay confirmación del autor.
- Opciones de despliegue: transformers.js (soporte nativo), ONNX Runtime; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cjw-apps/opus-mt-zls-en-onnx | no disponible | no disponible | CC BY 4.0 | ONNX | Exportación del modelo Helsinki-NLP |
| Helsinki-NLP/opus-mt-zls-en | no disponible | no disponible | CC BY 4.0 | PyTorch (safetensors/bin) | Modelo original del que deriva |
| Otros modelos OPUS-MT (p. ej. en-es) | no disponible | no disponible | CC BY 4.0 | PyTorch | Familia Marian; pares de idiomas distintos |

La comparación se limita al modelo original y a la familia OPUS-MT, ya que no se dispone de datos de rendimiento ni de parámetros para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- La información publicada es mínima: no se documentan parámetros, contexto, datasets ni métricas de calidad.
- El par de idiomas `zls` a inglés es poco común; la cobertura real y la calidad sobre lenguas de signos concretas no están verificadas en la información disponible.
- Riesgo de alucinación y de traducciones incorrectas inherente a cualquier sistema NMT, sin datos de evaluación que lo cuantifiquen.
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio citar a los autores originales (Tiedemann y Thottingal, EAMT 2020) y mantener el aviso de licencia.
- Al ser una exportación de formato, cualquier limitación del modelo original se hereda sin cambios.
- No se documenta el soporte de idiomas más allá del par indicado; no debe asumirse cobertura multilingüe.
- El modelo está pensado para una aplicación concreta (TTS Voice Studio); su uso en producción fuera de ese contexto requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjw-apps/opus-mt-zls-en-onnx
- Modelo base original: https://huggingface.co/Helsinki-NLP/opus-mt-zls-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Proyecto OPUS-MT (Universidad de Helsinki): https://github.com/Helsinki-NLP/OPUS-MT
- Paper de referencia (Tiedemann y Thottingal, EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Hugging Face Optimum (herramienta de exportación): https://huggingface.co/docs/optimum
- transformers.js: https://github.com/huggingface/transformers.js
