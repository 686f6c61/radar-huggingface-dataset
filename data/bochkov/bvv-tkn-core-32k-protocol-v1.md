# Bochkov/BVV-TKN-Core-32K-Protocol-v1

## Resumen

BVV-TKN-Core-32K-Protocol-v1 es un tokenizador multilingue de tipo ByteLevel BPE desarrollado por el autor Bochkov, publicado en Hugging Face bajo la libreria `tokenizers`. No es un modelo de lenguaje: el repositorio no contiene pesos neuronales preentrenados. Su funcion es servir como referencia estructural de interseccion estricta entre un vocabulario ordinario de 32.512 identificadores y una interfaz fija de 256 posiciones de control-token (el denominado Protocolo BVV v1), lo que da un vocabulario total de 32.768 entradas.

El tokenizador resuelve un problema concreto de ingenieria: disponer de un esquema de identificadores reservados y documentado de forma determinista para roles de conversacion, razonamiento, herramientas, salida estructurada, codigo y marcadores de vision, audio y video, sin depender de plantillas de chat entrenadas ni de pesos asociados. La interfaz emplea 88 posiciones funcionales con nombre y 168 posiciones reservadas para uso futuro, con normalizacion identidad y sin entrenamiento adicional de frecuencias.

Es relevante ahora porque propone una capa de control reutilizable para modelos que se inicializan desde cero y necesitan soporte multi-modal y de agentes desde el primer token, ademas de ofrecer verificacion de reconstruccion sin fallos sobre corpus Wikipedia congelados de noviembre de 2023. La ficha se limita a documentar el tokenizador y su protocolo; no hay datos de pesos, licencia ni benchmarks de calidad de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (sin pesos neuronales) |
| Parametros totales | No aplica: no incluye pesos neuronales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica a un tokenizador; el nombre de la variante indica 32K de vocabulario, no de contexto |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Multilingue; evaluado sobre 3 idiomas primarios (ruso, ingles, chino) y un perfil de 40 idiomas (XL40) |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (formato Hugging Face `tokenizers`), ademas de `protocol.json` y `protocol.csv` |

Datos adicionales del vocabulario:

| Propiedad | Valor |
|---|---:|
| Vocabulario ordinario | 32.512 |
| Posiciones de protocolo | 256 |
| Posiciones funcionales con nombre | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 32.768 |
| Merges BPE binarios | 32.256 |
| Alfabeto de bytes inicial | 256 |
| Normalizacion | Identidad |
| Modo de protocolo | Special tokens registrados en Hugging Face |
| Entrenamiento adicional de frecuencias | Ninguno |
| Pesos neuronales preentrenados | No incluidos |

Layout de identificadores y tokens de control destacados:

| Elemento | ID |
|---|---:|
| Rango ordinario | 0-32511 |
| Rango especial | 32512-32767 |
| BOS | 32512 |
| EOS | 32513 |
| PAD | 32514 |
| Fin de mensaje | 32529 |
| Fin de turno | 32536 |

Categorias del protocolo por rango de offset:

| Rango | Proposito |
|---|---|
| 0-15 | Control de secuencia |
| 16-31 | Conversacion y roles |
| 32-47 | Razonamiento y canales |
| 48-79 | Herramientas y salida estructurada |
| 80-95 | Codigo y fill-in-the-middle |
| 96-127 | Marcadores de vision |
| 128-143 | Marcadores de audio |
| 144-159 | Marcadores de video |
| 160-191 | Documentos y anotaciones |
| 192-255 | Reserva futura |

## Arquitectura y entrenamiento

El componente es un tokenizador ByteLevel BPE construido sobre un alfabeto inicial de 256 bytes, con 32.256 merges binarios y normalizacion identidad. El autor lo describe como sintesis libre de corpus para el vocabulario ordinario, sin entrenamiento adicional de frecuencias, y con la propiedad documentada de equivalencia con el tokenizador BPE ordinario padre: los 9.919 documentos evaluados produjeron secuencias de identificadores identicas en modo de texto ordinario, comprobando la secuencia completa y no solo la longitud. El repositorio se marca como trabajo de investigacion y educativo, con etiqueta de paper `arxiv:2612.48750`.

La capa de protocolo anade 256 posiciones fijas registradas como special tokens, organizadas en 88 posiciones funcionales con nombre y 168 reservadas, cubriendo control de secuencia, roles de conversacion, canales de razonamiento, herramientas y salida estructurada, codigo y FIM, y placeholders para vision, audio y video. El protocolo no anade automaticamente una plantilla de conversacion entrenada: el contenido ordinario del usuario se codifica por separado de los identificadores de control asignados explicitamente. La documentacion advierte de que el registro de un identificador especial no implica que el modelo tenga aprendida la capacidad correspondiente, y que al inicializar un modelo nuevo se necesitan al menos 32.768 filas de embedding (una matriz alineada a 1.024 tendria exactamente 32.768 filas), sin asumir compatibilidad con matrices de embedding preentrenadas existentes.

## Capacidades

- Codificacion y decodificacion de texto multilingue a nivel de byte con BPE, con reconstruccion exacta verificada (0 fallos en 9.919 documentos).
- Interfaz fija de 256 control tokens con identificadores estables y documentados en `protocol.json` y `protocol.csv`.
- Posiciones con nombre para BOS, EOS, PAD, fin de mensaje, fin de turno y roles de conversacion.
- Categorias reservadas para tool calling y salida estructurada, razonamiento y canales, codigo y fill-in-the-middle, y marcadores multimodales de vision, audio y video.
- Soporte de agentes y razonamiento multi-paso a nivel de esquema de identificadores, no de capacidad aprendida: el protocolo define los huecos de control, pero no incluye modelo.
- Compatibilidad con la libreria `tokenizers` de Hugging Face, incluyendo el modo `encode_special_tokens` para tratar texto ordinario que contenga cadenas de tokens especiales.
- No incluye capacidades de generacion de texto, razonamiento, codigo, matematicas, vision o audio: no hay pesos neuronales en el repositorio.

## Casos de uso

- Diseno de vocabulario para modelos inicializados desde cero: el tokenizador fija un vocabulario total de 32.768 entradas y un layout de identificadores conocido, lo que permite dimensionar la matriz de embedding (32.768 filas minimas, 32.768 en la version alineada a 1.024) antes de entrenar.
- Estandarizacion de plantillas de chat en proyectos de investigacion: las posiciones de conversacion y roles (rango 16-31) permiten construir mensajes estructurados de forma determinista y reproducible, sin depender de plantillas propietarias.
- Integracion con pipelines de tool calling en prototipos: las posiciones de herramientas y salida estructurada (rango 48-79) sirven de referencia para definir formatos de llamada y respuesta que un modelo posterior puede aprender a usar.
- Soporte multimodial en modelos nuevos: los rangos de placeholders de vision, audio y video (96-159) permiten reservar identificadores antes de entrenar, evitando reasignaciones posteriores del vocabulario.
- Codigo y fill-in-the-middle: el rango 80-95 aporta posiciones reservadas para tareas de completado de codigo en modelos de investigacion que lo necesiten.
- Evaluacion reproducible de eficiencia de tokenizacion: las metricas BPT sobre Wikipedia congelada (noviembre de 2023) permiten comparar el tokenizador con alternativas usando un protocolo documentado de 3 y 40 idiomas.
- Cliente ligero de tokenizacion en entornos sin GPU: al ser solo `tokenizers` con `tokenizer.json` y `protocol.json`, se puede desplegar en CPU para preprocesado, analisis de longitud de secuencias o validacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, porque el repositorio no contiene un modelo de lenguaje.

Si se publican metricas intrinsecas de tokenizacion sobre corpus Wikipedia congelados de noviembre de 2023, sin inyectar marcadores de protocolo en documentos ordinarios:

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 2.078.862 | 20.159.963 |
| Macro BPT | 3,030557 | 2,157875 |
| Micro BPT | 3,030056 | 2,142941 |
| Fallos de reconstruccion | 0 | 0 |

Bytes por token en idiomas primarios:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 3,080046 |
| Ingles | 3,659907 |
| Chino | 2,550920 |

El Macro BPT es el reciproco del coste medio de tokens por byte UTF-8; un BPT mas alto indica representaciones mas cortas para una misma cantidad de bytes. El autor recuerda que estas medidas miden eficiencia intrinseca de tokenizacion, no calidad de lenguaje aguas abajo. En la verificacion de ingenieria: estado de cualificacion PASS, perfil de cualificacion completo, 27 grupos de comprobacion superados, 256 posiciones de protocolo comprobadas, alfabeto de bytes ordinario de 256 y layout de identificadores especiales verificado. Tambien se documenta que los 9.919 documentos produjeron secuencias de identificadores identicas al tokenizador BPE ordinario padre en modo texto ordinario.

## Requisitos de hardware

- VRAM: no aplica, el repositorio no contiene pesos neuronales. El artefacto principal es `tokenizer.json` junto con `protocol.json` y `protocol.csv`.
- GPU recomendadas: no disponibles; el tokenizador funciona en CPU con la libreria `tokenizers`.
- Compatibilidad con GPU de consumo: no aplica como requisito; al ser solo tokenizacion, la memoria necesaria es la de los propios archivos y la de la secuencia procesada.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face, carga mediante `Tokenizer.from_file` sobre `tokenizer.json`, descarga con `huggingface_hub.snapshot_download` usando `allow_patterns=["tokenizer.json", "protocol.json"]`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles. No se han publicado cifras de rendimiento en la informacion proporcionada. Se advierte en la model card de que el runtime debe soportar `encode_special_tokens` (o la via equivalente de compilacion) para tratar texto ordinario con cadenas de tokens especiales.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Protocolo de control | Pesos neuronales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BVV-TKN-Core-32K-Protocol-v1 (Bochkov) | ByteLevel BPE | 32.768 (32.512 ordinario + 256 protocolo) | Si: 256 posiciones, 88 con nombre, 168 reservadas | No | No disponible | Hugging Face, `tokenizers` |
| Tokenizadores BPE multilingues tipo GPT-2/LLaMA | BPE a nivel de byte | Tipicamente 32K-128K | Limitado a unos pocos special tokens (BOS, EOS, pad, fin de turno) | No en el tokenizador, si en el modelo asociado | Segun el proyecto publicado | Amplia |
| Tokenizadores SentencePiece unigram (p. ej. familia T5/SentencePiece) | Unigram | Variable, 32K en configuraciones comunes | Limitado a special tokens basicos | No en el tokenizador, si en el modelo asociado | Segun el proyecto publicado | Amplia |

La comparacion se limita a categorias de tokenizador: no se dispone de datos en la informacion proporcionada sobre tokenizadores concretos con una interfaz de control equivalente de 256 posiciones, ni se han encontrado resultados que permitan comparar el BPT con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede generar texto, razonar, programar ni atender peticiones. Si se usa como si fuera un modelo se producira un error conceptual.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion. Es recomendable contactar con el autor antes de cualquier uso en produccion.
- El repositorio tiene 0 descargas y 0 likes y se publica el 2026-12-31, por lo que no existe evidencia de adopcion ni de soporte de la comunidad.
- El protocolo no incluye una plantilla de conversacion entrenada. Las posiciones de roles y control tienen identificadores asignados, pero ningun modelo ha aprendido necesariamente a interpretarlas; el propio autor advierte de que registrar un special token no confiere la capacidad correspondiente.
- Incompatibilidad con matrices de embedding preentrenadas: el modelo nuevo necesita al menos 32.768 filas, y no se debe dimensionar usando solo los 32.512 identificadores ordinarios. Cualquier fila de relleno no usada debe excluirse de la generacion salvo que se le asigne un significado explicito.
- La calidad de la tokenizacion es intrinseca: los BPT publicados no garantizan un buen rendimiento aguas abajo en un modelo entrenado con este vocabulario.
- Riesgo de alucinacion: no aplica como tal, pero si existe riesgo de interpretar mal el protocolo si se construyen mensajes sin consultar `protocol.json` o si se confunden los rangos de offsets.
- Limitaciones de idioma: la evaluacion documentada se realiza sobre 3 idiomas primarios (ruso, ingles, chino) y un perfil de 40 idiomas (XL40); no hay datos de cobertura para el resto de idiomas.
- Requisito de runtime: hay que usar un runtime que soporte `encode_special_tokens` para tratar texto ordinario con cadenas de special tokens; el codigo de ejemplo contempla dos rutas segun la version de `tokenizers`.
- Las metricas internas de eficiencia no se han comparado con numeros de otros tokenizadores en la informacion disponible, por lo que cualquiera que busque una comparativa externa debera generarla por su cuenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Core-32K-Protocol-v1
- Documentacion del protocolo: `PROTOCOL.md` en el repositorio
- Versiones legibles por maquina: `protocol.json` y `protocol.csv` en el repositorio
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia de paper indicada en las etiquetas: arxiv:2612.48750 (no se ha podido verificar titulo ni contenido en la informacion proporcionada)
- Libreria de tokenizadores de Hugging Face: `tokenizers` (instalacion via `python -m pip install tokenizers huggingface_hub`)
