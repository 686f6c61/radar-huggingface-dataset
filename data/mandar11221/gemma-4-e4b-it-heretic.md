# Mandar11221/gemma-4-E4B-it-heretic

## Resumen

Gemma-4-E4B-it-heretic es una variante "abliterated" (decensored) del modelo multimodal Google Gemma 4 E4B-it, publicada por el usuario Mandar11221. El modelo base, desarrollado por Google DeepMind, es un transformer denso de 4,5B de parametros efectivos (8B contando las tablas de embeddings por capa, PLE) que procesa texto, imagen y audio, y genera texto. Esta version concreta elimina los mecanismos de rechazo del modelo original mediante la tecnica Heretic v1.2.0 con Arbitrary-Rank Ablation (ARA) y preservacion de norma de fila, aplicada sobre las capas 21 a 42.

La relevancia de esta ficha radica en que combina dos cosas: por un lado, la arquitectura de Gemma 4, con ventana de contexto de 128K tokens, soporte nativo de system prompt y capacidades multimodales; por otro, una intervencion quirurgica sobre los pesos que reduce los rechazos de 99/100 a 3/100 en la evaluacion del autor, con una divergencia KL de 0,0058 respecto al original. Es, por tanto, un modelo pensado para investigacion sobre alineamiento y para casos donde el modelo base resulta excesivamente restrictivo.

El repositorio ocupa 16 GB y los pesos estan en safetensors, con 7.996.156.490 parametros totales segun los metadatos. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los terminos especificos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen, audio) con atencion hibrida sliding-window/global y Per-Layer Embeddings (PLE) |
| Parametros totales | 7.996.156.490 (4,5B efectivos; 8B con embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible en la informacion proporcionada; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 (con enlace a la licencia especifica de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B es un transformer denso de 42 capas con atencion hibrida que intercala atencion local de ventana deslizante (512 tokens) con atencion global completa, garantizando que la capa final sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. Incorpora Per-Layer Embeddings (PLE): cada capa decodificadora tiene su propia tabla de embeddings por token, lo que explica la diferencia entre los 4,5B efectivos y los 8B totales. El vocabulario es de 262K tokens. Ademas del codificador de vision (~150M de parametros), incluye un codificador de audio (~300M), lo que lo convierte en un modelo any-to-any con entrada de texto, imagen y audio.

Sobre el entrenamiento del modelo base no se aportan detalles en la informacion disponible (numero de tokens, composicion del dataset, fases de RLHF o DPO). La intervencion de esta version es un proceso de abliteration: se identifican direcciones de activacion asociadas a comportamientos de rechazo y se eliminan mediante una ablacion de rango arbitrario (ARA) con preservacion de norma de fila, aplicada entre las capas 21 y 42. Los parametros reportados son start_layer_index 21, end_layer_index 42, preserve_good_behavior_weight 0,3873, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 0,8555 y neighbor_count 14.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (thinking modes) heredados de Gemma 4.
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables.
- Comprension de audio nativa (propia de los modelos E2B y E4B de la familia).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Function calling nativo y soporte de agentes con razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues (el modelo base declara mas de 140 idiomas).
- Comportamiento decensored: rechazos reducidos a 3/100 en la evaluacion del autor, frente a 99/100 del original.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como varian las respuestas de un modelo al eliminar direcciones de rechazo, comparando directamente con el modelo original y midiendo la divergencia KL (0,0058 en este caso).
- Evaluacion de robustez de filtros: util para probar si los sistemas de moderacion externos detectan contenido que el modelo base rechazaria por si mismo.
- Asistentes multimodales en local: con 4,5B efectivos y contexto de 128K, puede desplegarse en portatiles para transcripcion y descripcion de imagenes o audio en entornos sin conexion.
- Procesamiento de documentos largos con imagenes: la ventana de 128K y la atencion hibrida permiten analizar informes con graficos y texto extenso en una sola pasada.
- Generacion de codigo en pipelines de desarrollo: el function calling nativo y el soporte de system prompt facilitan su integracion como agente de CI/CD o asistente de terminal.
- Creacion de contenido sin restricciones de estilo: escritura creativa, guiones o dialogos donde el modelo original aplicaria filtros de rechazo.
- Prototipado de agentes conversacionales multi-turno: el contexto largo y el rol `system` permiten mantener personalidades y reglas de negocio estables durante sesiones extensas.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/gemma-4-E4B-it) |
|---|---|---|
| Divergencia KL | 0,0058 | 0 (por definicion) |
| Rechazos | 3/100 | 99/100 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta variante ni para el modelo base.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 16 GB para los pesos completos (8B parametros totales), mas overhead de activaciones y cache KV; en la practica, 20-24 GB para contexto largo.
- Cuantizacion a 8 bits: en torno a 8-9 GB, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: en torno a 4-5 GB, viable en GPUs consumer de 8 GB como la RTX 3060 Ti o superiores.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto completo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090, 4080 o 4070 Ti para cuantizacion 8 bits; RTX 3060/4060 para 4 bits.
- Despliegue: transformers (formato nativo del repo), vLLM y TGI para servidores; llama.cpp y Ollama si se generan conversiones GGUF (no incluidas en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Rechazos |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-heretic (este) | 4,5B efectivos / 8B totales | 128K | Texto, imagen, audio | Apache 2.0 | 3/100 |
| google/gemma-4-E4B-it | 4,5B efectivos / 8B totales | 128K | Texto, imagen, audio | Apache 2.0 | 99/100 |
| Gemma 4 26B A4B (MoE) | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 | No disponible |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 | No disponible |

La comparativa se limita a la propia familia Gemma 4 porque la informacion disponible no incluye datos de rendimiento frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades generales; la divergencia KL de 0,0058 es baja pero no nula, y no se han publicado evaluaciones de razonamiento o codigo para esta variante.
- Riesgo elevado de generar contenido que el modelo original rechazaria; no es apto para aplicaciones orientadas al publico sin una capa de moderacion externa.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el proceso de abliteration.
- La licencia declarada es Apache 2.0, pero el enlace apunta a los terminos de Gemma 4 de Google; conviene revisar las condiciones de uso comercial y de redistribucion antes de desplegarlo en produccion.
- El modelo base declara mas de 140 idiomas, pero no hay evaluacion especifica de calidad multilingue para esta variante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- No se incluyen conversiones GGUF ni cuantizaciones listas para usar; el despliegue eficiente requiere generarlas.
- El proceso de abliteration se aplico solo a las capas 21-42; el comportamiento en capas tempranas no fue modificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mandar11221/gemma-4-E4B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
