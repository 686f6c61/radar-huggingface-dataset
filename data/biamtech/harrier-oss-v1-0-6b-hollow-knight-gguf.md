# biamtech/harrier-oss-v1-0.6b-hollow-knight-GGUF

## Resumen

Harrier-OSS-v1 0.6B · Hollow Knight es un modelo de embeddings derivado de `microsoft/harrier-oss-v1-0.6b` y afinado por biamtech para una tarea muy concreta: la recuperación de páginas de la wiki de Hollow Knight a partir de preguntas formuladas en español, incluyendo apodos y expresiones coloquiales de la comunidad («la que vende muescas» → Salubra). El modelo se distribuye en formato GGUF con cuantización Q8_0, pensado para ejecutarse con llama.cpp en modo embedding.

El modelo resuelve el problema de enlazar lenguaje natural informal con contenido estructurado de una wiki de videojuego, un caso típico de retrieval aumentado (RAG) en el que los embeddings genéricos fallan ante jerga específica del dominio. Forma parte del proyecto «Guía Hollow», un mod de Hollow Knight que incorpora una guía local con IA, y se publicó como material didáctico para un vídeo de BIAMTECH sobre harness, LoRA y entrenamiento de modelos.

Con 596.049.920 parámetros y un tamaño de repositorio de 0,6 GB, es un modelo compacto orientado a feature-extraction, con soporte declarado de español e inglés y licencia MIT. No es un modelo generativo: su salida son vectores de embedding para búsqueda semántica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings derivado de microsoft/harrier-oss-v1-0.6b) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | es, en |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la información disponible; se trata de un modelo de embeddings de 0,6B parámetros del que solo se conoce su identificador (`microsoft/harrier-oss-v1-0.6b`) y su pipeline de feature-extraction. El autor indica que el ajuste se realizó mediante LoRA sobre pares «pregunta en español → página de la wiki de Hollow Knight», un conjunto de datos derivado de Hollow Knight Wiki (CC BY-SA 3.0). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación adicionales.

La innovación principal es el ajuste de dominio: el modelo aprende a mapear formulaciones coloquiales y apodos de la comunidad a las páginas correspondientes de la wiki, algo que un modelo de embeddings genérico no captura. La cuantización a Q8_0 busca preservar la calidad de los vectores con un coste de memoria reducido para inferencia local con llama.cpp.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de documentos (feature-extraction).
- Recuperación de páginas de la wiki de Hollow Knight a partir de preguntas en español, incluyendo apodos y formas coloquiales.
- Soporte bilingüe declarado: español e inglés.
- Integración con llama.cpp mediante `llama-server --embedding`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de representación vectorial.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en la wiki de Hollow Knight: indexar las páginas de la wiki y usar el modelo para recuperar la más relevante ante una pregunta del jugador, aprovechando el ajuste específico sobre jerga de la comunidad.
- Guía local con IA en el mod «Guía Hollow»: el modelo actúa como recuperador dentro de un pipeline RAG que alimenta a un modelo generativo con el contexto correcto de la wiki, todo ejecutado en local.
- Asistente de preguntas frecuentes para comunidades de videojuegos: adaptar el enfoque a otras wikis o bases de conocimiento con jerga propia, replicando el pipeline de afinado con pares pregunta→página.
- Deduplicación y agrupación de consultas de usuarios: generar embeddings de las preguntas recibidas para agrupar formulaciones equivalentes y detectar las más frecuentes.
- Enrutado de consultas: clasificar una pregunta entrante y dirigirla al módulo o página adecuada según la similitud vectorial, reduciendo el coste frente a un modelo generativo.
- Prototipado educativo de RAG: servir como ejemplo reproducible de cómo se afina un modelo de embeddings con LoRA y se despliega en formato GGUF para un harness didáctico.
- Búsqueda en documentación técnica bilingüe español/inglés: usar el modelo como recuperador en bases documentales donde las consultas mezclan ambos idiomas.

## Benchmarks y rendimiento

El autor reporta resultados de validación propios sobre la tarea de recuperación de páginas de la wiki:

| Metrica | Modelo base | Modelo afinado |
|---|---|---|
| Acierto en primer puesto (top-1) | 42,3 % | 51,6 % |
| Acierto en tres primeros (top-3) | 55,4 % | 71,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 0,6-0,7 GB para los pesos Q8_0, más el overhead del runtime; cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; para indexación masiva conviene una GPU con buen throughput de cómputo (RTX 3060 en adelante, A100/H100 para volúmenes grandes).
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo con 2 GB de VRAM o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-server --embedding`), y por el formato GGUF es compatible con herramientas del ecosistema llama.cpp; el tag `endpoints_compatible` sugiere uso con endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| biamtech/harrier-oss-v1-0.6b-hollow-knight-GGUF | 596 M | no disponible | MIT | GGUF Q8_0 | Afinado para retrieval de la wiki de Hollow Knight |
| microsoft/harrier-oss-v1-0.6b | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Otros modelos de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la información |

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera del dominio de Hollow Knight y de preguntas en español puede degradarse respecto al modelo base.
- No es un modelo generativo: no produce texto, solo vectores; no debe usarse para tareas de generación, razonamiento o tool calling.
- Riesgo de alucinación no aplica directamente, pero sí de recuperación incorrecta: si la pregunta queda fuera de la distribución de entrenamiento, puede devolver páginas irrelevantes.
- Sesgos: los derivados de la wiki de origen (CC BY-SA 3.0) y de las formulaciones coloquiales recogidas en el dataset de afinado; no se documentan análisis de sesgo.
- Limitaciones de idioma: solo se declaran español e inglés; el ajuste está centrado en español.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el contenido de la wiki de origen está bajo CC BY-SA 3.0, lo que puede afectar a la redistribución de datos derivados.
- Proyecto sin relación con Team Cherry; uso de marcas y contenido del juego sujeto a las condiciones de sus titulares.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/biamtech/harrier-oss-v1-0.6b-hollow-knight-GGUF
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Hollow Knight Wiki: https://hollowknight.wiki/
- Harness en GitHub: no disponible (la model card lo menciona sin enlace explícito en la información proporcionada)
