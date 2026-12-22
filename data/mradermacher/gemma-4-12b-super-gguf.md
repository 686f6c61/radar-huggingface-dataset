# mradermacher/gemma-4-12b-super-GGUF

## Resumen

`mradermacher/gemma-4-12b-super-GGUF` es un repositorio de cuantizaciones GGUF estáticas del modelo base `shareit/gemma-4-12b-super`, publicado por el cuantizador mradermacher. No es un modelo entrenado desde cero: se trata de una conversión a formatos GGUF (de Q2_K a Q8_0, más suplementos multimodales mmproj) pensada para ejecución local con llama.cpp, Ollama o motores compatibles, sin necesidad de GPU de datacenter.

El modelo subyacente tiene 11.907.350.576 parámetros (aproximadamente 11,9 mil millones) según los metadatos del Hub, y la model card lo etiqueta con las categorías `gemma4` y `continual-learning`. El repositorio ocupa 83,7 GB en total, lo que refleja la suma de todos los ficheros de cuantización publicados, y acumula 4.265 descargas desde su creación el 19 de diciembre de 2026.

Su relevancia práctica es que permite desplegar un modelo de ~12B en hardware de consumo con cuantizaciones de 4,9 GB (Q2_K) a 12,8 GB (Q8_0), incluyendo variantes multimodales (mmproj) para entrada de imagen. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4`; familia Gemma) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |
| Tamano del repo | 83,7 GB |
| Modelo base | shareit/gemma-4-12b-super |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `shareit/gemma-4-12b-super` en la informacion proporcionada. Las etiquetas del Hub indican `gemma4` y `continual-learning`, lo que sugiere que pertenece a la familia Gemma 4 y que fue sometido a un proceso de aprendizaje continuo sobre el modelo original, pero no se especifican capas, tipo de atencion, dimensiones ni mecanismos concretos.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card del repositorio GGUF es exclusivamente una ficha de cuantizacion: documenta los ficheros generados, los tipos de cuantizacion y las recomendaciones de uso, sin informacion de entrenamiento. La presencia de ficheros `mmproj` (multi-modal supplement) indica que el modelo base admite entrada multimodal (imagen), aunque no se detalla el codificador visual ni la resolucion soportada.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el pipeline de la libreria transformers apuntan a un uso de chat multi-turno.
- Capacidades multimodales: la existencia de ficheros `mmproj-f16` y `mmproj-Q8_0` indica soporte de entrada de imagen en llama.cpp (vision).
- Aprendizaje continuo: etiqueta `continual-learning`, lo que sugiere ajuste incremental sobre el modelo Gemma base.
- Idiomas: la model card declara unicamente `en`; no se confirma soporte multilingue.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Generacion de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (7,5 GB) el modelo cabe en una GPU de 8-12 GB y permite chat multi-turno sin conexion a servicios externos, util para entornos con requisitos de privacidad.
- Analisis de imagenes en local: usando el fichero `mmproj` junto con la cuantizacion principal en llama.cpp, se pueden procesar capturas, diagramas o fotos para extraccion de texto y descripcion, sin enviar datos a la nube.
- Prototipado rapido de aplicaciones de IA: el rango de cuantizaciones (de Q2_K a Q8_0) permite ajustar el equilibrio calidad/memoria en portatiles con 8 GB de RAM o GPU, acelerando iteraciones de desarrollo.
- Despliegue en edge o entornos sin GPU: la variante Q2_K (4,9 GB) o Q3_K_S (5,6 GB) puede ejecutarse en CPU con llama.cpp u Ollama, adecuada para dispositivos con memoria limitada.
- Evaluacion comparativa de cuantizaciones: el repositorio publica 11 variantes de cuantizacion, lo que permite medir la degradacion de perplejidad y calidad entre Q2_K y Q8_0 en un mismo modelo, util para investigacion de metodos de cuantizacion.
- Integracion en pipelines de inferencia con endpoints compatibles: el tag `endpoints_compatible` facilita servir el modelo mediante APIs compatibles con OpenAI en herramientas como llama.cpp server u Ollama.
- Filtrado y clasificacion de contenido multimodal: con la variante mmproj se pueden clasificar imagenes o documentos escaneados en flujos batch locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB
  - Q3_K_S: ~5,6 GB
  - Q4_K_S: ~7,1 GB
  - Q4_K_M: ~7,5 GB
  - Q5_K_M: ~8,6 GB
  - Q6_K: ~9,9 GB
  - Q8_0: ~12,8 GB
  - mmproj-f16: ~0,2 GB adicionales si se usa vision
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano de pesos, una RTX 4090 (24 GB) ejecuta Q8_0 con holgura; una RTX 4070/4080 (12-16 GB) ejecuta Q4_K_M a Q6_K; una RTX 3060 (12 GB) ejecuta Q4_K_M con margen limitado.
- Cabe en GPU de consumo: si, desde Q2_K hasta Q8_0 segun VRAM disponible; las variantes Q4_K_S y Q4_K_M estan marcadas como "fast, recommended" por el autor.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base puede servirse con transformers. El tag `endpoints_compatible` sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: para contexto largo, sumar el consumo de la KV cache al tamano de los pesos; no se indica la longitud de contexto soportada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos concretos (no hay benchmarks ni especificaciones del modelo base mas alla del numero de parametros). Como referencia estructural, el repositorio ofrece cuantizaciones GGUF de un modelo de ~11,9B, categoria comparable a otros modelos de ~12B en formato GGUF, pero no se aportan cifras de rendimiento, contexto ni licencia de esos alternativos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12b-super-GGUF | ~11,9B | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas de shareit/gemma-4-12b-super |
| Alternativas de ~12B | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al tratarse de un modelo de la familia Gemma, es previsible que herede sesgos del entrenamiento original, pero no hay evidencia concreta en los datos disponibles.
- Riesgo de alucinacion: no se cuantifica; no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Limitaciones de idioma: la model card declara solo `en`; el uso en castellano no esta verificado y podria degradar la calidad.
- Restricciones de licencia: la licencia del repositorio es Apache 2.0, pero el modelo base `shareit/gemma-4-12b-super` puede tener condiciones adicionales (la familia Gemma suele usar licencias propias); verificar antes de uso comercial.
- Cuantizaciones de baja precision: Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para produccion se recomienda Q4_K_M o superior.
- Ficheros multimodales: el uso de vision requiere descargar ademas el fichero `mmproj` correspondiente; sin el, el modelo solo procesa texto.
- Longitud de contexto: no disponible, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- Fecha de creacion: el repositorio figura creado el 19 de diciembre de 2026; comprobar la vigencia y posibles actualizaciones del modelo base.
- Sin likes ni evaluaciones de la comunidad: el repositorio tiene 0 likes, lo que limita la validacion social del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-12b-super-GGUF
- Modelo base: https://huggingface.co/shareit/gemma-4-12b-super
- Cuantizaciones ponderadas/imatrix (i1): https://huggingface.co/mradermacher/gemma-4-12b-super-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#gemma-4-12b-super-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
