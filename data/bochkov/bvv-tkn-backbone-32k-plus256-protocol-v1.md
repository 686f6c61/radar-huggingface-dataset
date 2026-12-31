# Bochkov/BVV-TKN-Backbone-32K-Plus256-Protocol-v1

## Resumen

BVV-TKN-Backbone-32K-Plus256-Protocol-v1 es un tokenizador multilingue con un protocolo experimental de tokens de control, desarrollado por Bochkov y publicado en Hugging Face. No es un modelo de lenguaje: el repositorio no incluye pesos neuronales preentrenados, sino el artefacto de tokenizacion (`tokenizer.json`) y la especificacion del protocolo (`protocol.json`, `protocol.csv`, `PROTOCOL.md`).

El componente principal es un tokenizador ByteLevel BPE con un vocabulario ordinario de exactamente 32.768 entradas y 32.512 merges binarios, entrenado sin corpus adicional ("corpus-free synthesis") y con normalizacion identidad. Sobre esa base se anaden 256 posiciones de protocolo (IDs 32768-33023), de las cuales 88 son posiciones funcionales con nombre (BOS, EOS, PAD, fin de mensaje, fin de turno, roles, canales de razonamiento, herramientas, placeholders de vision/audio/video, documentos y anotaciones) y 168 quedan reservadas. El vocabulario total es de 33.024 entradas.

Su relevancia es de investigacion y diseno de interfaces: propone una interfaz fija de 256 posiciones de control estandarizada entre modelos, con identificadores y offsets documentados de forma legible por maquina, para que distintos entrenamientos compartan la misma semantica de control. Los datos idiomaticos indican soporte principal para ruso, ingles y chino, y el autor declara que el tokenizador paso verificacion de ingenieria en 27 grupos de comprobacion sobre las 256 posiciones de protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (sin pesos neuronales; no es un LLM) |
| Parametros totales | no disponible (no aplica: el repositorio no contiene pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el "32K" del nombre se refiere al tamano del vocabulario ordinario, no a contexto) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | ruso, ingles, chino (evaluado tambien en un perfil XL40 de 40 idiomas) |
| Licencia | no disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`), mas `protocol.json` y `protocol.csv`; sin safetensors ni GGUF |

Detalles adicionales del artefacto:

| Propiedad | Valor |
|---|---|
| Familia | BVV-TKN Backbone |
| Vocabulario ordinario | 32.768 (IDs 0-32767) |
| Posiciones de protocolo | 256 (IDs 32768-33023) |
| Posiciones funcionales con nombre | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 33.024 |
| Merges BPE binarios | 32.512 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | identidad |
| Modo de protocolo | tokens especiales registrados en Hugging Face |
| Entrenamiento adicional por frecuencia | ninguno |

## Arquitectura y entrenamiento

El tokenizador emplea ByteLevel BPE: parte de un alfabeto inicial de 256 bytes y aplica 32.512 merges binarios hasta formar 32.768 entradas ordinarias, sin normalizacion previa (identidad). Las 256 posiciones de protocolo se anaden como tokens especiales registrados y se organizan por rangos de offset: 0-15 control de secuencia, 16-31 conversacion y roles, 32-47 razonamiento y canales, 48-79 herramientas y salida estructurada, 80-95 codigo y fill-in-the-middle, 96-127 placeholders de vision, 128-143 de audio, 144-159 de video, 160-191 documentos y anotaciones, y 192-255 reserva futura.

El autor describe el entrenamiento como "corpus-free synthesis", es decir, sin ajuste posterior por frecuencia sobre corpus; no se han publicado detalles adicionales sobre el procedimiento de sintesis del vocabulario en la informacion disponible. La integracion con modelos requiere asignar al menos 33.024 filas de embedding (o 33.792 si se alinea a 1.024) y no se garantiza compatibilidad con matrices de embedding preentrenadas existentes.

En evaluacion intrinseca sobre Wikipedia congelada de noviembre de 2023, sin inyectar marcadores de protocolo en documentos ordinarios, se obtuvieron: 1.437 documentos y 6.299.068 bytes UTF-8 en el perfil TRI (3 idiomas), con BPT macro de 3,878819; y 8.482 documentos y 43.201.608 bytes en el perfil XL40 (40 idiomas), con BPT macro de 2,813565. No hubo fallos de reconstruccion. Por idioma principal, bytes por token: ruso 4,952730, ingles 3,642396 y chino 3,367253. En modo texto ordinario, los 9.919 documentos evaluados produjeron secuencias de IDs identicas a las del tokenizador BPE original.

## Capacidades

- Tokenizacion y detokenizacion exacta de texto UTF-8 en ruso, ingles y chino, con reconstruccion libre de errores en los corpus evaluados.
- Registro de 88 tokens especiales con nombre para roles, delimitacion de mensajes y turnos, canales de razonamiento, llamadas a herramientas, salida estructurada, codigo y FIM.
- Espacios reservados (placeholders) para vision, audio, video, documentos y anotaciones, que permiten reservar IDs de forma uniforme entre arquitecturas.
- Tablas de offsets documentadas y legibles por maquina (`protocol.json`, `protocol.csv`) para construir plantillas de conversacion de forma programatica.
- 168 posiciones futuras reservadas, sin semantica asignada, para extensiones del protocolo.
- Capacidad de codificar tokens especiales dentro del flujo de texto (`encode_special_tokens`), separando contenido de usuario de identificadores de control.
- No incluye capacidades de generacion, razonamiento, vision, audio ni tool calling: dicha funcionalidad solo existe si un modelo entrenado con este vocabulario la aprende.

## Casos de uso

- Investigacion en tokenizacion multilingue: usar el vocabulario de 32.768 entradas y sus metricas de BPT por idioma como linea base para comparar disenos de vocabulario en ruso, ingles y chino.
- Entrenamiento de modelos con interfaz de control comun: inicializar la matriz de embedding con 33.024 filas (o 33.792 alineadas a 1.024) para que varios modelos compartan los mismos IDs de BOS, EOS, roles y fin de mensaje.
- Construccion programatica de plantillas de chat: generar secuencias de mensajes con `bos`, `message_start`, `user`/`assistant` y `message_end` leyendo los IDs desde `protocol.json`, sin plantillas escritas a mano.
- Preparacion de datos para modelos con canales de razonamiento: aprovechar los offsets 32-47 para etiquetar segmentos de razonamiento y respuesta en un mismo texto.
- Formateo de ejemplos de fill-in-the-middle para modelos de codigo, delimitando prefijo, sufijo y hueco con los IDs del rango 80-95.
- Prototipado de pipelines multimodales: reservar IDs de vision, audio y video antes de tener el codificador correspondiente, manteniendo estable el espacio de tokens entre iteraciones.
- Verificacion de integridad de pipelines propios: comprobar que la reconstruccion texto -> IDs -> texto es exacta, como comprobacion de regresion en el preprocesado.
- Docencia y experimentos controlados: medir coste en tokens de distintos corpus sin depender de un tokenizador de produccion ni de pesos descargados.

## Benchmarks y rendimiento

Evaluacion intrinseca de tokenizacion sobre Wikipedia de noviembre de 2023 (sin modelos de lenguaje implicados):

| Metrica | TRI (3 idiomas) | XL40 (40 idiomas) |
|---|---:|---:|
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.624.230 | 15.285.667 |
| BPT macro | 3,878819 | 2,813565 |
| BPT micro | 3,878187 | 2,826282 |
| Fallos de reconstruccion | 0 | 0 |

Bytes por token por idioma principal (idioma | bytes/token):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 4,952730 |
| Ingles | 3,642396 |
| Chino | 3,367253 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el repositorio no incluye pesos. El BPT macro es el reciproco del coste medio de tokens por byte UTF-8 por idioma; un BPT mas alto implica representaciones mas cortas para un mismo volumen de bytes. El autor advierte explicitamente que estas medidas reflejan eficiencia intrinseca de tokenizacion, no calidad posterior del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos de modelo. El unico coste es el `tokenizer.json` en memoria (unos pocos MB) y CPU suficiente para la codificacion BPE.
- GPU recomendadas: ninguna; el proceso es de CPU. Puede ejecutarse en GPU dentro de un pipeline de entrenamiento mayor, pero no hay GPU especifica recomendada en la informacion disponible.
- Cabe en cualquier maquina, incluidos portatiles y contenedores de CI sin GPU.
- Opciones de despliegue: `tokenizers` (Python, con modo `compile` cuando esta disponible), `huggingface_hub` para descarga selectiva via `snapshot_download`, y carga de `protocol.json`/`protocol.csv` con bibliotecas estandar de JSON o CSV. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no hay pesos.
- Latencia y throughput estimados: no disponibles.

Consideraciones de integracion: el codigo de ejemplo exige un runtime capaz de codificar tokens especiales (`encode_special_tokens=True`) y desactiva padding y truncation; si el runtime no lo soporta, lanza un error explicitamente. Al inicializar un modelo con soporte de protocolo hay que usar 33.024 filas de embedding como minimo, no la longitud del vocabulario ordinario.

## Comparativa con modelos similares

No hay datos de rendimiento comparativo frente a otros tokenizadores en la informacion proporcionada. A continuacion se comparan propiedades declaradas frente a alternativas conocidas de la categoria, dejando como "no disponible" los campos que el autor no publica.

| Propiedad | BVV-TKN Backbone 32K+256 | Tiktoken (cl100k) | SentencePiece BPE | Tokenizador tipo Llama 3 |
|---|---|---|---|---|
| Tipo | ByteLevel BPE | BPE byte-level | BPE/Unigram | BPE byte-level |
| Vocabulario total | 33.024 | ~100.000 | configurable | ~128.000 |
| Protocolo de control fijo | 256 posiciones (88 con nombre) | no | no | tokens especiales ad hoc |
| Idiomas declarados | ru, en, zh (perfil XL40) | multilingue | multilingue | multilingue |
| Pesos de modelo incluidos | no | no | no | no |
| Licencia | no disponible | MIT (libreria) | Apache 2.0 (libreria) | sujeta a licencia del modelo/dataset |
| Metricas publicadas | BPT macro/micro por idioma | no disponible aqui | no disponible aqui | no disponible aqui |
| Alineacion a 1.024 en embeddings | documentada (33.792 filas) | no aplica | no aplica | no disponible |

La diferencia sustantiva es el protocolo fijo y documentado de 256 posiciones con mapa de offsets por categoria, algo que los tokenizadores generalistas no ofrecen: en ellos los tokens especiales son arbitrarios por modelo. La contrapartida es un vocabulario ordinario mucho menor (32.768 frente a ~100.000-128.000), lo que reduce la eficiencia en otros idiomas fuera de ru, en y zh.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene pesos. Cualquier capacidad asociada a los tokens de herramientas, razonamiento o vision existe solo como posicion reservada; el autor indica que registrar un identificador especial no aporta la capacidad aprendida correspondiente.
- La licencia no esta indicada en la informacion disponible, por lo que no puede asumirse uso comercial sin confirmacion del autor.
- El vocabulario ordinario de 32.768 entradas es pequeno frente a los 100.000-128.000 habituales, lo que penaliza la eficiencia en idiomas no cubiertos por los perfiles evaluados (TRI y XL40).
- Las metricas de BPT son intrinsecas: no predicen calidad posterior de un modelo entrenado con este tokenizador.
- No se garantiza compatibilidad con matrices de embedding preentrenadas; reutilizar un modelo existente exige redimensionar filas de embedding y perder la correspondencia de IDs.
- El protocolo no incluye una plantilla de conversacion entrenada: hay que construirla explicitamente.
- Las 168 posiciones reservadas no tienen semantica; las filas de padding adicionales deben excluirse de la generacion salvo que se les asigne un significado.
- El codigo de ejemplo depende de un runtime capaz de codificar tokens especiales y de la API de `tokenizers` (`compile` o `no_padding`/`no_truncation`), lo que restringe entornos compatibles.
- Riesgo de alucinacion y sesgos: no aplica al tokenizador en si, pero si al modelo que se entrene con el; no hay evaluaciones de sesgo en la informacion disponible.
- Posible confusion de nombre: "32K" se refiere al vocabulario ordinario, no a longitud de contexto.
- Repositorio con 0 descargas y publicado el 2026-12-31: no hay evidencia externa de uso en produccion ni de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Backbone-32K-Plus256-Protocol-v1
- Protocolo completo: `PROTOCOL.md` (en el repositorio)
- Especificacion legible por maquina: `protocol.json` y `protocol.csv` (en el repositorio)
- Paper referenciado en los tags: arXiv:2612.48750 (segun el tag `arxiv:2612.48750`; no verificado)
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Libreria de tokenizacion: `tokenizers` (https://github.com/huggingface/tokenizers)
- Herramienta de descarga: `huggingface_hub` (https://huggingface.co/docs/huggingface_hub)
