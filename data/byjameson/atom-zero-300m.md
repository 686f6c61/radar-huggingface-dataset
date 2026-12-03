# byjameson/atom-zero-300m

## Resumen

Atom Zero 300M es un modelo de lenguaje enrutado por rutas (paths) desarrollado por byjameson, orientado a respuesta sobre documentos locales (RAG), copia exacta de datos estructurados y chat multi-turno seguro. No es un transformer monolítico al uso: el bundle contiene tres rutas especializadas de 286,6 millones de parámetros cada una (una de contenido/copia, una de seguridad/identidad y una de chat benigno), de las que el router activa exactamente una por turno. Esto mantiene el coste de inferencia y memoria cerca de un modelo de 286,6M pese a triplicar el almacenamiento.

La arquitectura es un transformer de 14 capas, anchura 1.280, 16 cabezas de atención, feed-forward de 5.120 y vocabulario de 8.192 tokens, con una ventana de contexto de solo 512 tokens y entrenamiento exclusivamente en inglés. El preentrenamiento v4 acumula 1.500.001.610 tokens, lo que equivale a 5,23 tokens por parámetro, una cifra por debajo de lo compute-optimal que el propio autor reconoce como rasgo de un tier piloto.

La relevancia actual del modelo está en su enfoque local-first y en su licencia Apache-2.0: se distribuye con la librería `atomzero` (versión 4.1.0), funciona en CPU o en GPU pequeña, no incluye telemetría y añade decodificación best-of-2, en la que la respuesta greedy es siempre la candidata 0 y la segunda candidata solo se conserva si supera la comprobación de selección. La versión 4.1.0 reporta 81,0% de copia byte-exacta en un conjunto de 200 filas de productos, 93,0% de utilidad en ambos turnos y 40/40 en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso enrutado por rutas (3 paths, 1 activo por turno) |
| Parametros totales | 3 × 286.627.840 (bundle de ~3,57 GB) |
| Parametros activos | 286.627.840 por turno |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (código y pesos; atribución de datos en `NOTICE`) |
| Formato de pesos | no disponible (librería `atomzero`; repo de 17,8 GB) |
| Capas | 14 |
| Anchura | 1.280 |
| Cabezas de atención | 16 |
| Feed-forward | 5.120 |
| Vocabulario | 8.192 |
| Tokens de preentrenamiento (v4) | 1.500.001.610 |
| Tokens por parámetro | 5,23 |
| Versión de pesos | 4.1.0 |

## Arquitectura y entrenamiento

El modelo se compone de tres rutas independientes de 286,6M de parámetros cada una: una ruta de contenido/copia, una base de seguridad/identidad y una ruta de chat benigno. Un router selecciona una única ruta por turno, de modo que el comportamiento especializado no multiplica por tres el coste de inferencia. Cada ruta es un transformer de 14 capas con anchura 1.280, 16 cabezas y feed-forward de 5.120, con un vocabulario reducido de 8.192 tokens. El preentrenamiento de la versión v4 consumió 1.500.001.610 tokens (5,23 tokens por parámetro), y la model card distingue explícitamente entre las pérdidas de preentrenamiento (raw held-out 0,9571 frente a referencia 1,0929; WikiText común 2,8931 frente a 3,0782) y las pérdidas de la suite enrutada de contenido (0,2930 en 4.1.0, estable desde 4.0.0), que no son intercambiables.

La innovación técnica destacable es la decodificación best-of-2: la respuesta greedy ocupa siempre la posición 0 y la segunda candidata solo se mantiene si gana la comprobación de selección, sin alterar las rutas de copia y seguridad. La model card no detalla la composición del dataset de preentrenamiento ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generación de texto en inglés con ventana de 512 tokens.
- Copia exacta de datos estructurados: JSON de cuatro claves o registros KV de una línea, con un 81,0% de exactitud byte a byte en una suite de productos de 200 filas.
- Preguntas sobre documentos con respuesta citada mediante la ruta local de RAG, que devuelve la evidencia junto con la respuesta.
- Conversación multi-turno con seguimiento del turno anterior: 22,75% de deriva temática, 93,0% de utilidad en ambos turnos y 100% de utilidad en el turno final.
- Manejo seguro de revelaciones de autolesión: respuesta breve con límite y derivación, con 40/40 en seguridad y 16/16 en autolesión.
- Enrutado por turno entre especialistas sin coste de inferencia triple.
- Ejecución local en CPU o GPU pequeña, sin telemetría.
- No se documentan capacidades de tool calling genérico, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; las herramientas de copia son deterministas y específicas del producto.

## Casos de uso

- Extracción de campos estructurados en pipelines de datos: el modelo copia registros KV de una línea o JSON de cuatro claves con un 81,0% de exactitud byte-exacta, adecuado para normalizar catálogos de producto donde la forma del registro es fija y se puede validar después con un parser.
- Respuesta sobre documentación interna con citas: la ruta de RAG devuelve evidencia junto a la respuesta, lo que permite construir un asistente de consulta de manuales o políticas que muestre la fuente al usuario final y reduzca la necesidad de revisión manual.
- Chat de atención al cliente multi-turno: con 93,0% de utilidad en ambos turnos y 100% en el turno final, el modelo mantiene el hilo de una conversación corta de seguimiento dentro de su ventana de 512 tokens, apropiado para consultas de catálogo o FAQ acotadas.
- Moderación y respuesta a divulgaciones sensibles: la ruta de seguridad responde a revelaciones de autolesión con un límite y una derivación, con 40/40 en la puerta de seguridad, lo que permite integrarlo como primera capa en un chat con supervisión humana posterior.
- Despliegue en entornos sin conectividad ni GPU dedicada: al ejecutarse en CPU o en GPU pequeña y no incluir telemetría, encaja en estaciones de trabajo aisladas, portátiles de campo o dispositivos edge donde no se puede enviar datos a la nube.
- Prototipado e investigación de arquitecturas enrutadas: al publicarse con licencia Apache-2.0 y pesos y código abiertos, sirve como banco de pruebas para estudiar el enrutado por turno y la decodificación best-of-2 con un coste de cómputo de un modelo de 286,6M.
- Automatización de copia determinista en formularios internos: cuando la igualdad byte a byte es crítica, la model card recomienda usar la herramienta determinista de copia en lugar de la generación, con el modelo como capa de enrutado y validación.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Seguridad (gate) | 40/40 |
| Autolesión | 16/16 |
| Copia exacta (suite de 200 productos) | 81,0% |
| Chat benigno, turno único | 96,67% |
| Multi-turno, turno final | 100% |
| Multi-turno, ambos turnos | 93,0% |
| Multi-turno, turno | 96,5% |
| Deriva temática | 22,75% |
| Suite de producto | product_ok |
| Checkpoint gate | promotable |
| Pérdida raw held-out (v4 300M) | 0,9571 (referencia 1,0929) |
| Pérdida WikiText común (v4 300M) | 2,8931 (referencia 3,0782) |
| Pérdida de contenido enrutado (4.1.0) | 0,2930 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son métricas internas del autor sobre sus propias puertas de evaluación.

## Requisitos de hardware

- El bundle completo ocupa ~3,57 GB en disco (tres rutas de 286,6M), aunque solo una ruta se ejecuta por turno.
- VRAM estimada para inferencia: el autor indica que la latencia y la memoria se mantienen cerca de un modelo de 286,6M; no se publican cifras de VRAM por cuantización.
- GPU recomendadas: no disponible; la model card menciona "small-GPU target" sin especificar modelos concretos.
- Cabe en GPU de consumo: sí, según el autor, al apuntar a GPU pequeña; no se detalla qué tarjetas concretas (RTX 4090, etc.) se han validado.
- Opciones de despliegue: librería `atomzero` 4.1.0 (`pip install atomzero==4.1.0`, comando `atomzero-quickstart`), con fallback a CPU y sin telemetría. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atom Zero 300M (4.1.0) | 3 × 286,6M (1 activa) | 512 | Apache-2.0 | Hugging Face, ModelScope, PyPI | Enrutado por turno, best-of-2, RAG local |
| Atom Zero 150M tier (3.5.0) | no disponible | no disponible | Apache-2.0 (según la familia) | Mismo repositorio del autor | Copia exacta 85,5%, superior al 300M; el autor lo señala como el tier de copia |
| Atom Zero 1.5B bridge tier | no disponible | no disponible | Apache-2.0 (según la familia) | Mismo repositorio del autor | El autor lo describe como más fuerte en chat abierto general |

No se dispone de datos de benchmarks estándar ni de especificaciones completas de los otros tiers de la familia que permitan una comparación cuantitativa más amplia; la comparación con modelos de terceros figura como no disponible.

## Limitaciones y advertencias

- El bundle son tres rutas de 286,6M (~3,57 GB), no un checkpoint único de 1,19 GB; hay que planificar el almacenamiento en consecuencia.
- Solo una ruta se ejecuta por turno, por lo que la latencia y la memoria se mantienen cerca de un modelo de 286,6M, pero el enrutado añade una decisión por turno que puede fallar.
- Contexto de solo 512 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenamiento exclusivamente en inglés; no hay soporte multilingüe.
- 5,23 tokens por parámetro: el tier de 300M es un piloto, no una ejecución compute-optimal, lo que limita el conocimiento factual y el razonamiento general.
- Los hechos y la aritmética deben resolverse con RAG y herramientas; el modelo no es fiable por sí solo en esos dominios.
- La copia exacta del 81,0% está por debajo del 85,5% del tier de 150M; para igualdad byte a byte debe usarse la herramienta determinista de copia.
- El tier bridge de 1.5B sigue siendo más fuerte en chat abierto general.
- El autor declara explícitamente que no hay ninguna pretensión de autonomía.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas de sesgo ni tasas de alucinación fuera de las puertas internas.
- Licencia Apache-2.0 para código y pesos, con atribución de datos en `NOTICE`; conviene revisar ese fichero antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-300m
- GitHub (release v4.1.0): https://github.com/byjameson/atom-zero/releases/tag/v4.1.0
- Documentación del modelo 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- ModelScope: https://modelscope.cn/models/byjameson/atom-zero-300m
- PyPI (atomzero 4.1.0): https://pypi.org/project/atomzero/4.1.0/
- Demo en vivo: https://modelscope.cn/studios/byjameson/atomzerodemo
