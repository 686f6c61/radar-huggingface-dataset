# iris-hq/iris-names

## Resumen

Iris-names es un paquete de dos modelos ONNX orientados a la extraccion de entidades nombradas (NER) en local y sin GPU. El repositorio lo publica iris-hq, desarrollador de la aplicacion de gestion de conocimiento personal Iris, y combina dos modelos ya existentes: GLiNER 2.5 base v1 de Fastino AI (deteccion zero-shot de spans para etiquetas arbitrarias) y DeBERTa-v3-base-mnli-fever-anli de Moritz Laurer (clasificacion NLI para verificar si una entidad hallada tiene sentido en el contexto de la frase).

No hay entrenamiento ni ajuste fino propio: el valor del repositorio esta en el empaquetado, la exportacion a ONNX, los ajustes de tokenizer para compatibilidad con swift-transformers y un script de reconstruccion. El resultado es un pipeline de dos etapas que corre en CPU con unos 969 MiB de pesos y permite buscar nombres de personas, lugares u otras etiquetas definidas por el usuario sin enviar texto a servidores externos.

Es relevante para desarrolladores que necesitan NER zero-shot en dispositivos con recursos limitados (portatiles, moviles, aplicaciones de escritorio) y quieren una alternativa reproducible y ligera a los grandes LLM para tareas de extraccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos transformer: GLiNER 2.5 (encoder + boundary head) y DeBERTa-v3-base (NLI) |
| Parametros totales | no disponible (repo de 969 MiB en ONNX; DeBERTa-v3-base ~184 M en FP32, GLiNER 2.5 base no especificado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (el texto largo se procesa en ventanas no solapadas) |
| Tipos de cuantizacion | GLiNER en FP32; DeBERTa-v3 en Q4F16 (cuantizacion de Xenova, no del autor) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 y MIT combinadas (apache-2.0-and-mit) |
| Formato de pesos | ONNX (opset 18 para GLiNER; opset 12 con com.microsoft MatMulNBits para DeBERTa) |

## Arquitectura y entrenamiento

El pipeline encadena dos modelos. Primero, GLiNER 2.5 base v1 procesa el texto en minusculas dividido en palabras con posiciones, construye una secuencia de prompt con las etiquetas elegidas y las palabras (formato `( [P] entities ( [E] label ... ) ) [SEP_TEXT] words...`), y produce un vector de 768 dimensiones por token. El boundary head evalua hasta 192 candidatos de span por etiqueta y una puntuacion de ausencia; se descartan etiquetas con puntuacion de ausencia superior a 0,5 y spans por debajo del umbral, y se selecciona el mejor conjunto de spans no solapados por etiqueta. Segundo, opcionalmente, DeBERTa-v3-base-mnli-fever-anli puntua si una frase (premisa) apoya una afirmacion sobre la entidad (hipotesis), devolviendo logits de entailment, neutral y contradiction.

No hay innovaciones propias del autor en arquitectura ni entrenamiento: el trabajo es de exportacion, empaquetado y edicion de tokenizer (tokenizer_class XLMRobertaTokenizer, tokens anadidos al vocabulario Unigram para swift-transformers 1.4.0, sin cambiar IDs). El repositorio incluye un script de reconstruccion y un ejemplo de referencia en Python.

## Capacidades

- Extraccion de entidades nombradas zero-shot: el usuario define las etiquetas (por ejemplo `person`, `city`, `location`) sin reentrenar.
- Deteccion de spans de texto con puntuacion por entidad y control de umbral.
- Verificacion NLI opcional: comprueba si una frase respalda una afirmacion sobre la entidad extraida.
- Ejecucion en CPU con ONNX Runtime, sin GPU ni red una vez descargados los ficheros.
- Procesamiento de texto largo por ventanas de hasta 512 tokens.
- Soporte de etiquetas solapadas entre si (distintas etiquetas pueden compartir tokens).
- No incluye generacion de texto, razonamiento general, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Extraccion de nombres en una aplicacion de notas personales: el modelo detecta personas, lugares y organizaciones en cada linea del usuario sin enviar contenido a la nube, gracias a que todo corre en CPU con ~1 GB de disco.
- Indexado y busqueda en un gestor documental local: procesar ficheros de texto por ventanas de 512 tokens y almacenar spans con sus etiquetas para construir un indice de entidades consultable.
- Anonimizacion previa a un LLM remoto: detectar nombres de personas y lugares con GLiNER y sustituirlos por marcadores antes de enviar el texto a un servicio externo, usando la verificacion NLI para reducir falsos positivos.
- Procesamiento de correos y transcripciones en aplicaciones de escritorio: extraer remitentes, ubicaciones y organizaciones de forma incremental, sin dependencias de GPU, en equipos portatiles.
- Enriquecimiento de bases de datos CRM o de contactos: pasar descripciones libres por el pipeline para poblar campos estructurados (`person`, `organization`, `location`) con umbral configurable.
- Filtrado de contenido en pipelines de datos: etiquetar menciones de entidades sensibles en corpus de texto antes de entrenar o publicar, con la etapa NLI como control de calidad.
- Prototipado rapido de tareas NER en entornos sin GPU: usar el ejemplo incluido como referencia para integrar ONNX Runtime en una aplicacion Swift o Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta mediciones de tiempo y memoria en un Apple M4 Pro (64 GB, macOS 27.0.1, Python 3.13.11, 4 hilos, incluyendo arranque):

| Ejecucion | Tiempo | Memoria residente pico |
|---|---:|---:|
| Una frase, solo GLiNER | 0,9 s | 837 MB |
| Una frase, con `--check` | 1,2 s | 834 MB |
| 60 lineas, 480 palabras, con `--check` (180 nombres detectados) | 10 s (dato truncado en la model card) | no disponible |

## Requisitos de hardware

- Disco: 1.015.584.754 bytes (969 MiB) de ficheros de modelo; ~1 GB libre para la descarga.
- VRAM: no aplica; el autor indica explicitamente que solo se uso y probo CPU.
- GPU: no probada; al ser ONNX Runtime puede ejecutarse en GPU con el proveedor adecuado, pero no hay datos del autor.
- CPU de referencia: Apple M4 Pro con 64 GB; 0,9 s por frase con GLiNER y 1,2 s con la verificacion NLI.
- Memoria RAM pico: ~837 MB en las mediciones del autor.
- Despliegue: ONNX Runtime (version 1.23.2 en el ejemplo), tokenizers 0.22.2, huggingface_hub >= 1.0, numpy >= 2.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Nota de compatibilidad: `transformers.AutoTokenizer` (4.57.6) falla en `gliner25/`; hay que cargar el tokenizer con `tokenizers.Tokenizer.from_file`.
- El modelo DeBERTa usa `com.microsoft` `MatMulNBits`, por lo que requiere ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-names | no disponible (969 MiB ONNX) | 512 tokens | NER zero-shot + NLI | Apache-2.0 y MIT | Hugging Face, ONNX |
| fastino/gliner2.5-base-v1 | no disponible | no disponible | NER zero-shot | Apache-2.0 | Hugging Face |
| MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli | ~184 M | 512 tokens | NLI | MIT | Hugging Face |
| Xenova/DeBERTa-v3-base-mnli-fever-anli | ~184 M (Q4F16) | 512 tokens | NLI | MIT | Hugging Face, ONNX |

Iris-names no aporta un modelo nuevo: es la combinacion empaquetada de los dos ultimos. Frente a usar GLiNER 2.5 directamente, anade la verificacion NLI y los ficheros ONNX listos para CPU; frente a DeBERTa-v3-base-mnli-fever-anli aislado, anade la etapa de extraccion de spans.

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: en`; el rendimiento en castellano no esta documentado.
- Ventana de 512 tokens por ventana; las lineas largas se procesan en ventanas no solapadas, lo que puede partir entidades en los bordes.
- El ejemplo incluido no es el pipeline real de Iris: la aplicacion anade filtrado propio y los resultados pueden diferir.
- La cuantizacion Q4F16 de DeBERTa es de Xenova, no del autor; el autor no realizo cuantizacion propia.
- Riesgo de falsos positivos y negativos en NER zero-shot; el umbral de spans y la puntuacion de ausencia (0,5) son parametros ajustables pero no hay evaluacion publicada.
- No hay datos de sesgo, alucinacion ni evaluacion multilingue en la informacion disponible.
- Licencia combinada Apache-2.0 y MIT: hay que revisar `LICENSES.md` para obligaciones de atribucion de ambos modelos base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente sin validacion de la comunidad.
- El modelo DeBERTa depende de `com.microsoft` `MatMulNBits`, por lo que no es portable a runtimes ONNX que no implementen esa extension.
- La medicion de 10 s para 60 lineas aparece truncada en la model card; no se dispone del dato completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iris-hq/iris-names
- Licencias: https://huggingface.co/iris-hq/iris-names/blob/main/LICENSES.md
- Modelo base GLiNER 2.5: https://huggingface.co/fastino/gliner2.5-base-v1
- Modelo base DeBERTa-v3 NLI: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli
- Conversion ONNX de Xenova: https://huggingface.co/Xenova/DeBERTa-v3-base-mnli-fever-anli
- Organizacion iris-hq: https://huggingface.co/iris-hq
- swift-transformers: https://github.com/huggingface/swift-transformers
- uv: https://docs.astral.sh/uv/
- Paper referenciado en tags (arXiv:2507.18546): https://arxiv.org/abs/2507.18546
