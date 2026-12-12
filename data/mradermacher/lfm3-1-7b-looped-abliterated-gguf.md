# mradermacher/LFM3-1.7B-Looped-Abliterated-GGUF

## Resumen

LFM3-1.7B-Looped-Abliterated-GGUF es una cuantizacion estatica en formato GGUF del modelo OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated, publicada por el usuario mradermacher. Se trata de una version "abliterated" (es decir, con las capas de rechazo eliminadas mediante tecnicas de abliteracion) del modelo LFM3 de 1.700 millones de parametros de Liquid AI, sobre el que se ha aplicado ademas una modificacion de tipo "looped transformer". El resultado es un modelo conversacional sin censura, orientado a generacion de texto en ingles y distribuido bajo licencia Apache 2.0.

El modelo base cuenta con 1.972.198.720 parametros segun los pesos en safetensors, lo que lo situa en la categoria de modelos pequenos aptos para inferencia en hardware de consumo. La cuantizacion la realiza mradermacher, un conocido mantenedor de cuantizaciones GGUF en Hugging Face, y ofrece un abanico de tipos que van desde Q2_K (0,9 GB) hasta f16 (4,1 GB), pasando por Q4_K_M, Q5_K_M y Q8_0, entre otros.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un mismo artefacto: un modelo de la familia LFM3 (Liquid AI), una modificacion arquitectonica "looped" y un proceso de abliteracion que elimina las salvaguardas de alineamiento. Esto lo hace interesante para investigacion sobre robustez, estudios de sesgo y experimentacion con modelos sin restricciones, pero tambien plantea advertencias importantes para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de Liquid AI) con modificacion "looped"; detalles exactos no disponibles |
| Parametros totales | 1.972.198.720 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un LFM3 de Liquid AI, una familia de modelos transformer de proposito general. La variante concreta incorpora una modificacion "looped transformer", que segun la nomenclatura del autor implica alguna forma de reutilizacion o bucle de capas, aunque la model card no detalla la implementacion exacta ni el numero de repeticiones. Sobre esa base se ha aplicado abliteracion, una tecnica que identifica y neutraliza las direcciones de activacion asociadas al rechazo de peticiones, dando lugar a un modelo "uncensored".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La model card de la cuantizacion es puramente tecnica y se limita a listar los ficheros GGUF generados y a remitir a la pagina del modelo base. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal mas alla de la mencion al tag "looped-transformer".

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Modelo "uncensored" y "abliterated": no aplica las capas de rechazo tipicas de los modelos alineados, por lo que responde a peticiones que otros modelos rechazarian.
- Razonamiento basico y generacion de codigo propios de un modelo de 1.700 millones de parametros (sin datos de benchmarks que lo confirmen).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo `language` de la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion.

## Casos de uso

- Investigacion sobre alineamiento y abliteracion: el modelo permite estudiar como la eliminacion de las capas de rechazo afecta a la distribucion de respuestas, comparando con el modelo base original en tareas controladas.
- Experimentacion con arquitecturas "looped": util para analizar el impacto de la modificacion looped en calidad y latencia frente a un transformer convencional del mismo tamano.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el autor necesita un modelo que no filtre temas sensibles.
- Prototipado rapido en local: con cuantizaciones Q4_K_M de 1,3 GB, se puede ejecutar en portatiles y GPUs de gama baja para pruebas de concepto de chatbots.
- Analisis de sesgos y seguridad: al carecer de salvaguardas, sirve como caso extremo para evaluar sistemas de moderacion y filtros de contenido en pipelines de produccion.
- Educacion e investigacion academica: estudio de las diferencias entre modelos alineados y no alineados en tareas de razonamiento y generacion de codigo, con la ventaja de un modelo pequeno y facil de desplegar.
- Evaluacion de cuantizaciones: la variedad de tipos GGUF (de Q2_K a f16) permite medir la degradacion de calidad segun la cuantizacion en un modelo de ~2B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB (Q2_K), 1,3 GB (Q4_K_M), 1,7 GB (Q6_K), 2,2 GB (Q8_0) y 4,1 GB (f16), sin contar el espacio para el contexto KV cache.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son mas que suficientes. El modelo es viable incluso en GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales, incluidas las de gama de entrada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (oobabooga) y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que se recomienda llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion. En un modelo de ~2B parametros con cuantizacion Q4_K_M se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Looped-Abliterated-GGUF (este) | 1,97B | no disponible | apache-2.0 | GGUF | Abliterated, looped, solo ingles |
| OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated | 1,97B | no disponible | apache-2.0 | safetensors | Modelo base sin cuantizar |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE) | no disponible | no disponible | GGUF | Alternativa abliterated de mayor tamano |
| Qwen3.8-9B-Distill-uncensored-heretic | 9B | no disponible | no disponible | GGUF | Alternativa uncensored de mayor tamano |

La comparativa se limita a modelos de la misma familia de cuantizaciones de mradermacher y a alternativas "uncensored" mencionadas en la busqueda. No se dispone de datos de rendimiento para comparar calidad entre ellos.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de las capas de rechazo implica que puede generar contenido danino, ofensivo o ilegal sin filtros. No es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de ~2B parametros, la tasa de alucinacion es elevada en tareas de conocimiento factual; no se han publicado evaluaciones al respecto.
- Limitacion de idioma: el campo `language` solo declara ingles; el rendimiento en castellano u otros idiomas es incierto y probablemente deficiente.
- Limitacion de contexto: no se ha documentado la longitud de contexto del modelo; no se debe asumir una ventana grande.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede entrar en conflicto con legislaciones locales y con las politicas de plataformas de despliegue.
- Caveat de produccion: la modificacion "looped" no esta documentada en detalle, lo que dificulta evaluar su impacto real en calidad y estabilidad; se recomienda validacion exhaustiva antes de cualquier uso serio.
- Sin datos de benchmarks ni de composicion del dataset: imposible evaluar sesgos conocidos o calidad de forma objetiva con la informacion disponible.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/LFM3-1.7B-Looped-Abliterated-GGUF
- Modelo base: https://huggingface.co/OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/LFM3-1.7B-Looped-Abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LFM3-1.7B-Looped-Abliterated-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
