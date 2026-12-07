# isola-tropicale/Gryphe_Qwen4-35B-A3B-StyleTune-exl3-4.00bpw-h5-ng8-mb4-hq

## Resumen
Gryphe_Qwen4-35B-A3B-StyleTune-exl3-4.00bpw-h5-ng8-mb4-hq es una cuantizacion EXL3 a 4.00 bits por peso del modelo Qwen4-35B-A3B-StyleTune, un ajuste fino (style tune) realizado por Gryphe sobre la base Qwen4-35B-A3B de Alibaba. El modelo base es un transformer con arquitectura Mixture of Experts (MoE) que, segun la informacion disponible, cuenta con 35B parametros totales y 3B parametros activos por token, orientado a generacion de texto. Este repositorio concreto lo publica el usuario isola-tropicale y contiene unicamente los pesos cuantizados en formato EXL3, no el modelo original.

La relevancia de esta ficha es doble: por un lado documenta una variante de estilo del modelo Qwen4, pensada para modificar el registro de escritura del modelo (reduccion de cliches, estilo renovado); por otro, ilustra el ecosistema de cuantizaciones EXL3 de baja precision (4.00 bpw) que permiten ejecutar modelos MoE de gran tamano en hardware de consumo o en aceleradores integrados como AMD Strix Halo. El repositorio es de muy reciente creacion y no cuenta aun con descargas ni valoraciones.

Conviene senalar que la informacion disponible es escasa: la model card del repositorio esta practicamente vacia y los datos tecnicos provienen de la ficha del modelo base y de resultados de busqueda. Cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 35B (segun nombre del modelo; la busqueda menciona 57B para el modelo base de Gryphe, dato no confirmado) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4.00 bpw (esta variante); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con Mixture of Experts, con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representacion propia de un modelo de mayor tamano. Sobre esta base, Gryphe aplico un ajuste fino de estilo (StyleTune) descrito en su repositorio como un "experimento de finetuning quirurgico" orientado a modificar el estilo de escritura y reducir cliches, con una reduccion reportada del 46.9% en cliches para la variante Qwen3.6.

La variante aqui documentada es una cuantizacion EXL3 a 4.00 bits por peso con parametros de grupo h5, ng8 y mb4, generada por isola-tropicale. EXL3 es un formato de cuantizacion de exllamav2 orientado a GPU, que permite reducir el peso del modelo a aproximadamente 4 bits por parametro con bloques de cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el ajuste de estilo.

## Capacidades
- Generacion de texto en ingles y otros idiomas (no confirmados explicitamente para esta variante).
- Estilo de escritura modificado respecto al modelo base, con reduccion de cliches segun la documentacion del autor del style tune.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no verificados en esta cuantizacion).
- Soporte de tool calling y function calling: no confirmado para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Generacion creativa de texto: el ajuste de estilo busca reducir cliches y renovar el registro de escritura, por lo que resulta adecuado para ficcion, guiones o copy creativo donde se quiera evitar formulaciones repetitivas.
- Despliegue en hardware de consumo: la cuantizacion EXL3 a 4.00 bpw reduce el peso a un rango manejable para GPUs con 24 GB o aceleradores integrados con memoria unificada, permitiendo ejecutar un MoE de 35B en equipos de gama alta domesticos.
- Inferencia en AMD Strix Halo: el repositorio crucible-strix-halo menciona soporte para servir Qwen4-35B-A3B en EXL3 sobre Ryzen AI Max+ 395 con 128 GB, lo que convierte esta variante en candidata para dicho entorno.
- Prototipado rapido de asistentes conversacionales: al ser un MoE con 3B activos, ofrece latencia relativamente baja por token, adecuada para iteracion en desarrollo.
- Experimentacion con tecnicas de cuantizacion: util para investigadores que comparan calidad de EXL3 a 4 bpw frente a otras precisiones sobre un mismo modelo base.
- Generacion de texto asistida por estilo: para pipelines editoriales que requieran un tono concreto y bajo nivel de cliches, siempre que se valide la calidad en el dominio objetivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con 35B parametros a 4.00 bpw, el peso ronda los 17-18 GB, mas overhead de contexto y cache KV; se recomienda al menos 24 GB de VRAM para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB); en AMD, Ryzen AI Max+ 395 con 128 GB de memoria unificada segun el proyecto crucible-strix-halo.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 4 bpw y contexto contenido; en GPUs de 16 GB probablemente no sin offloading.
- Opciones de despliegue: exllamav2 / EXL3 (formato nativo), y motores compatibles con EXL3 como crucible-strix-halo; no se confirma soporte en vLLM, llama.cpp u Ollama para este formato.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos se espera un throughput por token superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gryphe_Qwen4-35B-A3B-StyleTune (EXL3 4 bpw) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (este repo) |
| Gryphe/Qwen4-35B-A3B-StyleTune (original) | 35B (la busqueda indica 57B, no confirmado) | 3B | no disponible | Apache 2.0 | Hugging Face |
| Gryphe/Qwen3.6-35B-A3B-StyleTune | 35B | 3B | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base, Alibaba) | 35B | 3B | no disponible | Apache 2.0 | Hugging Face / Alibaba Cloud Model Studio |

## Limitaciones y advertencias
- La model card del repositorio esta vacia: no hay documentacion sobre el proceso de cuantizacion, la calidad resultante ni los parametros exactos de EXL3.
- El ajuste de estilo puede degradar capacidades de razonamiento o codigo respecto al modelo base; no hay evaluaciones que lo confirmen.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado para esta variante.
- La cuantizacion a 4.00 bpw puede introducir perdida de calidad frente al modelo en precision completa; no hay comparativas publicadas.
- Idiomas soportados no confirmados; el ajuste de estilo podria estar sesgado hacia el ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el style tune deben verificarse por separado.
- Repositorio con 0 descargas y creado recientemente: no hay evidencia de uso en produccion ni validacion por la comunidad.
- La discrepancia entre 35B (nombre) y 57B (busqueda) para el modelo base debe resolverse antes de planificar el despliegue.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/isola-tropicale/Gryphe_Qwen4-35B-A3B-StyleTune-exl3-4.00bpw-h5-ng8-mb4-hq
- Modelo base (style tune de Gryphe): https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Variante anterior de Gryphe: https://huggingface.co/Gryphe/Qwen3.6-35B-A3B-StyleTune
- Documentacion de Alibaba Cloud Model Studio: https://www.alibabacloud.com/help/fr/model-studio/qwen4-35b-a3b
- Motor de inferencia EXL3 para AMD Strix Halo: https://github.com/jaedync/crucible-strix-halo/tree/main
