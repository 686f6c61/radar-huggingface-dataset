# Bochkov/BVV-TKN-Tri-32K-Protocol-v1

## Resumen

BVV-TKN-Tri-32K-Protocol-v1 es un tokenizador multilingue experimental desarrollado por el autor Bochkov, publicado en Hugging Face bajo la libreria `tokenizers`. No es un modelo de lenguaje: el repositorio contiene un vocabulario BPE a nivel de byte (ByteLevel BPE) de 32.768 posiciones y una interfaz fija de 256 tokens de control denominada BVV Protocol v1, disenada para estandarizar marcas de secuencia, roles de conversacion, canales de razonamiento, herramientas, codigo, y marcadores de vision, audio, video y documentos. El tokenizador cubre ruso, ingles y chino como idiomas principales.

Su relevancia es de investigacion y educativa: propone una interfaz de tokens de control con identificadores registrados como special tokens de Hugging Face, con el objetivo de que distintos modelos puedan compartir convenciones de formateo sin depender de plantillas de chat ad hoc. El vocabulario se divide en 32.512 identificadores ordinarios (0-32511) y 256 identificadores especiales (32512-32767), de los cuales 88 tienen funcion nombrada y 168 quedan reservados. La tokenizacion en modo texto ordinario es identica a la de su tokenizador BPE parental.

El proyecto no incluye pesos neuronales preentrenados ni datos de entrenamiento adicional por frecuencia, y su licencia no esta especificada en la informacion disponible. Es, por tanto, un componente de infraestructura de tokenizacion, no un modelo desplegable para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE con interfaz de 256 tokens de control (BVV Protocol v1) |
| Parametros totales | No aplica (sin pesos neuronales preentrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica al tokenizador; no disponible |
| Tipos de cuantizacion | No aplica (no hay pesos) |
| Idiomas soportados | Ruso (ru), ingles (en), chino (zh) como idiomas principales; el alfabeto de bytes cubre cualquier texto UTF-8 |
| Licencia | No disponible |
| Formato de pesos | No aplica; artefactos `tokenizer.json`, `protocol.json`, `protocol.csv` y `PROTOCOL.md` |

Datos adicionales del vocabulario:

| Propiedad | Valor |
|---|---|
| Vocabulario ordinario | 32.512 identificadores (0-32511) |
| Posiciones de protocolo | 256 (32512-32767) |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 32.768 |
| Merges BPE binarios | 32.256 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | Identidad (sin normalizacion) |
| Modo de protocolo | Special tokens registrados de Hugging Face |
| Entrenamiento adicional por frecuencia | Ninguno |
| Pesos neuronales preentrenados | No incluidos |
| Familias de tokens de control | Control de secuencia (0-15), conversacion y roles (16-31), razonamiento y canales (32-47), herramientas y salida estructurada (48-79), codigo y fill-in-the-middle (80-95), vision (96-127), audio (128-143), video (144-159), documentos y anotaciones (160-191), reserva futura (192-255) |

Identificadores de control destacados:

| Token de control | ID |
|---|---:|
| BOS | 32512 |
| EOS | 32513 |
| PAD | 32514 |
| Fin de mensaje (message end) | 32529 |
| Fin de turno (turn end) | 32536 |

## Arquitectura y entrenamiento

El componente central es un tokenizador ByteLevel BPE con normalizacion identidad, un alfabeto inicial de 256 bytes y 32.256 merges binarios, lo que produce 32.512 identificadores ordinarios. Sobre ese vocabulario se superpone el BVV Protocol v1: un espacio fijo de 256 posiciones (IDs 32512-32767) registrado como special tokens de la libreria `tokenizers` de Hugging Face, con 88 posiciones nombradas y 168 reservadas para extensiones futuras. La tokenizacion en modo texto ordinario no inyecta marcadores de protocolo en documentos corrientes.

No se ha realizado entrenamiento adicional por frecuencia sobre corpus especificos, y el autor indica explicitamente que el tokenizador fue sintetizado sin corpus ("corpus-free-synthesis" en las etiquetas del repositorio). Tampoco se incluyen pesos neuronales: el repositorio es puramente un artefacto de tokenizacion. La integracion con un modelo nuevo requiere al menos 32.768 filas de embedding (opcionalmente 32.768, alineadas a 1.024), y el autor advierte de que no se debe asumir compatibilidad con matrices de embedding preentrenadas existentes, ni usar la longitud del vocabulario ordinario (32.512) como tamano del embedding si se quiere soporte de protocolo.

## Capacidades

- Tokenizacion ByteLevel BPE reversible en UTF-8: el autor reporta 0 fallos de reconstruccion sobre los corpus evaluados.
- Codificacion de texto multilingue con un unico vocabulario para ruso, ingles y chino, sin normalizacion previa.
- Interfaz de tokens de control estructurada por categorias: secuencia, conversacion y roles, razonamiento y canales, herramientas y salida estructurada, codigo y fill-in-the-middle, y marcadores para modalidades no textuales (vision, audio, video, documentos).
- Soporte para construir mensajes estructurados (BOS, inicio de mensaje, rol, contenido, fin de mensaje, fin de turno) combinando texto ordinario codificado por separado con identificadores de control asignados explicitamente.
- Modo texto ordinario con equivalencia exacta de identificadores frente al tokenizador BPE parental: los 9.919 documentos evaluados produjeron secuencias de IDs identicas.
- Registro de tokens especiales compatible con la libreria `tokenizers` (con ruta de compilacion `compile()` cuando esta disponible).
- Sin capacidades de generacion, razonamiento, tool calling ni agentes: el artefacto no incluye un modelo que las ejecute. El autor senala que el registro de un identificador especial no aporta la capacidad aprendida correspondiente.

## Casos de uso

- Investigacion en diseno de vocabularios: permite comparar una interfaz de control fija y documentada frente a plantillas de chat ad hoc, midiendo si la estandarizacion simplifica el formateo entre modelos.
- Construccion de datasets de instrucciones multilingues: los identificadores de roles (usuario, asistente), fin de mensaje y fin de turno permiten serializar conversaciones ruso-ingles-chino con convenciones estables y verificables en `protocol.json` y `protocol.csv`.
- Educacion y prototipado de tokenizadores: el repositorio incluye ejemplos ejecutables de carga, codificacion y construccion de mensajes estructurados, utiles para cursos sobre tokenizacion BPE y manejo de special tokens.
- Formateo de trazas de razonamiento y canales: las posiciones 32-47 (razonamiento y canales) sirven para marcar bloques de pensamiento o canales separados en investigaciones sobre modelos que usan etiquetas think, sin comprometerse con una implementacion concreta.
- Serializacion de llamadas a herramientas: las posiciones 48-79 (herramientas y salida estructurada) ofrecen identificadores dedicados para entrenar o evaluar modelos pequeños con salida estructurada, separando el texto del usuario de las marcas de control.
- Marcado de datos multimodales en pipelines de investigacion: las posiciones 96-127, 128-143 y 144-159 permiten reservar marcadores de vision, audio y video en datasets mixtos antes de decidir la arquitectura del modelo.
- Evaluacion de eficiencia de tokenizacion: con las metricas BPT publicadas (macro BPT 3,812118 sobre el corpus TRI de 1.437 documentos y 6.299.068 bytes UTF-8) se puede usar como linea base para comparar vocabularios de 32K en rus-ingles-chino.
- Codigo y fill-in-the-middle: las posiciones 80-95 permiten experimentar con tareas FIM en un vocabulario que incluye chino y ruso, un escenario poco cubierto por tokenizadores anglocentricos.

## Benchmarks y rendimiento

El autor publica metricas intrinsecas de tokenizacion sobre los corpus de test congelados de Wikipedia de noviembre de 2023, sin inyectar marcadores de protocolo en documentos ordinarios.

| Metrica | TRI (este tokenizador) | XL40 (referencia) |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.652.690 | 15.864.693 |
| Macro BPT | 3,812118 | 2,712603 |
| Micro BPT | 3,811403 | 2,723129 |
| Fallos de reconstruccion | 0 | 0 |

Bytes por token en los idiomas principales:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 4,925118 |
| Ingles | 3,640620 |
| Chino | 3,233684 |

El macro BPT es el reciproco del coste medio por idioma en tokens por byte UTF-8; a mayor BPT, representaciones mas cortas para un mismo volumen de bytes. El autor advierte de que estas mediciones reflejan eficiencia intrinseca de tokenizacion y no calidad de modelo de lenguaje aguas abajo. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que no existe modelo neural asociado.

Verificacion de ingenieria: estado de cualificacion PASS con perfil completo, 27 grupos de comprobacion superados, 256 posiciones de protocolo comprobadas y alfabeto de bytes ordinario de 256 simbolos. La equivalencia con el tokenizador parental se comprobo sobre los 9.919 documentos evaluados, comparando secuencias completas de identificadores y no solo sus longitudes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el repositorio no contiene pesos neuronales.
- GPU recomendadas: no aplica; el tokenizador se ejecuta en CPU.
- Cabe en GPU consumer: si, por irrelevancia, ya que no requiere aceleracion grafica.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (Python), con `huggingface_hub.snapshot_download` para descargar `tokenizer.json` y `protocol.json`. No hay formato GGUF ni conversion publicada, por lo que no hay soporte directo en llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad de codificacion.
- Integracion en modelos: se requiere un embedding de al menos 32.768 filas para soporte de protocolo completo; las filas de relleno no asignadas deben excluirse de la generacion.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| BVV-TKN-Tri-32K-Protocol-v1 | Tokenizador ByteLevel BPE + protocolo de control | 32.768 (32.512 ordinarios + 256 de control) | ru, en, zh | No disponible | Hugging Face (0 descargas, 0 likes) |
| Tokenizador BPE parental (mencionado por el autor) | Tokenizador ByteLevel BPE sin protocolo | 32.512 ordinarios | ru, en, zh | No disponible | No identificado en la informacion disponible |
| BVV-TKN XL40 (referencia en la evaluacion) | Tokenizador ByteLevel BPE, 40 idiomas | No disponible (metricas: 15.864.693 tokens sobre 43.201.608 bytes) | 40 idiomas | No disponible | No identificado en la informacion disponible |
| Otros tokenizadores multilingues de 32K (no especificados) | Tokenizador BPE | No disponible | No disponible | No disponible | No disponible |

La comparativa disponible se limita a los dos artefactos citados en la propia model card. Frente a XL40, el tokenizador TRI obtiene un macro BPT mayor (3,812118 frente a 2,712603) a costa de cubrir 3 idiomas en lugar de 40; son ambitos distintos, no una mejora general. No se dispone de datos para comparar con tokenizadores de terceros.

## Limitaciones y advertencias

- No contiene pesos neuronales: no puede generar texto ni ejecutar tareas; cualquier uso como "modelo" es incorrecto.
- Licencia no disponible: no hay permiso explicito de uso comercial, por lo que debe tratarse como no autorizado hasta que el autor la defina.
- Cobertura linguistica limitada a tres idiomas principales (ru, en, zh); el rendimiento en otros idiomas no esta medido.
- Los 256 tokens de control no implican capacidades aprendidas: registrar una posicion de vision, audio o herramienta no habilita vision, audio ni tool calling.
- No se incluye plantilla de conversacion entrenada; el protocolo es una convencion de formateo, no un contrato de comportamiento.
- Incompatibilidad con embeddings preentrenados existentes: el autor advierte explicitamente de que no se asuma compatibilidad de matrices de embedding.
- Riesgo de filas de embedding sin usar: si se asignan filas de relleno extra, deben excluirse de la generacion salvo que tengan significado asignado.
- Las metricas BPT publicadas miden eficiencia intrinseca de tokenizacion y no predicen calidad de modelo aguas abajo.
- La equivalencia en modo texto ordinario solo se verifico sobre los 9.919 documentos del corpus de evaluacion; no hay garantia formal fuera de esa muestra.
- Repositorio sin traccion (0 descargas, 0 likes) y creado en la misma fecha que la consulta: no hay evidencia de uso en produccion ni de mantenimiento.
- Dependencia de la libreria `tokenizers` y de sus diferencias de version: en modo compilado hay que desactivar padding y truncacion y activar `encode_special_tokens` para tratar el texto del usuario como texto ordinario.
- El aviso de la model card advierte de que no se inyectan marcadores de protocolo en documentos normales; cualquier inyeccion debe hacerse de forma explicita y controlada por quien construye los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-32K-Protocol-v1
- Articulo citado en las etiquetas: arXiv:2612.48750 (referencia incluida en la model card; no verificada en la informacion disponible)
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Archivos del repositorio citados por el autor: `PROTOCOL.md`, `protocol.json`, `protocol.csv`, `tokenizer.json` (ubicados en la raiz del repositorio de Hugging Face)
