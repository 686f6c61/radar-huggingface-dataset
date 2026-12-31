# Bochkov/BVV-TKN-Tri-128K-Protocol-v1

## Resumen

BVV-TKN-Tri-128K-Protocol-v1 es un tokenizador multilingue de tipo ByteLevel BPE publicado por Bochkov, junto con una especificacion experimental de tokens de control denominada BVV Protocol v1. No es un modelo de lenguaje: el repositorio no contiene pesos neuronales preentrenados, sino un `tokenizer.json` y ficheros de protocolo (`protocol.json`, `protocol.csv`, `PROTOCOL.md`).

El tokenizador cubre tres idiomas principales (ruso, ingles y chino) con un vocabulario total de 131.072 posiciones: 130.816 identificadores ordinarios y 256 posiciones reservadas para el protocolo de control, de las cuales 88 tienen funcion nombrada y 168 quedan en reserva. La normalizacion es identidad y el entrenamiento de merges BPE se describe como "corpus-free synthesis", con 130.560 merges binarios y un alfabeto inicial de 256 bytes.

Su relevancia es de investigacion y diseno de interfaces: propone una asignacion fija y documentada de identificadores especiales para control de secuencia, roles de conversacion, canales de razonamiento, herramientas, salida estructurada, codigo, placeholders de vision, audio, video y documentos. El autor advierte explicitamente de que registrar un token especial no aporta la capacidad aprendida correspondiente: cualquier modelo que use esta interfaz necesita inicializar al menos 131.072 filas de embeddings y entrenarse desde cero o adaptarse, sin asumir compatibilidad con matrices de embeddings preentrenadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (no es un modelo neuronal; no incluye pesos) |
| Parametros totales | No aplica (0 parametros; el repositorio no contiene pesos preentrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto; el sufijo "128K" hace referencia al tamano del vocabulario, 131.072 posiciones) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ruso (ru), ingles (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | No hay pesos; se distribuye `tokenizer.json` (formato de la libreria `tokenizers`) mas `protocol.json` y `protocol.csv` |

Datos adicionales del vocabulario:

| Propiedad | Valor |
|---|---|
| Familia | BVV-TKN Tri |
| Algoritmo | ByteLevel BPE |
| Vocabulario ordinario | 130.816 |
| Posiciones de protocolo | 256 |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 131.072 |
| Merges BPE binarios | 130.560 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | Identidad |
| Modo de protocolo | Tokens especiales registrados de Hugging Face |
| Entrenamiento adicional por frecuencia | Ninguno |
| Pesos neuronales preentrenados | No incluidos |

Identificadores especiales destacados:

| Token de control | ID |
|---|---|
| BOS | 130816 |
| EOS | 130817 |
| PAD | 130818 |
| Message end | 130833 |
| Turn end | 130840 |

## Arquitectura y entrenamiento

El componente de tokenizacion es un BPE a nivel de byte (ByteLevel BPE) con normalizacion identidad, lo que garantiza reconstruccion exacta de la cadena UTF-8 de entrada (0 fallos de reconstruccion en la evaluacion). El alfabeto inicial cubre los 256 valores de byte y sobre el se aplican 130.560 merges binarios para producir 130.816 identificadores ordinarios. El autor describe el proceso de construccion como "corpus-free synthesis", es decir, sintesis de merges sin corpus de entrenamiento declarado, y no se aplica ningun entrenamiento adicional por frecuencia.

Sobre esa base se define BVV Protocol v1, una interfaz fija de 256 posiciones de token de control en el rango de identificadores 130.816 a 131.071, organizada por bloques de offset: 0-15 control de secuencia, 16-31 conversacion y roles, 32-47 razonamiento y canales, 48-79 herramientas y salida estructurada, 80-95 codigo y fill-in-the-middle, 96-127 placeholders de vision, 128-143 placeholders de audio, 144-159 placeholders de video, 160-191 documentos y anotaciones, y 192-255 reserva futura. El protocolo se documenta en `PROTOCOL.md` y en versiones legibles por maquina (`protocol.json`, `protocol.csv`), y no impone una plantilla de conversacion entrenada: el contenido ordinario del usuario se codifica por separado de los identificadores de control asignados explicitamente.

No existe fase de preentrenamiento neuronal, RLHF, DPO ni ajuste de instrucciones en este repositorio: es un artefacto de tokenizacion y especificacion de interfaz. Cualquier modelo que lo adopte debe reservar al menos 131.072 filas de embeddings (una matriz alineada a 1.024 tendria exactamente 131.072 filas) y excluir de la generacion las filas de relleno no asignadas.

## Capacidades

- Tokenizacion y detokenizacion sin perdida de texto multilingue en ruso, ingles y chino, con reconstruccion exacta verificada (0 fallos sobre 9.919 documentos evaluados).
- Codificacion a nivel de byte: cualquier secuencia UTF-8 es representable, incluidos caracteres fuera de los tres idiomas principales.
- Interfaz estructurada de tokens de control para marcar BOS, EOS, PAD, fin de mensaje (ID 130833) y fin de turno (ID 130840), entre otros.
- Bloques reservados para roles de conversacion, canales de razonamiento, llamadas a herramientas, salida estructurada, codigo y fill-in-the-middle, placeholders de vision, audio, video y anotaciones documentales.
- Compatibilidad con la libreria `tokenizers` de Hugging Face, con soporte de tokens especiales registrados y de `encode_special_tokens`.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling: esas capacidades dependen del modelo neuronal que se entrene sobre este tokenizador.
- No incluye modo de pensamiento (thinking mode) ni etiquetas de razonamiento activas; el bloque de razonamiento y canales solo reserva posiciones.

## Casos de uso

- Diseno de vocabulario para modelos multilingues ru/en/zh: el tokenizador ofrece mediciones reproducibles de bytes por token en los tres idiomas, util para decidir el presupuesto de vocabulario de un modelo nuevo antes de invertir en preentrenamiento.
- Prototipado de formatos de chat y plantillas de conversacion: las posiciones de mensaje, rol y fin de turno (por ejemplo, 130833 y 130840) permiten definir un formato de dialogo explicito y verificable por pruebas unitarias, sin depender de plantillas implicitas.
- Estandarizacion de interfaces de agentes y tool calling: el bloque 48-79 reserva identificadores para herramientas y salida estructurada, lo que facilita que distintos modelos y frameworks compartan una misma convencion de marcado.
- Integracion de modelos multimodales en ciernes: los placeholders de vision (96-127), audio (128-143) y video (144-159) permiten reservar posiciones desde el diseno del vocabulario para futuras proyecciones multimodales sin reentrenar el tokenizador.
- Investigacion en eficiencia de tokenizacion: el autor publica metricas BPT macro y micro sobre Wikipedia congelada de noviembre de 2023, lo que permite comparar configuraciones (TRI frente a XL40) de forma controlada.
- Pipelines de codigo con fill-in-the-middle: el bloque 80-95 dedicado a codigo y FIM sirve como base para entrenar modelos de autocompletado con marcadores dedicados y reproducibles.
- Validacion de ingenieria y pruebas de regresion de tokenizadores: el autor reporta una verificacion con estado PASS, perfil completo, 27 grupos de comprobaciones y 256 posiciones de protocolo comprobadas, util como plantilla de baterias de test para otros tokenizadores.

## Benchmarks y rendimiento

Evaluacion intrinseca sobre corpus de test de Wikipedia congelados de noviembre de 2023 (sin inyectar marcadores de protocolo en documentos ordinarios):

| Metrica | TRI | XL40 |
|---|---|---|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.347.580 | 11.469.598 |
| Macro BPT | 4,675044 | 3,743704 |
| Micro BPT | 4,674356 | 3,766619 |
| Fallos de reconstruccion | 0 | 0 |

Bytes por token en los idiomas principales:

| Idioma | Bytes por token |
|---|---|
| Ruso | 5,973506 |
| Ingles | 4,315553 |
| Chino | 4,122364 |

El BPT macro es el reciproco del coste medio de tokens por byte UTF-8 en cada idioma; un BPT mayor indica representaciones mas cortas para una misma cantidad de bytes de entrada. Adicionalmente, los 9.919 documentos evaluados produjeron secuencias de identificadores identicas con el tokenizador BPE ordinario original en modo texto ordinario, comparando secuencias completas y no solo longitudes.

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el repositorio no contiene ningun modelo neuronal. El propio autor indica que estas mediciones se refieren a eficiencia intrinseca de tokenizacion, no a calidad posterior del modelo.

## Requisitos de hardware

- VRAM para inferencia del tokenizador: practicamente nula. Es un artefacto de tokenizacion en CPU; la carga en memoria de `tokenizer.json` (vocabulario de 131.072 entradas y 130.560 merges) se situa en el orden de decenas de MB, sin necesidad de GPU.
- GPU recomendadas: no aplica para el tokenizador. Si se entrena un modelo de lenguaje desde cero sobre este vocabulario, el requisito dependera del tamano del modelo y no del tokenizador; el autor solo especifica que el modelo necesita al menos 131.072 filas de embeddings.
- Cabe en cualquier CPU y en cualquier GPU consumer, incluida una RTX 3060 o similar, en el caso de uso de tokenizacion; no hay requisito especifico de A100 u H100 para este artefacto.
- Opciones de despliegue: la libreria `tokenizers` de Hugging Face (carga directa con `Tokenizer.from_file`), descarga mediante `huggingface_hub.snapshot_download` usando `tokenizer.json` y `protocol.json`. No se indica compatibilidad declarada con vLLM, TGI, llama.cpp u Ollama, ni ficheros GGUF, al no existir pesos.
- Latencia y throughput: no disponibles. La model card no publica tiempos de codificacion ni tokens por segundo.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos cuantitativos de otros tokenizadores comparables (por ejemplo, vocabularios de Llama, Mistral, Qwen o DeepSeek) sobre los mismos corpus; la unica comparacion publicada es interna, entre las configuraciones BVV-TKN Tri y BVV-TKN XL40.

| Criterio | BVV-TKN Tri 128K | BVV-TKN XL40 128K | Otros tokenizadores |
|---|---|---|---|
| Idiomas evaluados | 3 (ru, en, zh) | 40 | No disponible |
| Vocabulario ordinario | 130.816 | No disponible en la informacion | No disponible |
| Posiciones de protocolo | 256 | No disponible en la informacion | No disponible |
| Macro BPT | 4,675044 | 3,743704 | No disponible |
| Micro BPT | 4,674356 | 3,766619 | No disponible |
| Bytes por token (ru / en / zh) | 5,973506 / 4,315553 / 4,122364 | No disponible | No disponible |
| Fallos de reconstruccion | 0 | 0 | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Pesos neuronales | No incluidos | No incluidos | No aplica o no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: el repositorio no contiene pesos preentrenados ni capacidades generativas, de razonamiento, vision o audio. Las posiciones de protocolo para multimodalidad, herramientas o razonamiento son reservas, no capacidades funcionales.
- Compatibilidad de embeddings: no se debe asumir compatibilidad con matrices de embeddings de modelos preentrenados existentes; un modelo nuevo necesita al menos 131.072 filas y no debe usarse solo la longitud del vocabulario ordinario (130.816) al inicializar con soporte de protocolo.
- Filas de relleno: si se asignan filas de padding por alineacion (por ejemplo, una matriz alineada a 1.024), deben excluirse de la generacion salvo que se les asigne un significado explicito.
- Licencia no disponible: no se especifica licencia en la informacion publicada, por lo que el uso comercial debe considerarse no autorizado hasta confirmacion expresa del autor.
- Volumen comunitario nulo: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente y de ecosistema probado en produccion.
- Idiomas limitados: el diseno y las metricas se centran en ruso, ingles y chino; no hay evaluacion publicada en espanol ni en otras lenguas, mas alla de la garantia de cobertura por bytes.
- Riesgo de alucinacion: no aplica directamente al tokenizador, pero si al modelo que se entrene sobre el; no existen datos de seguridad, sesgos o filtrado de datos en la informacion disponible.
- Referencia a preprint: la etiqueta incluye el identificador arXiv 2612.48750, sin informacion adicional en la model card sobre el contenido del articulo.
- El protocolo no aporta plantilla de conversacion entrenada: el contenido del usuario se codifica separadamente de los identificadores de control y los marcadores no se inyectan automaticamente en documentos ordinarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-128K-Protocol-v1
- Documentacion del protocolo (referenciada en la model card): PROTOCOL.md, dentro del repositorio
- Ficheros de protocolo legibles por maquina: `protocol.json` y `protocol.csv`, dentro del repositorio
- Preprint referenciado en las etiquetas: arXiv 2612.48750 (no disponible enlace directo en la informacion proporcionada)
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
