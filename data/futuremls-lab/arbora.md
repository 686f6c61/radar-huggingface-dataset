# FutureMLS-Lab/Arbora

## Resumen

Arbora es un conjunto de pesos entrenados publicado por FutureMLS-Lab que acompaña al artículo "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters" (arXiv:2611.38735). No es un modelo de lenguaje generativo en sentido estricto, sino una colección de drafters, path scorers y expertos diseñados para decodificación especulativa sobre modelos objetivo concretos: Qwen3-8B, Qwen3.8-27B y MiniMax-M3.1-Flash. Su función es acelerar la inferencia de esos modelos objetivo prediciendo bloques de tokens candidatos que el modelo grande verifica después.

La propuesta técnica central es un "mixture of speculators" consciente de candidatos: en lugar de un único drafter, se combinan varios expertos junto con un path scorer que selecciona la ruta de tokens más prometedora en un esquema de block diffusion. Esto se apoya en los drafters DFlash2 de la familia z-lab (Qwen3-8B-DFlash-b16, Qwen3.8-27B-DFlash2) y en el drafter de MiniMax-M3.1-Flash-DFlash2.

El repositorio agrupa nueve carpetas de pesos con licencias mixtas: las variantes para Qwen3-8B y Qwen3.8-27B son Apache-2.0, mientras que las de MiniMax-M3.1-Flash quedan restringidas a uso no comercial. El tamaño total del repo es de 31,8 GB, con pesos en formato safetensors. Es relevante para equipos que ya sirven alguno de esos modelos objetivo y buscan reducir la latencia de decodificación sin cambiar el modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafters de block diffusion con mezcla de especuladores (mixture of speculators) y path scorer; no es un modelo base autonomo |
| Parametros totales | No disponible (depende de la carpeta; los pesos van de 0,16 GB a 8,93 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo objetivo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache-2.0 (Qwen3-8B y Qwen3.8-27B) y MiniMax Community License, solo no comercial (MiniMax-M3.1-Flash) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arbora se construye sobre drafters de block diffusion: módulos que predicen varios tokens a la vez y que un modelo objetivo verifica en paralelo dentro de un esquema de decodificación especulativa. La innovación del artículo es sustituir el drafter único por una mezcla de especuladores (expertos) más un path scorer que puntúa rutas candidatas y elige la más probable antes de la verificación. Los pesos publicados incluyen tanto el drafter DFlash2 de partida como los expertos Arbora añadidos y el path scorer, de modo que se pueden reproducir las filas "DFlash2" y "Arbora" de las tablas del paper.

El repositorio también incluye pesos de tres ejecuciones de aprendizaje en línea (online learning) para Qwen3-8B: el drafter DFlash2 con todo el drafter entrenado, el nuevo experto Arbora y el nuevo experto con path scorer. Para Qwen3.8-27B el drafter parte de z-lab/Qwen3.8-27B-DFlash2 y se entrena tres épocas adicionales en el formato de la librería speculators. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; el artículo es la referencia para esos datos.

## Capacidades

- Aceleración de decodificación especulativa sobre Qwen3-8B, Qwen3.8-27B y MiniMax-M3.1-Flash mediante predicción de bloques de tokens candidatos.
- Selección de rutas de tokens mediante un path scorer entrenado específicamente para cada modelo objetivo.
- Mezcla de especuladores: combinación de varios expertos drafters para cubrir distintos patrones de generación.
- Aprendizaje en línea: los pesos de qwen3-8b-online permiten reproducir el entrenamiento incremental del drafter y de los expertos.
- Integración con la librería speculators para el formato de los drafters de Qwen3.8-27B.
- No incluye generación de texto autónoma, tool calling, visión ni capacidades multilingües propias: todas ellas dependen del modelo objetivo sobre el que se aplica.

## Casos de uso

- Servicio de inferencia de Qwen3-8B con baja latencia: desplegar el drafter Arbora y el path scorer junto al modelo objetivo para reducir el tiempo por token en entornos de chat interactivo, aprovechando la verificación en paralelo de bloques.
- Serving de Qwen3.8-27B en producción: usar la carpeta qwen3.8-27b-experts (6,52 GB) para acelerar un modelo de 27B sin modificar sus pesos, manteniendo la calidad del objetivo.
- Sustitución de un drafter único por una mezcla de expertos: equipos que ya usan DFlash2 pueden comparar la fila DFlash2 frente a la fila Arbora con los mismos pesos publicados y decidir según la tasa de aceptación medida.
- Investigación en decodificación especulativa: reproducir las tablas del artículo cargando cada carpeta según el mapeo documentado en el repositorio de código.
- Experimentos de aprendizaje en línea: partir de qwen3-8b-online para estudiar cómo evoluciona el drafter y el experto durante el entrenamiento incremental.
- Evaluación de path scoring: aislar el path scorer (0,16 GB para Qwen3-8B) y medir su impacto en la selección de rutas candidatas dentro de un pipeline de block diffusion.
- Prototipado en investigación académica no comercial con MiniMax-M3.1-Flash: usar las carpetas minimax-m3.1-flash-experts para experimentar con la mezcla de especuladores bajo la licencia comunitaria de MiniMax.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artículo arXiv:2611.38735 y los ficheros de benchmark públicos en FutureMLS-Lab/arbora-public-benchmarks son las fuentes donde consultar las métricas (tasas de aceptación, speedup de decodificación y comparativas entre filas DFlash2 y Arbora).

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo objetivo. Los pesos Arbora añaden entre 0,16 GB (path scorer de Qwen3-8B) y 6,52 GB (expertos de Qwen3.8-27B) sobre la memoria del objetivo.
- Para Qwen3-8B: el conjunto drafter + path scorer + expertos suma aproximadamente 2,34 + 0,16 + 3,85 GB; conviene sumar la memoria del modelo objetivo en la precisión elegida.
- Para Qwen3.8-27B: el drafter (8,93 GB) más path scorer (0,26 GB) y expertos (6,52 GB) requieren GPU de clase数据中心; no cabe en GPU de consumo junto al objetivo de 27B.
- Para MiniMax-M3.1-Flash: path scorer (0,21 GB) y expertos (6,51 GB), sin embedding ni cabeza de salida, que se toman del objetivo.
- GPU recomendadas: A100, H100 o similares para los objetivos de 27B y MiniMax; para Qwen3-8B es viable en RTX 4090 con cuantización del objetivo, aunque los pesos Arbora publicados son safetensors sin cuantizar.
- Opciones de despliegue: la información disponible menciona la librería speculators y un servidor que toma embedding y cabeza del objetivo para MiniMax; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el speedup depende de la tasa de aceptación del drafter y debe medirse con los benchmarks públicos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arbora (Qwen3-8B) | Mezcla de especuladores + path scorer | No disponible (pesos de 3,85 GB) | Heredado del objetivo | Apache-2.0 | Hugging Face |
| DFlash2 (Qwen3-8B-DFlash-b16) | Drafter de block diffusion | No disponible | Heredado del objetivo | Segun z-lab | Hugging Face |
| Arbora (Qwen3.8-27B) | Mezcla de especuladores + path scorer | No disponible (pesos de 6,52 GB) | Heredado del objetivo | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-DFlash2 | Drafter de block diffusion | No disponible | Heredado del objetivo | Segun z-lab | Hugging Face |
| Arbora (MiniMax-M3.1-Flash) | Mezcla de especuladores + path scorer | No disponible (pesos de 6,51 GB) | Heredado del objetivo | MiniMax Community License (no comercial) | Hugging Face |

La comparación relevante es frente a los drafters DFlash2 de partida, que el propio artículo usa como línea base en sus tablas. No se dispone de datos de rendimiento en la información proporcionada para cuantificar la mejora.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un modelo objetivo (Qwen3-8B, Qwen3.8-27B o MiniMax-M3.1-Flash) y no genera texto por sí mismo.
- Licencia mixta: las carpetas de MiniMax-M3.1-Flash están bajo MiniMax Community License y son solo para uso no comercial; verificar cada carpeta antes de desplegar en producción.
- El drafter DFlash2 de GLM-5.3-Flash (CC BY-NC-ND 4.0) no se distribuye porque su licencia no permite redistribuir pesos derivados; solo está disponible el código de entrenamiento.
- El rendimiento depende de la tasa de aceptación del drafter; en dominios muy distintos al de entrenamiento la aceleración puede degradarse.
- No hay datos publicados en la información disponible sobre sesgos, alucinación o cobertura idiomática del drafter; estos riesgos recaen sobre el modelo objetivo.
- Los pesos se distribuyen en safetensors sin cuantizaciones oficiales; el despliegue en GPU de consumo exige cuantizar el objetivo y planificar la memoria de los expertos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/FutureMLS-Lab/Arbora
- Artículo: https://arxiv.org/abs/2611.38735
- Repositorio de código: https://github.com/FutureMLS-Lab/Arbora
- Documentación de pesos entrenados: https://github.com/FutureMLS-Lab/Arbora/blob/main/docs/models-and-data.md#trained-weights
- Benchmarks públicos: https://huggingface.co/datasets/FutureMLS-Lab/arbora-public-benchmarks
- Licencias: https://huggingface.co/FutureMLS-Lab/Arbora#licenses
- Modelo base Qwen3-8B-DFlash-b16: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Modelo base Qwen3.8-27B-DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo base MiniMax-M3.1-Flash-DFlash2: https://huggingface.co/incoai/MiniMax-M3.1-Flash-DFlash2
