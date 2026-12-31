# Bochkov/BVV-TKN-Union-BPE-Protocol-v1

## Resumen
BVV-TKN-Union-BPE-Protocol-v1 es un tokenizer multilingue de nivel de byte (ByteLevel BPE) desarrollado por el autor Bochkov, publicado en Hugging Face bajo la etiqueta `tokenizers`. No es un modelo de lenguaje: el repositorio no contiene pesos neuronales preentrenados, sino un vocabulario de 582.072 identificadores y un protocolo experimental de 256 posiciones de tokens de control denominado BVV Protocol v1.

El componente diferencial es su escala: 581.816 identificadores ordinarios generados mediante 581.560 fusiones BPE binarias sobre un alfabeto inicial de 256 bytes, mas 256 posiciones reservadas para tokens especiales (88 con funcion nombrada y 168 reservadas para uso futuro). El protocolo define categorias fijas para control de secuencia, roles de conversacion, razonamiento, herramientas, salida estructurada, codigo, relleno intermedio (FIM) y marcadores de vision, audio, video y documentos.

Es relevante como referencia de ingenieria para quien disene vocabularios de gran tamano con interfaz de control fija, y como objeto de estudio academico (el repo referencia el preprint arXiv:2612.48750). Su utilidad practica inmediata es limitada: no hay modelo entrenado asociado y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer ByteLevel BPE (sin pesos neuronales) |
| Parametros totales | No aplica (no contiene pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Multilingue; evaluado en ruso, ingles y chino (conjunto TRI) y 40 idiomas (conjunto XL40) |
| Licencia | No disponible |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`); ficheros auxiliares `protocol.json` y `protocol.csv` |

Datos adicionales del vocabulario:

| Propiedad | Valor |
|---|---|
| Vocabulario ordinario | 581.816 |
| Posiciones de protocolo | 256 |
| Posiciones funcionales nombradas | 88 |
| Posiciones reservadas | 168 |
| Vocabulario total | 582.072 |
| Fusiones BPE binarias | 581.560 |
| Alfabeto inicial de bytes | 256 |
| Normalizacion | Identidad |
| Entrenamiento adicional por frecuencia | Ninguno |
| Modo de protocolo | Tokens especiales registrados en Hugging Face |

## Arquitectura y entrenamiento
El tokenizer emplea ByteLevel BPE con normalizacion identidad, lo que garantiza reconstruccion exacta de la secuencia de bytes UTF-8 de entrada. El vocabulario ordinario ocupa los identificadores 0 a 581.815 y el bloque especial los identificadores 581.816 a 582.071. El protocolo se organiza por rangos de desplazamiento: 0-15 control de secuencia, 16-31 conversacion y roles, 32-47 razonamiento y canales, 48-79 herramientas y salida estructurada, 80-95 codigo y fill-in-the-middle, 96-127 marcadores de vision, 128-143 de audio, 144-159 de video, 160-191 documentos y anotaciones, y 192-255 reserva futura. Tokens clave: BOS (581.816), EOS (581.817), PAD (581.818), fin de mensaje (581.833) y fin de turno (581.840).

Segun la model card, el vocabulario se genera mediante sintesis sin corpus ("corpus-free synthesis"), sin entrenamiento adicional basado en frecuencia, lo que explica que no haya dependencia de un dataset concreto para la construccion del vocabulario. No hay informacion sobre datos de entrenamiento supervisado, RLHF, DPO ni sobre innovaciones de decodificacion, porque el artefacto no incluye un modelo de lenguaje. La verificacion de ingenieria declarada reporta estado PASS en perfil completo, con 27 grupos de comprobacion superados y las 256 posiciones de protocolo verificadas.

## Capacidades
- Tokenizacion multilingue a nivel de byte con reconstruccion exacta garantizada (0 fallos de reconstruccion en las evaluaciones declaradas).
- Interfaz fija de tokens de control para construir secuencias estructuradas: BOS, EOS, PAD, inicio y fin de mensaje, fin de turno.
- Espacios reservados para roles de conversacion (usuario, asistente y otros) y para canales de razonamiento.
- Espacios reservados para llamada a herramientas y salida estructurada.
- Espacios reservados para codigo y relleno intermedio (fill-in-the-middle).
- Espacios reservados para marcadores de vision, audio, video, documentos y anotaciones.
- Equivalencia verificada con el tokenizer BPE ordinario padre: los 9.919 documentos evaluados producen secuencias de identificadores identicas en modo texto ordinario.
- No incluye capacidades aprendidas: la propia model card advierte que registrar un identificador especial no aporta la capacidad del modelo correspondiente.

## Casos de uso
- Diseno de vocabularios para modelos nuevos: sirve como referencia para inicializar matrices de embeddings de al menos 582.072 filas (o 582.656 si se alinea a 1.024), evitando el error de dimensionar solo por el vocabulario ordinario.
- Investigacion sobre interfaces de control estandarizadas: permite estudiar protocolos fijos de tokens especiales para conversacion, razonamiento, herramientas y multimodalidad sin depender de un modelo concreto.
- Evaluacion comparativa de eficiencia de tokenizacion: sus metricas de bytes por token (BPT) sobre Wikipedia permiten comparar vocabularios de gran tamano frente a alternativas de menor cardinalidad.
- Validacion de pipelines de tokenizacion sin perdida: la garantia de reconstruccion byte a byte con normalizacion identidad lo hace adecuado para pruebas de regresion en infraestructura de tokenizacion.
- Prototipado de formatos de mensaje estructurado: la separacion explicita entre contenido de usuario y identificadores de control permite experimentar con plantillas de conversacion en entornos de investigacion.
- Docencia sobre tokenizacion BPE: el repositorio incluye ejemplos de carga con `huggingface_hub` y `tokenizers`, con codigo de verificacion de ida y vuelta, util para materiales educativos.
- Experimentacion con relleno intermedio en edicion de codigo: los rangos 80-95 proporcionan una convencion de identificadores para tareas FIM, siempre que el modelo que los use se entrene con ellos.

## Benchmarks y rendimiento
La model card reporta evaluaciones intrinsecas del tokenizer sobre los corpus de prueba congelados de Wikipedia de noviembre de 2023, sin inyectar marcadores de protocolo en los documentos ordinarios:

| Metrica | TRI | XL40 |
|---|---:|---:|
| Idiomas | 3 | 40 |
| Documentos | 1.437 | 8.482 |
| Bytes UTF-8 | 6.299.068 | 43.201.608 |
| Tokens | 1.198.401 | 8.377.460 |
| Macro BPT | 5,256903 | 5,119115 |
| Micro BPT | 5,256227 | 5,156886 |
| Fallos de reconstruccion | 0 | 0 |

Bytes por token en los idiomas principales:

| Idioma | Bytes por token |
|---|---:|
| Ruso | 6,615737 |
| Ingles | 4,818706 |
| Chino | 4,717007 |

Macro BPT es el reciproco del coste medio de tokens por byte UTF-8 por idioma; un BPT mayor indica representaciones mas cortas para una cantidad fija de bytes de entrada. Se declara equivalencia total con el tokenizer BPE ordinario padre en los 9.919 documentos evaluados, comparando secuencias completas de identificadores y no solo longitudes. No hay resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) porque el repositorio no contiene un modelo entrenado. Las mediciones presentadas miden eficiencia intrinseca de tokenizacion, no calidad posterior del modelo.

## Requisitos de hardware
- No requiere GPU: es un tokenizer ByteLevel ejecutable en CPU mediante la libreria `tokenizers`. El tamano del repositorio se declara como 0,0 GB en el campo de metadatos, aunque el `tokenizer.json` con 581.560 fusiones ocupa espacio real en disco; el dato exacto no esta disponible.
- VRAM estimada para inferencia: no aplica (el artefacto no contiene pesos neuronales). Si se inicializa un modelo con este vocabulario, la matriz de embeddings requiere al menos 582.072 filas; la model card propone una variante alineada a 1.024 con 582.656 filas. El consumo real depende de la dimension oculta del modelo escogido, no disponible en la informacion proporcionada.
- GPU recomendadas: no aplica al tokenizer. Para la carga offline de `tokenizer.json` basta memoria RAM convencional; el uso de pico con vocabularios de ~582k entradas y 581.560 fusiones es moderado pero requiere varias centenas de megabytes, cantidad exacta no disponible.
- Cabe en consumer GPU: si, en cualquier GPU o incluso sin GPU, dado que no hay inferencia de modelo.
- Opciones de despliegue: la libreria `tokenizers` de Hugging Face (unica via documentada en la model card), a traves de `Tokenizer.from_file` o `Tokenizer.from_pretrained`; el autor incluye una ruta compatible con versiones que exponen `compile()`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tiempos de codificacion o decodificacion, solo metricas de longitud de secuencia (BPT).

## Comparativa con modelos similares
La informacion proporcionada no incluye comparativas frente a otros tokenizers. Dado que el artefacto es un tokenizer de vocabulario muy grande y no un modelo de lenguaje, no se pueden establecer comparaciones de rendimiento de modelos comparables.

| Aspecto | BVV-TKN-Union-BPE-Protocol-v1 | Alternativas comparables |
|---|---|---|
| Tipo de artefacto | Tokenizer ByteLevel BPE con protocolo | No disponible en la informacion |
| Vocabulario total | 582.072 | No disponible |
| Posiciones de protocolo | 256 (88 nombradas, 168 reservadas) | No disponible |
| Licencia | No disponible | No disponible |
| Datos de benchmark frente a terceros | No disponibles | No disponible |

## Limitaciones y advertencias
- No incluye pesos de modelo: no puede generar texto ni ejecutar tareas de razonamiento por si mismo. La model card lo indica de forma explicita.
- La licencia no aparece declarada en los metadatos ni en la model card; no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Los tokens de protocolo (roles, herramientas, vision, audio, video, documentos) son identificadores reservados sin capacidad aprendida asociada; un modelo entrenado con ellos debe aprender esas competencias.
- Los rangos 192-255 estan reservados para uso futuro sin semantica definida; cualquier uso ad hoc carece de especificacion.
- No existe una plantilla de conversacion entrenada; el protocolo no anade automaticamente un formato de dialogo y el usuario debe construir las secuencias manualmente.
- No es compatible con matrices de embeddings preentrenadas existentes: inicializar un modelo con este vocabulario exige dimensionar la matriz al menos a 582.072 filas.
- La variante alineada a 1.024 con 582.656 filas introduce filas de relleno que, segun el autor, deben excluirse de la generacion salvo que se les asigne significado.
- Riesgo de alucinacion: no aplica a un tokenizer; si aplica a cualquier modelo que se entrene con el.
- Idiomas: la evaluacion cubre ruso, ingles y chino (TRI) y 40 idiomas (XL40); el comportamiento en otros idiomas no esta documentado.
- Las metricas de BPT son intrinsecas al tokenizer y no predicen la calidad posterior de un modelo de lenguaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Uso previsto declarado: investigacion y fines educativos segun las etiquetas del repositorio.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-Union-BPE-Protocol-v1
- Preprint referenciado en las etiquetas: arXiv:2612.48750
- Documentacion del protocolo: `PROTOCOL.md` en el propio repositorio (URL absoluta no disponible)
- Versiones legibles por maquina: `protocol.json` y `protocol.csv` en el repositorio (URL absoluta no disponible)
- Dataset de evaluacion: https://huggingface.co/datasets/wikimedia/wikipedia
