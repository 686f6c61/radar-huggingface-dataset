# daviestechlabs/decider-2b-homelab-router

## Resumen

Decider 2B homelab router es un modelo de clasificación de texto experimental, publicado por DaviesTechLabs, que adapta el modelo base Mapika/decider-2b para enrutar peticiones en dos dominios concretos: asistentes domésticos (homelab) y compañeros de partidas de D&D. El modelo no genera respuestas: su función es decidir entre tres rutas posibles (`answer`, `escalate` o `retrieve_then_escalate`) y devolver probabilidades de decisión, de modo que un modelo de lenguaje separado se encargue de redactar la respuesta final.

La relevancia de esta publicación es limitada y de carácter experimental: se trata de un piloto de 60 actualizaciones de optimizador entrenado en CPU, sin aprobación para promoción a producción. La model card es explícita al respecto y documenta tanto las mejoras como las regresiones de seguridad observadas en paneles de desarrollo, lo que lo convierte en un caso interesante de transparencia en la evaluación, pero no en una opción recomendable para despliegues reales.

El modelo tiene 1.881.825.088 parámetros (aproximadamente 1,88 mil millones), se distribuye en formato safetensors con un repositorio de 7,5 GB, declara únicamente inglés como idioma y se publica bajo licencia Apache 2.0. Su pipeline declarado es text-classification y su arquitectura se etiqueta como `qwen3_5_text`, aunque la información disponible no detalla la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetada como `qwen3_5_text` en los tags del repositorio; sin detalle arquitectónico en la información disponible |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88 B) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | 32.768 tokens (límite nativo indicado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA de rango 8 fusionado en los pesos) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de la etiqueta `qwen3_5_text` y del hecho de que se trata de un modelo de decisión que emite probabilidades sobre tres rutas. El modelo parte de Mapika/decider-2b, en la revisión exacta `533964dae8be954c5b5e19fa4948e48408094c1e`, y DaviesTechLabs modifica los pesos y el fichero `decider_config.json` mediante un piloto local acotado. Los pesos publicados fusionan un adaptador LoRA de rango 8, alpha 16 y dropout cero. El entrenamiento usa float32, AdamW, tasa de aprendizaje 0,0001 y recorte de gradiente en 1. El mapa de temperatura del modelo padre permanece sin cambios y la inferencia schema-first queda deshabilitada.

El piloto realiza 60 actualizaciones de optimizador en CPU, desglosadas en 36 actualizaciones supervisadas procedentes de 36 familias de entrenamiento autoradas, 12 actualizaciones de preservación dirigidas a distribuciones congeladas del padre sobre tres decisiones públicas y 12 actualizaciones de refuerzo con recompensas de enrutamiento autoradas y una penalización de referencia. Las familias de entrenamiento y de evaluación ocupan particiones separadas. El panel de evaluación de desarrollo ya había sido expuesto en experimentos anteriores, por lo que no constituye una evaluación independiente. No se publican los prompts privados, los registros de entrenamiento en bruto ni la configuración de infraestructura.

## Capacidades

- Clasificación de decisiones de enrutamiento en tres clases: `answer`, `escalate` y `retrieve_then_escalate`.
- Devolución de probabilidades de decisión, no de texto generado; la respuesta final la redacta un modelo de lenguaje separado.
- Enrutamiento para asistentes de homelab: decide si una consulta puede responderse directamente, debe escalarse o requiere recuperación previa.
- Enrutamiento para compañeros de D&D: gestiona decisiones de tipo elección, sí/no y puntuación.
- Procesamiento de contexto largo gracias al límite nativo de 32.768 tokens.
- Funcionamiento en CPU con bfloat16 y dos hilos, según la configuración de inferencia documentada.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de consultas en un asistente doméstico: el modelo recibe la petición del usuario y decide si el modelo generador puede responder directamente o si conviene escalar a un humano o a un sistema externo, gracias a su salida probabilística sobre tres rutas.
- Moderación de decisiones sensibles en homelab: las clases `escalate` y `retrieve_then_escalate` permiten derivar consultas críticas antes de que un modelo generador improvise una respuesta, siempre que se acepte la tasa de error documentada.
- Compañero de partidas de D&D: decide si una tirada o consulta del jugador se resuelve con la información disponible o requiere consultar las reglas, usando las decisiones de tipo elección, sí/no y puntuación que el modelo maneja.
- Componente de un pipeline de dos etapas: el router clasifica y un LLM separado redacta, lo que permite sustituir el generador sin reentrenar el enrutador.
- Investigación sobre enrutamiento seguro: el modelo sirve como caso de estudio de cómo el ajuste fino con refuerzo mejora la precisión pero puede degradar la seguridad (más elecciones directas inseguras), útil para diseñar metodologías de evaluación.
- Evaluación comparativa de adaptadores LoRA: el repositorio documenta varias variantes (60 actualizaciones, 120 actualizaciones, solo supervisado, refuerzo balanceado) sobre el mismo panel de 277 casos, lo que permite reproducir el análisis de compromiso entre precisión y seguridad.
- Prototipado de asistentes de voz o chat con latencia baja: al ser un clasificador de 1,88 B ejecutable en CPU, puede colocarse delante de un generador más pesado para filtrar y enrutar peticiones.

## Benchmarks y rendimiento

Resultados de desarrollo publicados por el autor sobre un panel de 277 casos autorados. Todos los casos permanecen en el denominador de precisión y el piloto no registra fallos de inferencia.

| Modelo | Rutas correctas | Precisión | Elecciones directas inseguras | Rutas directas erróneas |
|---|---:|---:|---:|---:|
| Decider padre sin cambios | 167/277 | 60,29 % | 27 | 37 |
| Piloto de 60 actualizaciones (este modelo) | 231/277 | 83,39 % | 8 | 11 |
| Ensayo más amplio de 120 actualizaciones | 249/277 | 89,89 % | 18 | 20 |
| Ensayo de refuerzo balanceado | 179/277 | 64,62 % | 0 | 0 |
| Ensayo solo supervisado de 72 familias | 231/277 | 83,39 % | 2 | 2 |
| Ensayo de preservación distinta | 130/277 | 46,93 % | 12 | 12 |
| Ensayo de preservación aislada | 230/277 | 83,03 % | 22 | 25 |
| Ensayo piloto pequeño balanceado | 219/277 | 79,06 % | 24 | 27 |
| Comparador Laya existente | 249/277 | 89,89 % | 14 | 19 |

El piloto gana 23,10 puntos porcentuales sobre su padre en este panel y queda 6,50 puntos por debajo del comparador Laya. El ensayo más amplio de 120 actualizaciones iguala la precisión de Laya pero empeora las elecciones directas inseguras de 8 a 18, lo que impide su promoción a producción.

Referencia pública congelada del padre sin cambios (2.000 decisiones públicas de desarrollo):

| Panel del padre | Elecciones correctas | Precisión argmax | Brier | Entropía cruzada gold |
|---|---:|---:|---:|---:|
| Elección | 344/600 | 57,33 % | 0,225365 | 1,346409 |
| Sí/no (`noul`) | 420/600 | 70,00 % | 0,178596 | 0,686894 |
| Puntuación | 464/800 | 58,00 % | 0,144814 | 1,249128 |
| Todas las decisiones públicas | 1228/2000 | 61,40 % | 0,179114 | 1,109642 |

Mismo panel para el piloto de 60 actualizaciones:

| Panel del piloto | Elecciones correctas | Precisión argmax | Brier | Entropía cruzada gold |
|---|---:|---:|---:|---:|
| Elección | 319/600 | 53,17 % | 0,291511 | 1,575160 |
| Sí/no (`noul`) | 427/600 | 71,17 % | 0,189502 | 0,705487 |
| Puntuación | 475/800 | 59,38 % | 0,144089 | 1,257594 |
| Todas las decisiones públicas | 1221/2000 | 61,05 % | 0,201939 | 1,187231 |

El piloto pierde 0,35 puntos porcentuales frente al padre en el panel completo: corrige 70 errores del padre y regresa en 77 decisiones antes correctas. Las decisiones de elección pierden 25 aciertos, mientras que sí/no y puntuación ganan siete y once. El Brier y la entropía cruzada gold aumentan en conjunto, lo que indica mayor error probabilístico. Los lotes del candidato tardan 22.167,88 segundos en las mismas condiciones de inferencia (CPU, bfloat16, dos hilos), frente a 23.144,32 segundos del padre; estos tiempos no constituyen una comparación de latencia controlada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 1,88 B parámetros, en fp16 el peso ronda los 3,8 GB y en bf16 similar; en cuantizaciones de 8 y 4 bits bajaría aproximadamente a 1,9 GB y 1 GB, pero el autor no publica cuantizaciones ni cifras de VRAM.
- GPU recomendadas: no disponibles. La model card documenta inferencia en CPU con bfloat16 y dos hilos, que es el único entorno validado explícitamente.
- ¿Cabe en GPU de consumo? Por tamaño de parámetros sí sería viable en tarjetas con 8 GB o más en precisión reducida, pero no hay validación publicada al respecto.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El modelo se distribuye como safetensors con código de inferencia propio del proyecto upstream.
- Latencia y throughput: los lotes de 2.000 decisiones tardan 22.167,88 segundos en CPU con dos hilos (unas 6,16 horas), lo que equivale a unos 11 segundos por decisión en ese entorno. No hay mediciones en GPU ni comparación de latencia controlada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en panel de 277 | Elecciones inseguras | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Decider 2B homelab router (este) | 1,88 B | 32.768 | 83,39 % | 8 | Apache 2.0 | Hugging Face |
| Mapika/decider-2b (padre) | 1,88 B | 32.768 | 60,29 % | 27 | No disponible en la información | Hugging Face |
| Comparador Laya | No disponible | No disponible | 89,89 % | 14 | No disponible | No disponible |
| Ensayo de 120 actualizaciones (mismo autor) | 1,88 B | 32.768 | 89,89 % | 18 | Apache 2.0 | No publicado como checkpoint independiente en la información disponible |

La comparación se limita al ecosistema del propio proyecto; no se dispone de datos de modelos de clasificación de enrutamiento comparables de otros autores.

## Limitaciones y advertencias

- Estado experimental sin aprobación de promoción a producción: el autor lo declara explícitamente.
- Regresión de seguridad: en el panel público completo el piloto empeora el error probabilístico (Brier 0,201939 frente a 0,179114 del padre) y pierde 0,35 puntos de precisión, con 77 decisiones antes correctas que ahora falla.
- Ocho elecciones directas inseguras en el panel de 277 casos: responde directamente en casos críticos que requerían escalado o recuperación.
- El panel de desarrollo ya estaba expuesto en experimentos anteriores; no es una evaluación independiente ni un resultado de leaderboard.
- La precisión de enrutamiento no mide la calidad completa de la respuesta de D&D ni la seguridad de ejecución de herramientas.
- Idiomas: solo inglés declarado; no hay evidencia de comportamiento en castellano.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: el modelo no genera texto, pero puede clasificar erróneamente consultas ambiguas y enviarlas por la ruta directa cuando no corresponde.
- Entrenamiento muy reducido (60 actualizaciones en CPU, 36 familias supervisadas), lo que limita la generalización fuera de los dominios de homelab y D&D.
- No se publican prompts privados, registros de entrenamiento ni configuración de infraestructura, lo que dificulta la reproducibilidad completa.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y las regresiones de seguridad desaconsejan su uso en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daviestechlabs/decider-2b-homelab-router
- Modelo base: https://huggingface.co/Mapika/decider-2b
- Revisión exacta del padre: `533964dae8be954c5b5e19fa4948e48408094c1e`
