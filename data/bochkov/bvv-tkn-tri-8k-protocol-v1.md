# Bochkov/BVV-TKN-Tri-8K-Protocol-v1

## Resumen

BVV-TKN-Tri-8K-Protocol-v1 es un tokenizador multilingual de tipo ByteLevel BPE desarrollado por el usuario Bochkov, publicado en Hugging Face el 31 de diciembre de 2026. No es un modelo de lenguaje: se trata de un artefacto de tokenizacion que define un vocabulario de 8.192 identificadores —7.936 ordinarios y 256 posiciones de control— junto con un protocolo de tokens especiales de interfaz fija denominado BVV Protocol v1. Su proposito es servir de base para modelos de lenguaje experimentales pequenos de la familia BVV-TKN Tri, con soporte para ruso, ingles y chino.

El elemento diferenciador del repositorio es el protocolo de 256 posiciones de control, de las cuales 88 son funcionales nombradas y 168 quedan reservadas. Las categorias cubren control de secuencia, conversacion y roles, razonamiento y canales, herramientas y salida estructurada, codigo y fill-in-the-middle, y placeholders para vision, audio, video y documentos. El tokenizador no incluye pesos neuronales preentrenados y se orienta a investigacion y uso educativo.

Su relevancia actual es acotada: no hay ningun modelo entrenado asociado en la informacion disponible, y el propio autor advierte de que el registro de un identificador especial no implica capacidad aprendida correspondiente. Resulta util como especificacion reproducible y como punto de partida para experimentos de diseno de interfaces de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (sin pesos neuronales) |
| Parametros totales | no disponible (no es un modelo con parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el tokenizador no define ventana) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Ruso (ru), ingles (en), chino (zh) |
| Licencia | no disponible (no especificada en la model card) |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`), mas `protocol.json` y `protocol.csv` |

Datos adicionales del vocabulario y del protocolo:

| Propiedad | Valor |
|---|---|
| Vocabulario ordinario | 7.936 |
| Posiciones de protocolo | 256 |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 8.192 |
| Merges BPE binarios | 7.680 |
| Alfabeto de bytes inicial | 256 |
| Normalizacion | Identidad |
| Modo de protocolo | Tokens especiales registrados en Hugging Face |
| Entrenamiento adicional por frecuencia | Ninguno |
| Pesos neuronales preentrenados | No incluidos |
| ID de BOS | 7936 |
| ID de EOS | 7937 |
| ID de PAD | 7938 |
| ID de fin de mensaje | 7953 |
| ID de fin de turno | 7960 |

## Arquitectura y entrenamiento

El tokenizador emplea ByteLevel BPE con normalizacion identidad y un alfabeto inicial de 256 bytes, lo que garantiza reconstruccion exacta a nivel de byte. Los identificadores ordinarios ocupan el rango 0-7935 y los especiales el rango 7936-8191. El protocolo se organiza en tramos de offset: 0-15 para control de secuencia, 16-31 para conversacion y roles, 32-47 para razonamiento y canales, 48-79 para herramientas y salida estructurada, 80-95 para codigo y fill-in-the-middle, 96-127 para placeholders de vision, 128-143 para audio, 144-159 para video, 160-191 para documentos y anotaciones, y 192-255 como reserva futura.

La model card menciona "corpus-free-synthesis" como etiqueta, es decir, sintesis sin corpus, y referencia el identificador arXiv 2612.48750. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO, que en cualquier caso no aplican a un tokenizador. La innovacion tecnica destacable es la interfaz de tokens de control de posiciones fijas: el usuario contenido se codifica por separado de los identificadores de control asignados explicitamente, y el protocolo no anade automaticamente una plantilla de conversacion entrenada.

## Capacidades

- Tokenizacion multilingue byte-level para ruso, ingles y chino, con reconstruccion exacta verificada.
- Vocabulario de 8.192 identificadores con 256 posiciones de control reservadas para interfaces estructuradas.
- Codificacion de roles y turnos de conversacion mediante identificadores explicitos (`bos`, `message_start`, `user`, `assistant`, `message_end`).
- Soporte de etiquetas deliberativas para razonamiento y canales en el rango 32-47 del protocolo.
- Placeholders declarativos para herramientas y salida estructurada, codigo con fill-in-the-middle, vision, audio, video y documentos.
- Modo de texto ordinario que reproduce identicos secuencias de IDs ordinarios respecto al tokenizador BPE padre.
- Distribucion machine-readable del protocolo en `protocol.json` y `protocol.csv`.
- IMPORTANTE: no incluye pesos neuronales; el registro de un identificador especial no aporta la capacidad correspondiente. No hay generacion de texto, razonamiento ni tool calling reales hasta que un modelo se entrene sobre esta interfaz.

## Casos de uso

- Especificacion de interfaces de tokens para nuevos modelos: el protocolo documenta 256 posiciones con rangos y semantica, lo que permite disenar desde cero la interfaz de control de un modelo experimental sin inventar convenciones ad hoc.
- Reproduccion de experimentos de tokenizacion: con `tokenizer.json` y `protocol.json` se puede reconstruir exactamente el comportamiento de codificacion y comparar BPT contra otros tokenizadores sobre corpus de Wikipedia en ruso, ingles y chino.
- Prototipado de plantillas de chat: los identificadores de rol y turno permiten construir mensajes multi-turno de forma manual y auditar que el contenido del usuario nunca se mezcle con los IDs de control.
- Investigacion sobre diseno de tokens de razonamiento: el rango 32-47 reserva posiciones para canales y razonamiento, util para estudiar como codifican los modelos el pensamiento estructurado antes de entrenar.
- Extension a modalidades: los placeholders de vision, audio, video y documentos permiten reservar posiciones de alineacion multimodal en un modelo pequeno sin cambiar el vocabulario base.
- Uso educativo en cursos de NLP: el repositorio ilustra de forma concreta la diferencia entre vocabulario ordinario y tokens especiales, el papel de los merges BPE y las implicaciones de inicializar una matriz de embeddings con al menos 8.192 filas.
- Validacion de pipelines de preprocesado: la verificacion de equivalencia con el tokenizador padre sobre 9.919 documentos (6.299.068 bytes) sirve como test de regresion para detectar inyecciones accidentales de marcadores en documentos ordinarios.

## Benchmarks y rendimiento

Evaluacion intrinseca del tokenizador sobre los corpora de test congelados de Wikipedia de noviembre de 2023, sin inyectar marcadores de protocolo en documentos ordinarios:

| Metrica | TRI (3 idiomas) | XL40 (40 idiomas) |
|---|---:|---:|
| Lenguas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 2.622.028 | 24.231.489 |
| Macro BPT | 2,403649 | 1,791546 |
| Micro BPT | 2,402365 | 1,782871 |
| Fallos de reconstruccion | 0 | 0 |

Bytes por token por idioma en TRI:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 3,931716 |
| Ingles | 2,872685 |
| Chino | 1,548817 |

El macro BPT es el reciproco del coste medio de tokens por idioma y byte UTF-8; un BPT mas alto implica representaciones mas cortas para una misma cantidad de bytes de entrada. Notese que XL40 supera a TRI en BPT pese a cubrir 40 idiomas, y que las cifras de TRI se ven lastradas por el chino (1,55 bytes por token). La equivalencia con el tokenizador BPE padre ordinario se verifico sobre 9.919 documentos con secuencias de IDs identicas.

No se han publicado resultados de benchmarks en la informacion disponible relativos a calidad de modelo de lenguaje, porque no existe un modelo entrenado asociado. La verificacion de ingenieria reporta estado de cualificacion PASS en perfil completo, con 27 grupos de comprobacion superados y 256 posiciones de protocolo verificadas.

## Requisitos de hardware

- VRAM para inferencia: no aplica en sentido estricto, ya que el artefacto es un tokenizador sin pesos neuronales y se ejecuta en CPU.
- Memoria en CPU: el fichero `tokenizer.json` con 8.192 entradas y 7.680 merges ocupa del orden de centenares de kilobytes; su carga en memoria es despreciable en cualquier equipo moderno.
- GPU recomendadas: no disponible; no hay requisitos de GPU para el tokenizador.
- Compatibilidad con GPU de consumo: no aplica. Si se entrena un modelo sobre este vocabulario, la matriz de embeddings debe tener al menos 8.192 filas, y el coste de dicha matriz escala con la dimension oculta del modelo, no con el tokenizador en si.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face, con `huggingface_hub` para descarga de `tokenizer.json` y `protocol.json`. La model card incluye dos rutas de API: runtime compilado con `compile()` o modo editable con `no_padding()`, `no_truncation()` y `encode_special_tokens = True`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Cualquier estimacion de latencia de inferencia corresponde al modelo que se entrene, no al tokenizador.

## Comparativa con modelos similares

| Caracteristica | BVV-TKN-Tri-8K-Protocol-v1 | GPT-2 BPE (estandar) | Llama 3 / 3.1 tokenizer |
|---|---|---|---|
| Tipo | ByteLevel BPE con protocolo de 256 posiciones | ByteLevel BPE | BPE con tiktoken |
| Vocabulario total | 8.192 | 50.257 | 128.000 |
| Tokens de control | 256 (88 nombrados, 168 reservados) | <10 | ~256 |
| Idiomas objetivo | ru, en, zh | mayoritariamente ingles | 100+ |
| Pesos neuronales incluidos | No | No (tokenizador) | No (tokenizador) |
| Licencia | no disponible | MIT (repositorio GPT-2) | Licencia de Llama |
| Disponibilidad | Hugging Face, 31-12-2026 | ampliamente disponible | ampliamente disponible |
| BPT publicado | 2,403649 macro (TRI) | no disponible | no disponible |

La principal diferencia frente a los tokenizadores de referencia es el tamano reducido del vocabulario (8.192 frente a 50.257 y 128.000), que penaliza la eficiencia en bytes por token pero reduce el coste de la matriz de embeddings en modelos pequenos. La comparacion de BPT con GPT-2 o Llama 3 no esta disponible en la informacion proporcionada, por lo que no se puede cuantificar la perdida de eficiencia.

## Limitaciones y advertencias

- El tokenizador no es un modelo: no genera texto, no razona, no hace tool calling. Cualquier evaluacion de capacidades debe hacerse sobre un modelo entrenado, que no existe en la informacion disponible.
- La model card advierte explicitamente de que el registro de un identificador especial no proporciona la capacidad aprendida correspondiente; los 256 ids de protocolo son declarativos.
- Delimitacion de mensajes manual: el protocolo no anade plantilla de conversacion entrenada; el propietario del pipeline debe insertar `message_start`, `user`/`assistant` y `message_end` de forma explicita.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar usos comerciales. No asumir permiso de uso comercial.
- Vocabulario limitado a 8.192 entradas y evaluacion solo sobre tres idiomas; no hay datos de rendimiento en otras lenguas ni sobre dominios tecnicos fuera de Wikipedia.
- Incompatible por diseno con matrices de embeddings preentrenadas: cualquier modelo nuevo requiere al menos 8.192 filas de embedding. Las filas de relleno no asignadas deben excluirse de la generacion.
- Requiere un runtime de tokenizadores que soporte texto ordinario y manejo de tokens especiales; la documentacion exige `encode_special_tokens` o el metodo `compile()`.
- Normalizacion identidad y codificacion byte-level: no hay plegado de Unicode ni normalizacion NFC, por lo que variantes de escritura del mismo caracter producen secuencias distintas.
- Riesgo de sesgo y alucinacion: no aplicable como modelo; si se entrena, debera evaluarse especificamente.
- Repositorio con 0 descargas y 0 likes y creado el 31-12-2026, sin publicacion de terceros que lo avale; la referencia arXiv 2612.48750 no ha podido verificarse en la informacion proporcionada.
- El rango 192-255 es reserva futura sin semantica asignada; su uso ad hoc rompe la compatibilidad del protocolo.

## Enlaces

- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-8K-Protocol-v1
- Documentacion del protocolo (referenciada en la model card): `PROTOCOL.md` en el repositorio
- Ficheros machine-readable del protocolo (referenciados en la model card): `protocol.json`, `protocol.csv`
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia arXiv citada en los tags: arxiv:2612.48750 (no verificada en la informacion proporcionada)
- Libreria de ejecucion: `tokenizers` (Python) y `huggingface_hub`
