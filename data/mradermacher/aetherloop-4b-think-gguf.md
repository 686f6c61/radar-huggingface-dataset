# mradermacher/AetherLoop-4B-Think-GGUF

## Resumen

AetherLoop-4B-Think-GGUF es la coleccion de cuantizaciones estaticas en formato GGUF del modelo AetherLoop-4B-Think, publicado por el usuario mradermacher (nethype GmbH) a partir de los pesos originales de entity2260. El modelo base es un transformer con arquitectura de tipo "looped-transformer" —etiquetado tambien como derivado de Gemma 4 en los tags del repositorio— disenado especificamente para razonamiento y calibracion de confianza (Brier calibration) con capacidad de abstenerse ("abstain") cuando no tiene certeza suficiente.

El repositorio ofrece catorce archivos GGUF (Q2_K, Q3_K_S/M/L, IQ4_XS, Q4_K_S/M, Q5_K_S/M, Q6_K, Q8_0 y f16) que permiten ejecutar el modelo en CPU, GPU consumer y entornos con VRAM limitada mediante llama.cpp, Ollama o backends compatibles con GGUF, sin necesidad de cargar los pesos completos en precision f16 (15 GB). El modelo declara estar orientado al idioma ingles y a uso conversacional, y su licencia es la de Gemma.

Los metadatos del Hub indican 7.463.013.674 parametros totales de pesos, lo que sugiere que el "4B" del nombre comercial no refleja el numero exacto de parametros almacenados; el tamano del repo completo es de 74,8 GB. Fue creado el 23 de diciembre de 2026 y contaba con 1.812 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (etiquetado aetherloop / gemma4 en los tags del repositorio); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub); el nombre comercial indica 4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (tambien existen variantes i1/imatrix en repositorio separado) |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | gemma (licencia de Google Gemma; condiciones especificas no detalladas en el repositorio) |
| Formato de pesos | GGUF (tambien se referencia el modelo base en Transformers) |

## Arquitectura y entrenamiento

El modelo base, entity2260/AetherLoop-4B-Think, emplea una arquitectura descrita como *looped-transformer*: en lugar de encadenar un numero fijo de capas, se reutiliza un bloque transformer iterativamente un numero de veces antes de producir la salida, lo que permite aumentar la profundidad efectiva de computo sin aumentar linealmente los parametros almacenados. Los tags de la model card apuntan a que el modelo deriva de la familia Gemma 4 y que incorpora mecanismos orientados a razonamiento explicito (los tags `reasoning` y `brier-calibration`) y a la calibracion de probabilidades de respuesta mediante puntuaciones de Brier, junto con una capacidad de abstenerse cuando la confianza es baja (`abstain`).

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO u otro metodo de alineamiento, ni de innovaciones adicionales (decodificacion especulativa, atencion lineal, etc.). La cuantizacion GGUF realizada por mradermacher corresponde a un proceso de conversion tipo `hf` sin cuantizacion de tensores de salida, y las cuantizaciones ponderadas con imatrix se publican en un repositorio independiente.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos ("thinking"), segun los tags `reasoning` del modelo.
- Calibracion de confianza mediante Brier calibration, pensada para que el modelo exponga su grado de certeza.
- Capacidad de abstencion ("abstain") ante preguntas fuera de su conocimiento o con incertidumbre alta.
- Inferencia con cuantizaciones GGUF de distintos niveles de precision para diferentes presupuestos de VRAM.
- Compatibilidad declarada con `endpoints_compatible` y formato conversacional.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling, agentes, codigo o matematicas, ni soporte multilingue distinto del ingles.

## Casos de uso

- Sistemas de preguntas y respuestas con deteccion de incertidumbre: la calibracion Brier y la capacidad de abstencion permiten que el modelo rechace responder cuando no tiene suficiente confianza, reduciendo respuestas erroneas en dominios sensibles.
- Atencion al cliente con derivacion a un humano: el modelo puede gestionar turnos conversacionales en ingles y, cuando el score de confianza cae por debajo del umbral, abstenerse y escalar el caso a un operador.
- Clasificacion y moderacion con umbral de confianza: las puntuaciones calibradas permiten fijar un umbral para aceptar o rechazar clasificaciones automaticamente.
- Razonamiento de multiples pasos en entornos locales: la arquitectura de bloques repetidos permite ejecutar razonamiento iterativo en una maquina de escritorio con cuantizaciones Q4_K_S o Q4_K_M de 5,3-5,4 GB.
- Asistentes de documentacion tecnica en ingles: el modelo puede resumir y responder preguntas sobre manuales o documentacion almacenada, siempre que la ventana de contexto lo permita (no disponible).
- Prototipado y evaluacion de sistemas de razonamiento en investigacion: la disponibilidad de doce precisiones distintas (desde Q2_K de 4,5 GB hasta f16 de 15 GB) permite medir el impacto de la cuantizacion en la calidad de la calibracion.
- Ejecucion en estaciones de trabajo sin GPU dedicada: las versiones Q2_K a Q4_K_S pueden ejecutarse en CPU mediante llama.cpp u Ollama con RAM moderada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5,4 GB con cuantizaciones de 2 a 4 bits (Q2_K a Q4_K_M), 5,7-6,3 GB con 5-6 bits (Q5_K_S a Q6_K), 8,1 GB con Q8_0 y 15 GB con f16, sin contar la memoria adicional para el contexto KV.
- GPUs recomendadas: no se especifican en la informacion disponible; por tamano de pesos, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en todas las cuantizaciones hasta Q8_0, y en GPUs de datacenter (A100, H100) en precision f16.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 8 GB de VRAM usando Q4_K_M o inferior; en equipos con 6-8 GB de RAM puede ejecutarse en CPU con cuantizaciones Q2_K a Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, y backends compatibles con GGUF; el repositorio tambien referencia el modelo base en Transformers y marca `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada. Como referencia de categoria, se comparan a continuacion solo los datos disponibles del modelo frente a caracteristicas tipicas de modelos de razonamiento de ~4B en GGUF, indicando explicitamente lo no disponible.

| Modelo | Parametros | Contexto | Razonamiento calibrado | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|
| AetherLoop-4B-Think-GGUF | 7.463.013.674 (metadatos Hub) | No disponible | Si (tags brier-calibration, abstain) | gemma | Si, Q2_K a f16 |
| Alternativa de ~4B no especificada | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; un modelo entrenado en ingles y calibrado en un dominio especifico puede mostrar sesgos hacia la distribucion de sus datos de entrenamiento.
- Riesgo de alucinacion: aunque incorpora calibracion de confianza y abstencion, estos mecanismos no garantizan la correccion factual de las respuestas; en cuantizaciones muy bajas (Q2_K, Q3_K_S) la calibracion puede degradarse.
- Limitaciones de idioma: la model card declara unicamente ingles; no hay evidencia de soporte para castellano.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: la licencia es `gemma`; cualquier uso comercial debe cumplir los terminos de la licencia de Google Gemma, que no se reproducen en este repositorio.
- Uso en produccion: las cuantizaciones de 2 y 3 bits (Q2_K a Q3_K_M) estan marcadas por el cuantizador como de menor calidad; para produccion se recomienda Q4_K_S, Q4_K_M, Q6_K o Q8_0, o las variantes i1/imatrix.
- El repositorio ocupa 74,8 GB por incluir todas las cuantizaciones; descargar el conjunto completo no es necesario para usar una sola variante.
- No hay informacion sobre tool calling, function calling ni soporte para agentes, por lo que no debe asumirse su funcionamiento en pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AetherLoop-4B-Think-GGUF
- Modelo base: https://huggingface.co/entity2260/AetherLoop-4B-Think
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/AetherLoop-4B-Think-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#AetherLoop-4B-Think-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
