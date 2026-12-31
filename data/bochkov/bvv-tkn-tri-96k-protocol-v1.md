# Bochkov/BVV-TKN-Tri-96K-Protocol-v1

## Resumen
BVV-TKN-Tri-96K-Protocol-v1 es un tokenizador multilingue (ruso, ingles y chino) publicado por el usuario Bochkov en Hugging Face, acompanado de un protocolo experimental de tokens de control de 256 posiciones fijas denominado BVV Protocol v1. No es un modelo neuronal: el repositorio no incluye pesos preentrenados y su unico artefacto ejecutable es `tokenizer.json`, cargable con la libreria `tokenizers` de Hugging Face.

El componente resuelve dos problemas distintos. Por un lado, ofrece un vocabulario BPE a nivel de byte (`ByteLevel BPE`) de 98,048 identificadores ordinarios con fusiones binarias y normalizacion identidad, entrenado sin corpus adicional de frecuencias ("corpus-free synthesis" segun las etiquetas del autor). Por otro, define una interfaz fija de 256 identificadores especiales (98,048 a 98,303) que cubre control de secuencia, roles de conversacion, canales de razonamiento, herramientas, FIM de codigo y marcadores de vision, audio, video y documentos.

Es relevante ahora porque propone una convencion de tokens de control estandarizada y documentada de forma legible por maquina (`protocol.json`, `protocol.csv`) para modelos futuros, con 88 posiciones con nombre funcional y 168 reservadas. Conviene subrayar que registrar un identificador especial no aporta la capacidad aprendida correspondiente: cualquier modelo que use este tokenizador debe inicializarse con al menos 98,304 filas de embedding y entrenarse desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (no es un modelo neuronal; sin pesos) |
| Parametros totales | no disponible (no contiene pesos; requiere >= 98,304 filas de embedding en el modelo que lo use) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | ruso (ru), ingles (en), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | no disponible; artefacto `tokenizer.json` (libreria `tokenizers`) mas `protocol.json` y `protocol.csv` |

Datos adicionales del vocabulario:

| Propiedad | Valor |
|---|---|
| Familia | BVV-TKN Tri |
| Vocabulario ordinario | 98,048 (IDs 0 a 98,047) |
| Posiciones de protocolo | 256 (IDs 98,048 a 98,303) |
| Posiciones funcionales con nombre | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 98,304 |
| Fusiones BPE binarias | 97,792 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | identidad |
| Modo de protocolo | tokens especiales registrados de Hugging Face |
| Entrenamiento adicional de frecuencias | ninguno |
| Pesos neuronales preentrenados | no incluidos |

## Arquitectura y entrenamiento
El tokenizador emplea ByteLevel BPE con un alfabeto inicial de 256 bytes, 97,792 fusiones binarias y normalizacion identidad, lo que garantiza reconstruccion exacta byte a byte sin fallos (0 fallos de reconstruccion en la evaluacion del autor). El vocabulario se divide en 98,048 identificadores ordinarios y 256 identificadores especiales registrados como special tokens de Hugging Face.

El protocolo BVV v1 organiza las 256 posiciones especiales por rangos de desplazamiento: 0-15 control de secuencia (BOS en 98,048, EOS en 98,049, PAD en 98,050), 16-31 conversacion y roles (fin de mensaje en 98,065, fin de turno en 98,072), 32-47 razonamiento y canales, 48-79 herramientas y salida estructurada, 80-95 codigo y fill-in-the-middle, 96-127 marcadores de vision, 128-143 audio, 144-159 video, 160-191 documentos y anotaciones, y 192-255 reserva futura. No se describe ninguna fase de RLHF, DPO ni ajuste por instrucciones, ya que no existe modelo entrenado en el repositorio.

Segun la model card, el tokenizador se evaluo sobre corpus de prueba congelados de Wikipedia de noviembre de 2023, sin inyectar marcadores de protocolo en documentos ordinarios. En modo texto ordinario, los 9,919 documentos evaluados produjeron secuencias de IDs identicas a las del tokenizador BPE original del que deriva ("equivalencia con el padre ordinario"), comparando secuencias completas y no solo longitudes. El autor verifica 27 grupos de comprobaciones con estado PASS en perfil completo.

## Capacidades
- Tokenizacion y detokenizacion reversible byte a byte en ruso, ingles y chino (0 fallos de reconstruccion).
- Codificacion de texto ordinario sin inyeccion automatica de tokens especiales (`add_special_tokens=False`).
- Registro de tokens de control de secuencia: BOS, EOS y PAD con IDs fijos.
- Interfaz de conversacion por roles: `message_start`, `user`, `assistant`, `message_end`, `turn_end`.
- Canales de razonamiento, herramientas y salida estructurada mediante posiciones especiales dedicadas.
- Marcadores de imagenes, audio y video como placeholders reservados para modelos multimodales futuros.
- Soporte de fill-in-the-middle para tareas de edicion de codigo.
- Documentacion legible por maquina del protocolo (`protocol.json`, `protocol.csv`, `PROTOCOL.md`).
- No incluye: generacion de texto, razonamiento, tool calling real, vision, audio ni ninguna capacidad aprendida; el propio protocolo advierte que registrar un identificador no confiere la capacidad correspondiente.

## Casos de uso
- Integracion en el entrenamiento de modelos multilingues desde cero: un modelo nuevo debe inicializarse con al menos 98,304 filas de embedding; este tokenizador fija tanto el vocabulario como los IDs de control, evitando renegociar la convencion durante el desarrollo.
- Estandarizacion de plantillas de chat en investigacion: los IDs de `bos`, `message_start`, `user`, `assistant`, `message_end` y `turn_end` permiten construir conversaciones con formato reproducible entre equipos y experimentos.
- Evaluacion de eficiencia de tokenizacion: comparar bytes por token (BPT) sobre Wikipedia permite decidir entre este tokenizador y alternativas como XL40 antes de invertir en preentrenamiento.
- Pipelines de codigo con fill-in-the-middle: los marcadores del rango 80-95 permiten entrenar o evaluar modelos de autocompletado con prefijo, sufijo y hueco explicitamente delimitados.
- Preparacion de modelos multimodales: los placeholders de vision (96-127), audio (128-143) y video (144-159) permiten reservar posiciones fijas para modulos de percepcion sin rediseñar el vocabulario.
- Investigacion educativa sobre tokenizacion: el repositorio documenta el reparto exacto de rangos, el numero de fusiones y la verificacion de reconstruccion, lo que lo hace util como material didactico.
- Compatibilidad controlada con embeddings existentes: la equivalencia verificada en 9,919 documentos en modo texto ordinario permite reutilizar pipelines de datos ya existentes y anadir despues la capa de protocolo.

## Benchmarks y rendimiento

Evaluacion del tokenizador sobre el conjunto de test congelado de Wikipedia de noviembre de 2023, sin marcadores de protocolo en documentos ordinarios:

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1,437 | 8,482 |
| Bytes UTF-8 | 6,299,068 | 43,201,608 |
| Tokens | 1,397,281 | 12,214,514 |
| Macro BPT | 4.508769 | 3.515870 |
| Micro BPT | 4.508090 | 3.536908 |
| Fallos de reconstruccion | 0 | 0 |

BPT por idioma principal (TRI):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5.747751 |
| Ingles | 4.184582 |
| Chino | 3.961706 |

El BPT macro es el reciproco del coste medio por idioma en tokens por byte UTF-8; un BPT mayor indica representaciones mas cortas para una misma cantidad de bytes. El autor advierte explicitamente que estas medidas reflejan eficiencia intrinseca de tokenizacion, no calidad de modelos de lenguaje posteriores. No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks similares porque el repositorio no contiene modelo entrenado.

## Requisitos de hardware
- VRAM para inferencia del tokenizador: minima (unos pocos cientos de MB de RAM para cargar `tokenizer.json`; no se publica medicion de latencia).
- No requiere GPU: es un tokenizador BPE de CPU; el coste dominante es la carga del fichero en memoria.
- Si se usa como base para un modelo nuevo, el coste de memoria de embeddings se deriva de 98,304 filas multiplicadas por la dimension de embedding (al menos 98,304 x d_model); por ejemplo, con d_model=4096 en fp16 serian unos 805 MB solo en la matriz de embeddings (estimacion, no publicada).
- Opciones de despliegue: `tokenizers` de Hugging Face (obligatorio para la carga documentada), `huggingface_hub` para descarga por `snapshot_download`; la model card exige un runtime "ordinary-text-capable" con `encode_special_tokens` o el metodo `compile()`.
- No se indican cifras de throughput ni latencia; el ejemplo de uso muestra solo validacion de ciclo codificacion/decodificacion.
- Advertencia de integracion: no reutilizar longitudes del vocabulario ordinario (98,048) para inicializar modelos con soporte de protocolo; usar 98,304 filas y excluir de la generacion las filas de padding no asignadas.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Idiomas | Tokens de control | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BVV-TKN-Tri-96K-Protocol-v1 | Tokenizador ByteLevel BPE | 98,304 (98,048 ordinarios + 256 protocolo) | ru, en, zh | 88 con nombre + 168 reservados | no disponible | Hugging Face (`Bochkov/BVV-TKN-Tri-96K-Protocol-v1`) |
| BVV-TKN XL40 (mencionado en la evaluacion) | Tokenizador BPE | no disponible | 40 idiomas | no disponible | no disponible | referenciado en los resultados del autor, sin URL |
| BVV-TKN padre ordinario | Tokenizador BPE | no disponible | no disponible | no disponible | no disponible | referenciado como "original ordinary BPE tokenizer", sin URL |
| Alternativas generalistas (p. ej. tokenizadores de modelos abiertos multilingues) | Tokenizador BPE/SentencePiece | no disponible en la informacion recibida | no disponible | no disponible | no disponible | no disponible |

Comparativa tecnica con el unico referente cuantificado (XL40) en la misma evaluacion: TRI obtiene un macro BPT de 4.508769 frente a 3.515870 de XL40, sobre un corpus mucho menor (1,437 documentos y 6,299,068 bytes frente a 8,482 documentos y 43,201,608 bytes). No son cifras directamente comparables por cubrir TRI solo 3 idiomas frente a 40; el dato indica que especializar el vocabulario en tres idiomas mejora la compresion en esos idiomas concretos.

## Limitaciones y advertencias
- No es un modelo generativo: no contiene pesos neuronales, no responde a prompts y no puede usarse para tareas de lenguaje sin un modelo entrenado que lo adopte.
- Registro de un token especial no equivale a capacidad: los marcadores de razonamiento, herramientas, vision, audio y video existen como IDs, pero no hay habilidad aprendida detras.
- El protocolo no anade una plantilla de conversacion entrenada de forma automatica; los IDs de roles deben componerse manualmente.
- No se declara licencia: sin licencia explicita deben asumirse restricciones legales por defecto para uso comercial; advertencia grave para produccion.
- Sin validacion externa: 0 descargas y 0 likes en el momento de la ficha, y la evaluacion procede del propio autor.
- El repositorio esta marcado como "research" y "educational"; el articulo referenciado (arXiv 2612.48750) pertenece a una numeracion de 2026 y no se ha verificado contenido independiente.
- Incompatibilidad con matrices de embedding preentrenadas existentes: el rango 98,048 a 98,303 no tiene correlato en otros tokenizadores.
- Riesgo de alucinacion: no aplica al tokenizador (no genera texto), pero cualquier modelo nuevo inicializado con el necesitara evaluacion propia.
- Cobertura linguistica limitada a ruso, ingles y chino; el resto de idiomas solo se cubre de facto a nivel de bytes, con peor eficiencia de tokens.
- Las cifras de contexto, cuantizacion y parametros no estan disponibles y no deben extrapolarse desde el tamano del vocabulario.
- Si se asignan filas de embedding de padding no utilizadas, el autor recomienda excluirlas de la generacion salvo que se les asigne un significado explicito.

## Enlaces
- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-96K-Protocol-v1
- Protocolo completo: `PROTOCOL.md` en el repositorio
- Documentacion legible por maquina: `protocol.json` y `protocol.csv` en el repositorio
- Corpus de evaluacion citado: https://huggingface.co/datasets/wikimedia/wikipedia
- Articulo referenciado en las etiquetas: arXiv:2612.48750 (sin URL directa proporcionada en la informacion disponible)
- Libreria de carga: https://pypi.org/project/tokenizers/ (segun el ejemplo de instalacion de la model card)
