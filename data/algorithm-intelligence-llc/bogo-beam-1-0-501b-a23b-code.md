# algorithm-intelligence-llc/BOGO-Beam-1.0-501B-A23B-Code

## Resumen

BOGO-Beam-1.0-501B-A23B-Code es un modelo derivado de Reflection Beam-1.0-501B-A23B (501.267.612.352 parámetros totales, 23B activos por token, arquitectura MoE) publicado por algorithm-intelligence-llc. Su propósito no es mejorar las capacidades de programación del modelo base, sino demostrar que el optimizador BOGO de Algorithm Intelligence permite continuar el preentrenamiento de todos los parámetros de un modelo de 501B en un único nodo de ocho NVIDIA H200, sin adaptadores ni capas congeladas.

El modelo se entrenó con 20 millones de tokens de código fuente procedente de repositorios públicos de GitHub creados a partir del 15 de octubre de 2026, una semana después del lanzamiento del modelo base. El resultado es una reducción del 7,6 % en la pérdida sobre código reservado (de 0,7223 a 0,6674) y un aumento de la precisión de predicción del siguiente token del 82,46 % al 83,27 %. Es relevante porque demuestra que el ajuste completo de un modelo de esa escala cabe en 118.533 MiB de VRAM por tarjeta (82 % de los 141 GB de una H200), frente a los aproximadamente 3.000 GB que requeriría AdamW con estado de 8 bits.

El repositorio ocupa 1.002,7 GB y se distribuye en formato safetensors con licencia Apache 2.0. No se ha evaluado ningún benchmark de código ni de conversación, por lo que su rendimiento frente al modelo base en tareas reales no está medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, según el modelo base Beam-1.0-501B-A23B |
| Parametros totales | 501.267.612.352 (501B) |
| Parametros activos | 23B por token |
| Longitud de contexto | no disponible (bloques de entrenamiento de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés y código; el resto, no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato del modelo base, sin cambios) |
| Tamano del repositorio | 1.002,7 GB |
| Modelo base | reflection/Beam-1.0-501B-A23B |
| Tipo de ajuste | continuación de preentrenamiento con todos los parámetros (full-parameter) |
| Tokenizador y plantilla de chat | los del modelo base, sin cambios |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base: un transformer con mezcla de expertos de 501B parámetros totales y 23B activos por token. No se ha publicado en la información disponible ningún detalle adicional sobre el número de capas, dimensión oculta, número de expertos, mecanismo de atención ni innovaciones específicas del modelo base.

El entrenamiento consistió en una continuación de preentrenamiento de todos los parámetros sobre 20,0 millones de tokens de código en Python, TypeScript, Rust y Go (un cuarto de los tokens cada uno), extraídos de repositorios públicos de GitHub creados el 15 de octubre de 2026 o después, con todos los commits de su historial posteriores a esa fecha. Se filtraron repositorios con licencias detectadas como MIT, Apache-2.0 o BSD, se excluyeron forks, ficheros vendorizados, generados y minificados, y ficheros fuera del rango de 200 bytes a 100 kB. El texto se concatenó fichero a fichero con token de fin y se cortó en bloques de 4.096 tokens, entrenando todos los tokens. El ritmo de aprendizaje tuvo un calentamiento durante el 5 % inicial de los pasos y una decaída hasta una décima parte en el 20 % final. Se realizaron 305 pasos de 65.536 tokens (dos bloques de 4.096 por tarjeta) a 8.362 tokens por segundo, con un tiempo de entrenamiento de 39,8 minutos y un coste estimado de 26,56 dólares a 40 dólares por hora.

El elemento técnico destacable es el optimizador BOGO, que permite mantener pesos, gradientes y estado del optimizador en un solo nodo de ocho H200 con un pico de 118.533 MiB en la tarjeta más cargada. La comparación con AdamW se realizó en un modelo más pequeño (Moonlight-16B-A3B, 50 millones de tokens de código, tres semillas, una H200): AdamW con estado de 8 bits terminó con una pérdida un 0,5 % menor, pero BOGO entrenó un 23 % más rápido con un 30 % menos de memoria. No se ejecutó AdamW a 501B porque los pesos solos (1.003 GB) no dejan espacio para un gradiente en el nodo.

## Capacidades

- Generación de texto y código en inglés, con el formato, tokenizador y plantilla de chat del modelo base.
- Continuación de preentrenamiento sobre código fuente reciente en Python, TypeScript, Rust y Go, lo que desplaza la distribución del modelo hacia ficheros de código sin procesar.
- Capacidades conversacionales heredadas del modelo base (etiqueta `conversational` en los metadatos del Hub), aunque su comportamiento en conversación no se ha medido frente al base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés y código declarados; el resto, no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Autocompletado y generación de código en editores: el modelo se entrenó sobre ficheros completos de código en Python, TypeScript, Rust y Go, por lo que puede utilizarse como base para completar funciones y ficheros en esos lenguajes, siempre que se valide su comportamiento frente al modelo base en tareas reales.
- Evaluación de optimizadores de memoria para ajuste completo: es el uso principal declarado por el autor. Sirve como referencia reproducible para medir el coste y la convergencia de BOGO en un modelo de 501B sobre un nodo de ocho H200.
- Investigación sobre continuación de preentrenamiento con datos recientes: el corpus está acotado por fecha de creación de repositorio y por licencia, con un manifiesto público de ficheros, lo que permite reproducir o ampliar el experimento con otros cortes temporales.
- Prototipado de pipelines de generación de código en entornos con licencias permisivas: la licencia Apache 2.0 y el filtrado de licencias del corpus facilitan el uso en proyectos que exigen trazabilidad de licencias, aunque cada fichero de entrenamiento conserva la suya.
- Estudio de deriva de capacidades tras ajuste completo: al no haberse medido qué conserva el modelo de las capacidades del base, puede usarse como caso de estudio para diseñar evaluaciones de olvido catastrófico en modelos MoE de gran escala.
- Servicio de inferencia autoalojado con el stack del modelo base: al mantener formato, tokenizador y plantilla de chat sin cambios, se puede desplegar con las mismas herramientas y configuraciones que Reflection Beam-1.0-501B-A23B sin adaptar el pipeline.

## Benchmarks y rendimiento

El autor no ejecutó ningún benchmark de código ni de conversación. La única métrica publicada es la pérdida sobre código reservado (1,0 millones de tokens de 69 repositorios, ninguno en el fichero de entrenamiento, de los cuales se leen 0,5 millones en cada evaluación):

| Tokens entrenados | 0 | 3,3M | 6,6M | 9,8M | 13,1M | 16,4M | 19,7M | 20,0M (este modelo) |
|---|---|---|---|---|---|---|---|---|
| Pérdida en reserva | 0,7223 | 0,6781 | 0,6730 | 0,6709 | 0,6692 | 0,6680 | 0,6672 | 0,6674 |
| Precisión siguiente token | 82,46 % | 83,08 % | 83,18 % | 83,22 % | 83,25 % | 83,26 % | 83,28 % | 83,27 % |

La mayor parte de la caída de pérdida ocurre en los primeros tres millones de tokens. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. Los pesos en BF16 ocupan 1.003 GB, por lo que la inferencia en precisión completa requiere varios aceleradores; no se han publicado estimaciones para cuantizaciones.
- GPU recomendadas para entrenamiento: ocho NVIDIA H200 de 141 GB en un único nodo, con un pico de 118.533 MiB en la tarjeta más cargada (82 % de ocupación).
- Cabe en GPU de consumo: no disponible; con 501B parámetros totales y 1.003 GB en BF16 no es viable en tarjetas de consumo sin cuantización agresiva, y no se han publicado datos al respecto.
- Opciones de despliegue: el autor indica que se sirva como el modelo base, con el mismo formato, tokenizador y plantilla de chat. No se especifican herramientas concretas (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput de inferencia: no disponible. Solo se publica el rendimiento de entrenamiento: 8.362 tokens por segundo en el nodo de ocho H200, 39,8 minutos para 20,0 millones de tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| BOGO-Beam-1.0-501B-A23B-Code | 501B | 23B | no disponible | Apache 2.0 | Ajuste completo sobre 20M tokens de código; sin benchmarks |
| Reflection Beam-1.0-501B-A23B | 501B | 23B | no disponible | no disponible | Modelo base; mismas capacidades no medidas frente al derivado |
| Moonlight-16B-A3B | 16B | 3B | no disponible | no disponible | Usado como referencia para comparar BOGO con AdamW 8-bit |

La comparación con el modelo base es la más directa: comparten arquitectura, tokenizador y plantilla de chat, y difieren únicamente en los 20 millones de tokens de continuación de preentrenamiento. El autor no publica métricas de capacidad para ninguno de los dos, por lo que la comparación se limita a la pérdida en código reservado.

## Limitaciones y advertencias

- Es una demostración de entrenamiento a gran escala, no un modelo de programación mejorado: no se ejecutó ningún benchmark de código antes ni después del ajuste.
- Se entrenó solo con código sin procesar; no se ha medido cómo responde en conversación frente al modelo base.
- No se ha medido qué capacidades del modelo base se conservan tras el ajuste completo, por lo que existe riesgo de degradación en tareas ajenas al código.
- Los repositorios y commits son posteriores al modelo base, pero el código que contienen puede ser antiguo, portado o generado con ayuda de modelos de lenguaje; no es un corpus de código que el base no haya podido ver.
- Cada fichero del corpus conserva su propia licencia, aunque el modelo se distribuya bajo Apache 2.0 como obra derivada.
- Se aplican las limitaciones y notas de seguridad del modelo base Reflection Beam-1.0-501B-A23B.
- El experimento se hizo con una sola ejecución, una semilla y una tasa de aprendizaje sin ajustar, lo que limita la generalización de los resultados.
- El repositorio ocupa 1.002,7 GB, lo que condiciona el almacenamiento y la descarga en producción.
- No hay datos publicados sobre sesgos, alucinación, latencia de inferencia ni rendimiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algorithm-intelligence-llc/BOGO-Beam-1.0-501B-A23B-Code
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Manifiesto del corpus de entrenamiento: https://huggingface.co/datasets/algorithm-intelligence-llc/github-recent-code-60m-manifest
- Licencia en el repositorio: https://huggingface.co/algorithm-intelligence-llc/BOGO-Beam-1.0-501B-A23B-Code/blob/main/LICENSE
