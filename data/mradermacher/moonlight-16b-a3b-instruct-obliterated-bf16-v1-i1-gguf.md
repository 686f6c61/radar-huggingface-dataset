# mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF

## Resumen

Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF es una cuantizacion en formato GGUF del modelo Moonlight-16B-A3B-Instruct, publicada por el usuario mradermacher. El repositorio contiene unicamente los pesos cuantizados derivados del checkpoint BF16 original alojado en la cuenta OBLITERATUS, no una model card tecnica independiente. El nombre "OBLITERATED" sugiere una modificacion o ablation del modelo base original, aunque el autor no documenta en que consiste dicho proceso.

El modelo subyacente, Moonlight-16B-A3B, es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 16.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la convencion de nomenclatura "A3B". Esta orientado a instrucciones y tareas de razonamiento y generacion de texto. La relevancia de esta publicacion concreta reside en que ofrece el modelo en multiples niveles de cuantizacion GGUF, lo que permite su despliegue en hardware de consumo mediante llama.cpp u Ollama.

No obstante, la informacion disponible es muy limitada: no se especifican licencia, idiomas soportados, contexto, datos de entrenamiento ni resultados de benchmarks. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,1 GB, coherente con un conjunto de cuantizaciones de un modelo MoE pequeno en terminos de pesos activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, segun nomenclatura del modelo base |
| Parametros totales | 19.707.762 (dato reportado en safetensors del repo; el nombre indica 16B, discrepancia no aclarada) |
| Parametros activos | Aproximadamente 3B (por la denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (derivado de BF16 safetensors) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es de tipo mixture-of-experts, con 16.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El sufijo "Instruct" indica un ajuste fino supervisado orientado a seguir instrucciones, presumiblemente con tecnicas de alineacion como RLHF o DPO, aunque no se documenta el proceso exacto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el contexto nativo ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La variante "OBLITERATED" sugiere una modificacion del checkpoint original, posiblemente una ablation de capas o pesos, pero el autor no describe en que consiste ni que efectos tiene sobre el comportamiento del modelo. Las cuantizaciones se generaron con version 2 del proceso de cuantizacion y con imatrix (matriz de importancia), segun los metadatos del README.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, heredadas del modelo base Moonlight-16B-A3B-Instruct.
- Razonamiento multi-paso y respuesta a prompts conversacionales, segun el ajuste instruct.
- Capacidades de codigo y matematicas no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Nota: el proceso "OBLITERATED" puede alterar o degradar capacidades respecto al modelo original; no se documenta su alcance.

## Casos de uso

- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, util para prototipado offline sin dependencia de APIs.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que permite medir la degradacion de calidad frente al BF16 original en tareas de generacion y razonamiento.
- Experimentacion con modelos MoE: al tener solo ~3B parametros activos, es adecuado para estudiar el comportamiento de arquitecturas MoE en entornos con recursos limitados.
- Investigacion sobre ablations: si "OBLITERATED" implica una modificacion de pesos, el modelo puede usarse para estudiar el impacto de dicha ablation en tareas concretas, siempre comparando con el checkpoint original.
- Generacion de texto asistida en entornos aislados: por su tamano reducido en cuantizacion baja (Q2_K, IQ2), puede ejecutarse en CPU para tareas de borrador o resumen en sistemas sin GPU.
- Fine-tuning ligero sobre la base cuantizada: aunque GGUF no es ideal para entrenamiento, puede servir como referencia para destilar comportamiento en modelos mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para un modelo MoE de ~16B totales, las cuantizaciones Q4_K_M rondarian los 9-10 GB, IQ2_XXS los 5-6 GB y Q6_K los 13-14 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones altas; RTX 3060/4060 Ti (12-16 GB) para Q4; GPUs con 8 GB para IQ2/IQ3.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones, gracias a los ~3B parametros activos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, el throughput deberia ser superior al de un denso de 16B, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Moonlight-16B-A3B-Instruct-OBLITERATED (este) | ~16B (19,7M reportados) | ~3B | no disponible | no disponible | GGUF |
| Moonlight-16B-A3B-Instruct (original) | 16B | ~3B | no disponible | no disponible | safetensors |
| Mixtral 8x7B Instruct | 46,7B | ~12,9B | 32k | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | 14,3B | ~2,7B | 32k | Apache 2.0 | safetensors, GGUF |

La comparativa con el checkpoint original es la mas relevante, ya que permite evaluar el efecto de la cuantizacion y del proceso "OBLITERATED". Frente a Mixtral y Qwen-MoE, este modelo ofrece un perfil de parametros activos similar al de Qwen1.5-MoE, pero sin datos publicos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se documentan licencia, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad para produccion.
- El proceso "OBLITERATED" no esta descrito; puede implicar degradacion de capacidades o comportamientos no deseados respecto al modelo original.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion publicada.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden identificar sesgos especificos.
- Restricciones de licencia para uso comercial: no disponibles; se desconoce si el modelo base permite uso comercial.
- Discrepancia en el numero de parametros: el campo safetensors reporta 19.707.762, muy inferior a los 16B del nombre, lo que sugiere un error de metadatos o un subconjunto de pesos; conviene verificar antes de desplegar.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia de que las cuantizaciones funcionen correctamente.
- Contexto e idiomas no confirmados: no se puede garantizar soporte multilingue ni ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1-i1-GGUF
- Checkpoint original BF16: https://huggingface.co/OBLITERATUS/Moonlight-16B-A3B-Instruct-OBLITERATED-BF16-v1
