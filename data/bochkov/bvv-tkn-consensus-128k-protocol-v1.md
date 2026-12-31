# Bochkov/BVV-TKN-Consensus-128K-Protocol-v1

## Resumen

BVV-TKN-Consensus-128K-Protocol-v1 es un tokenizador multilingue de codigo abierto publicado por el usuario Bochkov en Hugging Face. No es un modelo de lenguaje: el repositorio contiene unicamente el tokenizador (fichero `tokenizer.json`) y una especificacion de protocolo de tokens de control, sin pesos neuronales preentrenados. Su funcion es servir como referencia de investigacion para un esquema de tokenizacion byte-level BPE con un vocabulario total fijo de 131.072 identificadores.

El componente destacable es el "BVV Protocol v1", una interfaz de 256 posiciones de tokens de control reservadas dentro del vocabulario (IDs 130.816 a 131.071), con categorias asignadas para control de secuencia, roles de conversacion, razonamiento, herramientas, codigo, vision, audio, video y documentos. El tokenizador ordinario subyacente emplea ByteLevel BPE con 130.816 identificadores ordinarios y 130.560 merges binarios, normalizacion identidad y alfabeto inicial de 256 bytes.

Su relevancia es limitada pero concreta: propone una convencion estandarizada y reproducible de tokens especiales para modelos futuros, acompanada de una evaluacion de eficiencia intrinseca de tokenizacion sobre Wikipedia (ruso, ingles y chino, mas un perfil XL40 de 40 idiomas) con cero fallos de reconstruccion. No hay datos de licencia, idiomas declarados en metadatos ni benchmarks de calidad de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (no es un modelo neuronal; sin pesos) |
| Parametros totales | no disponible (no contiene pesos neuronales) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (el tokenizador no define ventana de contexto; el nombre comercial indica "128K" referido al tamano de vocabulario, 131.072 = 128 Ki) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | no declarados en metadatos; evaluado en ruso, ingles y chino (TRI) y en 40 idiomas (XL40) |
| Licencia | no disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`); ficheros auxiliares `protocol.json`, `protocol.csv`, `PROTOCOL.md` |

Datos adicionales del vocabulario:

| Parametro | Valor |
|---|---|
| Vocabulario ordinario | 130.816 posiciones (IDs 0 a 130.815) |
| Posiciones de protocolo | 256 posiciones (IDs 130.816 a 131.071) |
| Posiciones funcionales con nombre | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 131.072 |
| Merges BPE binarios | 130.560 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | Identity |
| Modo de protocolo | Tokens especiales registrados en Hugging Face |
| Entrenamiento adicional por frecuencia | Ninguno |
| Pesos neuronales preentrenados | No incluidos |
| BOS / EOS / PAD | 130.816 / 130.817 / 130.818 |
| Fin de mensaje / fin de turno | 130.833 / 130.840 |
| Requisito de matriz de embeddings | Al menos 131.072 filas |

## Arquitectura y entrenamiento

El tokenizador es un ByteLevel BPE clasico construido sobre un alfabeto inicial de 256 bytes, sin normalizacion previa (Identity) y con 130.560 merges binarios que producen 130.816 identificadores ordinarios. Sobre esa base se anaden 256 identificadores de control registrados como tokens especiales de Hugging Face, distribuidos en rangos por proposito: 0-15 control de secuencia, 16-31 conversacion y roles, 32-47 razonamiento y canales, 48-79 herramientas y salida estructurada, 80-95 codigo y fill-in-the-middle, 96-127 marcadores de vision, 128-143 marcadores de audio, 144-159 marcadores de video, 160-191 documentos y anotaciones, y 192-255 reserva futura.

El autor indica que el procedimiento es de sintesis sin corpus ("corpus-free-synthesis") para el componente de protocolo: los identificadores de control se asignan por diseno y no por frecuencia observada en un corpus. El tokenizador ordinario mantiene equivalencia total con el tokenizador BPE padre: los 9.919 documentos evaluados producen secuencias de IDs identicas en modo texto ordinario, comparando la secuencia completa y no solo la longitud. La evaluacion se realizo sobre los corpus de test congelados de Wikipedia de noviembre de 2023, sin inyectar marcadores de protocolo en documentos ordinarios.

Resultados de la evaluacion del tokenizador:

| Metrica | TRI | XL40 |
|---|---|---|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.539.436 | 12.101.182 |
| Macro BPT | 4,092340 | 3,562233 |
| Micro BPT | 4,091802 | 3,570032 |
| Fallos de reconstruccion | 0 | 0 |

Bytes por token en idiomas principales:

| Idioma | Bytes por token |
|---|---|
| Ruso | 4,563792 |
| Ingles | 4,223702 |
| Chino | 3,607481 |

El Macro BPT es el reciproco del coste medio por idioma en tokens por byte UTF-8; un BPT mayor indica representaciones mas cortas para una cantidad fija de bytes de entrada. El autor advierte explicitamente que estas medidas se refieren a eficiencia intrinseca de tokenizacion, no a calidad de modelo de lenguaje.

## Capacidades

- Tokenizacion y detokenizacion byte-level BPE sin perdida: reconstruccion exacta verificada en 9.919 documentos (0 fallos).
- Vocabulario fijo de 131.072 identificadores con separacion limpia entre rango ordinario (0-130.815) y rango de control (130.816-131.071).
- Protocolo de 256 posiciones de control con categorias preasignadas para secuencias, turnos de conversacion, canales de razonamiento, llamadas a herramientas, salida estructurada, codigo y fill-in-the-middle, y marcadores multimodales (vision, audio, video, documentos).
- Codificacion de texto con tokens especiales activable (`encode_special_tokens=True`), de modo que el contenido del usuario se codifica de forma separada de los identificadores de control.
- Funcionamiento multiproceso y multiplataforma mediante la libreria `tokenizers`, con ruta de compatibilidad hacia `Tokenizer.compile()`.
- Capacidad multilingue empirica en 40 idiomas (perfil XL40) y detalle para ruso, ingles y chino.
- Verificacion de ingenieria: estado de calificacion PASS, perfil completo, 27 grupos de comprobaciones superados, 256 posiciones de protocolo comprobadas y alfabeto de 256 bytes.
- No incluye pesos neuronales, plantilla de conversacion entrenada, decodificacion especulativa ni ninguna capacidad de generacion.

## Casos de uso

- Definicion de un esquema de tokens de control comun para un equipo que entrena modelos desde cero: el protocolo asigna roles, turnos, herramientas y marcadores multimodales a IDs concretos, evitando decisiones ad hoc por proyecto.
- Validacion de pipelines de tokenizacion: el requisito de al menos 131.072 filas de matriz de embeddings y el aviso de no usar la longitud del vocabulario ordinario permiten detectar errores de configuracion antes de lanzar un entrenamiento.
- Investigacion en eficiencia de tokenizacion: los datos de Macro y Micro BPT sobre Wikipedia (TRI y XL40) sirven como linea base reproducible para comparar variantes de tokenizadores byte-level.
- Integracion en un modelo que ya tiene embedding de 131.072 filas o que va a reasignar filas de padding: las filas reservadas (192-255) permiten anadir capacidades sin cambiar el tamano del vocabulario.
- Serializacion de conversaciones con separacion estricta entre datos del usuario y tokens de control: util en entornos donde se necesita auditar que parte de la secuencia proviene del usuario y que parte es control, por ejemplo en sistemas con validacion de contenido.
- Prototipado didactico de protocolos de chat y herramientas: los ficheros `protocol.json` y `protocol.csv` permiten generar ejemplos y tests unitarios sin necesidad de un modelo entrenado.
- Evaluacion de robustez de tokenizadores: la comprobacion de reconstruccion exacta sobre 9.919 documentos y 43,2 MB de bytes UTF-8 es un test de regresion reutilizable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el repositorio no contiene pesos neuronales. Los unicos datos cuantitativos disponibles son de eficiencia de tokenizacion, recogidos en la seccion de arquitectura: Macro BPT de 4,092340 (TRI) y 3,562233 (XL40); Micro BPT de 4,091802 y 3,570032; bytes por token de 4,563792 en ruso, 4,223702 en ingles y 3,607481 en chino; y cero fallos de reconstruccion sobre 1.437 y 8.482 documentos respectivamente.

## Requisitos de hardware

- VRAM para inferencia: no disponible; al no contener pesos, la carga en memoria del tokenizador es del orden de megabytes (vocabulario de 131.072 entradas mas 130.560 merges serializados en `tokenizer.json`).
- GPU recomendadas: ninguna especifica; la tokenizacion byte-level BPE se ejecuta en CPU con la libreria `tokenizers` (implementacion Rust) y no requiere aceleracion por GPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU: el uso de memoria del tokenizador es irrelevante frente al de un modelo neuronal.
- Opciones de despliegue: libreria `tokenizers` con `tokenizer.json`; descarga mediante `huggingface_hub.snapshot_download`; compatible con el formato de tokenizador de la libreria de Hugging Face, aunque el autor advierte de que no debe asumirse compatibilidad con matrices de embeddings preentrenadas existentes.
- Latencia y throughput: no disponibles de forma explicita; la evaluacion proceso 43.201.608 bytes UTF-8 en 12.101.182 tokens sobre 8.482 documentos (XL40) sin fallos de reconstruccion.
- Requisito adicional de despliegue: cualquier modelo que utilice este tokenizador debe inicializarse con al menos 131.072 filas de embeddings; una matriz alineada a 1.024 contendra exactamente 131.072 filas y las filas de padding sin uso deben excluirse de la generacion salvo que se les asigne un significado explicito.

## Comparativa con modelos similares

No se dispone de comparativas con otros tokenizadores dentro de la informacion proporcionada; los datos de referencia disponibles estan limitados al tokenizador padre ordinario BPE, con el que este mantiene equivalencia exacta de IDs en los 9.919 documentos evaluados.

| Modelo | Tipo | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BVV-TKN-Consensus-128K-Protocol-v1 | Tokenizador ByteLevel BPE + protocolo de control | 131.072 (130.816 ordinarios + 256 de protocolo) | no aplica | no disponible | Hugging Face, 0 descargas, 0 likes |
| Tokenizador BPE padre (referencia del autor) | Tokenizador ByteLevel BPE | 130.816 | no aplica | no disponible | Interno, usado como linea base de equivalencia |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no dispone de pesos. El repositorio contiene solo el tokenizador y la especificacion del protocolo.
- Los marcadores de protocolo registrados no implican capacidad aprendida: el autor advierte explicitamente de que registrar un identificador especial no proporciona la capacidad correspondiente (vision, audio, herramientas, etc.). Esas capacidades requieren entrenamiento posterior.
- No existe plantilla de conversacion entrenada; el protocolo no anade automaticamente un formato de dialogo.
- El nombre "128K" hace referencia al tamano del vocabulario (131.072 = 128 Ki), no a una ventana de contexto de 128.000 tokens; no debe interpretarse como longitud de contexto.
- Licencia no disponible: no puede confirmarse el uso comercial ni las condiciones de redistribucion. Debe consultarse con el autor antes de integrarlo en produccion.
- Idiomas no declarados en metadatos de Hugging Face: la cobertura multilingue documentada proviene de la evaluacion (40 idiomas en XL40) y no de una declaracion formal de soporte.
- Riesgo de incompatibilidad con modelos existentes: no debe asumirse compatibilidad con matrices de embeddings preentrenadas; los modelos nuevos necesitan al menos 131.072 filas, lo que supone un incremento de 256 filas respecto al vocabulario ordinario.
- Las filas de padding adicionales alineadas a 1.024 deben excluirse de la generacion si no se les asigna un significado, para evitar IDs sin proposito en la salida.
- Riesgo de alucinacion: no aplica, al no existir componente generativo.
- Adopcion nula (0 descargas, 0 likes) y fecha de creacion 31 de diciembre de 2026: es un artefacto reciente y de investigacion, sin evidencia de uso o mantenimiento por terceros.
- El identificador arxiv:2612.48750 aparece en las etiquetas del repositorio; no se ha podido verificar en la informacion proporcionada el contenido ni la existencia del articulo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Consensus-128K-Protocol-v1
- Documentacion del protocolo: `PROTOCOL.md` (referenciado en la model card dentro del repositorio)
- Versiones legibles por maquina: `protocol.json`, `protocol.csv` (en el repositorio)
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia de articulo en las etiquetas: arxiv:2612.48750 (sin verificar)
