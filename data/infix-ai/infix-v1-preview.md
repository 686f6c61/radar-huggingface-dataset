# InfiX-ai/InfiX-V1-preview

## Resumen

InfiX-V1-preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por InfiX-ai, presentado como la version post-entrenada de su modelo base InfiX-V1-base. Cuenta con 209.000 millones de parametros totales y 14.000 millones activados por token, lo que lo situa en la categoria de modelos dispersos de gran escala con un coste de inferencia contenido. Ha sido pre-entrenado sobre 13,36 billones de tokens bajo un esquema propio denominado PACE (Progressive Adaptive Cognitive Expansion), que combina crecimiento progresivo de la arquitectura con co-escalado de datos.

El modelo destaca por su ventana de contexto nativa de 256K tokens, extensible hasta 1M, y por su capacidad de alternar entre modo de razonamiento explicito (thinking) y respuestas directas (non-thinking). Incorpora atencion hibrida con sumideros de atencion aprendibles, un MoE de grano fino con 288 expertos enrutados y decodificacion especulativa DFlash2. El post-entrenamiento se estructura en tres etapas: SFT por dominios, RL especializado y fusion de modelos mediante destilacion on-policy multi-profesor (MOPD).

La relevancia actual del modelo radica en su combinacion de contexto muy largo, uso agentico multi-turno de herramientas y un formato de pesos MXFP4 que reduce el coste de memoria en inferencia. La licencia MIT facilita su adopcion comercial, aunque el acceso practico esta condicionado por el gran tamano del repositorio (124,5 GB) y por la necesidad de infraestructura de GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (SWA + FA) y sumideros de atencion aprendibles |
| Parametros totales | 209B (excluyendo embeddings y modulo MTP) |
| Parametros activos | 14B por token |
| Longitud de contexto | 256K nativo, extensible a 1M |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, block size 32, E2M1 con escalas compartidas potencia de dos); modulos no-expertos y activaciones en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors (MXFP4 para expertos, BF16 para el resto) |

## Arquitectura y entrenamiento

InfiX-V1-base emplea una arquitectura MoE de grano fino con 288 expertos enrutados, de los cuales se activan 13 por token, mas un experto compartido; la primera capa es densa. El equilibrio de carga se gestiona mediante una estrategia de sesgo sin perdida auxiliar complementada con una pequena perdida de equilibrio por secuencia. La red consta de 42 capas organizadas en 10 bloques hibridos, cada uno con tres capas de atencion de ventana deslizante (SWA) de 512 tokens seguidas de una capa de atencion completa (FA). Cada capa incorpora un sumidero de atencion aprendible que mantiene accesibles los primeros tokens fuera de la ventana y estabiliza el entrenamiento; las capas SWA tienen mas cabezas y mayor dimension de cabeza para compensar la perdida frente a una linea base de atencion completa.

El pre-entrenamiento cubre 13,36 billones de tokens con un esquema de crecimiento progresivo (InfiGrow) en cuatro etapas de anchura y profundidad, acompanado de co-escalado de diversidad, calidad y dificultad de datos (InfiCoScale). El post-entrenamiento se divide en tres fases: SFT mixto y por dominios que genera un modelo non-thinking y otro thinking (este ultimo especializado en tareas generales, agente general y agente de codigo); RL especializado en entornos aislados con recompensas de correccion en dos etapas, GRS, GAR y controles anti-reward-hacking; y fusion de pesos mas destilacion on-policy multi-profesor de vocabulario completo (MOPD). Los expertos enrutados adoptan QAT en MXFP4 desde la fase de SFT, manteniendo modulos no-expertos y activaciones en BF16 para minimizar el desajuste entrenamiento-inferencia. La decodificacion especulativa DFlash2 usa un drafter de 5 capas que genera bloques de 7 tokens candidatos verificados en paralelo por el modelo principal.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento explicito en modo thinking, con trazas de razonamiento, y respuestas directas en modo non-thinking.
- Razonamiento matematico y STEM, entrenado mediante RL especializado.
- Generacion y comprension de codigo, incluida resolucion de tareas a nivel de repositorio.
- Uso agentico multi-turno de herramientas (tool calling / function calling).
- Capacidad de agente general y agente de codigo, con planificacion multi-paso.
- Contexto largo de 256K tokens nativo (hasta 1M), adecuado para documentos extensos y bases de codigo.
- Decodificacion especulativa integrada para acelerar la generacion.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historiales largos gracias a su ventana de 256K tokens, alternando modo non-thinking para respuestas rapidas y thinking para consultas complejas.
- Agente de codigo en produccion: con soporte de tool calling y entrenamiento especifico en tareas a nivel de repositorio, puede integrarse en pipelines de CI/CD para revision de cambios, generacion de parches y resolucion de issues.
- Analisis de documentos extensos: informes, contratos o bases de codigo de cientos de miles de tokens caben en una sola pasada, evitando estrategias de troceado y recuperacion.
- Asistencia en investigacion STEM: el RL especializado en matematicas y ciencia permite resolver problemas paso a paso en modo thinking con trazas verificables.
- Automatizacion de flujos agenticos: tareas que requieren planificacion multi-paso y llamadas encadenadas a APIs o herramientas, aprovechando el entrenamiento en entornos de agente general.
- Generacion de contenido tecnico bilingue: redaccion y traduccion entre ingles y chino en contextos de documentacion o soporte.
- Despliegue en infraestructura con memoria limitada: el formato MXFP4 reduce la huella de los expertos enrutados, permitiendo servir el modelo con menos memoria que un equivalente en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una tabla de evaluacion en modo thinking con comparaciones frente a otros modelos, pero los datos numericos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. El repositorio ocupa 124,5 GB en MXFP4 con modulos no-expertos en BF16; el peso combinado de pesos y estados de activacion requiere multiples GPU de gama alta.
- GPU recomendadas: no especificadas por el autor. Por el tamano y el formato MXFP4, se requiere un nodo multi-GPU (por ejemplo, H100 o A100 de 80 GB) para servir el modelo completo.
- Cabe en GPU consumer: no, dado el tamano de 209B parametros totales y el repositorio de 124,5 GB; no es viable en una unica GPU de consumo.
- Opciones de despliegue: transformers (libreria indicada en la model card, con custom_code); compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa DFlash2 esta disenada para acelerar la generacion, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking no garantiza correccion factual.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; no debe inferirse el tamano real de pesos ni la VRAM a partir de el.
- El repositorio de 124,5 GB y la necesidad de infraestructura multi-GPU limitan el despliegue en entornos pequenos.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni compromisos de soporte.
- Modelo en estado preview: puede presentar inestabilidades o comportamiento no pulido frente a una version final.
- La compatibilidad con frameworks de inferencia populares (vLLM, TGI, llama.cpp) no esta confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfiX-ai/InfiX-V1-preview
- Modelo base: https://huggingface.co/InfiX-ai/InfiX-V1-base
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.41324
