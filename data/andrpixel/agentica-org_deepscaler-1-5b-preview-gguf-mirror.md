# AndrPixel/agentica-org_DeepScaleR-1.5B-Preview-GGUF-mirror

## Resumen

DeepScaleR-1.5B-Preview es un modelo de lenguaje de 1.777 millones de parámetros (aproximadamente 1,78 mil millones) desarrollado por Agentica, orientado específicamente al razonamiento matemático y a la resolución de problemas de competición. Se trata de un modelo compacto que busca ofrecer capacidades de razonamiento profundo con un coste computacional muy reducido, lo que lo hace atractivo para despliegues en hardware modesto y para investigación sobre técnicas de razonamiento en modelos pequeños.

La ficha que nos ocupa no documenta el modelo original, sino un espejo no oficial: el repositorio `AndrPixel/agentica-org_DeepScaleR-1.5B-Preview-GGUF-mirror` es una copia byte a byte del archivo `agentica-org_DeepScaleR-1.5B-Preview-Q4_K_M.gguf` publicado por bartowski, en la revisión `9632aa047524c44510438cb3a7bc6262833e9014`. El autor del espejo indica explícitamente que no es una publicación oficial y que la autoría y los derechos corresponden al proyecto original. El SHA-256 del archivo copiado es `bf51b412360a84792ae9145e2ca322379234c118dbff498ff08e589253b67ded`.

El interés de este repositorio es fundamentalmente práctico: proporciona una cuantización Q4_K_M lista para usar con llama.cpp y derivados (Ollama, LM Studio), con licencia MIT, en un archivo de aproximadamente 1,1 GB. Es relevante para quien quiera probar el modelo original sin depender de la disponibilidad del repositorio de bartowski, aunque conviene tener presente que se trata de un espejo de terceros y no de la fuente canónica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 1,5B; detalles no documentados en la informacion proporcionada) |
| Parametros totales | 1.777.088.000 (aproximadamente 1,78 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido en este espejo); el repositorio original de bartowski ofrece otras cuantizaciones, no detalladas aqui |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo `agentica-org_DeepScaleR-1.5B-Preview-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. Por el nombre y el tamano, se trata de un modelo de lenguaje de aproximadamente 1,78 mil millones de parametros, presumiblemente basado en una arquitectura transformer densa y especializado en razonamiento matematico mediante tecnicas de razonamiento extendido (el sufijo "DeepScaleR" y el caracter "Preview" sugieren un entrenamiento orientado a cadenas de razonamiento largas). Los detalles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO o RL con verificacion de respuestas no estan disponibles.

La unica innovacion tecnica documentada en este repositorio es la cuantizacion Q4_K_M generada por bartowski, que segun los tags del repositorio incluye una matriz de importancia (`imatrix`), lo que suele mejorar la calidad de la cuantizacion en comparacion con una cuantizacion K-quants estandar. El espejo no introduce ninguna modificacion sobre el archivo original.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta orientado a la resolucion de problemas matematicos y tareas que requieren razonamiento paso a paso.
- Razonamiento matematico: su proposito declarado es resolver problemas de competicion y calculo, con cadenas de razonamiento extensas (etiquetas think, segun la convencion habitual en esta familia de modelos).
- Conversacion: el tag `conversational` del repositorio indica que el modelo puede emplearse en formato de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el archivo GGUF puede servirse mediante infraestructura compatible con la API de Hugging Face Endpoints.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el enfoque en cadenas de razonamiento largas es compatible con flujos multi-paso, pero no hay confirmacion en la documentacion.
- Capacidades multilingues: no disponibles; no se documentan idiomas soportados.
- Vision o audio: no soportados segun la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos en local: el modelo puede ejecutarse en un portatil con llama.cpp u Ollama gracias a su cuantizacion Q4_K_M de aproximadamente 1,1 GB, lo que permite resolver ejercicios de algebra, calculo y problemas de competicion sin conexion a servicios en la nube.
- Tutoria educativa automatizada: integrado en una aplicacion de aprendizaje, el modelo puede generar explicaciones paso a paso de problemas matematicos, aprovechando su entrenamiento orientado a cadenas de razonamiento para mostrar el procedimiento y no solo el resultado.
- Prototipado rapido de pipelines de razonamiento: investigadores que estudian tecnicas de chain-of-thought o verificacion de respuestas pueden usar este modelo como banco de pruebas de bajo coste antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones: al existir el repositorio original de bartowski con multiples cuantizaciones, este espejo Q4_K_M sirve como referencia para medir la perdida de calidad frente a pesos sin cuantizar en tareas de matematicas.
- Despliegue en entornos con recursos limitados: con 1,78 mil millones de parametros y cuantizacion de 4 bits, el modelo cabe en GPUs de consumo e incluso puede ejecutarse en CPU, lo que lo hace adecuado para dispositivos edge o servidores sin aceleradores dedicados.
- Generacion de ejercicios y soluciones: puede utilizarse para crear bancos de problemas matematicos con sus soluciones razonadas, utiles en plataformas de evaluacion o en la generacion de datos sinteticos para fine-tuning.
- Pruebas de integracion de aplicaciones de IA: el autor del espejo indica que lo usa para probar la aplicacion "Mi servidor con IA", por lo que es un caso real de uso como modelo de prueba en el desarrollo de infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas de MMLU, GSM8K, HumanEval ni de ningun otro conjunto de evaluacion, y tampoco se proporcionan datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB solo para los pesos en Q4_K_M; con overhead de contexto y KV cache, se recomienda al menos 2-3 GB de VRAM para contextos moderados (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con 3 GB o mas de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien funciona en GPUs de datacenter (A100, H100) aunque estas estarian sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere soporte en infraestructura de Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 1,78B en 4 bits, la generacion deberia ser rapida en GPU de consumo, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales. Se incluyen alternativas de tamano similar orientadas a razonamiento, con datos solo cuando son conocidos de forma general; los campos no confirmados se marcan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato en este contexto | Notas |
|---|---|---|---|---|---|
| DeepScaleR-1.5B-Preview (este espejo) | 1,78B | no disponible | MIT | GGUF Q4_K_M | Orientado a razonamiento matematico; espejo no oficial |
| Qwen2.5-Math-1.5B | 1,5B | no disponible | Apache 2.0 (segun publicacion original) | safetensors/GGUF | Especializado en matematicas |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | MIT (segun publicacion original) | safetensors/GGUF | Destilado de razonamiento de DeepSeek-R1 |
| SmolLM2-1.7B | 1,7B | no disponible | Apache 2.0 (segun publicacion original) | safetensors/GGUF | Modelo generalista pequeno |

Los datos de contexto y rendimiento de los modelos comparados no se han verificado en la informacion proporcionada y deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- Espejo no oficial: este repositorio no es una publicacion del desarrollador original; la autoria y la responsabilidad sobre el modelo corresponden a Agentica y a bartowski (cuantizacion). Para uso en produccion, conviene referenciar el repositorio canonico.
- Sin garantias de mantenimiento: el espejo fue creado y actualizado el mismo dia (2026-12-12) y no hay indicios de que vaya a recibir actualizaciones; si el repositorio original cambia de revision, este espejo quedara desactualizado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar razonamientos plausibles pero incorrectos, especialmente en problemas matematicos complejos; no debe usarse como unica fuente de verdad en contextos criticos.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo pequeno y especializado, se desconoce su comportamiento en dominios fuera de las matematicas.
- Limitaciones de idioma: no se documentan los idiomas soportados; el entrenamiento orientado a matematicas sugiere un sesgo hacia el ingles, pero no esta confirmado.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide garantizar su comportamiento en conversaciones o documentos largos.
- Restricciones de licencia: la licencia MIT permite uso comercial y modificacion, pero el usuario debe verificar que la licencia del modelo original en la revision citada sea efectivamente MIT, como indica el espejo.
- Un solo tipo de cuantizacion: este espejo solo contiene Q4_K_M; para otras cuantizaciones (Q2, Q8, etc.) hay que acudir al repositorio de bartowski.
- Caveat de produccion: al ser un modelo de 1,78B, su capacidad de razonamiento es limitada en comparacion con modelos mayores; es adecuado para tareas acotadas y prototipado, no para cargas de trabajo de alta exigencia sin evaluacion previa.

## Enlaces

- Repositorio del espejo en Hugging Face: https://huggingface.co/AndrPixel/agentica-org_DeepScaleR-1.5B-Preview-GGUF-mirror
- Repositorio original de la cuantizacion (bartowski): https://huggingface.co/bartowski/agentica-org_DeepScaleR-1.5B-Preview-GGUF
- Repositorio del modelo original (Agentica): https://huggingface.co/agentica-org/DeepScaleR-1.5B-Preview
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
