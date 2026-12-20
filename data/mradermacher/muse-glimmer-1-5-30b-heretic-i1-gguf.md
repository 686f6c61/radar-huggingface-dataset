# mradermacher/Muse-Glimmer-1.5-30B-Heretic-i1-GGUF

## Resumen

`mradermacher/Muse-Glimmer-1.5-30B-Heretic-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `synthetic0x/Muse-Glimmer-1.5-30B-Heretic`, una variante "abliterated" y "heretic" de la familia Muse-Glimmer 1.5 en su version de 30B. El modelo original es multimodal (vision) y de razonamiento, con etiquetas think, y esta publicado bajo licencia Apache 2.0.

El repositorio no contiene pesos originales en safetensors, sino conversiones a GGUF en una amplia gama de niveles de cuantizacion (desde IQ1_S de 6,6 GB hasta Q6_K de 23,0 GB), generadas con el metodo i1 (imatrix) de mradermacher. Esto permite ejecutar un modelo de ~27,85 mil millones de parametros en hardware de consumo mediante llama.cpp y derivados.

Su relevancia practica radica en que ofrece una via de despliegue local de un modelo de 30B multimodal y de razonamiento, con cuantizaciones que cubren desde GPUs de 8-12 GB (a costa de calidad) hasta configuraciones de 24 GB o superiores con cuantizaciones Q4_K_M o Q5_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `post-norm-dmetric`; se infiere transformer, sin confirmar) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Las etiquetas del repositorio indican `post-norm-dmetric`, `reasoning` y `multimodal`, lo que sugiere un transformer con normalizacion posterior y capacidades de vision y razonamiento, pero no se confirma el tipo exacto de atencion ni la composicion del dataset de entrenamiento.

El modelo base lleva las etiquetas `abliterated` y `heretic`, terminos habituales para variantes en las que se ha reducido o eliminado el rechazo (refusal) del modelo mediante tecnicas de ablation de direcciones de activacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones tecnicas concretas. Las cuantizaciones i1 se han generado con un fichero imatrix (0,1 GB) para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con etiquetas think (modo de pensamiento), segun la etiqueta `reasoning`.
- Capacidades multimodales (vision): el autor indica que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Comportamiento "abliterated/heretic": menor tendencia al rechazo de peticiones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales adicionales (audio, etc.): no disponible.

## Casos de uso

- Despliegue local de un modelo de 30B en GPU de consumo: con cuantizaciones Q4_K_M (17,0 GB) o Q4_K_S (16,2 GB) puede ejecutarse en GPUs de 24 GB (RTX 3090/4090) mediante llama.cpp u Ollama, manteniendo calidad razonable para chat y generacion.
- Asistente conversacional en ingles con modo de razonamiento: el modelo soporta etiquetas think, por lo que puede emplearse en tareas que requieran cadenas de razonamiento explicitas antes de responder.
- Analisis de imagenes en local: al ser un modelo multimodal, puede usarse para descripcion de imagenes o preguntas visuales si se dispone del fichero mmproj del repositorio estatico.
- Prototipado en entornos sin conexion o con requisitos de privacidad: las cuantizaciones GGUF permiten ejecutar el modelo sin enviar datos a servicios externos, util en entornos con datos sensibles.
- Investigacion sobre modelos abliterated: util para estudiar el efecto de la ablation de rechazo en modelos de 30B y comparar comportamiento frente al modelo base.
- Evaluacion de cuantizaciones: el repositorio incluye 24 niveles de cuantizacion, lo que permite medir el compromiso calidad/tamano en un modelo de ~27,85B para elegir el punto optimo segun el hardware disponible.
- Generacion de codigo o matematicas: no hay evidencia en la informacion proporcionada de benchmarks que respalden un rendimiento concreto en estas tareas; se recomienda validar antes de usarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF, mas overhead de contexto y KV cache):
  - IQ1_S (6,6 GB): ~8 GB de VRAM.
  - IQ2_M (9,9 GB): ~11-12 GB de VRAM.
  - IQ3_M (12,9 GB): ~14-15 GB de VRAM.
  - Q4_K_M (17,0 GB): ~19-20 GB de VRAM.
  - Q5_K_M (19,9 GB): ~22-23 GB de VRAM.
  - Q6_K (23,0 GB): ~25-26 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M/Q5_K_S; A100 40/80 GB o H100 para cuantizaciones altas y contextos largos; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: si, en GPUs de 12 GB con cuantizaciones IQ2/IQ3 (calidad reducida) y en GPUs de 24 GB con Q4_K_M o Q5_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros clientes compatibles con GGUF; el repositorio incluye la etiqueta `endpoints_compatible`. Para el modelo base en transformers se requiere el repositorio original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones suficientes del modelo base para establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, se compara con el propio modelo base y con el repositorio estatico del mismo autor:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mradermacher/Muse-Glimmer-1.5-30B-Heretic-i1-GGUF | ~27,85B | no disponible | GGUF i1 (imatrix) | apache-2.0 | Cuantizaciones ponderadas con imatrix |
| mradermacher/Muse-Glimmer-1.5-30B-Heretic-GGUF | ~27,85B | no disponible | GGUF estatico | apache-2.0 | Incluye ficheros mmproj para vision |
| synthetic0x/Muse-Glimmer-1.5-30B-Heretic | ~27,85B | no disponible | transformers | apache-2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Modelo "abliterated/heretic": la reduccion de rechazos puede aumentar la probabilidad de generar contenido inapropiado o inseguro; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no hay benchmarks publicados que cuantifiquen la fiabilidad; en tareas factuales debe validarse.
- Idioma: solo ingles segun la etiqueta `language: en`; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Cuantizaciones muy bajas (IQ1_S, IQ1_M, Q2_K_S): el propio autor las marca como "for the desperate" o "very low quality"; no son adecuadas para produccion.
- Vision: los ficheros mmproj no estan en este repositorio, sino en el repositorio estatico; sin ellos no hay soporte multimodal.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus derivados deben cumplir las condiciones de atribucion correspondientes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Heretic-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Heretic-i1-GGUF
- Grafica de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
