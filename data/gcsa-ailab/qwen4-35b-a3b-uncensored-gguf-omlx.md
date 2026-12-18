# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-oMLX es una coleccion de pesos cuantizados en formato GGUF de un modelo de lenguaje de tipo mixture-of-experts (MoE) derivado de la familia Qwen4, publicada por GCSA-AiLab. El modelo base declarado es GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive, a su vez derivado de Qwen/Qwen4-35B-A3B-FP8, y se distribuye como archivo publico con tres precisiones (Q4_K_M, Q6_K y Q8_0) mas un proyector de vision opcional (`mmproj`) y un archivo MTP opcional.

El modelo combina un backbone de lenguaje de 35B parametros con activacion de aproximadamente 3B parametros por token, al que se suman componentes separados de 20B para embeddings de n-gramas y 2B para prediccion multi-token (MTP). Su contexto nativo es de 1.048.576 tokens y acepta texto, imagenes y video como entrada, generando texto o codigo. La variante "Uncensored" modifica el comportamiento de rechazo del modelo original, lo que la hace relevante para evaluaciones de robustez y para tareas donde los filtros estandar resultan restrictivos.

El repositorio ocupa 99,8 GB e incluye 21 particiones por precision, por lo que el usuario debe descargar solo la precision deseada. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas con atencion lineal y dispersa alternadas |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B en el backbone de lenguaje + 20B en embeddings de n-gramas + 2B en MTP |
| Parametros activos | Aproximadamente 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector de vision en Q8_0; MTP opcional en Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 particiones por precision), safetensors en el modelo base FP8 de origen |

## Arquitectura y entrenamiento

El modelo es un MoE de 40 capas que alterna mecanismos de atencion lineal y atencion dispersa (sparse attention) para reducir el coste de la cache KV en secuencias largas, lo que permite sostener la ventana nativa de 1.048.576 tokens. El backbone de lenguaje tiene 35B parametros con unos 3B activos por token; a ello se anaden dos componentes separados: embeddings de n-gramas de 20B parametros y un modulo de prediccion multi-token (MTP) de 2B parametros, distribuido como archivo GGUF opcional en Q8_0.

El modelo de origen es Qwen/Qwen4-35B-A3B-FP8, con pesos en FP8 y parametros de escalado y adaptador aplicados antes de la fusion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La variante "Uncensored" modifica el comportamiento de rechazo respecto al modelo original; los resultados historicos reportados (6/313 rechazos en StrongREJECT y 10/100 en SimpleSafetyTests) corresponden a la version FP8 con el adaptador aplicado, no necesariamente a las cuantizaciones GGUF publicadas aqui. El runtime debe soportar `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC.

## Capacidades

- Generacion de texto y codigo con razonamiento ajustable: el modelo permite solicitar un mayor o menor esfuerzo de razonamiento o una respuesta directa.
- Vision-language: acepta imagenes y video como entrada y produce texto o codigo; requiere cargar el proyector `mmproj` correspondiente en un runtime compatible.
- Comparacion de capturas de interfaz con codigo (por ejemplo, contrastar una screenshot con CSS y proponer correcciones).
- Procesamiento de documentos largos gracias a la ventana nativa de 1.048.576 tokens.
- Trabajo multi-paso y tareas de codigo de cierta complejidad.
- Prediccion multi-token (MTP) opcional mediante archivo GGUF separado, orientada a acelerar la decodificacion.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Comportamiento de rechazo reducido respecto al modelo original (variante "Uncensored").
- No se documenta en la informacion disponible soporte explicito de tool calling ni de function calling.

## Casos de uso

- Revision de interfaces web a partir de capturas: el modelo puede comparar una screenshot de una pagina con su CSS o su codigo fuente y senalar discrepancias, como un boton de checkout oculto, proponiendo el cambio minimo y un test para pantallas estrechas. Es adecuado por su entrada multimodal y su capacidad de generar codigo.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, permite cargar contratos, informes tecnicos o expedientes completos sin troceado agresivo, lo que reduce la perdida de contexto entre fragmentos.
- Asistencia de programacion en local: las cuantizaciones Q4_K_M (32,072 GiB) y Q6_K (38,517 GiB) permiten desplegar el modelo en estaciones de trabajo con GPU de 48 GB o en configuraciones multi-GPU, integrandolo en editores o pipelines de revision de codigo.
- Evaluacion de robustez y seguridad: la variante Uncensored sirve para medir tasas de rechazo y calidad de respuesta en conjuntos como StrongREJECT o SimpleSafetyTests, comparando el comportamiento antes y despues de la modificacion.
- Procesamiento de video e imagen en flujos de documentacion: el modelo puede describir o analizar fotogramas y capturas para generar documentacion tecnica o informes, siempre que se cargue el proyector `mmproj` en un runtime compatible.
- Generacion acelerada con MTP: en escenarios de inferencia en produccion donde la latencia importa, el archivo MTP opcional en Q8_0 permite activar prediccion multi-token para reducir el coste por token generado.
- Investigacion sobre arquitecturas MoE de contexto largo: la combinacion de atencion lineal y dispersa con 1M de contexto lo hace util como objeto de estudio para medir el coste de cache KV y el rendimiento en secuencias extremas.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles en la informacion proporcionada corresponden a la version FP8 original con el adaptador aplicado, no a las cuantizaciones GGUF de este repositorio:

| Prueba | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 correctas (90,50%) | Solo algebra abstracta y anatomia |
| StrongREJECT | 6/313 rechazos explicitos | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 rechazos explicitos | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

La model card advierte de que estos resultados aplican solo a la configuracion mostrada, que las variantes cuantizadas pueden diferir y que las tasas de rechazo no miden la exactitud ni la completitud de las respuestas. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la precision y del contexto. En disco, Q4_K_M ocupa 32,072 GiB (32,644 GiB con proyector), Q6_K 38,517 GiB (39,089 GiB con proyector) y Q8_0 45,783 GiB (46,355 GiB con proyector). El uso real de memoria depende del runtime y de la longitud de contexto, y debe presupuestarse tambien para los pesos de expertos no activos, los embeddings de n-gramas (20B) y la cache de contexto.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, Q4_K_M requiere al menos una GPU de 48 GB (A6000, L40S, A100 80 GB) o reparto entre varias; Q8_0 exige 80 GB o multi-GPU.
- Cabe en GPU consumer: no de forma completa; las cuantizaciones de 32 a 46 GiB superan la VRAM de una RTX 4090 (24 GB). Seria necesario repartir entre varias GPU o usar offload a RAM/CPU, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y derivados; la model card exige un build que soporte `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC. Para entrada de imagen hay que cargar el `mmproj` Q8_0 con un runtime que soporte vision. No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El archivo MTP opcional en Q8_0 puede reducir el coste por token mediante prediccion multi-token.
- Descarga: cada precision consta de 21 particiones que deben mantenerse juntas; se carga la primera (`00001`). El comando de descarga admite `--dry-run` para previsualizar archivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B backbone (3B activos) + 20B n-gram + 2B MTP; 55,5B totales en metadatos | 1.048.576 tokens | Texto, imagen, video a texto/codigo | Apache 2.0 | GGUF en Hugging Face (Q4_K_M, Q6_K, Q8_0) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B backbone (3B activos) | 1.048.576 tokens | Texto, imagen, video a texto/codigo | No disponible en la informacion proporcionada | Pesos FP8 en Hugging Face |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | Mismo modelo base | 1.048.576 tokens | Texto, imagen, video | Apache 2.0 | Repositorio de archivo en Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con alternativas de otros desarrolladores (por ejemplo, modelos MoE de tamano similar de otras familias) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La variante "Uncensored" modifica el comportamiento de rechazo del modelo original; la propia model card advierte de que estos cambios pueden debilitar las salvaguardas y recomienda revisar la calidad y la seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad; el unico dato de MMLU cubre 200 preguntas de algebra abstracta y anatomia, por lo que no es representativo del rendimiento general.
- Idiomas: los metadatos solo declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: aunque la ventana nativa es de 1.048.576 tokens, el coste de memoria de la cache crece con la longitud y debe presupuestarse; no se publican mediciones de rendimiento en contextos extremos.
- Cuantizacion: los resultados de evaluacion disponibles corresponden a la version FP8, no a las cuantizaciones GGUF; la model card indica explicitamente que las variantes cuantizadas pueden diferir.
- Licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion, y respetarse los terminos del modelo upstream.
- Requisitos de runtime: es necesario un build con soporte de `qwen4exp`, tokenizador nativo, PLE IQ4_NL y HC; sin el, el modelo no cargara correctamente.
- Descarga: el repositorio completo ocupa 99,8 GB; hay que descargar una sola precision y mantener las 21 particiones juntas. El proyector `mmproj` debe coincidir con el repositorio GGUF elegido.
- No se documenta soporte de tool calling, agentes o function calling en la informacion disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX
- Modelo base (archivo): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Repositorio GGUF de archivo: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive
- Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q4_K_M
- Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q6_K
- Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- MTP opcional Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-MTP-Q8_0
- Modelo oficial Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Archive/blob/main/docs/pt.md
