# Bochkov/BVV-TKN-Backbone-64K-Plus256-Protocol-v1

## Resumen

BVV-TKN-Backbone-64K-Plus256-Protocol-v1 es un tokenizador multilingüe byte-level BPE publicado por el usuario Bochkov en Hugging Face, acompañado de una especificación experimental de tokens de control llamada BVV Protocol v1. No es un modelo de lenguaje: el repositorio no incluye pesos neuronales preentrenados, sino el vocabulario, las fusiones BPE y un conjunto fijo de 256 posiciones reservadas para control, roles, herramientas, razonamiento, visión, audio y vídeo.

El tokenizador define un vocabulario ordinario de exactamente 65.536 entradas (identificadores 0-65535) más 256 identificadores especiales (65536-65791), para un total de 65.792. Se entrenó con BPE a nivel de byte sobre ruso, inglés y chino, con normalización de identidad y sin entrenamiento adicional por frecuencia. La evaluación sobre Wikipedia de noviembre de 2023 reporta reconstrucción exacta sin fallos y eficiencias de 5,4489 bytes por token en ruso, 3,9964 en inglés y 3,7038 en chino.

Su relevancia es de ingeniería más que de rendimiento: propone una interfaz de control estandarizada y reproducible para modelos futuros, con posiciones asignadas de forma fija y documentación legible por máquina (protocol.json, protocol.csv). Es útil para quien diseñe arquitecturas desde cero o necesite un tokenizador multilingüe determinista; no sirve para sustituir el tokenizador de un modelo preentrenado existente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (no es un modelo neuronal) |
| Parametros totales | No aplica: no incluye pesos neuronales |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ruso, inglés, chino (evaluación extendida a 40 idiomas en el perfil XL40) |
| Licencia | No disponible |
| Formato de pesos | tokenizer.json (librería tokenizers), protocol.json, protocol.csv, PROTOCOL.md |

Datos adicionales del vocabulario: 65.536 identificadores ordinarios, 256 posiciones de protocolo, 88 posiciones funcionales con nombre, 168 posiciones reservadas, 65.280 fusiones BPE binarias y alfabeto inicial de 256 bytes. Modo de protocolo: tokens especiales registrados en Hugging Face. Normalización: identidad.

## Arquitectura y entrenamiento

El componente es un tokenizador ByteLevel BPE con un alfabeto inicial de 256 bytes y 65.280 fusiones binarias, lo que produce el prefijo ordinario de 65.536 entradas. La normalización es identidad, de modo que la reconstrucción byte a byte es exacta: la evaluación reporta 0 fallos de reconstrucción sobre 1.437 documentos (6.299.068 bytes UTF-8, 1.477.869 tokens) en el perfil TRI y 0 fallos sobre 8.482 documentos (43.201.608 bytes, 13.156.123 tokens) en el perfil XL40. La model card indica que no hubo entrenamiento adicional por frecuencia y que el vocabulario ordinario reproduce exactamente las secuencias de identificadores del tokenizador BPE original en los 9.919 documentos evaluados.

La innovación principal es el protocolo de control, no el BPE. Las 256 posiciones especiales se reparten en rangos fijos: 0-15 control de secuencia; 16-31 conversación y roles; 32-47 razonamiento y canales; 48-79 herramientas y salida estructurada; 80-95 código y fill-in-the-middle; 96-127 marcadores de visión; 128-143 de audio; 144-159 de vídeo; 160-191 documentos y anotaciones; 192-255 reserva futura. Entre los identificadores con nombre figuran BOS (65536), EOS (65537), PAD (65538), fin de mensaje (65553) y fin de turno (65560). La model card advierte explícitamente de que registrar un identificador especial no aporta la capacidad aprendida correspondiente: el protocolo define la interfaz, no el comportamiento. Tampoco incluye una plantilla de conversación entrenada.

## Capacidades

- Tokenización y detokenización byte-level exacta en ruso, inglés y chino, con reconstrucción verificada sin pérdidas.
- Vocabulario ordinario de tamaño exacto y potencia de dos (65.536), con fusiones deterministas y reproducibles.
- Interfaz de 256 tokens de control con posiciones con nombre para BOS, EOS, PAD, fin de mensaje y fin de turno.
- Rangos reservados para roles de conversación, canales de razonamiento, llamadas a herramientas y salida estructurada.
- Posiciones dedicadas para fill-in-the-middle en código.
- Marcadores de marcador de posición para visión, audio y vídeo, pensados para modelos multimodales futuros.
- Soporte de documentos y anotaciones mediante el rango 160-191.
- Documentación legible por máquina del protocolo (JSON y CSV) para integración en pipelines.
- No incluye generación de texto, razonamiento, código ni ninguna capacidad de modelo: no hay pesos neuronales.

## Casos de uso

- Diseño de un modelo de lenguaje desde cero con vocabulario multilingüe ru/en/zh: el tokenizador proporciona un prefijo ordinario cerrado de 65.536 entradas y una matriz de embeddings mínima de 65.792 filas (o 66.560 si se alinea a 1.024), lo que simplifica el dimensionado inicial.
- Protocolo de conversación en sistemas propios: los identificadores de rol y de fin de mensaje (65553) y fin de turno (65560) permiten construir secuencias estructuradas sin depender de plantillas de chat improvisadas.
- Integración de llamadas a herramientas en agentes: el rango 48-79 reserva posiciones para herramientas y salida estructurada, de modo que un modelo entrenado sobre esta interfaz puede delimitar invocaciones y resultados de forma uniforme.
- Pipelines de código con fill-in-the-middle: el rango 80-95 permite marcar prefijo, sufijo y hueco de relleno con identificadores dedicados en lugar de cadenas ad hoc.
- Tokenización multilingüe de corpus de investigación: la eficiencia medida (5,45 bytes/token en ruso, 4,00 en inglés, 3,70 en chino) y la reconstrucción sin fallos lo hacen adecuado para preprocesado reproducible de conjuntos ru/en/zh.
- Preparación de modelos multimodales: los rangos de visión, audio y vídeo ofrecen marcadores de posición estables para insertar características de otros codificadores antes de entrenar el modelo.
- Verificación de compatibilidad en migraciones: el repositorio permite comprobar si un tokenizador candidato reproduce exactamente las secuencias del BPE original en modo texto ordinario, como se hizo con los 9.919 documentos evaluados.

## Benchmarks y rendimiento

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.477.869 | 13.156.123 |
| Macro BPT | 4,262955 | 3,266697 |
| Micro BPT | 4,262264 | 3,283764 |
| Fallos de reconstruccion | 0 | 0 |

| Idioma principal | Bytes por token |
|---|---:|
| Ruso | 5,448907 |
| Ingles | 3,996446 |
| Chino | 3,703816 |

El Macro BPT es el recíproco del coste medio de tokens por byte UTF-8 por idioma; un BPT mayor indica representaciones más cortas para una misma cantidad de bytes. El conjunto de evaluación es Wikimedia Wikipedia con fecha congelada de noviembre de 2023, sin marcadores de protocolo inyectados en documentos ordinarios. La model card recalca que estas cifras miden eficiencia intrínseca de tokenización, no calidad de modelo aguas abajo. No hay comparación con otros tokenizadores en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del tokenizador: no aplica; es un componente de CPU con memoria despreciable (decenas de megabytes para tokenizer.json).
- GPU recomendadas: no aplica al tokenizador. Para un modelo que lo use, la VRAM depende del tamaño de ese modelo, no de este repositorio.
- GPU de consumo: el tokenizador se ejecuta en cualquier CPU; la matriz de embeddings de un modelo asociado requeriría al menos 65.792 filas.
- Opciones de despliegue: librería tokenizers de Hugging Face (Tokenizer.from_file), huggingface_hub para descarga por snapshot_download con allow_patterns. No hay GGUF, safetensors ni pesos que servir con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de velocidad, solo de eficiencia en tokens por byte.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVV-TKN-Backbone-64K-Plus256-Protocol-v1 | Tokenizador BPE + protocolo de 256 tokens especiales | 65.792 (65.536 ordinarios + 256 especiales) | ru, en, zh (evaluado en 40) | no disponible | Hugging Face, 0 descargas |
| Tokenizador BPE de un LLM multilingüe típico (por ejemplo, familias tipo LLaMA o Qwen) | Tokenizador integrado en un modelo preentrenado | Habitualmente entre 32K y 150K | Variable, decenas | Según la licencia del modelo matriz | Ampliamente adoptado |
| Tokenizador byte-level de un modelo pequeño ru/en/zh | Tokenizador BPE | Variable | ru, en, zh | no disponible | no disponible |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada: solo se conoce la equivalencia con el tokenizador BPE ordinario padre, que produjo secuencias de identificadores idénticas en los 9.919 documentos evaluados. La diferencia estructural frente a tokenizadores integrados en modelos es la ausencia de pesos y la presencia de rangos de control documentados y fijos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código ni realiza llamadas a herramientas. El repositorio no contiene pesos neuronales preentrenados.
- Registrar un identificador especial no proporciona la capacidad asociada. Los rangos de visión, audio, vídeo, herramientas y razonamiento son marcadores de posición vacíos hasta que un modelo se entrene con ellos.
- El protocolo no incluye una plantilla de conversación entrenada; cada integrador debe construir las secuencias manualmente.
- No es compatible con matrices de embeddings de modelos preentrenados existentes. Inicializar un modelo con este tokenizador exige al menos 65.792 filas de embedding y descartar filas de relleno no asignadas durante la generación.
- La licencia no está declarada en la información disponible, por lo que no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Sesgos: no disponibles; no hay evaluación de sesgos en la model card.
- Riesgo de alucinación: no aplica al tokenizador, pero sí al modelo que lo use, y la model card advierte de que las métricas de BPT no implican calidad aguas abajo.
- Cobertura idiomática: el entrenamiento declarado se limita a ruso, inglés y chino; el perfil XL40 de evaluación abarca 40 idiomas, pero no se detallan cuáles ni sus BPT individuales.
- Adopción prácticamente nula en la fecha de la ficha: 0 descargas y 0 likes, sin modelos ni demostraciones asociados publicados.
- La referencia a un arXiv (2612.48750) aparece en las etiquetas; no se dispone del contenido del artículo en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Backbone-64K-Plus256-Protocol-v1
- Archivo del protocolo (relativo al repositorio): PROTOCOL.md
- Versiones legibles por máquina: protocol.json y protocol.csv en el mismo repositorio
- Conjunto de evaluación: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia arXiv citada en las etiquetas: arxiv:2612.48750 (contenido no disponible)
