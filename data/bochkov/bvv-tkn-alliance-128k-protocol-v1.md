# Bochkov/BVV-TKN-Alliance-128K-Protocol-v1

## Resumen

BVV-TKN-Alliance-128K-Protocol-v1 es un tokenizador multilingüe desarrollado por Bochkov bajo la familia BVV-TKN, publicado en Hugging Face con fecha del 31 de diciembre de 2026. No se trata de un modelo neuronal con pesos entrenados, sino de un tokenizador ByteLevel BPE acompañado de una especificación de protocolo de tokens de control de 256 posiciones fijas, denominada BVV Protocol v1. Su vocabulario total alcanza 131.072 identificadores: 130.816 ordinarios y 256 posiciones de protocolo, de las cuales 88 tienen funciones nombradas y 168 quedan reservadas.

El problema que aborda es la falta de una interfaz estandarizada y explícita para tokens de control en tokenizadores multilingües: el autor propone una asignación por rangos de offset para control de secuencia, roles conversacionales, canales de razonamiento, herramientas, código, visión, audio, vídeo y documentos. La síntesis del vocabulario se presenta como «corpus-free synthesis» (síntesis sin corpus), de modo que la tarjeta del modelo no cita un corpus de entrenamiento de frecuencias adicional.

Es relevante como objeto de estudio y de diseño de interfaces de tokens, ya que separa de forma explícita los identificadores de contenido ordinario de las marcas de protocolo, exige un mínimo de 131.072 filas de embedding para modelos nuevos e incluye evaluación de eficiencia intrínseca sobre corpus Wikipedia congelados de noviembre de 2023. El repositorio no incluye pesos neuronales ni plantilla conversacional entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE con protocolo de tokens de control de 256 posiciones (no es un modelo neuronal) |
| Parametros totales | No aplica: no incluye pesos neuronales preentrenados |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica al tokenizador; el nombre del repositorio indica 128K, pero no se documenta una ventana de contexto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe; evaluación principal sobre ruso, inglés y chino (TRI) y conjunto ampliado de 40 idiomas (XL40) |
| Licencia | No disponible |
| Formato de pesos | No hay pesos; se distribuyen `tokenizer.json`, `protocol.json` y `protocol.csv` |

Datos adicionales del tokenizador:

| Propiedad | Valor |
|---|---|
| Familia | BVV-TKN Alliance |
| Rol | Síntesis de vocabulario de tres fuentes |
| Algoritmo | ByteLevel BPE |
| Vocabulario ordinario | 130.816 |
| Posiciones de protocolo | 256 |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 131.072 |
| Merges BPE binarios | 130.560 |
| Alfabeto inicial de bytes | 256 |
| Normalización | Identidad |
| Modo de protocolo | Tokens especiales registrados en Hugging Face |
| Entrenamiento adicional de frecuencias | Ninguno |
| Identificadores ordinarios | 0 a 130.815 |
| Identificadores especiales | 130.816 a 131.071 |

Tokens de control de referencia:

| Token de control | ID |
|---|---:|
| BOS | 130.816 |
| EOS | 130.817 |
| PAD | 130.818 |
| Message end | 130.833 |
| Turn end | 130.840 |

## Arquitectura y entrenamiento

El componente principal es un tokenizador ByteLevel BPE con alfabeto inicial de 256 bytes, 130.560 merges binarios y normalización de identidad, lo que garantiza reconstrucción exacta byte a byte. El vocabulario se compone de 130.816 identificadores ordinarios y 256 posiciones de protocolo registradas como tokens especiales de Hugging Face. Según la tarjeta, la construcción sigue un enfoque de síntesis de vocabulario sin corpus («corpus-free synthesis») de tres fuentes, sin entrenamiento adicional de frecuencias.

El protocolo BVV v1 organiza las 256 posiciones de control por rangos de offset: 0-15 para control de secuencia, 16-31 para conversación y roles, 32-47 para razonamiento y canales, 48-79 para herramientas y salida estructurada, 80-95 para código y fill-in-the-middle, 96-127 para marcadores de visión, 128-143 para audio, 144-159 para vídeo, 160-191 para documentos y anotaciones, y 192-255 como reserva futura. La tarjeta advierte de forma explícita de que registrar un identificador especial no proporciona la capacidad aprendida correspondiente.

La evaluación intrínseca se realizó sobre corpus de prueba de Wikipedia congelados de noviembre de 2023, sin inyectar marcadores de protocolo en documentos ordinarios, y se verificó además que los documentos evaluados producen secuencias de identificadores idénticas a las del tokenizador BPE ordinario original.

## Capacidades

- Tokenización y detokenización multilingüe byte a byte con reconstrucción exacta verificada (0 fallos de reconstrucción en ambos conjuntos de evaluación).
- Registro de 256 tokens especiales de protocolo con identificadores fijos y documentación máquina-legible en `protocol.json` y `protocol.csv`.
- Marcado explícito de secuencias (BOS, EOS, PAD), conversaciones y roles, canales de razonamiento, herramientas y salida estructurada.
- Marcadores para código y fill-in-the-middle, visión, audio, vídeo, y documentos y anotaciones.
- Reserva de 168 posiciones para extensiones futuras del protocolo.
- Compatibilidad con la librería `tokenizers` de Hugging Face, incluyendo la ruta de compilación con `compile()` cuando está disponible.
- No incluye capacidad de generación de texto, razonamiento, tool calling efectivo, agentes, visión, audio ni ninguna otra capacidad de modelo: el repositorio solo contiene el tokenizador y la especificación del protocolo.

## Casos de uso

- Diseño de modelos propios con interfaz de control estandarizada: un equipo que inicializa un modelo desde cero puede reservar exactamente 131.072 filas de embedding y usar los identificadores de protocolo documentados para roles, herramientas y canales de razonamiento sin improvisar convenciones propias.
- Investigación comparativa sobre tokenizadores: el repositorio permite reproducir las métricas de BPT sobre Wikipedia congelada de 2023 y contrastar los valores del tokenizador con el tokenizador BPE ordinario padre, verificando igualdad de secuencias de identificadores.
- Experimentos de separación entre contenido y control: al codificar el contenido de usuario por separado de las marcas de protocolo, se puede auditar en pipelines de análisis qué marcas de control se insertan y evitar que el texto del usuario las contamine.
- Formación en tokenización: el conjunto de los 256 identificadores de protocolo, sus rangos de offset y los ejemplos de construcción de mensajes estructurados sirven como material didáctico para explicar tokenizadores BPE y tokens especiales.
- Prototipos de formatos de conversación: las posiciones para roles, mensajes y turnos permiten definir plantillas explícitas de chat en sistemas que quieran separar la sintaxis del contenido y evaluar la influencia de esa sintaxis en el entrenamiento posterior.
- Integración en herramientas de preprocesado: los scripts de ejemplo con `snapshot_download`, `Tokenizer.from_file` y `encode_special_tokens=True` permiten incorporar el tokenizador a un pipeline de datos para medir coste en tokens por idioma o por documento antes de decidir el vocabulario de un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del autor incluye, sin embargo, métricas intrínsecas de tokenización sobre Wikipedia congelada de noviembre de 2023:

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.531.414 | 11.407.641 |
| Macro BPT | 4,114035 | 3,766159 |
| Micro BPT | 4,113237 | 3,787076 |
| Fallos de reconstrucción | 0 | 0 |

Rendimiento por idioma principal:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,063211 |
| Inglés | 4,136314 |
| Chino | 3,448908 |

El autor aclara que estas mediciones se refieren a eficiencia intrínseca de tokenización y no a calidad posterior de un modelo de lenguaje. No hay comparación numérica con otros tokenizadores en la información disponible.

## Requisitos de hardware

- VRAM: no aplica al tokenizador, que se ejecuta en CPU y requiere memoria despreciable (los ficheros son `tokenizer.json`, `protocol.json` y `protocol.csv`).
- GPU recomendadas: ninguna para el uso del tokenizador. Para entrenar o servir un modelo que lo use, se requiere una matriz de embeddings de al menos 131.072 filas, lo que reduce la memoria disponible para el resto de parámetros.
- GPU de consumo: el tokenizador cabe sin problemas en CPU y en cualquier GPU doméstica; no hay requisitos propios de inferencia.
- Opciones de despliegue: librería `tokenizers` de Hugging Face con `huggingface_hub.snapshot_download`, tal como muestra la tarjeta. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se encontró información sobre modelos o tokenizadores comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVV-TKN-Alliance-128K-Protocol-v1 | no aplica (tokenizador) | no disponible | 0,0 descargas, 0,0 likes en el momento de la ficha | no disponible | https://huggingface.co/Bochkov/BVV-TKN-Alliance-128K-Protocol-v1 |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No contiene pesos neuronales preentrenados: no puede usarse como modelo de generación, razonamiento ni agente.
- La licencia no está indicada en el repositorio, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Los tokens de protocolo registrados no implican capacidades aprendidas; el propio autor advierte de que la existencia de un identificador no aporta la capacidad correspondiente (visión, audio, herramientas, etc.).
- No incluye plantilla conversacional entrenada: el protocolo no añade automáticamente un formato de chat.
- No es compatible de forma asumible con matrices de embedding de modelos preentrenados existentes; exige un modelo inicializado con al menos 131.072 filas de embedding.
- Las filas de relleno no utilizadas deben excluirse de la generación salvo que se les asigne un significado explícito.
- El repositorio tiene 0 descargas y 0 likes, está creado y actualizado el mismo día y el autor lo etiqueta como «research» y «educational»: conviene tratarlo con cautela en producción.
- La evaluación se limita a eficiencia de tokenización; el nombre «128K» del repositorio no está respaldado por una ventana de contexto documentada.
- Se menciona un identificador arXiv (`arxiv:2612.48750`) en las etiquetas, pero no se aporta el texto del artículo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Alliance-128K-Protocol-v1
- Documentación del protocolo citada en la tarjeta: PROTOCOL.md (relativo al repositorio)
- Versiones máquina-legibles citadas: `protocol.json`, `protocol.csv` (relativos al repositorio)
- Dataset de evaluación citado: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia arXiv indicada en las etiquetas: arxiv:2612.48750 (no se aporta enlace directo en la información disponible)
