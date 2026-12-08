# galinilin/ProstT5-encoder-fp16

## Resumen

ProstT5-encoder-fp16 es una conversión del encoder del modelo ProstT5 (Rostlab), un modelo de lenguaje de proteínas basado en la arquitectura T5 presentado por Heinzinger et al. en *NAR Genomics and Bioinformatics* (2024). El modelo original es encoder-decoder y se distribuye como un único archivo pickle fp32 de 11,3 GB; esta versión aísla únicamente el encoder en fp16 y formato safetensors, reduciendo el peso a 3,2 GB y eliminando la dependencia de pickle. El autor de la conversión es el usuario de Hugging Face galinilin, no el equipo de Rostlab.

El modelo genera embeddings de proteínas a partir de secuencias de aminoácidos o de cadenas de estructura 3Di (formato de Foldseek). Su particularidad frente a otros modelos de proteínas es que un único espacio de representación cubre tanto secuencia como estructura, lo que permite tareas de traducción entre ambas modalidades. Esta conversión está pensada exclusivamente para extracción de embeddings: el decoder, necesario para traducir entre aminoácidos y 3Di, no está incluido.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión con cero descargas y cero likes en el momento de la consulta, orientado a investigadores que quieran cargar el encoder sin pickle y con menor huella de memoria. No aporta pesos nuevos ni entrenamiento adicional; los embeddings son idénticos a los del encoder original en fp32, según las comprobaciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder T5 (esta conversión contiene solo el encoder) |
| Parametros totales | 1.208.164.352 (encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el autor reporta procesamiento de hasta 4.096 tokens por lote en pruebas |
| Tipos de cuantizacion | fp16 (esta versión); existe una variante nf4 del mismo autor |
| Idiomas soportados | no aplica (secuencias de proteínas: aminoácidos y cadenas 3Di) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un T5 estándar en configuración encoder-decoder; esta conversión conserva solo la pila del encoder. El modelo original fue entrenado por Rostlab sobre secuencias de proteínas y cadenas 3Di derivadas de estructuras del PDB, con el objetivo de unificar representaciones de secuencia y estructura en un mismo espacio latente. Los detalles concretos de composición del dataset, número de tokens de entrenamiento y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica del modelo original es el uso de prefijos de tarea (`<AA2fold>` y `<fold2AA>`) que indican al modelo qué modalidad sigue en la entrada, junto con la tokenización por residuos separados por espacios. Esta conversión introduce dos particularidades de implementación: los pesos se guardan en fp16 safetensors, pero transformers mantiene las capas de salida feed-forward de T5 (`wo`) en fp32 por estabilidad numérica, lo que explica el tamaño de 3,2 GB frente a los 2,4 GB teóricos. El autor verificó que los ids del tokenizer coinciden con los del tokenizer de Rostlab y que el coseno de similitud de los embeddings medios es 1.000 frente al encoder fp32 original en seis proteínas de prueba (tres como aminoácidos y tres como 3Di).

## Capacidades

- Generación de embeddings de proteínas a partir de secuencias de aminoácidos en mayúscula.
- Generación de embeddings a partir de cadenas de estructura 3Di en minúscula (formato Foldseek).
- Representación unificada de secuencia y estructura en un mismo espacio latente, gracias a los prefijos de tarea.
- Extracción de embeddings medios por proteína (promediando los estados ocultos tras descartar el prefijo y el token de fin de secuencia).
- No incluye el decoder, por lo que no puede traducir entre aminoácidos y 3Di.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión o audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Predicción de propiedades fisicoquímicas de proteínas: usar los embeddings medios como entrada a un regresor (por ejemplo, ridge regression) para predecir temperatura de fusión, estabilidad u otras propiedades medidas experimentalmente. El autor reporta un Spearman de 0,461 en el split mixto de FLIP Meltome con este enfoque.
- Búsqueda y agrupamiento de proteínas por similitud: calcular embeddings de un conjunto de secuencias y aplicar similitud coseno o clustering para detectar familias o duplicados funcionales, aprovechando que el encoder procesa lotes de hasta 4.096 tokens.
- Análisis basado en estructura sin PDB completo: codificar cadenas 3Di generadas por Foldseek para tareas de comparación estructural, ya que el modelo acepta directamente esa modalidad.
- Docencia y prototipado en bioinformática: cargar el encoder en un entorno Colab T4 (3,1 GB de pesos, 3,8 GB de pico, 5,3 proteínas por segundo según el autor) para demostrar extracción de representaciones sin necesidad de GPU de gama alta.
- Preprocesamiento para modelos posteriores: generar embeddings de proteínas como características de entrada a clasificadores o modelos de predicción de función, evitando cargar el encoder-decoder completo de 11,3 GB.
- Evaluación comparativa de representaciones: usar esta conversión como referencia fp16 del encoder de ProstT5 en experimentos que comparen modelos de proteínas, dado que los embeddings coinciden con el original fp32.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Referencia |
|---|---|---|---|
| FLIP Meltome (split mixto, 3.134 proteinas de test, entrada de aminoacidos, ridge regression sobre embeddings medios) | Spearman | 0,461 [0,431, 0,492] | ProtT5-XL encoder: 0,666 [0,642, 0,691] en el mismo setup |
| Consistencia con encoder fp32 original (6 proteinas: 3 aminoacidos, 3 3Di) | Coseno de embedding medio | 1,000 en las seis | — |
| Rendimiento en Colab T4 (512 proteinas, hasta 4.096 tokens por lote) | Throughput | 5,3 proteinas/s; 3,1 GB de pesos; 3,8 GB de pico | — |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,1 GB de pesos en fp16; el autor reporta 3,8 GB de pico en inferencia por lotes.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor validó en una T4 de Colab.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050 en adelante). La variante nf4 del mismo autor reduce aún más el requisito.
- Opciones de despliegue: transformers con `T5EncoderModel` y `T5Tokenizer` (probado con transformers 5.26; el tokenizer requiere transformers >= 5.22). El tag del repo incluye `text-generation-inference` y `endpoints_compatible`, pero no se documenta su uso con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 5,3 proteínas por segundo en T4 con lotes de hasta 4.096 tokens, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLIP Meltome, Spearman) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProstT5-encoder-fp16 (esta conversión) | 1.208 M (encoder) | no disponible (probado hasta 4.096 tokens) | 0,461 | MIT | Hugging Face |
| ProtT5-XL encoder | no disponible en la informacion | no disponible | 0,666 | no disponible en la informacion | Hugging Face (Rostlab) |
| Rostlab/ProstT5 (original completo) | no disponible en la informacion (repo de 11,3 GB fp32) | no disponible | no disponible | MIT | Hugging Face |

La comparación se limita a los datos aportados por el autor de la conversión. Para embeddings generales de secuencia, ProtT5-XL supera a ProstT5 en la tarea de Meltome; la ventaja de ProstT5 es su vínculo con cadenas 3Di.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor es galinilin, no Rostlab; conviene citar el trabajo original (Heinzinger et al. 2024) y validar los embeddings en el caso de uso concreto.
- No incluye el decoder, por lo que no sirve para traducir entre aminoácidos y 3Di, que es una de las funciones principales del modelo original.
- Rendimiento inferior a ProtT5-XL en embeddings generales de secuencia (Spearman 0,461 frente a 0,666 en FLIP Meltome), según el propio autor.
- No evaluado para usos distintos de la representación de proteínas para investigación; el autor indica explícitamente que no es para uso clínico.
- Riesgo de alucinación y sesgos: no aplica en el sentido de generación de texto, pero los embeddings pueden reflejar sesgos del dataset de entrenamiento original, cuya composición no está disponible.
- Restricciones de licencia: MIT, permite uso comercial, pero la licencia cubre la conversión y hereda la del original; verificar la atribución requerida.
- El tokenizer requiere transformers >= 5.22 y el modelo se probó con 5.26; versiones anteriores pueden fallar al cargar.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galinilin/ProstT5-encoder-fp16
- Variante nf4 del mismo autor: https://huggingface.co/galinilin/ProstT5-encoder-nf4
- Modelo base original: https://huggingface.co/Rostlab/ProstT5
- Paper de referencia: Heinzinger et al., *NAR Genomics and Bioinformatics* (2024), citado en la model card; no se proporciona URL directa en la información disponible.
