# mradermacher/ZGCM-1.5-27B-i1-GGUF

## Resumen

ZGCM-1.5-27B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo ZGCM-1.5-27B, publicado originalmente por el usuario zgcagi en Hugging Face. No se trata de un modelo entrenado desde cero por mradermacher, sino de una distribucion derivada: su valor esta en ofrecer el modelo base en formatos comprimidos listos para ejecutarse con llama.cpp y herramientas compatibles, incluyendo variantes con cuantizacion por imatrix.

El modelo base cuenta con 26.895.998.464 parametros (aproximadamente 27.000 millones), lo que lo situa en la categoria de modelos densos de gran tamano, aptos para razonamiento y conversacion pero con requisitos de hardware considerables. La model card del repositorio es extremadamente parca: no incluye informacion sobre arquitectura, datos de entrenamiento, licencia ni idiomas soportados, por lo que buena parte de los datos tecnicos de esta ficha figuran como no disponibles.

La relevancia de esta publicacion es practica: permite desplegar un modelo de 27B en hardware de consumo mediante cuantizaciones de 2 a 6 bits, con la etiqueta conversational y compatibilidad con endpoints, lo que facilita su integracion en aplicaciones de chat. Al no haber descargas ni likes registrados en el momento de la consulta, se trata de una publicacion reciente y practicamente sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ZGCM-1.5-27B; presumiblemente transformer denso, sin confirmar) |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small-IQ4_NL), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base ZGCM-1.5-27B en la documentacion proporcionada. El recuento de parametros (26.895.998.464) corresponde a un modelo denso de aproximadamente 27.000 millones de parametros; no hay indicios de que se trate de una arquitectura MoE, SSM o hibrida. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similares.

Lo unico documentado es el proceso de cuantizacion: el repositorio contiene cuantizaciones ponderadas con imatrix (matriz de importancia) del modelo original, generadas con una version 2 del pipeline de cuantizacion y conversion desde formato Hugging Face. La presencia de imatrix suele mejorar la calidad de las cuantizaciones de baja precision (IQ1 a IQ3) al ponderar los pesos segun su relevancia para la perplejidad, aunque no se aportan metricas que lo confirmen en este caso.

## Capacidades

- Generacion de texto conversacional: la etiqueta conversational indica que el modelo base esta orientado a dialogos multi-turno, aunque no se detalla el formato de prompt.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere que puede servirse a traves de infraestructuras de inferencia compatibles con la API de Hugging Face.
- Cuantizacion flexible: al ofrecerse en 24 variantes de cuantizacion (de IQ1_S a Q6_K), permite ajustar el equilibrio entre calidad y memoria en funcion del hardware.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Despliegue local de chat conversacional: usar las variantes Q4_K_M o Q5_K_M con llama.cpp u Ollama para ejecutar un asistente de 27B en una estacion de trabajo con GPU de 24 GB, aprovechando la cuantizacion para reducir el uso de VRAM sin perder demasiada calidad.
- Prototipado rapido en CPU: las variantes IQ2 o Q2_K permiten probar el modelo en maquinas sin GPU dedicada, con un rendimiento menor pero suficiente para validar flujos de conversacion antes de invertir en hardware.
- Servicio de inferencia autoalojado: gracias a la etiqueta endpoints_compatible, el modelo cuantizado puede integrarse en un endpoint interno que exponga una API compatible, sirviendo a equipos de desarrollo que necesiten un modelo privado sin depender de proveedores externos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir empiricamente la degradacion de calidad (por ejemplo, en perplejidad o en tareas de razonamiento) entre IQ1_S y Q6_K para decidir el punto de equilibrio optimo.
- Fine-tuning ligero sobre la marcha: aunque el formato GGUF no es el ideal para entrenamiento, las herramientas de llama.cpp permiten adaptar el modelo cuantizado con LoRA para dominios especificos y desplegarlo despues en el mismo formato.
- Generacion de texto por lotes en entornos con memoria limitada: usar Q3_K_M o Q4_K_S para procesar grandes volumenes de documentos en pipelines de resumen o clasificacion, donde el throughput importa mas que la maxima fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del repo de 23,9 GB y el numero de parametros):
  - IQ1_S / IQ2_XXS: en torno a 6-8 GB.
  - Q2_K / IQ3_XXS: en torno a 9-11 GB.
  - Q4_K_M / IQ4_XS: en torno a 15-17 GB.
  - Q5_K_M: en torno a 18-20 GB.
  - Q6_K: en torno a 21-23 GB.
- GPU recomendadas: A100 40/80 GB o H100 para las variantes de mayor precision con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para las mismas variantes; RTX 4080 (16 GB) para Q4_K_S o IQ4_XS.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizaciones bajas, en GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card no describe arquitectura, entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para produccion con garantias.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe contactarse con el autor del modelo base (zgcagi) antes de cualquier despliegue comercial.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: desconocidas; la ausencia de metadatos impide saber la ventana de contexto real y los idiomas entrenados.
- Cuantizaciones muy agresivas: las variantes IQ1_S e IQ2_XXS pueden degradar notablemente la coherencia y la capacidad de razonamiento; no se recomiendan para tareas criticas.
- Sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta; el modelo no ha sido probado de forma amplia por la comunidad.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-10, lo que sugiere un error de metadatos o una publicacion programada; conviene verificar la integridad de los archivos antes de usarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ZGCM-1.5-27B-i1-GGUF
- Modelo base: https://huggingface.co/zgcagi/ZGCM-1.5-27B
