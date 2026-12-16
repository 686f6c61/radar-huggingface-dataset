# mradermacher/clairic-flash-captcha-GGUF

## Resumen

`mradermacher/clairic-flash-captcha-GGUF` es una recopilacion de cuantizaciones en formato GGUF del modelo base `PNPM244/clairic-flash-captcha`, un modelo multimodal orientado al reconocimiento de texto en imagenes (OCR) y a la resolucion de CAPTCHA. La ficha corresponde al repositorio de cuantizaciones publicado por mradermacher, no al modelo original, por lo que los datos tecnicos disponibles se limitan a los metadatos del Hub y a la model card del cuantizador.

El modelo base cuenta con 9.197.093.888 parametros (aproximadamente 9,2 mil millones) y esta etiquetado como multimodal, con soporte para salida estructurada y reconocimiento de texto. Su licencia es Apache 2.0 y el unico idioma declarado es ingles. La relevancia practica de este repositorio radica en que ofrece versiones GGUF listas para ejecutar en llama.cpp y entornos compatibles, con tamanos que van desde 4,1 GB (Q2_K) hasta 18,5 GB (f16), lo que permite desplegar el modelo en hardware de consumo.

El repositorio fue creado y actualizado el 16 de diciembre de 2026, no registra descargas ni likes en el momento de la consulta, y su tamano total es de 85,6 GB, incluyendo todos los ficheros de cuantizacion y los complementos multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con componente de vision, segun etiquetas) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `PNPM244/clairic-flash-captcha`. Las etiquetas del Hub indican que se trata de un modelo multimodal con capacidades de OCR, reconocimiento de texto, salida estructurada y conversacion, lo que sugiere un transformer con un codificador de vision acoplado a un modelo de lenguaje, aunque no se confirma en la documentacion proporcionada.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El repositorio de cuantizacion indica que las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no habia cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion. Los ficheros `mmproj` (Q8_0 de 0,7 GB y f16 de 1,0 GB) son el complemento multimodal necesario para procesar imagenes en llama.cpp.

## Capacidades

- Reconocimiento de texto en imagenes (OCR), segun las etiquetas del repositorio.
- Resolucion de CAPTCHA, segun el nombre y las etiquetas del modelo.
- Procesamiento multimodal: acepta imagenes como entrada junto con texto.
- Salida estructurada (structured-output), util para extraer campos concretos de forma programatica.
- Generacion de texto conversacional (etiqueta conversational).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo de razonamiento extendido (thinking mode), vision adicional o audio: no disponible.

## Casos de uso

- Automatizacion de formularios con CAPTCHA: el modelo puede recibir la imagen del desafio y devolver el texto reconocido en formato estructurado, integrándose en un pipeline de scraping o automatizacion de pruebas sobre entornos propios.
- Extraccion de texto de documentos escaneados: gracias a su componente multimodal y a la salida estructurada, puede convertir facturas, recibos o formularios en campos JSON para su volcado en bases de datos.
- Digitalizacion de archivos historicos en ingles: el modelo puede procesar lotes de imagenes y devolver transcripciones, con la ventaja de ejecutarse localmente mediante GGUF en hardware modesto.
- Verificacion de accesibilidad en capturas de pantalla: permite comprobar que el texto renderizado en una interfaz coincide con el esperado, usando la salida estructurada para comparar cadenas.
- Clasificacion y enrutado de imagenes con texto: en un sistema de atencion al cliente, el modelo puede leer el texto de una captura enviada por el usuario y decidir a que departamento dirigirla.
- Pruebas de regresion de pipelines de OCR: al disponer de cuantizaciones de distinto tamano (Q2_K a f16), se puede comparar calidad y latencia entre configuraciones en un entorno de CI.
- Prototipado en local sin GPU dedicada: las versiones Q2_K (4,1 GB) y Q3_K_S (4,5 GB) permiten ejecutar el modelo en equipos con 8 GB de RAM o VRAM, utiles para validar la viabilidad antes de escalar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar el contexto ni el complemento multimodal):
  - Q2_K: ~4,1 GB.
  - Q3_K_S: ~4,5 GB; Q3_K_M: ~4,9 GB; Q3_K_L: ~5,3 GB.
  - IQ4_XS: ~5,5 GB; Q4_K_S: ~5,6 GB; Q4_K_M: ~5,9 GB.
  - Q5_K_S: ~6,6 GB; Q5_K_M: ~6,8 GB.
  - Q6_K: ~7,7 GB; Q8_0: ~9,9 GB; f16: ~18,5 GB.
  - Anadir ~0,7 GB (mmproj Q8_0) o ~1,0 GB (mmproj f16) para el procesamiento de imagenes.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070); Q8_0 y f16 requieren GPUs de 16-24 GB o superiores.
- Cabe en GPU de consumo: si, en las cuantizaciones Q2_K a Q5_K_M con GPUs de 8-12 GB; Q6_K y Q8_0 en GPUs de 12-16 GB o mas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio y cualquier runtime compatible con GGUF y con soporte de `mmproj` para multimodal. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base tiene ~9,2 B de parametros, licencia Apache 2.0 y soporte multimodal, pero no se han encontrado en la documentacion cifras que permitan una comparacion cuantitativa con alternativas de OCR o resolucion de CAPTCHA.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| clairic-flash-captcha (base) | ~9,2 B | no disponible | Apache 2.0 | safetensors | Modelo multimodal OCR/CAPTCHA |
| mradermacher/clairic-flash-captcha-GGUF | ~9,2 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del anterior |
| Alternativas de OCR/CAPTCHA | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones; en tareas de OCR y CAPTCHA, un modelo de lenguaje puede generar caracteres plausibles que no aparecen en la imagen, por lo que conviene validar la salida en produccion.
- Limitaciones de contexto o idioma: el unico idioma declarado es ingles; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del modelo base `PNPM244/clairic-flash-captcha` por si anade terminos adicionales.
- Caveats para produccion: el repositorio no registra descargas ni likes, lo que indica que es una publicacion reciente y sin validacion comunitaria. Las cuantizaciones son estaticas y no hay versiones ponderadas o con imatrix, lo que puede afectar a la calidad en cuantizaciones bajas (Q2_K, Q3_K_S). El uso de `mmproj` es obligatorio para procesar imagenes en llama.cpp. El uso de un modelo para resolver CAPTCHA puede contravenir los terminos de servicio de los sitios objetivo; debe limitarse a entornos propios o con autorizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/clairic-flash-captcha-GGUF
- Modelo base: https://huggingface.co/PNPM244/clairic-flash-captcha
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#clairic-flash-captcha-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
