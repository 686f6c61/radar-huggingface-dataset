# Bochkov/BVV-TKN-Tri-64K-Protocol-v1

## Resumen

BVV-TKN-Tri-64K-Protocol-v1 es un tokenizador multilingue de tipo ByteLevel BPE publicado por el usuario Bochkov en Hugging Face, que ademas incorpora una interfaz experimental de 256 posiciones de tokens de control fijos denominada BVV Protocol v1. El repositorio contiene unicamente el tokenizador (fichero `tokenizer.json`, `protocol.json` y `protocol.csv`) y no incluye pesos neuronales preentrenados, por lo que no es un modelo de lenguaje sino un componente de infraestructura de tokenizacion.

El tokenizador cubre tres idiomas principales (ruso, ingles y chino) con un vocabulario total de 65.536 identificadores: 65.280 identificadores ordinarios generados mediante BPE de nivel de byte y 256 posiciones reservadas para tokens de control especiales (88 con proposito funcional definido y 168 reservadas para uso futuro). La particularidad tecnica es que el protocolo define marcas para control de secuencia, turnos de conversacion, canales de razonamiento, llamadas a herramientas, generacion de codigo, y placeholders de vision, audio, video y documentos.

Es relevante ahora porque propone una interfaz de control-token estandarizada y explicita, independiente de cualquier modelo preentrenado, que los desarrolladores pueden reutilizar al entrenar modelos desde cero o al construir pipelines de datos. El autor declara que la sintesis del vocabulario es "corpus-free" (sin entrenamiento adicional sobre frecuencias) y que la evaluacion se ha hecho sobre corpus Wikipedia congelados, midiendo solo eficiencia intrinseca de tokenizacion, no calidad de modelos posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (no es un modelo neuronal) |
| Parametros totales | No aplica (sin pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ruso (ru), ingles (en), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | `tokenizer.json` (formato Hugging Face `tokenizers`), `protocol.json`, `protocol.csv` |

Propiedades adicionales del vocabulario y del protocolo:

| Propiedad | Valor |
|---|---|
| Familia | BVV-TKN Tri |
| Vocabulario ordinario | 65.280 (IDs 0-65.279) |
| Posiciones de protocolo | 256 (IDs 65.280-65.535) |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 65.536 |
| Merges BPE binarios | 65.024 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | Identidad |
| Modo de protocolo | Tokens especiales registrados en Hugging Face |
| Entrenamiento adicional por frecuencia | Ninguno |
| Pesos neuronales preentrenados | No incluidos |

Tokens de control de ejemplo documentados:

| Token de control | ID |
|---|---|
| BOS | 65.280 |
| EOS | 65.281 |
| PAD | 65.282 |
| Message end | 65.297 |
| Turn end | 65.304 |

Categorias del espacio de protocolo (offsets sobre el bloque especial):

| Rango de offset | Proposito |
|---|---|
| 0-15 | Control de secuencia |
| 16-31 | Conversacion y roles |
| 32-47 | Razonamiento y canales |
| 48-79 | Herramientas y salida estructurada |
| 80-95 | Codigo y fill-in-the-middle |
| 96-127 | Placeholders de vision |
| 128-143 | Placeholders de audio |
| 144-159 | Placeholders de video |
| 160-191 | Documentos y anotaciones |
| 192-255 | Reserva futura |

## Arquitectura y entrenamiento

Se trata de un tokenizador ByteLevel BPE con normalizacion identidad y un alfabeto inicial de 256 bytes, sobre el que se aplican 65.024 merges binarios para producir un vocabulario ordinario de 65.280 identificadores. A ese bloque se le anade un bloque contiguo de 256 posiciones especiales (65.280-65.535), de las cuales 88 tienen semantica funcional documentada y 168 quedan reservadas para extensiones futuras del protocolo.

La sintesis del vocabulario se describe como "corpus-free", es decir, sin entrenamiento adicional basado en frecuencias de un corpus especifico, y el autor indica que la evaluacion se realizo sobre corpus de prueba de Wikipedia de noviembre de 2023 sin inyectar marcadores de protocolo en los documentos ordinarios. No se describe en la informacion disponible ningun proceso de RLHF, DPO ni ajuste por instrucciones, coherente con el hecho de que no se distribuyen pesos neuronales. El autor verifica que, en modo texto ordinario, el tokenizador produce secuencias de IDs identicas al tokenizador BPE padre original en todos los documentos evaluados (9.919 documentos), comprobando no solo la longitud sino la secuencia completa de identificadores.

## Capacidades

- Tokenizacion byte-level BPE determinista con round-trip exacto (`decode(encode(texto)) == texto`) en el ejemplo de la model card.
- Soporte multilingue para ruso, ingles y chino en el mismo vocabulario.
- Interfaz fija de 256 tokens de control con categorias predefinidas: control de secuencia, roles de conversacion, canales de razonamiento, herramientas y salida estructurada, codigo/FIM, y placeholders multimodales (vision, audio, video, documentos).
- Registro explicito de tokens especiales (BOS, EOS, PAD, message_start, message_end, turn_end y otros) con IDs estables y documentados en `protocol.json` y `protocol.csv`.
- Capacidad de construir mensajes estructurados separando el contenido ordinario del usuario de los identificadores de control asignados explicitamente.
- No incluye capacidades aprendidas de generacion, razonamiento, tool calling efectivo ni multimodalidad: la model card advierte que registrar un token especial no confiere la capacidad correspondiente al modelo.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero con soporte de protocolo: el tokenizador fija un vocabulario total de 65.536 filas de embedding, por lo que un modelo nuevo debe inicializarse con al menos 65.536 filas (y alinearse opcionalmente a 1.024). Es adecuado porque evita redefinir IDs de control ad hoc en cada proyecto.
- Construccion de datasets multilingues ru/en/zh: con un vocabulario compartido de 65.280 tokens ordinarios y eficiencia medida de 5,46 bytes/token en ruso, 4,00 en ingles y 3,74 en chino, sirve para pipelines de preprocesado que necesitan un tokenizador unico para los tres idiomas.
- Serializacion de conversaciones multi-turno en datos de entrenamiento: los tokens `message_start`, `user`, `assistant`, `message_end` y `turn_end` permiten marcar turnos de forma explicita, util para generar datasets SFT con estructura consistente entre proyectos.
- Marcado de bloques de razonamiento o canales: la categoria "Reasoning and channels" (offsets 32-47) permite delimitar secciones de pensamiento en corpus de entrenamiento, aunque el autor no define plantillas conversacionales entrenadas.
- Preparacion de datos para modelos con tool calling: los offsets 48-79 reservan posiciones para llamadas a herramientas y salida estructurada, lo que facilita construir datasets con marcadores estables para evaluar modelos que implementen function calling.
- Tokenizacion para modelos de codigo con fill-in-the-middle: los offsets 80-95 cubren FIM, lo que permite entrenar o evaluar modelos de completado de codigo con marcadores consistentes.
- Reserva de espacios para modelos multimodales en entrenamiento: los placeholders de vision (96-127), audio (128-143) y video (144-159) permiten planificar la interfaz de tokens multimodales antes de entrenar el modelo.
- Investigacion academica sobre diseno de vocabularios y protocolos de control: el autor publica metricas de BPT y verificacion de equivalencia con el tokenizador padre, util como referencia reproducible en articulos sobre tokenizacion.

## Benchmarks y rendimiento

Evaluacion intrinseca de tokenizacion sobre corpus de prueba de Wikipedia congelados de noviembre de 2023:

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.470.880 | 13.262.858 |
| Macro BPT | 4,283188 | 3,239493 |
| Micro BPT | 4,282517 | 3,257338 |
| Fallos de reconstruccion | 0 | 0 |

Eficiencia por idioma principal:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 5,458878 |
| Ingles | 4,002339 |
| Chino | 3,740120 |

Verificacion de ingenieria:

| Propiedad | Resultado |
|---|---|
| Estado de cualificacion | PASS |
| Perfil de cualificacion | full |
| Grupos de checks superados | 27 |
| Posiciones de protocolo verificadas | 256 |
| Alfabeto de bytes ordinario | 256 |

No se han publicado resultados de benchmarks de calidad de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, porque el repositorio no contiene pesos neuronales. Las metricas BPT (bytes per token) miden unicamente eficiencia intrinseca de tokenizacion, no calidad de generacion.

## Requisitos de hardware

- VRAM para inferencia: no aplica en sentido estricto, ya que el repositorio solo distribuye un tokenizador, no un modelo neuronal. Su carga en memoria es del orden de megabytes (fichero `tokenizer.json` con 65.024 merges y 65.536 entradas de vocabulario).
- GPU recomendadas: ninguna; la tokenizacion se ejecuta en CPU con la libreria `tokenizers` de Hugging Face.
- Cabe en cualquier entorno consumer: si, incluso en CPUs modestas y en el propio navegador via implementaciones portadas de BPE.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (cargando `tokenizer.json` con `Tokenizer.from_file`), o cualquier runtime compatible con el formato JSON de Hugging Face Tokenizers. No aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos.
- Latencia y throughput: no disponibles de forma explicita; para un vocabulario de 65.536 entradas los tiempos tipicos de tokenizacion son del orden de microsegundos a milisegundos por documento en CPU, si bien no se han publicado mediciones concretas.
- Si se usa como base para entrenar un modelo: la matriz de embedding debe tener al menos 65.536 filas (opcionalmente 65.536 con alineacion a 1.024), lo que para un modelo de tamaño habitual implica sumar tantos parametros de embedding como `65536 * d_model`.

## Comparativa con modelos similares

| Modelo | Tipo | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---:|---|---|---|
| BVV-TKN-Tri-64K-Protocol-v1 | Tokenizador BPE + protocolo de control | 65.536 (65.280 + 256) | ru, en, zh | no disponible | Interfaz de control experimental; sin pesos |
| BVV-TKN XL40 (mencionado en la model card) | Tokenizador BPE (variante del mismo autor) | no disponible | 40 idiomas | no disponible | Macro BPT 3,239493 frente a 4,283188 del Tri |
| Tokenizadores BPE de modelos tipo Llama o Qwen | Tokenizador BPE integrado en LLM | tipicamente 32K-152K | multilingue | dependiente del modelo | Requieren descarga del modelo o del tokenizador completo |
| tiktoken / cl100k base de OpenAI | Tokenizador BPE | ~100K | multilingue | licencia MIT (para el codigo) | Sin protocolo de tokens de control documentado |

La comparativa de rendimiento solo puede realizarse en terminos de eficiencia de tokenizacion, dado que el repositorio no contiene un modelo neuronal con el que comparar calidad de generacion. En ese plano, el propio autor reporta la variante XL40 de su familia como mas eficiente en BPT (3,239493 frente a 4,283188), a costa de cubrir 40 idiomas y 8.482 documentos en lugar de 3 idiomas y 1.437 documentos.

## Limitaciones y advertencias

- No incluye pesos neuronales: no es un modelo de lenguaje y no puede generar texto, razonar, ejecutar tool calling ni procesar vision/audio/video. La model card advierte explicitamente que registrar un token especial no confiere la capacidad correspondiente.
- Compatibilidad de embeddings: no es seguro asumir compatibilidad con matrices de embedding de modelos preentrenados existentes; debe inicializarse un modelo nuevo con al menos 65.536 filas.
- Riesgo de alucinacion: no aplica directamente, aunque el protocolo no penaliza el uso incorrecto de marcadores; el desarrollador debe validar que los tokens de control no se filtren en texto de usuario.
- Cobertura idiomatica limitada: solo ruso, ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Rendimiento comparativamente inferior al de la variante XL40 del mismo autor en BPT.
- Licencia no disponible: antes de usar el tokenizador en produccion o en modelos comerciales conviene verificar los terminos explicitos con el autor.
- Sin plantilla conversacional entrenada: el protocolo define los IDs pero no una plantilla de dialogo validada; cualquier esquema debe definirla el usuario.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se etiqueta como "research" y "educational"; no hay evidencia de uso en produccion.
- Referencia preprint: los tags incluyen `arxiv:2612.48750`, pero no se dispone de mas detalles del articulo en la informacion proporcionada.
- El propio autor recomienda no usar la longitud del vocabulario ordinario (65.280) al inicializar un modelo con soporte de protocolo; hay que usar 65.536.

## Enlaces

- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Tri-64K-Protocol-v1
- Fichero `PROTOCOL.md`: referenciado en el repositorio, ruta relativa (no se ha proporcionado URL completa).
- Ficheros `protocol.json` y `protocol.csv`: presentes en el repositorio, ruta relativa.
- Dataset de evaluacion (Wikimedia Wikipedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Referencia preprint: arxiv:2612.48750 (identificador listado en los tags; no se ha proporcionado URL directa).
