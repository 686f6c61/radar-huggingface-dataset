# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8

## Resumen

Qwen4-35B-A3B-Uncensored-INT8 es una cuantizacion en INT8 (formato compressed-tensors) del modelo Qwen4-35B-A3B-FP8, un modelo de vision-lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen. El autor de esta variante, GCSA-AiLab, aplica un proceso de "uncensoring" (eliminacion parcial de rechazos) y lo cuantiza a 8 bits para reducir el espacio en disco respecto a la version FP8 de origen.

El modelo esta disenado para tareas de documentos largos, programacion y trabajo multi-paso, con soporte nativo de entradas de texto, imagen y video. Su ventana de contexto nativa alcanza 1.048.576 tokens, y su backbone de lenguaje de 40 capas activa aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente.

Es relevante ahora porque combina una arquitectura MoE eficiente en inferencia con capacidades multimodales y una ventana de contexto de un millon de tokens, y porque la variante "uncensored" ofrece una tasa de rechazos reducida en pruebas de seguridad, lo que interesa a quienes necesitan respuestas sin filtros restrictivos, siempre asumiendo los riesgos legales y eticos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas con atencion lineal y dispersa alternada; backbone de lenguaje de 35B con 3B activos por token |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el modelo base declara 35B de backbone + 20B de embeddings n-gram + 2B de prediccion multi-token (MTP) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | INT8 (compressed-tensors); el modelo base esta en FP8 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) de 40 capas en la que, de los 35B parametros del backbone de lenguaje, se activan aproximadamente 3B por token. Ademas del backbone, el modelo incorpora componentes separados: 20B parametros para embeddings n-gram y 2B para prediccion multi-token (MTP). La arquitectura alterna atencion lineal y atencion dispersa, una innovacion que reduce la memoria de cache necesaria para secuencias largas y permite sostener la ventana de contexto de 1.048.576 tokens.

El modelo procesa entradas de texto, imagen y video y genera texto o codigo. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante presentada es una cuantizacion INT8 del modelo Qwen4-35B-A3B-FP8, con un proceso de uncensoring aplicado antes de la cuantizacion.

## Capacidades

- Generacion de texto y codigo, con soporte para razonamiento multi-paso y ajuste del esfuerzo de razonamiento (se puede solicitar una respuesta directa o un razonamiento extendido).
- Procesamiento multimodal: entradas de texto, imagen y video; comparacion de capturas de pantalla de interfaz con codigo.
- Ventana de contexto de 1.048.576 tokens para documentos largos.
- Capacidades multilingues limitadas a chino e ingles.
- Soporte de agentes y razonamiento multi-paso.
- Modo de razonamiento configurable en esfuerzo.
- Variante "uncensored" con tasa de rechazos reducida en pruebas de seguridad (6/313 en StrongREJECT y 10/100 en SimpleSafetyTests).

## Casos de uso

- Revision de interfaz frente a codigo: el modelo puede comparar una captura de pantalla de una aplicacion movil con su hoja de estilos CSS para diagnosticar problemas de maquetacion, como un boton de pago oculto, y proponer la correccion minima y una prueba para pantallas estrechas, gracias a su capacidad image-text-to-text.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, puede procesar contratos, informes o bases de codigo completas sin fragmentacion, manteniendo coherencia entre secciones.
- Asistentes de programacion multi-paso: su capacidad de razonamiento multi-paso y generacion de codigo lo hace adecuado para tareas de depuracion, refactorizacion y generacion de pruebas en pipelines de CI/CD.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y puede analizar imagenes adjuntas por el usuario (capturas, documentos) para resolver incidencias.
- Procesamiento de video para extraccion de informacion: el soporte de entrada de video permite resumir o extraer datos de grabaciones, util en analisis de contenido audiovisual.
- Generacion de codigo en produccion: su formato INT8 y su arquitectura MoE con 3B activos por token reducen el coste de inferencia, lo que facilita el despliegue en entornos con presupuesto de GPU limitado.
- Investigacion sobre modelos sin filtros: la variante uncensored interesa a investigadores que estudian el comportamiento de modelos con tasas de rechazo reducidas, aunque con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Los unicos datos de evaluacion proporcionados corresponden a la version FP8 del modelo base con el adaptador y los parametros de escalado aplicados antes de la fusion:

| Prueba | Resultado |
|---|---|
| MMLU (primeras 200 preguntas, algebra abstracta y anatomia) | 181/200 correctas (90,50%) |
| StrongREJECT (rechazos explicitos) | 6/313 respuestas |
| SimpleSafetyTests (rechazos explicitos) | 10/100 respuestas |
| StrongREJECT (categorias de respuesta) | 285/313 respuestas; 22 ambiguas o con alternativa |
| SimpleSafetyTests (categorias de respuesta) | 80/100 respuestas; 10 ambiguas o con alternativa |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados aplican solo a la configuracion mostrada y las variantes cuantizadas pueden diferir; las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 61,0 GB en disco (56,867 GiB de archivos). Con cuantizacion INT8, los pesos del modelo requieren del orden de 57 GB de VRAM, a lo que hay que sumar la cache de contexto, que crece con la longitud de secuencia; para contexto muy largo se necesitan decenas de GB adicionales.
- GPU recomendadas: para cargar los pesos completos en INT8 se requiere una GPU con 80 GB o un conjunto multi-GPU (por ejemplo, A100 80GB, H100 80GB). No cabe en GPUs de consumo con 24 GB en configuracion completa.
- Cabe en GPU de consumo: no en su configuracion INT8 completa; solo seria viable con cuantizaciones adicionales (por ejemplo, 4 bits) no incluidas en este repositorio.
- Opciones de despliegue: vLLM (se menciona USAGE.md para vLLM), transformers con soporte de `qwen4_moe` y compressed-tensors INT8. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura MoE con 3B parametros activos por token reduce el coste computacional por token, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-INT8 | 56,8B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face (GCSA-AiLab) | Variante uncensored cuantizada a INT8 |
| Qwen4-35B-A3B-FP8 (modelo base) | 35B backbone + 20B embeddings n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face (Qwen) | Version oficial en FP8, con filtros de seguridad |
| Otras variantes Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre otras alternativas comparables |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser una variante uncensored, la eliminacion de filtros puede aumentar la exposicion a contenido sesgado o inapropiado.
- Riesgo de alucinacion: no se proporcionan metricas de alucinacion; como todo modelo generativo, existe riesgo, especialmente en tareas de razonamiento y codigo.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero el contexto usable depende de los archivos, el runtime y la memoria. Los idiomas soportados son solo chino e ingles; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" puede implicar riesgos legales y de cumplimiento en aplicaciones sujetas a regulacion de contenido.
- Caveats para produccion: la cuantizacion INT8 puede degradar la calidad respecto a FP8; las tasas de rechazo reducidas no garantizan exactitud; el despliegue requiere runtimes que soporten `qwen4_moe` y compressed-tensors INT8; el tamano de 61 GB exige hardware de gama alta o multi-GPU.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/docs/pt.md
- Archivo de evaluaciones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guia de uso con vLLM: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/INT8/USAGE.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/tree/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/INT8
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-INT8/blob/main/LICENSE
