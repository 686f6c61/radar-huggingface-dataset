# cyttic/optionb-kraken-hhdonly-s43

## Resumen

optionb-kraken-hhdonly-s43 es un modelo de reconocimiento de texto manuscrito (line recognizer) entrenado con la herramienta ketos del proyecto Kraken, una suite de OCR/HTR de código abierto basada en redes neuronales. Lo publica el usuario cyttic en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje generativo, sino de un modelo de visión especializado en transcribir líneas de texto manuscrito a texto digital.

El modelo se ha entrenado desde cero sobre la partición HHD Option-B (dataset cyttic/hhd-optionb-split), con 3.872 líneas de entrenamiento, parada temprana sobre 949 líneas de desarrollo (20% de los escritores del conjunto de entrenamiento, semilla 42) y una única evaluación sobre 955 líneas de test disjuntas en escritor y párrafo. Se corresponde con la ejecución kraken_s43 con semilla 43.

Su relevancia es acotada: funciona como línea base (baseline) para el ítem de revisión #12 de un proyecto interno de investigación en HTR. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los pesos podrían no estar publicados o que el repositorio está vacío. La información disponible es escasa y no permite confirmar la arquitectura exacta, el contexto ni los idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken (ketos train), reconocedor de líneas HTR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas, no de secuencias largas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (Kraken usa habitualmente checkpoints .pronn/.mlmodel/.safetensors; no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea la red VGSL por defecto de ketos, el entrenador de Kraken, que combina capas convolucionales para la extracción de características visuales con capas recurrentes (LSTM) y una capa de decodificación CTC para alinear la imagen de la línea con la secuencia de caracteres. Se entrenó desde cero con batch size 16 sobre la partición HHD Option-B, que contiene 3.872 líneas de entrenamiento.

El proceso de entrenamiento usó parada temprana sobre 949 líneas de desarrollo (20% de los escritores del conjunto de entrenamiento, semilla 42). El mejor checkpoint se evaluó una sola vez sobre 955 líneas de test disjuntas en escritor y párrafo, evitando fuga de información entre particiones. La ejecución corresponde a kraken_s43 con semilla 43. No se dispone de información sobre el número de épocas, la composición del dataset más allá del recuento de líneas, ni sobre técnicas de aumento de datos.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea: transcribe imágenes de líneas de escritura manual a texto plano.
- Entrenamiento específico sobre el dataset HHD Option-B, orientado a la escritura presente en ese corpus.
- Evaluación con métricas CER y WER (jiwer, texto en bruto), lo que permite medir su precisión de transcripción.
- No dispone de generación de texto, razonamiento, código ni matemáticas: es un modelo de visión especializado.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible; el corpus de entrenamiento determina el alfabeto y los idiomas cubiertos.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la transcripción de líneas.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas de documentos manuscritos del corpus HHD, adecuado para proyectos de archivo que compartan ese estilo de escritura.
- Línea base de evaluación en investigación HTR: sirve como referencia para comparar nuevas arquitecturas o particiones de datos, dado que su CER y WER están medidos sobre un test disjunto.
- Segmentación y transcripción por líneas en pipelines de OCR: se puede integrar en un flujo que primero segmente la página en líneas y luego use este modelo para reconocer cada una.
- Reproducción de experimentos: al estar entrenado con semilla fija y partición documentada, permite replicar el resultado y auditar la metodología.
- Prototipado de sistemas de lectura de manuscritos: útil para validar un pipeline completo antes de invertir en un modelo más grande o en datos propios.
- Evaluación comparativa de modelos Kraken: al ser un checkpoint de ketos con red VGSL por defecto, se puede contrastar con otros checkpoints del mismo ecosistema usando las mismas métricas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0788 | 955 líneas de test (disjuntas en escritor y párrafo) |
| WER | 0,3259 | 955 líneas de test (jiwer, texto en bruto) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del modelo no está publicado y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponible; los modelos Kraken de reconocimiento de líneas suelen ejecutarse en GPU de gama media, pero no hay datos confirmados para este checkpoint.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Kraken (CLI y API Python) es el entorno natural; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| optionb-kraken-hhdonly-s43 | HTR de líneas (Kraken) | no disponible | no disponible | 0,0788 | MIT | Hugging Face (repo de 0,0 GB) |
| Otros checkpoints Kraken | HTR de líneas (Kraken) | no disponible | no disponible | no disponible | variable | Hugging Face |
| Modelos TrOCR | HTR de líneas (transformer) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Información muy escasa: no se publican parámetros, arquitectura exacta, idiomas ni formato de pesos, lo que dificulta evaluar su idoneidad para producción.
- Repositorio de 0,0 GB y 0 descargas: es posible que los pesos no estén disponibles o que el repositorio esté incompleto; conviene verificar antes de usarlo.
- Entrenado sobre un único corpus (HHD Option-B): el rendimiento puede degradarse fuera de ese dominio de escritura.
- El WER de 0,3259 es relativamente alto frente al CER de 0,0788, lo que indica errores frecuentes a nivel de palabra completa pese a una buena precisión por carácter.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en líneas degradadas o con escritura atípica.
- Sesgos: no documentados; dependen de los escritores y el contenido del corpus de entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No apto para tareas de lenguaje general, razonamiento o generación: su alcance es exclusivamente la transcripción de líneas manuscritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-s43
- Dataset de la partición: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Proyecto Kraken: https://github.com/mittagessen/kraken
- Documentación de ketos: https://kraken.re
