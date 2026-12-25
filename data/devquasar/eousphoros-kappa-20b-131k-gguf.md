# DevQuasar/eousphoros.kappa-20b-131k-GGUF

## Resumen

`DevQuasar/eousphoros.kappa-20b-131k-GGUF` es una version cuantizada en formato GGUF del modelo base `eousphoros/kappa-20b-131k`, publicado por DevQuasar. Se trata de un modelo de generacion de texto de aproximadamente 20.900 millones de parametros, orientado a tareas conversacionales y de generacion de lenguaje, con una ventana de contexto nominal de 131.000 tokens segun el nombre del modelo.

El modelo resuelve el problema de desplegar un LLM de tamano medio-grande (20B) en entornos donde no se dispone de GPUs de datacenter, al ofrecer pesos cuantizados en GGUF compatibles con motores de inferencia locales como llama.cpp, Ollama o LM Studio. La cuantizacion reduce el espacio de memoria y permite ejecutar el modelo en GPUs de consumo o incluso en CPU, a cambio de una ligera perdida de precision.

Es relevante ahora porque el repositorio se mantiene actualizado (ultima actualizacion en diciembre de 2026) y acumula mas de mil descargas, lo que indica cierto uso activo de la comunidad. La informacion publica sobre el modelo base y sobre las especificaciones del proceso de cuantizacion es, sin embargo, muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de generacion de texto; probable transformer, no confirmado) |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 131.000 tokens (inferida del nombre del modelo) |
| Tipos de cuantizacion | GGUF (multiples variantes; no detalladas en la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card de la version GGUF no describe la arquitectura del modelo subyacente. El nombre `kappa-20b-131k` indica un modelo de 20B de parametros con contexto de 131K, pero no se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni los detalles de atencion (por ejemplo, si usa atencion lineal o sliding window).

Tampoco hay informacion sobre datos de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO, SFT) o innovaciones tecnicas. La cuantizacion GGUF realizada por DevQuasar se limita a convertir los pesos del modelo base `eousphoros/kappa-20b-131k` a formatos admitidos por llama.cpp; no hay informacion sobre metodos de cuantizacion especificos (Q4_K_M, Q8_0, etc.) ni sobre el impacto medido en calidad.

## Capacidades

- Generacion de texto en formato conversacional (tag `conversational` en el Hub).
- Compatibilidad con `endpoints_compatible`, lo que permite usarla detras de endpoints compatibles con la API de inferencia.
- Ventana de contexto amplia (131K tokens segun nombre), util para documentos largos.
- No hay informacion publicada sobre capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision o audio.
- No hay informacion sobre modo de pensamiento ("thinking") ni sobre etiquetas think.
- No se especifican idiomas soportados.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con contexto extenso (hasta 131K tokens) y ejecutarse en estaciones de trabajo con GPUs de consumo mediante llama.cpp u Ollama.
- Procesamiento de documentos largos: resumen, extraccion de informacion y preguntas y respuestas sobre contratos, informes o articulos que excedan decenas de miles de tokens.
- Prototipado offline sin conexion: desarrolladores que necesitan un LLM local para pruebas de prompts o generacion de texto sin depender de APIs externas.
- Generacion de contenido editorial: borradores de articulos o respuestas a partir de instrucciones, con un modelo de 20B que equilibra calidad y coste frente a modelos de 7B.
- Integracion en pipelines propios: al ser GGUF y compatible con endpoints, puede desplegarse con motores como vLLM (si soporta GGUF) o llama.cpp server para atender peticiones HTTP.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye varias cuantizaciones del mismo modelo base, lo que permite medir el trade-off calidad/memoria en tareas de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 20,9B en FP16 requiere en torno a 42 GB de VRAM; las cuantizaciones GGUF habituales reducen esta cifra a rangos aproximados (valores orientativos, no publicados para este repo): Q8 alrededor de 22 GB, Q5 alrededor de 14-15 GB, Q4 alrededor de 12-13 GB.
- GPU recomendadas: para FP16, A100 80GB, H100 80GB o dos RTX 4090 en paralelo; para Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: previsiblemente si, con cuantizaciones Q4/Q5 en GPUs de 24 GB; en GPUs de 12-16 GB solo con cuantizaciones muy agresivas (Q3 y similares).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI con soporte GGUF limitado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DevQuasar/eousphoros.kappa-20b-131k-GGUF | ~20,9B | 131K (segun nombre) | no disponible | GGUF | Cuantizacion del base eousphoros/kappa-20b-131k |
| Mistral Small 3.x (referencia) | ~22-24B | 32K-128K | Apache 2.0 | safetensors / GGUF | Modelo abierto ampliamente usado en rango 20-25B |
| Qwen2.5-14B / Qwen2.5-32B | 14B / 32B | 32K-128K | Apache 2.0 (14B/32B) | safetensors / GGUF | Alternativas muy extendidas con benchmarks publicos |

No hay datos de rendimiento publicados para `kappa-20b-131k`, por lo que no es posible compararlo cuantitativamente con estos modelos. La comparativa debe tomarse como referencia de categoria, no de calidad.

## Limitaciones y advertencias

- La informacion del modelo base es practicamente inexistente: se desconocen arquitectura, datos de entrenamiento y resultados de evaluacion.
- Sin licencia publicada, el uso comercial y la redistribucion deben considerarse no autorizados salvo confirmacion por parte del autor.
- Riesgo de alucinacion no evaluado; en ausencia de benchmarks no hay garantias de fidelidad en tareas de codigo, matematicas o razonamiento.
- Idiomas soportados no documentados; el rendimiento en castellano no puede asumirse.
- La cuantizacion GGUF puede degradar la calidad respecto al modelo base, especialmente en cuantizaciones de baja precision; no se publican mediciones del impacto.
- Tamano del repositorio de 199,9 GB: el espacio en disco y el ancho de banda para descargar son considerables.
- Ventana de contexto de 131K anunciada solo en el nombre, sin confirmacion en la model card.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/DevQuasar/eousphoros.kappa-20b-131k-GGUF
- Hugging Face (modelo base): https://huggingface.co/eousphoros/kappa-20b-131k
- Web del cuantizador: https://devquasar.com
