# Bochkov/BVV-TKN-Backbone-128K-Protocol-v1

## Resumen

BVV-TKN-Backbone-128K-Protocol-v1 es un tokenizador multilingue de tipo ByteLevel BPE acompanado de una especificacion experimental de tokens de control, publicado por el autor Bochkov bajo el identificador `Bochkov/BVV-TKN-Backbone-128K-Protocol-v1`. No es un modelo de lenguaje: el repositorio no incluye pesos neuronales preentrenados, sino un `tokenizer.json` con un vocabulario total de 131.072 identificadores y un conjunto de artefactos (`protocol.json`, `protocol.csv`, `PROTOCOL.md`) que documentan una interfaz fija de 256 posiciones de control.

El componente diferencial es esa interfaz de 256 posiciones reservadas para tokens especiales, de las cuales 88 tienen funcion nombrada y 168 quedan como reserva. Las categorias cubren control de secuencia (0-15), conversacion y roles (16-31), razonamiento y canales (32-47), herramientas y salida estructurada (48-79), codigo y fill-in-the-middle (80-95), placeholders de vision (96-127), audio (128-143), video (144-159) y documentos y anotaciones (160-191). El vocabulario ordinario ocupa 130.816 identificadores (0-130.815) y los especiales los 256 restantes (130.816-131.071).

Es relevante para desarrolladores e investigadores interesados en diseno de vocabularios y esquemas de tokens de control estandarizados, porque propone una asignacion determinista de identificadores para capacidades multimodales y de agente, y porque el autor reporta verificacion de equivalencia con el tokenizador BPE padre en modo texto ordinario sobre 9.919 documentos. Su alcance es de investigacion y educativo: la etiqueta `corpus-free-synthesis` sugiere que el vocabulario se sintetizo sin corpus, y el propio autor advierte de que registrar un identificador especial no confiere la capacidad aprendida correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (sin pesos neuronales) |
| Parametros totales | no disponible (no es un modelo neuronal; no incluye pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica al tokenizador; la interfaz tiene 256 posiciones de control |
| Tipos de cuantizacion | no aplica (los tokenizadores no se cuantizan) |
| Idiomas soportados | ruso (ru), ingles (en), chino (zh); evaluacion extendida a 40 idiomas (perfil XL40) |
| Licencia | no disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`), acompanado de `protocol.json`, `protocol.csv` y `PROTOCOL.md` |

Datos adicionales de vocabulario:

| Parametro | Valor |
|---|---|
| Vocabulario total | 131.072 |
| Vocabulario ordinario | 130.816 (IDs 0-130.815) |
| Posiciones de protocolo | 256 (IDs 130.816-131.071) |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Merges BPE binarios | 130.560 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | identidad |
| Modo de protocolo | tokens especiales registrados en Hugging Face |
| Entrenamiento adicional por frecuencia | ninguno |
| Pesos neuronales preentrenados | no incluidos |

Tokens de control destacados:

| Token de control | ID |
|---|---:|
| BOS | 130.816 |
| EOS | 130.817 |
| PAD | 130.818 |
| Message end | 130.833 |
| Turn end | 130.840 |

## Arquitectura y entrenamiento

El tokenizador implementa ByteLevel BPE con normalizacion identidad, un alfabeto inicial de 256 bytes y 130.560 merges binarios, lo que produce un vocabulario ordinario de 130.816 identificadores. Sobre ese vocabulario se superponen 256 posiciones de protocolo registradas como tokens especiales de Hugging Face, lo que da el total de 131.072. La etiqueta `corpus-free-synthesis` indica que la construccion del vocabulario se realizo sin entrenamiento sobre corpus adicional; la model card indica explicitamente "Additional frequency training: None".

El protocolo BVV v1 se organiza por rangos de offset, de modo que cada capacidad tiene un bloque de identificadores contiguo y documentado en `PROTOCOL.md`, `protocol.json` y `protocol.csv`. El autor subraya dos advertencias tecnicas: el registro de un identificador especial no proporciona la capacidad aprendida correspondiente (por ejemplo, los placeholders de vision, audio o video son solo posiciones reservadas), y el protocolo no anade automaticamente una plantilla de conversacion entrenada. La model card tambien especifica que la codificacion de contenido de usuario se realiza por separado de la asignacion explicita de identificadores de protocolo, y que no debe asumirse compatibilidad con matrices de embeddings preentrenadas existentes.

Como verificacion de ingenieria, el autor reporta estado "PASS" con perfil "full", 27 grupos de comprobacion superados y 256 posiciones de protocolo comprobadas. Tambien reporta equivalencia con el tokenizador BPE padre: los 9.919 documentos evaluados produjeron secuencias de IDs ordinarios identicas en modo texto ordinario, comparando secuencias completas y no solo longitudes.

## Capacidades

- Codificacion y decodificacion de texto multilingue en modo byte-level, con reconstruccion exacta: la model card reporta 0 fallos de reconstruccion tanto en el perfil TRI (3 idiomas) como en el XL40 (40 idiomas).
- Representacion de ruso, ingles y chino como idiomas primarios, con eficiencia medida en bytes por token: 5,971873 para ruso, 4,317223 para ingles y 4,127524 para chino.
- Interfaz de tokens de control para conversacion y roles (bloque 16-31), con ejemplos de construccion de mensajes estructurados con BOS, message_start, user, assistant, message_end.
- Posiciones de control reservadas para razonamiento y canales (32-47), herramientas y salida estructurada (48-79) y codigo con fill-in-the-middle (80-95).
- Posiciones reservadas para placeholders multimodales: vision (96-127), audio (128-143) y video (144-159), sin capacidad de vision, audio o video implicita, ya que no hay pesos neuronales.
- Posiciones para documentos y anotaciones (160-191) y un bloque de reserva futura (192-255).
- No incluye tool calling, agentes ni razonamiento multi-paso funcionales: son posiciones de identificador, no capacidades aprendidas.

## Casos de uso

- Investigacion sobre diseno de vocabularios: comparar la eficiencia tokenizadora del BPE byte-level de 131.072 entradas frente a tokenizadores de otros modelos en ruso, ingles y chino, usando el protocolo de evaluacion del autor sobre corpus de Wikipedia.
- Estandarizacion de tokens de control en pipelines propios: usar `protocol.json` como fuente unica de verdad para asignar identificadores estables de BOS, EOS, PAD, message_end y turn_end en un entrenamiento desde cero, evitando colisiones entre roles y contenido de usuario.
- Entrenamiento desde cero de modelos con soporte de protocolo: el autor indica que un modelo inicializado desde cero necesita al menos 131.072 filas de embedding; el esquema permite reservar bloques contiguos para capacidades futuras sin reindexar el vocabulario.
- Experimentos de fill-in-the-middle para codigo: el bloque 80-95 proporciona identificadores dedicados a tareas FIM que pueden usarse en un modelo propio entrenado con ese esquema, sin necesidad de inventar tokens ad hoc.
- Linea base de tokenizacion en evaluaciones multilingues: el perfil XL40 (40 idiomas, 8.482 documentos, 43.201.608 bytes UTF-8, 11.527.963 tokens, micro BPT 3,747549) sirve como referencia reproducible para medir coste de tokenizacion por byte.
- Docencia y materiales educativos: la model card esta etiquetada como `educational` y `research`, e incluye un ejemplo ejecutable de carga con `huggingface_hub.snapshot_download` y `tokenizers.Tokenizer`, util para explicar el funcionamiento interno de BPE y de los tokens especiales.
- Auditoria de tokenizadores en produccion: la verificacion de equivalencia con el tokenizador BPE padre sobre 9.919 documentos permite comprobar que anadir posiciones de protocolo no altera las secuencias de IDs en modo texto ordinario.

## Benchmarks y rendimiento

El autor reporta evaluacion intrinseca de tokenizacion sobre los corpus de test de Wikipedia congelados de noviembre de 2023, sin inyectar marcadores de protocolo en los documentos ordinarios. No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque no hay pesos neuronales en el repositorio.

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.346.850 | 11.527.963 |
| Macro BPT | 4,677575 | 3,728028 |
| Micro BPT | 4,676889 | 3,747549 |
| Fallos de reconstruccion | 0 | 0 |

Eficiencia por idioma primario:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,971873 |
| Ingles | 4,317223 |
| Chino | 4,127524 |

Nota metodologica del autor: el macro BPT es el reciproco del coste medio de tokens por byte UTF-8 por idioma, y un BPT mas alto indica representaciones mas cortas para una cantidad fija de bytes de entrada. Estas medidas se refieren a eficiencia intrinseca de tokenizacion, no a calidad de un modelo de lenguaje posterior. Dataset empleado: Wikimedia Wikipedia.

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizador, que no ejecuta inferencia neuronal. El artefacto principal es `tokenizer.json`, pensado para cargarse con la libreria `tokenizers` en CPU.
- GPU recomendadas: no aplica. La carga y codificacion se pueden hacer en CPU y con requisitos de memoria minimos.
- GPU de consumo: no aplica; no hay pesos que resident en GPU.
- Opciones de despliegue: `tokenizers` de Hugging Face (unica via documentada por el autor, con ejemplo de `Tokenizer.from_file` y de `snapshot_download`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Consideracion de memoria si se usa para inicializar un modelo: el autor indica que se necesitan al menos 131.072 filas de embedding; el coste en VRAM dependera de la dimension de embedding elegida y no se proporciona cifra.
- Latencia y throughput: no disponibles. Solo se reporta el volumen procesado en la evaluacion (6.299.068 bytes en TRI y 43.201.608 bytes en XL40) sin tiempos de ejecucion.
- Requisito de runtime: la model card advierte de que se necesita un runtime capaz de codificar texto ordinario y de comprobar la existencia de `encode_special_tokens`, lanzando un error si no esta disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas en la informacion disponible. La model card solo establece una comparacion interna contra el "tokenizador BPE ordinario padre" sobre 9.919 documentos, con resultado de secuencias de IDs identicas en modo texto ordinario.

| Aspecto | BVV-TKN-Backbone-128K-Protocol-v1 | Tokenizador BPE padre |
|---|---|---|
| Tamano de vocabulario | 131.072 (130.816 ordinarios + 256 de protocolo) | no disponible en la informacion |
| Merges BPE | 130.560 | no disponible |
| Bloque de control | 256 posiciones con documentacion en `PROTOCOL.md` | no disponible |
| Equivalencia en texto ordinario | identica en 9.919 documentos | referencia |
| Licencia | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: el repositorio no contiene pesos neuronales, por lo que no genera texto, no razona y no ejecuta tool calling. Cualquier expectativa de "modelo" es un error de interpretacion.
- Los 256 tokens de protocolo son identificadores, no capacidades. La model card lo dice explicitamente: registrar un identificador especial no proporciona la capacidad aprendida correspondiente, por lo que los bloques de vision, audio, video, herramientas y razonamiento solo tienen sentido en un modelo entrenado con ese esquema.
- Sin plantilla de conversacion: el protocolo no anade automaticamente un template entrenado, de modo que la construccion de mensajes debe hacerse manualmente con los IDs documentados.
- Incompatibilidad con embeddings preentrenados: la model card advierte de que no debe asumirse compatibilidad con matrices de embeddings existentes; inicializar un modelo requiere al menos 131.072 filas.
- Filas de padding: si se asignan filas de padding adicionales, deben excluirse de la generacion salvo que se les asigne un significado explicito.
- Licencia no disponible: el campo de licencia no consta en la informacion proporcionada, por lo que no hay base para confirmar permisos de uso comercial. Conviene contactar con el autor antes de cualquier uso en produccion.
- Idiomas: los idiomas primarios son ruso, ingles y chino; la evaluacion XL40 amplia a 40 idiomas, pero no se enumeran en la informacion disponible los resultados por idioma fuera de los tres primarios.
- Eficiencia asimetrica entre idiomas: el ruso obtiene 5,971873 bytes por token frente a 4,127524 del chino, lo que implica un coste de tokenizacion sustancialmente mayor para chino en el mismo volumen de bytes.
- Ausencia de traccion comunitaria: el repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y no hay senales de versionado posterior ni de adopcion.
- Las metricas reportadas son intrinsecas de tokenizacion y no predicen la calidad de un modelo de lenguaje entrenado con este vocabulario.
- Advertencia adicional no recogida por el autor: la tag `arxiv:2612.48750` apunta a un articulo no verificable en la informacion disponible, por lo que no debe citarse como referencia confirmada sin comprobacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Backbone-128K-Protocol-v1
- Protocolo completo (dentro del repo): PROTOCOL.md
- Versiones legibles por maquina (dentro del repo): protocol.json y protocol.csv
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia indicada en tags (no verificada): arxiv:2612.48750
