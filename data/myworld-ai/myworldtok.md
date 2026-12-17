# MyWorld-AI/MyWorldTok

## Resumen

MyWorldTok (identificador `MyWorld-AI/MyWorldTok`) es un tokenizador de tipo byte-level BPE entrenado desde cero por MyWorld-AI para la familia de modelos de lenguaje pequeños MyWorld. Convierte texto en identificadores de token y, al operar sobre bytes, garantiza que cualquier secuencia de bytes pueda codificarse sin tokens desconocidos.

El recurso no es un modelo generativo, sino un componente de preprocesado: se compone de un script `byte_bpe.py` y un fichero JSON con el vocabulario y las fusiones aprendidas. El vocabulario final es de 8.192 tokens, resultado de 7.936 fusiones, y cubre cinco idiomas: inglés, francés, español, árabe y chino.

Su relevancia es acotada pero clara para quien entrene o evalúe modelos pequeños multilingües: ofrece un tokenizador ligero, con licencia Apache 2.0, entrenado en CPU en menos de una hora y sin dependencias de tokenizadores propietarios. El entrenamiento se realizó sobre un corpus reducido de 6.000 documentos, lo que condiciona su cobertura léxica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (vocabulario de 8.192 tokens, 7.936 fusiones) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés, francés, español, árabe y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON de vocabulario y fusiones (`my_world_tok_multi.json`) más script Python `byte_bpe.py` |

## Arquitectura y entrenamiento

Se trata de un tokenizador byte-level BPE, es decir, un algoritmo de compresión iterativa que parte de la representación en bytes del texto y aprende 7.936 fusiones sucesivas hasta alcanzar un vocabulario de 8.192 tokens. Al trabajar a nivel de byte, no existe token de desconocido: cualquier entrada, incluso texto fuera de dominio o secuencias binarias, se puede codificar.

El entrenamiento se realizó desde cero, sin partir de un tokenizador preexistente, sobre 6.000 documentos repartidos en cinco idiomas: 2.000 en inglés y 1.000 en cada uno de francés, español, árabe y chino. El proceso se ejecutó en CPU en una máquina local durante menos de una hora, con un impacto ambiental descrito como negligible. No se especifica el número total de tokens de entrenamiento ni la composición por dominio de los documentos.

## Capacidades

- Codificación y decodificación de texto a identificadores de token y viceversa, sin tokens desconocidos para cualquier secuencia de bytes.
- Cobertura multilingüe para inglés, francés, español, árabe y chino, con frecuencias de token que reflejan la mezcla de entrenamiento (el inglés tiene el doble de documentos que cada uno de los otros cuatro idiomas).
- Funcionamiento independiente de bibliotecas externas de tokenización: la carga se hace con el script `byte_bpe.py` incluido en el repositorio.
- No incluye manejo especial de código fuente ni de texto estructurado.
- No es un modelo generativo: no ofrece generación de texto, razonamiento, tool calling, capacidades de agente ni multimodalidad.

## Casos de uso

- Preprocesado de corpus multilingües para entrenar modelos pequeños: el tokenizador convierte documentos en inglés, francés, español, árabe y chino a secuencias de identificadores con un vocabulario compacto de 8.192 tokens, adecuado para modelos con presupuesto reducido de embeddings.
- Tokenización de respaldo en pipelines de datos: al ser byte-level, permite procesar ficheros con caracteres inusuales o texto parcialmente corrupto sin perder información por tokens desconocidos.
- Reproducción de experimentos de la familia MyWorld: cualquier evaluación que quiera replicar los resultados de los modelos MyWorld necesita usar exactamente este vocabulario y estas fusiones para que los identificadores coincidan.
- Prototipado rápido en local: al cargarse con un script Python y un JSON, se puede integrar en notebooks o scripts de análisis sin instalar frameworks de tokenización pesados.
- Análisis de eficiencia de tokenización por idioma: con la mezcla de entrenamiento conocida (2.000 documentos en inglés y 1.000 por cada otro idioma), sirve para medir la tasa de compresión por lengua y detectar desequilibrios antes de entrenar.
- Base para tokenizadores derivados: al estar bajo Apache 2.0 y publicarse el código y el JSON, un equipo puede extender el vocabulario o reentrenar las fusiones con su propio corpus manteniendo la compatibilidad con el formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de compresión por idioma, tasas de fertilidad ni comparaciones con otros tokenizadores.

## Requisitos de hardware

- Inferencia en CPU: el tokenizador se entrenó y se ejecuta en CPU; no requiere GPU.
- VRAM estimada: 0 GB (no usa GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el repositorio contiene un JSON de vocabulario de 8.192 tokens y un script Python, con huella en disco y memoria muy reducida.
- Opciones de despliegue: carga directa con `ByteBPE.load("my_world_tok_multi.json")` desde Python, descargando los ficheros con `huggingface_hub`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el entrenamiento completo llevó menos de una hora en CPU local.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MyWorldTok | Byte-level BPE | 8.192 | Inglés, francés, español, árabe, chino | Apache 2.0 | Hugging Face y GitHub de MyWorld |
| Tokenizadores de familias de modelos pequeños multilingües | BPE o SentencePiece | No disponible | No disponible | Variable | No disponible |
| Tokenizadores de modelos grandes multilingües | BPE | No disponible | No disponible | Variable | No disponible |

No se dispone de datos verificables de tokenizadores comparables en la informacion proporcionada; la comparativa anterior se limita a señalar la categoría. Cualquier comparación numérica de vocabulario, fertilidad o cobertura requeriría datos que no se han publicado.

## Limitaciones y advertencias

- Entrenado con solo 6.000 documentos: la cobertura de palabras poco frecuentes es limitada y puede fragmentar términos raros en muchos tokens.
- Sin tratamiento especial de código ni de texto estructurado, por lo que su rendimiento en dominios técnicos o programación será peor que el de tokenizadores entrenados con esos datos.
- Las frecuencias de token reflejan la mezcla de entrenamiento, con el inglés representado con el doble de documentos que cada uno de los otros idiomas; esto puede penalizar la eficiencia en árabe y chino.
- No se documenta el número de tokens de entrenamiento ni la composición por dominio, lo que dificulta estimar su comportamiento fuera de los cinco idiomas declarados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar el aviso de licencia del repositorio antes de redistribuir.
- El identificador del repositorio aparece como `MyWorld-AI/MyWorldTok` en Hugging Face, mientras que la model card cita `MyWorld-AI/my-world-tok` y el ejemplo de código usa `MyWorld-AI/my-world-tok`; hay que verificar la ruta exacta antes de integrarlo en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la fecha de creación es 2026-12-05: es un recurso muy reciente y sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/MyWorld-AI/MyWorldTok
- Repositorio GitHub: https://github.com/bennasser-eng/MyWorld
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ahmedeza/MyWorldTok
- Página del autor: https://huggingface.co/MyWorld-AI
