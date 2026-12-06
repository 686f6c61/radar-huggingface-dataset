# mradermacher/gpt2-small-gutenberg.0.instruct-GGUF

## Resumen

`gpt2-small-gutenberg.0.instruct-GGUF` es una cuantizacion estatica en formato GGUF del modelo `vparkash/gpt2-small-gutenberg.0.instruct`, publicada por el usuario mradermacher. Se trata de un modelo derivado de GPT-2 Small (163.043.328 parametros) afinado sobre el corpus Gutenberg y orientado a tareas de instruccion y uso de herramientas (tool use), con un enfasis particular en el uso de calculadora. El modelo original fue desarrollado por vparkash y esta etiquetado con las capacidades `tool-use` y `calculator`.

El modelo es relevante por su tamano reducido (163 millones de parametros) y su licencia MIT, lo que lo hace adecuado para experimentacion, prototipado rapido y despliegue en entornos con recursos limitados. Al estar cuantizado en GGUF, puede ejecutarse en CPU y en GPUs de consumo mediante llama.cpp u Ollama, sin necesidad de hardware especializado. No obstante, su tamano y arquitectura lo limitan a tareas muy acotadas y no debe compararse con modelos de instruccion modernos de mayor escala.

Esta ficha se centra en la version cuantizada publicada por mradermacher, que ofrece 12 variantes de cuantizacion (desde Q2_K hasta f16) con tamanos que van de 0,2 GB a 0,4 GB. La informacion disponible sobre el modelo base es limitada: no se detallan datos de entrenamiento, composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 Small) |
| Parametros totales | 163.043.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (GPT-2 Small estandar: 1024 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura corresponde a GPT-2 Small, un transformer decoder-only con 12 capas, 12 cabezas de atencion y una dimension de embedding de 768. El modelo base `vparkash/gpt2-small-gutenberg.0.instruct` fue afinado sobre el corpus Gutenberg (dominio publico en ingles) y posteriormente ajustado para instrucciones y uso de herramientas, segun indican las etiquetas `tool-use` y `calculator`. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal de esta publicacion es la cuantizacion estatica realizada por mradermacher, que genera versiones optimizadas para inferencia en llama.cpp. No se han publicado cuantizaciones ponderadas o con imatrix para este modelo; el autor indica que podrian no estar disponibles. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles, limitada por el tamano del modelo (163M parametros).
- Uso de herramientas (tool use) y function calling, segun las etiquetas del modelo.
- Capacidad especifica de calculadora, indicada en las etiquetas del modelo.
- Razonamiento multi-paso y agentes: no confirmado; el tamano del modelo sugiere capacidades muy limitadas en este ambito.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.
- Razonamiento matematico y generacion de codigo: no confirmado; probablemente muy limitado.

## Casos de uso

- Prototipado de pipelines de tool calling: el modelo puede emplearse para validar la integracion de llamadas a funciones y calculadoras en entornos de desarrollo, gracias a su etiqueta `tool-use` y su reducido tamano.
- Experimentacion educativa con modelos GPT-2: util para demostrar el funcionamiento de transformers decoder-only y tecnicas de instruccion en cursos y talleres, con un coste computacional minimo.
- Despliegue en dispositivos de bajos recursos: al ocupar entre 0,2 y 0,4 GB en GGUF, puede ejecutarse en CPU, Raspberry Pi o moviles mediante llama.cpp, para tareas de generacion de texto muy acotadas.
- Generacion de texto creativo en ingles sobre dominio publico: el ajuste sobre Gutenberg puede producir texto con estilo literario clasico, aunque con coherencia limitada.
- Banco de pruebas para cuantizacion: sirve para comparar la calidad de distintas cuantizaciones GGUF (Q2_K frente a Q8_0) en un modelo pequeno y de licencia permisiva.
- Filtrado y clasificacion de texto simple: puede usarse como baseline en tareas de NLP de baja complejidad en ingles, siempre que no se requiera alta precision.
- Demostraciones de inferencia local con Ollama o llama.cpp: ideal para tutoriales sobre despliegue de modelos GGUF sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB (Q2_K) y 0,4 GB (f16); en la practica, menos de 1 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (GTX 1050, RTX 3060, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera alta velocidad en CPU y GPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gpt2-small-gutenberg.0.instruct-GGUF (este) | 163M | no disponible | MIT | GGUF | Hugging Face |
| GPT-2 Small original | 124M | 1024 | MIT | safetensors, GGUF | Hugging Face |
| DistilGPT-2 | 82M | 1024 | MIT | safetensors | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2048 | Apache 2.0 | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo para este modelo. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre Gutenberg (texto literario historico en ingles), puede reflejar sesgos culturales y de epoca del corpus; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: alto, dado el reducido tamano del modelo y la falta de datos sobre su ajuste; no es fiable para tareas factuales.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, aunque GPT-2 Small estandar soporta 1024 tokens.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; sin embargo, el modelo base podria tener condiciones adicionales no documentadas.
- Caveats para produccion: no recomendado para aplicaciones en produccion que requieran coherencia, precision o seguridad; su uso adecuado es experimental y educativo.
- No se han publicado cuantizaciones ponderadas o con imatrix; la calidad de las cuantizaciones bajas (Q2_K, Q3_K_S) puede degradarse notablemente.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/gpt2-small-gutenberg.0.instruct-GGUF
- Modelo base: https://huggingface.co/vparkash/gpt2-small-gutenberg.0.instruct
- Pagina de resumen de mradermacher para este modelo: https://hf.tst.eu/model#gpt2-small-gutenberg.0.instruct-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia de TheBloke sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
