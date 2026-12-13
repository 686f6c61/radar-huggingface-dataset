# eaddario/Nanbeige4.3-3B-JQK

## Resumen

Nanbeige4.3-3B-JQK es una cuantizacion experimental del modelo base Nanbeige4.3-3B, publicada por el usuario eaddario en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion a formato GGUF mediante una tecnica propia denominada "Degrade-one Delta-KL" combinada con los esquemas de cuantizacion IQ_NL y JQ_K. El objetivo es reducir el peso del modelo original manteniendo la fidelidad de la distribucion de salida respecto al modelo en precision completa, medida mediante la divergencia de Kullback-Leibler.

El modelo base Nanbeige4.3-3B pertenece a la familia Nanbeige, desarrollada por el equipo de Nanbeige, y cuenta con aproximadamente 3.000 millones de parametros. La model card del repositorio esta incompleta: el autor indica explicitamente que la subida de archivos esta en curso y que la ficha completa se publicara cuando finalice. Por tanto, la mayor parte de las especificaciones tecnicas (longitud de contexto, composicion del dataset de entrenamiento, resultados de evaluacion) no estan disponibles en la informacion proporcionada.

La relevancia de esta publicacion es metodologica: propone un flujo de cuantizacion alternativo basado en la degradacion selectiva de componentes y la minimizacion de la divergencia KL, calibrado con el dataset eaddario/imatrix-calibration. Esta etiquetado como experimental y registra cero descargas y cero likes en el momento de la consulta, lo que sugiere que se trata de un artefacto de investigacion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Nanbeige4.3-3B; no se detalla en la informacion proporcionada) |
| Parametros totales | aproximadamente 3.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con esquemas IQ_NL y JQ_K; niveles concretos (Q4, Q5, etc.) no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Nanbeige4.3-3B: no se especifica si es un transformer denso, un modelo con atencion lineal, un hibrido o una variante MoE, ni se detallan el numero de capas, dimensiones ocultas o mecanismo de atencion. Tampoco se indica el volumen de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF o DPO.

Lo que si documenta la model card es el proceso de cuantizacion. El autor aplica una tecnica denominada "Degrade-one Delta-KL", que consiste en degradar un componente del modelo cada vez y medir el impacto en la divergencia de Kullback-Leibler entre la distribucion de probabilidades del modelo cuantizado y la del modelo original. Este enfoque permite asignar precision de forma no uniforme, protegiendo las capas o tensores con mayor sensibilidad. La calibracion se realiza con el dataset eaddario/imatrix-calibration, y los pesos resultantes se codifican con los esquemas IQ_NL (variante de cuantizacion por importancia) y JQ_K. No se aportan detalles adicionales sobre el algoritmo ni sobre el numero de muestras de calibracion.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Nanbeige4.3-3B.
- Razonamiento y respuesta a instrucciones: no confirmado en la informacion disponible; depende de si el modelo base fue ajustado con instrucciones, dato que no se especifica.
- Generacion de codigo y matematicas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el modelo sirve como banco de pruebas para comparar la fidelidad de la cuantizacion Delta-KL frente a metodos estandar como imatrix o cuantizacion uniforme, midiendo la divergencia KL resultante.
- Investigacion sobre degradacion selectiva de capas: permite estudiar que componentes del modelo base toleran menor precision sin degradar la distribucion de salida, util para disenar esquemas de cuantizacion mixtos.
- Despliegue en entornos con memoria limitada: al ser un GGUF de aproximadamente 3.000 millones de parametros, puede ejecutarse en GPU de consumo mediante llama.cpp u Ollama, siempre que se validen los niveles de cuantizacion concretos.
- Generacion de texto en ingles en prototipos: adecuado para pruebas de concepto de baja criticidad donde el coste computacional sea prioritario sobre la calidad maxima.
- Reproduccion de experimentos: el dataset de calibracion publico permite replicar el pipeline de cuantizacion y verificar los resultados del autor.
- Comparacion de esquemas IQ_NL frente a JQ_K: util para analizar el compromiso entre tamano de archivo y perplejidad en modelos de ~3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad o divergencia KL para los distintos niveles de cuantizacion.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que no se especifican los niveles de cuantizacion publicados. Para un modelo de ~3.000 millones de parametros en GGUF, las estimaciones habituales son de aproximadamente 2 GB en cuantizacion de 4 bits y 3,5-4 GB en 8 bits, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable en tarjetas con 6-8 GB de VRAM o mas, sujeta a verificacion de los archivos efectivamente subidos.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-JQK | ~3.000 M | no disponible | GGUF | apache-2.0 | Cuantizacion experimental Delta-KL, sin benchmarks publicados |
| Nanbeige4.3-3B (base) | ~3.000 M | no disponible | safetensors (presumiblemente) | apache-2.0 | Modelo original en precision completa; referencia para medir la degradacion |
| Alternativas de ~3B en GGUF | ~3.000 M | variable | GGUF | variable | No se dispone de datos concretos en la informacion proporcionada para establecer una comparacion cuantitativa |

No se dispone de datos de rendimiento que permitan una comparacion numerica con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card incompleta: el autor indica que la subida esta en curso, por lo que las especificaciones y los archivos pueden cambiar sin aviso.
- Caracter experimental: la tecnica Delta-KL no ha sido validada de forma independiente y no se aportan metricas de calidad.
- Idiomas: el modelo esta declarado unicamente para ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Licencia apache-2.0: permite uso comercial, pero al derivar del modelo base Nanbeige4.3-3B conviene verificar que la licencia del modelo original sea compatible y que se cumplan sus condiciones de atribucion.
- Ausencia de benchmarks: no es posible estimar la perdida de calidad respecto al modelo en precision completa.
- Cero adopcion registrada: sin descargas ni likes, no hay evidencia de uso en produccion ni informes de la comunidad.
- Niveles de cuantizacion no confirmados: no se detalla que variantes (Q4_K_M, Q5_K_M, etc.) se han publicado, lo que impide planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eaddario/Nanbeige4.3-3B-JQK
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset de calibracion: https://huggingface.co/datasets/eaddario/imatrix-calibration
