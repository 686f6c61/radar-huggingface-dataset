# JACKERKINGMONSTER/Y-Jacker-Q4_K_M

## Resumen

Y-Jacker-Q4_K_M es la edición cuantizada en formato GGUF con precisión Q4_K_M de Y-Jacker v3, un modelo de lenguaje de investigación orientado a ciberseguridad, análisis técnico y razonamiento profundo. Lo desarrolla el equipo YNXWEB4-TEAM y se distribuye bajo la cuenta JACKERKINGMONSTER en Hugging Face. No es un modelo fundacional entrenado desde cero: es una derivación directa del checkpoint de referencia Y-Jacker v3 en BF16 (safetensors), del que hereda arquitectura y pesos antes de aplicar la cuantización.

El modelo emplea una arquitectura Qwen3.5 de tipo Mixture-of-Experts (MoE) dispersa, con 34.660.610.688 parámetros totales según los metadatos del Hub y una ventana de contexto larga (el autor la etiqueta como "long-context", sin cifra concreta publicada). Su propósito declarado es servir como modelo de investigación y asistencia técnica en dominios como pentesting, análisis de vulnerabilidades, ingeniería inversa, análisis de malware, respuesta a incidentes y seguridad de contratos inteligentes, además de generación y revisión de código.

La relevancia de esta edición concreta radica en que reduce el peso del repositorio a unos 21,2 GB, lo que permite inferencia local en CPU o con offloading parcial a GPU mediante llama.cpp, sin necesidad de infraestructura multi-GPU para el checkpoint BF16 de referencia. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) dispersa, familia Qwen3.5 |
| Parámetros totales | 34.660.610.688 (34,66 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como "long-context" en la model card) |
| Tipos de cuantización | Q4_K_M (4 bits) en esta edición; el modelo base existe en BF16 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta edición); safetensors BF16 en el modelo base; MLX en las ediciones para Apple Silicon |

## Arquitectura y entrenamiento

La model card describe Y-Jacker v3 como un modelo con arquitectura Qwen3.5 de tipo sparse MoE, es decir, un transformer con capas de mezcla de expertos donde solo un subconjunto de parámetros se activa por token. El dato de parámetros activos no se publica, por lo que no es posible calcular el coste real de cómputo por token ni compararlo con precisión frente a otros MoE. El modelo está ajustado para instrucciones (instruction-tuned) y orientado a conversación, según las etiquetas del repositorio.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia arquitectura MoE y la etiqueta de contexto largo. La model card advierte explícitamente de que la preservación de la arquitectura no garantiza equivalencia numérica ni de comportamiento entre las distintas ediciones de la familia, lo que es relevante al comparar esta cuantización Q4_K_M con el checkpoint BF16 de referencia.

## Capacidades

- Generación de texto y conversación multi-turno con ajuste a instrucciones.
- Razonamiento técnico y razonamiento de varios pasos, con etiquetas think según la model card (modo de pensamiento).
- Generación, autocompletado, análisis y revisión de código.
- Capacidades orientadas a ciberseguridad: análisis de vulnerabilidades, auditoría de seguridad, pentesting, ingeniería inversa, análisis de binarios, análisis estático de programas, análisis de exploits, forense digital, análisis de malware, inteligencia de amenazas, respuesta a incidentes, criptografía y análisis de protocolos.
- Seguridad en blockchain y contratos inteligentes.
- Conocimiento de Linux, sistemas operativos y resolución de retos CTF.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni uso de agentes en la información disponible.

## Casos de uso

- Auditoría de código y revisión de seguridad en CI/CD: el modelo puede analizar diffs y ficheros de código para señalar patrones inseguros, inyecciones, gestión incorrecta de secretos o malas prácticas, integrándose como paso de revisión en pipelines de integración continua gracias a su entrenamiento en análisis estático y secure coding.
- Asistencia en pentesting y reconocimiento: sirve como copiloto para interpretar salidas de herramientas, proponer hipótesis de ataque y redactar informes de hallazgos, aprovechando su especialización declarada en penetration testing y vulnerability analysis.
- Análisis de malware y forense digital: puede resumir indicadores, explicar el comportamiento de muestras descritas en texto y ayudar a estructurar informes de incidentes, dado su enfoque en malware analysis, digital forensics e incident response.
- Ingeniería inversa y análisis de binarios: útil para razonar sobre fragmentos de desensamblado, estructuras de protocolos y flujos de ejecución, apoyándose en sus capacidades de binary analysis y protocol analysis.
- Revisión de contratos inteligentes: el modelo cubre smart contract security y blockchain security, por lo que puede revisar contratos en busca de vulnerabilidades típicas antes de un despliegue.
- Formación y resolución de CTF: como asistente local para explicar técnicas, razonar sobre retos de criptografía, redes o sistemas y proponer enfoques, con la ventaja de ejecutarse en local sin enviar datos a terceros.
- Asistente técnico de desarrollo general: generación y explicación de código en inglés o chino, con contexto largo para trabajar sobre repositorios o documentación extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa unos 21,2 GB, por lo que se necesita del orden de 21-24 GB de memoria total (VRAM más RAM) para cargar los pesos completos; con offloading parcial a CPU puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: no hay recomendaciones oficiales publicadas. Por tamaño de pesos, encajan GPU de 24 GB o más (RTX 3090, RTX 4090, A10G, L4 de 24 GB) para carga completa; en A100 40/80 GB y H100 sobra memoria, aunque el modelo no aprovecharía su ancho de banda al ser una cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB con Q4_K_M; en GPUs de 16 GB requeriría offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y cualquier runtime compatible con GGUF; el repositorio está marcado como "endpoints_compatible". No se documenta soporte de vLLM o TGI para esta edición GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parámetros activos del modelo, por lo que la comparación cuantitativa con alternativas de la misma categoría (otros MoE abiertos de ~30-35 B en GGUF Q4_K_M) no puede establecerse con rigor. A modo cualitativo:

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Y-Jacker-Q4_K_M | 34,66 B (MoE) | no disponible ("long-context") | Apache 2.0 | GGUF Q4_K_M | Ciberseguridad y razonamiento técnico |
| Alternativas MoE abiertas de ~30 B | no disponible | no disponible | variable | GGUF / safetensors | Generalista |
| Alternativas de seguridad especializadas | no disponible | no disponible | variable | variable | Ciberseguridad |

No se identifican en la información proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado solo en inglés y chino, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: es un modelo de investigación sin benchmarks publicados; en dominios de seguridad, donde una recomendación errónea puede tener consecuencias graves, requiere validación humana.
- Limitaciones de contexto e idioma: la longitud de contexto no se publica con cifra concreta pese a la etiqueta "long-context"; solo se declaran inglés y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card incluye llamadas a donaciones en criptomonedas y enlaces externos que conviene tratar con cautela; la licencia no impone restricciones adicionales conocidas.
- Caveats para producción: la propia model card advierte de que la cuantización no garantiza equivalencia numérica ni de comportamiento con el modelo BF16 de referencia; el número de parámetros activos no se publica, lo que dificulta planificar capacidad; el modelo está etiquetado como "research-model" y no como modelo listo para producción.
- Uso dual: un modelo especializado en explotación y análisis de malware puede emplearse con fines ofensivos; el despliegue debería acompañarse de controles de uso y registro.

## Enlaces

- Hugging Face (esta edición): https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-Q4_K_M
- Modelo base BF16: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker
- Edición MLX BF16: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-BF16
- Edición MLX 4-bit: https://huggingface.co/JACKERKINGMONSTER/Y-Jacker-MLX-4bit
- Sitio oficial del autor: https://ai-model.ynxweb4.com/
