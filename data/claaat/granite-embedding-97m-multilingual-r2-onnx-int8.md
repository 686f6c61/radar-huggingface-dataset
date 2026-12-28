# claaat/granite-embedding-97m-multilingual-r2-onnx-int8

## Resumen
`claaat/granite-embedding-97m-multilingual-r2-onnx-int8` es una versión cuantizada a int8 en formato ONNX del modelo de embeddings `ibm-granite/granite-embedding-97m-multilingual-r2` de IBM, publicada por el usuario `claaat`. Convierte cada texto en un vector de 384 dimensiones y permite ejecutar búsqueda semántica, recuperación para RAG y similitud entre frases sin GPU, directamente en CPU mediante ONNX Runtime, Sentence Transformers, FastEmbed, LangChain, LlamaIndex o transformers.js.

El modelo está orientado a reducción de tamaño en despliegues en el borde o en servidores sin acelerador: el archivo int8 ocupa aproximadamente 105 MB frente a los 390 MB del ONNX original, conservando, según la model card, el 99% de la calidad de búsqueda. El repositorio completo tiene un tamaño de 0,1 GB, lo que facilita su integración en aplicaciones clientes o contenedores pequeños.

Soporta 18 idiomas (entre ellos español, árabe, chino, hindi, japonés, ruso y swahili) y una ventana de 1.024 tokens, lo que lo convierte en una opción práctica para pipelines de recuperación multilingüe que no quieren depender de infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 97M (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | int8 (ONNX quantized); el repositorio también incluye otros artefactos ONNX (p. ej. el archivo completo de 390 MB) |
| Idiomas soportados | 18 idiomas: ar, bn, de, en, es, fa, fi, fr, hi, id, ja, ko, ru, sw, te, th, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), con `tokenizer.json`; compatible con transformers.js |
| Dimension de embedding | 384 |
| Pooling | CLS (primer token), con normalización L2 |
| Librerias soportadas | transformers.js, ONNX Runtime, Sentence Transformers (backend ONNX), FastEmbed, LangChain, LlamaIndex |

## Arquitectura y entrenamiento
El modelo es un encoder ModernBERT de 97M de parámetros, utilizado como extractor de características para sentence-similarity. Se deriva del modelo `ibm-granite/granite-embedding-97m-multilingual-r2` de IBM y se ha cuantizado a int8 para ejecución en CPU mediante ONNX Runtime, manteniendo el formato de embeddings (vectores de 384 dimensiones con pooling CLS y normalización L2).

La model card no detalla el corpus de entrenamiento, el número de tokens ni el proceso de ajuste del modelo base. La cuantización aplicada por el autor tiene como objetivo principal reducir el tamaño de 390 MB a 105 MB manteniendo, según los datos aportados, el 99% de la calidad de búsqueda original frente a otros dos archivos int8 probados que solo alcanzaban el 91%. No requiere código remoto ni prefijos especiales en el texto de entrada.

## Capacidades
- Generación de embeddings de 384 dimensiones para textos de hasta 1.024 tokens.
- Búsqueda semántica multilingüe en 18 idiomas, con soporte explícito de español, inglés, árabe, chino, hindi, japonés, ruso y swahili, entre otros.
- Recuperación de información para pipelines RAG y chatbots.
- Cálculo de similitud entre frases (sentence-similarity) y detección de paráfrasis.
- Ejecución en CPU sin GPU y sin dependencia de PyTorch (ejemplo oficial con ONNX Runtime + tokenizers + numpy).
- Compatibilidad con transformers.js para aplicaciones JavaScript/Node y navegador.
- Integración con frameworks de ecosistema: Sentence Transformers, FastEmbed, LangChain y LlamaIndex.
- No soporta tool calling, agentes, visión, audio, ni modo "thinking": es exclusivamente un encoder de embeddings.

## Casos de uso
- Recuperación en RAG sobre bases documentales multilingües: indexación de documentos en varios idiomas y recuperación de fragmentos relevantes mediante similitud coseno, sin necesidad de GPU.
- Búsqueda semántica en aplicaciones de escritorio o en el navegador: gracias a los 105 MB del archivo int8 y al soporte de transformers.js, se puede desplegar búsqueda semántica local sin llamadas a servidores.
- Clasificación de tickets o correos por significación: generación de embeddings para agrupar y etiquetar automáticamente solicitudes de clientes en distintos idiomas en un servicio backend de bajo coste.
- Deduplicación y clustering de contenidos: cálculo de similitud entre artículos, noticias o descripciones de producto para detectar duplicados o agrupar temáticamente.
- Sistemas de preguntas y respuestas sobre corpus fijos: combinar este modelo con un LLM pequeño en CPU para pipelines de QA donde la fase de recuperación ocupa la mayor parte del cómputo.
- Filtros previos en motores de búsqueda empresarial: generación de embeddings de consultas y documentos para reordenar resultados (re-ranking ligero) en entornos sin acelerador.
- Chatbots de atención al cliente multilingües: recuperación de las respuestas más relevantes de una base de conocimiento en el idioma del usuario antes de pasarlas a un generador.

## Benchmarks y rendimiento
La model card no publica resultados numéricos de benchmarks estándar (MMLU, MTEB, etc.). El único dato cuantitativo aportado por el autor es que la versión int8 conserva aproximadamente el 99% de la calidad de búsqueda del modelo original, frente al 91% de otros dos archivos int8 probados.

| Metrica | Resultado |
|---|---|
| Retencion de calidad frente al ONNX completo | ~99% (segun el autor) |
| Tamano del archivo int8 | 105 MB |
| Tamano del ONNX original | 390 MB |
| Ejemplo de similitud coseno (Beijing vs. "capital of China") | 0,971 |
| Ejemplo de similitud coseno (Berlin vs. "capital of China") | 0,780 |
| Ejemplo de similitud coseno (Pandas vs. "capital of China") | 0,737 |

"No se han publicado resultados de benchmarks en la informacion disponible." Para comparativas con MTEB u otros, habría que consultar la model card del modelo base de IBM.

## Requisitos de hardware
- VRAM: no requiere GPU; el modelo está pensado para ejecución en CPU.
- RAM: el archivo int8 ocupa 105 MB, por lo que cabe holgadamente en cualquier máquina; el ejemplo de ONNX Runtime puede ejecutarse con unos pocos cientos de MB de RAM.
- GPU: no es necesaria; si se ejecuta con GPU habría que usar el backend ONNX con CUDA, pero no está documentado en la model card.
- Cabe en cualquier portátil o incluso en entornos embebidos y navegador (transformers.js).
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), Sentence Transformers con `backend="onnx"`, FastEmbed, LangChain, LlamaIndex y transformers.js.
- Latencia y throughput: no disponibles en la model card; el autor no publica mediciones.
- Nota de la model card: con Sentence Transformers se recomienda la versión 5 (`>=5.7,<6`) porque la versión 6 no se instala junto con su parte ONNX (a diciembre de 2026); si se usa la versión 6, hay que emplear FastEmbed o el ejemplo con ONNX Runtime directamente.
- Ajustes del ejemplo oficial: `tokenizer.enable_truncation(1024)`, `pad_id=179935`, `pad_token="<|endoftext|>"`, pooling sobre el primer token y normalización L2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| claaat/granite-embedding-97m-multilingual-r2-onnx-int8 | 97M (int8, 105 MB) | 1.024 tokens | 384 | Apache 2.0 | Hugging Face (transformers.js, ONNX) |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97M | 1.024 tokens | 384 | Apache 2.0 | Hugging Face (modelo base original) |
| Otros dos archivos int8 probados por el autor (sin identificar) | no disponible | no disponible | no disponible | no disponible | El autor indica que retienen el 91% frente al 99% de esta versión |

La model card no aporta comparativas frente a otros modelos de embeddings (p. ej. familia E5, BGE o multilingual MiniLM); no hay datos disponibles para hacer una comparación más amplia.

## Limitaciones y advertencias
- No es un modelo generativo: solo produce embeddings; no puede responder preguntas ni redactar texto.
- Ventana limitada a 1.024 tokens; los documentos más largos deben trocearse antes de calcular embeddings.
- La cuantización int8 introduce una pequeña pérdida de calidad (según el autor, retiene un 99% aproximado del original).
- Riesgo de alucinación: no aplica directamente, pero los resultados de recuperación dependen de la calidad de los vectores y de la normalización CLS; un pooling distinto (mean, etc.) daría resultados incorrectos.
- Idiomas soportados declarados: 18; para idiomas no cubiertos (p. ej. lenguas minoritarias o de bajos recursos) el rendimiento no está documentado.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones relevantes indicadas por el autor.
- Procedencia de la cuantización: el autor es `claaat`, no IBM; conviene validar la calidad en el dominio de producción antes de sustituir al modelo original.
- Dependencias de la cuantización ONNX: requiere ONNX Runtime y, en el caso de Sentence Transformers, versiones específicas (>=5.7,<6 con transformers<4.58 a diciembre de 2026).
- La compañía distribuidora incluye un aviso sobre telemetría en ONNX Runtime (variable `ORT_DISABLE_TELEMETRY=1`), relevante en entornos con requisitos de privacidad.

## Enlaces
- Hugging Face: https://huggingface.co/claaat/granite-embedding-97m-multilingual-r2-onnx-int8
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
