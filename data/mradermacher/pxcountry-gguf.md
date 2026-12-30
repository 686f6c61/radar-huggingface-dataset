# mradermacher/PXCountry-GGUF

## Resumen

PXCountry-GGUF es el repositorio de cuantizaciones GGUF del modelo PXCountry, publicado por mradermacher a partir de los pesos originales de MikeWu597/PXCountry. Se trata de una conversión orientada a inferencia local y en entornos con recursos limitados: ofrece desde cuantizaciones de 2 bits (Q2_K, 1,4 GB) hasta pesos en precisión f16 (6,3 GB), pasando por las recomendadas Q4_K_M y Q8_0.

El modelo base tiene 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) y está etiquetado únicamente en chino (zh), con licencia Apache 2.0. Su relevancia práctica es acotada: no hay información sobre arquitectura, datos de entrenamiento ni benchmarks, y el repositorio acumula 171 descargas y 0 likes desde su creación en abril de 2025.

Es un modelo de tamaño medio (clase 3B) cuyo principal atractivo es poder ejecutarse en GPU de consumo mediante llama.cpp u otros runtimes compatibles con GGUF. No hay evidencia publicada de rendimiento que permita recomendarlo frente a alternativas consolidadas de su misma clase.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 3.085.938.688 (~3,09B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en transformers |
| Modelo base | MikeWu597/PXCountry |
| Tamaño del repositorio | 27,9 GB |
| Pipeline | no disponible |
| Etiquetas destacadas | transformers, gguf, conversational, endpoints_compatible |
| Creado | 2025-04-12 |
| Última actualización | 2026-12-30 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo: la model card del repositorio GGUF no detalla si se trata de un transformer decoder-only convencional, un MoE o una arquitectura híbrida. Tampoco se indica la longitud de contexto, el tipo de atención ni si incorpora técnicas como attention lineal o decodificación especulativa.

Tampoco hay datos sobre el entrenamiento: no se especifica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO u otra alineación. La única información estructural disponible es el recuento de parámetros del hub (3.085.938.688) y el hecho de que el modelo está catalogado como conversacional y soporta el pipeline de transformers. Las cuantizaciones son estáticas, generadas por mradermacher, y el autor indica que no ha publicado cuantizaciones ponderadas o imatrix para este modelo.

## Capacidades

- Generación de texto en chino (zh), único idioma declarado en las etiquetas del repositorio.
- Uso conversacional: el modelo está etiquetado como `conversational`.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling o function calling.
- No se documentan capacidades de agentes ni de razonamiento multi-paso.
- No se documentan capacidades de visión, audio, código, matemáticas ni modo de razonamiento extendido.
- No se documenta soporte multilingüe más allá del chino.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M (2,0 GB) o Q8_0 (3,4 GB) permiten cargar el modelo en tarjetas con 4-8 GB de VRAM, útil para pruebas de concepto y prototipado en equipos personales.
- Despliegue con llama.cpp u Ollama: el formato GGUF es directamente compatible con estos runtimes, lo que facilita ejecutar el modelo sin depender de PyTorch ni de infraestructura cloud.
- Experimentación con modelos en chino: para desarrolladores que necesiten un modelo compacto de 3B entrenado o ajustado para chino, las cuantizaciones permiten iterar rápidamente sin costes de GPU dedicada.
- Integración en pipelines de CI para validación de formato GGUF: el abanico de niveles de cuantización (de 2 a 16 bits) permite verificar el impacto de la compresión en la calidad de salida de forma sistemática.
- Servidor de chat conversacional ligero: la etiqueta `conversational` sugiere un uso como chatbot de propósito general en chino, siempre que la calidad se valide antes de desplegarlo en producción.
- Evaluación comparativa de cuantizaciones: con 12 ficheros GGUF disponibles, se puede medir la degradación de perplejidad entre Q2_K y Q8_0 para cargas de trabajo de texto en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~1,4 GB, Q3_K_M ~1,7 GB, Q4_K_M ~2,0 GB, Q5_K_M ~2,3 GB, Q6_K ~2,6 GB, Q8_0 ~3,4 GB y f16 ~6,3 GB. A estos valores hay que añadir la memoria del contexto KV cache, que depende de la longitud de contexto no publicada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar Q4_K_M. Para Q8_0 se recomienda un mínimo de 6 GB; para f16, 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores para cuantizaciones Q4 a Q8.
- Opciones de despliegue: llama.cpp, Ollama, y endpoints compatibles con GGUF; también es posible cargar el modelo base con transformers si se dispone de los pesos en safetensors originales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| PXCountry-GGUF (este) | ~3,09B | no disponible | zh | Apache 2.0 | no disponible |
| Modelos GGUF de ~3B en chino de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos sobre modelos comparables con los que contrastar tantos parámetros, contexto y rendimiento; la comparativa queda limitada a la clase de tamaño (~3B) y a la disponibilidad en formato GGUF.

## Limitaciones y advertencias

- No hay información sobre sesgos conocidos del modelo.
- No hay datos sobre la tasa de alucinación ni sobre evaluaciones de fiabilidad.
- Limitación idiomática importante: el modelo está etiquetado únicamente en chino; el rendimiento en castellano u otros idiomas no está garantizado.
- No se ha documentado la longitud de contexto, lo que impide dimensionar el KV cache y prever el comportamiento en conversaciones largas.
- La licencia Apache 2.0 permite uso comercial, siempre que se respeten las obligaciones de atribución y aviso correspondientes.
- La ausencia de cuantizaciones imatrix o ponderadas limita la calidad potencial en los niveles bajos (Q2_K, Q3_K), que el propio autor no recomienda como opción principal.
- Antes de usar el modelo en producción es imprescindible validar su calidad con evaluaciones propias, ya que no existen benchmarks publicados.
- El autor del repositorio GGUF no es el autor original del modelo; cualquier problema de calidad subyacente debe verificarse contra el modelo base MikeWu597/PXCountry.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PXCountry-GGUF
- Modelo base: https://huggingface.co/MikeWu597/PXCountry
- Página de descargas del autor: https://hf.tst.eu/model#PXCountry-GGUF
- Solicitud de cuantizaciones del autor: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica comparativa de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
