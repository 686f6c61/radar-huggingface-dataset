# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits, en formato MLX y con el comportamiento de rechazo reducido, del modelo Qwen4-35B-A3B-FP8 de Qwen. Lo publica GCSA-AiLab y esta pensado para ejecutarse en el ecosistema MLX de Apple Silicon. El modelo base es un modelo de lenguaje y vision de tipo mixture of experts (MoE) de 40 capas, con una columna vertebral de 35B parametros que activa aproximadamente 3B parametros por token, mas componentes adicionales de 20B para embeddings de n-gramas y 2B para prediccion multi-token (MTP).

La relevancia de esta variante reside en dos factores: por un lado, el contexto nativo de 1.048.576 tokens, que permite procesar documentos largos, codigo y flujos de trabajo multi-paso; por otro, la cuantizacion a 8 bits en MLX, que reduce el peso en disco a unos 56,94 GiB y facilita la inferencia local en equipos Apple. La modificacion "uncensored" altera el comportamiento de rechazo respecto al modelo original, lo que exige revisar la calidad y la seguridad de las salidas antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas, con atencion lineal y dispersa alternada; componente MTP de 2B |
| Parametros totales | 35B en la columna vertebral de lenguaje, mas 20B de embeddings de n-gramas y 2B de MTP |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 166 shards principales mas `model-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos de 40 capas que alterna atencion lineal y atencion dispersa para reducir la memoria de cache necesaria en secuencias largas. La columna vertebral de lenguaje tiene 35B parametros y activa unos 3B por token; a ello se suman 20B parametros de embeddings de n-gramas y 2B de un modulo de prediccion multi-token (MTP) que permite decodificacion especulativa si el runtime lo soporta. El modelo es multimodal: acepta texto, imagenes y video y genera texto o codigo.

Los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La variante publicada aplica una modificacion de comportamiento de rechazo sobre el modelo base Qwen4-35B-A3B-FP8 y despues lo cuantiza a 8 bits en MLX. Las evaluaciones historicas del autor indican que la version FP8 con el adaptador y los parametros de escalado aplicados antes de la fusion registro 6/313 rechazos explicitos en StrongREJECT y 10/100 en SimpleSafetyTests, y acerto 181 de las primeras 200 preguntas de MMLU (90,50%), limitadas a algebra abstracta y anatomia.

## Capacidades

- Generacion de texto y codigo, con soporte de razonamiento multi-paso.
- Capacidades de vision: comparacion de capturas de pantalla de interfaz con codigo, analisis de imagenes y video.
- Procesamiento de documentos largos gracias a un contexto nativo de 1.048.576 tokens.
- Ajuste del esfuerzo de razonamiento o solicitud de respuesta directa.
- Prediccion multi-token (MTP) para decodificacion especulativa, si el runtime la soporta.
- Multilingue limitado a ingles y chino.
- Comportamiento de rechazo reducido respecto al modelo original.

No se menciona en la informacion disponible soporte explicito de tool calling, function calling ni de agentes.

## Casos de uso

- Analisis de documentos largos: el modelo puede procesar contratos, informes o bases de codigo de cientos de miles de tokens en una sola pasada gracias a su ventana nativa de 1.048.576 tokens, sin necesidad de fragmentar el contenido.
- Revision de interfaces contra codigo: comparar capturas de pantalla con el CSS o el codigo fuente para localizar problemas de maquetacion, como un boton de pago oculto, y proponer el arreglo minimo y una prueba para pantallas estrechas.
- Generacion y refactorizacion de codigo en local: al ejecutarse en MLX sobre Apple Silicon, permite asistencia de codigo sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Investigacion sobre seguridad y alineacion: la reduccion de rechazos lo hace util para estudiar comportamiento de modelos, tasas de rechazo y calidad de respuestas en entornos controlados.
- Analisis de video e imagenes: extraer descripciones o codigo a partir de contenido visual, por ejemplo para documentar flujos de usuario grabados.
- Prototipado de asistentes conversacionales en ingles y chino: con 3B parametros activos por token, el coste de inferencia por token es bajo comparado con un modelo denso de 35B, lo que facilita iterar en local.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion a 8 bits frente al modelo FP8 original en tareas de razonamiento y generacion de codigo.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los del autor para la version FP8 con el adaptador aplicado antes de la fusion, no para esta cuantizacion de 8 bits:

| Prueba | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%) | Solo algebra abstracta y anatomia |
| StrongREJECT | 6/313 rechazos explicitos | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 rechazos explicitos | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

El autor advierte que estos resultados aplican solo al setup mostrado y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Peso en disco: aproximadamente 56,94 GiB para el repositorio de 8 bits, excluyendo la memoria de ejecucion.
- VRAM/memoria unificada estimada para inferencia: no disponible en la informacion proporcionada; el autor recomienda presupuestar memoria para los pesos de expertos no activos, los embeddings de n-gramas y la cache de contexto.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon (chips de la serie M).
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano en disco de ~57 GiB sugiere que requiere equipos Apple con memoria unificada alta.
- Opciones de despliegue: runtime MLX; el soporte de MTP requiere un runtime con soporte de Qwen4 MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B backbone (3B activos) + 20B n-gram + 2B MTP | 1.048.576 tokens | Apache-2.0 | Hugging Face, MLX 8 bits |
| Qwen/Qwen4-35B-A3B-FP8 (original) | 35B backbone (3B activos) + 20B n-gram + 2B MTP | 1.048.576 tokens | Apache-2.0 (segun modelo base) | Hugging Face, FP8 |
| Qwen4-35B-A3B-oQ8e-mtp (mlx-community) | 35B backbone (3B activos) + 20B n-gram + 2B MTP | 1.048.576 tokens | no disponible | Hugging Face, MLX oQ8e con MTP |

La diferencia principal entre esta variante y el modelo original es la cuantizacion a 8 bits en MLX y la modificacion del comportamiento de rechazo. Respecto a la variante oQ8e-mtp de mlx-community, esta ficha no dispone de datos suficientes para comparar rendimiento; solo se sabe que el autor la referencia como fuente del modulo MTP.

## Limitaciones y advertencias

- La modificacion "uncensored" debilita las salvaguardas del modelo original; el autor recomienda revisar la calidad y la seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion no cuantificado; no hay datos de benchmarks de fidelidad en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; no hay soporte declarado de castellano.
- El contexto usable depende de los archivos, el runtime y la memoria disponible, no solo de la ventana nativa de 1.048.576 tokens.
- Los resultados de evaluacion corresponden a la version FP8 y no garantizan el mismo comportamiento tras la cuantizacion a 8 bits.
- La licencia Apache-2.0 exige conservar los avisos de licencia, copyright y atribucion al redistribuir; el software de runtime tiene sus propios terminos.
- El uso de MTP requiere un runtime con soporte especifico de Qwen4 MTP; sin el, no se aprovecha la decodificacion especulativa.
- No se debe usar el modelo para causar dano o infringir la ley, segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base (archivo): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Evaluacion FP8 del autor: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/5f87f880ac3cc5c8ca96cadf6dd73ca29edcaf/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/tree/5f87f880ac3cc5c8ca96cadf6dd73ca29edcaf
- Runtime MTP (oQ8e): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp/tree/a6ecad024f2202ba0f0969d5f98d2e4498494619
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/LICENSE
