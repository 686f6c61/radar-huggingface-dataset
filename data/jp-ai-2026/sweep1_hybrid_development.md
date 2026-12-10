# JP-AI-2026/Sweep1_hybrid_development

## Resumen

Sweep.1 Hybrid v2 es un modelo de lenguaje experimental de tipo decoder-only con 307 millones de parametros, desarrollado por JP-AI-2026 bajo la etiqueta Sweep AI. Emplea una arquitectura hibrida que combina Gated DeltaNet con mecanismos de atencion, una propuesta que busca reducir el coste computacional del contexto largo frente a la atencion cuadratica clasica. El modelo esta orientado a tareas de analisis de datos, generacion de codigo Python y SQL, razonamiento matematico y generacion de informes estructurados.

El repositorio se publica como implementacion de investigacion en PyTorch y, segun la propia model card, no incluye pesos entrenados: el estado declarado es de 163 pruebas en CPU superadas y entrenamiento en GPU aun no validado. Esto implica que, en la practica, el artefacto disponible es el codigo de la arquitectura y no un modelo listo para inferencia. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia actual es principalmente arquitectonica: documenta una variante hibrida de estado recurrente y atencion sobre un modelo pequeno, lo que sirve como banco de pruebas para investigacion sobre eficiencia de contexto y para validar implementaciones antes de escalar a tamanos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + atencion, decoder-only |
| Parametros totales | 307M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se incluyen pesos entrenados) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only hibrido que intercala capas de Gated DeltaNet, un mecanismo de estado recurrente con compuertas, con capas de atencion. Incorpora RMSNorm para la normalizacion, embeddings posicionales rotatorios (RoPE) y activacion SwiGLU en las capas feed-forward. La implementacion esta escrita en PyTorch puro, sin dependencias de frameworks de inferencia especializados.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card indica explicitamente que el entrenamiento en GPU no ha sido validado y que no se incluyen pesos entrenados, por lo que no existen datos de entrenamiento efectivo que reportar. Las 163 pruebas en CPU mencionadas corresponden a validacion de la implementacion, no a evaluacion de calidad del modelo.

## Capacidades

- Generacion de texto general en ingles.
- Analisis de datos y calculo estadistico, segun las aplicaciones previstas por el autor.
- Generacion de codigo Python y SQL.
- Razonamiento matematico basico a nivel de modelo pequeno.
- Generacion de informes estructurados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado de arquitecturas hibridas: el repositorio permite a investigadores reproducir y modificar la combinacion de Gated DeltaNet y atencion en un modelo de 307M, un tamano manejable para experimentos en una sola GPU.
- Validacion de implementaciones en CPU: las 163 pruebas superadas lo convierten en una referencia para verificar correccion de capas recurrentes con compuertas antes de portar el codigo a otros frameworks.
- Generacion asistida de consultas SQL: en un escenario con pesos entrenados, el modelo podria traducir descripciones en lenguaje natural a SQL para equipos de analitica, aunque hoy no es ejecutable por falta de pesos.
- Analisis exploratorio de datos: la orientacion declarada a estadistica y analisis permitiria, con un modelo entrenado, resumir datasets y generar scripts de analisis en Python.
- Generacion de informes estructurados: util para pipelines que convierten resultados numericos en resumenes con formato fijo.
- Base para fine-tuning en dominios tecnicos: su tamano de 307M y licencia Apache 2.0 lo hacen candidato para ajuste supervisado sobre datos propios de analitica o codigo.
- Educacion e investigacion: sirve como ejemplo didactico de arquitectura hibrida con RoPE, RMSNorm y SwiGLU documentados en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos entrenados publicados. Como referencia de orden de magnitud para un modelo denso de 307M en precision fp16, la huella de pesos rondaria los 0,6 GB, y en int8 unos 0,3 GB, sin contar cache de atencion ni overhead del runtime.
- GPU recomendadas: no disponible. Cualquier GPU consumer con al menos 4 GB de VRAM seria suficiente para un modelo de este tamano en fp16, pero no hay validacion por parte del autor.
- Cabe en GPU consumer: previsiblemente si (RTX 3060, RTX 4090 y similares), aunque no esta verificado.
- Opciones de despliegue: el repositorio es PyTorch nativo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La arquitectura hibrida Gated DeltaNet probablemente requiera implementaciones personalizadas en esos runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| Sweep.1 Hybrid v2 | 307M | no disponible | Hibrida Gated DeltaNet + atencion | Apache 2.0 | No |
| Qwen2.5-0.5B | 494M | 32K | Transformer denso | Apache 2.0 | Si |
| SmolLM2-360M | 362M | 8K | Transformer denso | Apache 2.0 | Si |
| Phi-3-mini | 3.8B | 4K | Transformer denso | MIT | Si |

La comparacion con Qwen2.5-0.5B y SmolLM2-360M se basa en el rango de parametros y en la orientacion a generacion de texto y codigo; no hay datos de rendimiento de Sweep.1 Hybrid v2 que permitan una comparacion cuantitativa. La diferencia practica principal es la disponibilidad: los tres modelos alternativos publican pesos entrenados, mientras que Sweep.1 Hybrid v2 solo distribuye codigo de arquitectura.

## Limitaciones y advertencias

- No se incluyen pesos entrenados: el modelo no puede utilizarse para inferencia tal como se publica.
- El entrenamiento en GPU no ha sido validado; solo se reportan pruebas en CPU.
- Es una implementacion de investigacion, sin garantias de estabilidad ni soporte.
- Unico idioma declarado: ingles; el rendimiento en castellano no esta evaluado.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con contextos largos.
- Riesgo de alucinacion y sesgos: no evaluable sin pesos ni datos de entrenamiento publicados.
- La licencia Apache 2.0 permite uso comercial del codigo, pero al no haber pesos no hay modelo comercializable.
- La arquitectura hibrida puede no ser compatible con runtimes de inferencia estandar, lo que anade coste de integracion.

## Enlaces

- Hugging Face: https://huggingface.co/JP-AI-2026/Sweep1_hybrid_development
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
