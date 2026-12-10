# abhirajratna/anlp-a2-moe-v3

## Resumen

ANLP A2 Part 1 variant v3 es un modelo de traduccion automatica neuronal desarrollado por el usuario abhirajratna en el contexto de una asignatura de procesamiento de lenguaje natural (ANLP). Se trata de un transformer decoder-only entrenado desde cero para traducir vietnamita a ingles y japones a ingles, y forma parte de una serie de cinco modelos que solo difieren en la capa feed-forward, de modo que sirve como experimento controlado para comparar arquitecturas densas frente a variantes de mezcla de expertos (MoE).

El modelo emplea una capa MoE con cuatro expertos enrutados y seleccion top-2, con router en float32, sobre un transformer de 8 capas, dimension de modelo 512 y 8 cabezas de atencion. Cuenta con 33,6 millones de parametros totales y 25,2 millones activos por token, con un vocabulario compartido de 16.384 tokens BPE a nivel de byte para los tres idiomas (vietnamita, japones e ingles).

Su relevancia es fundamentalmente academica y experimental: demuestra que un modelo de escala muy reducida, entrenado con apenas 114 millones de tokens en 3 epocas, puede alcanzar BLEU de 43,79 en vietnamita-ingles y 34,07 en japones-ingles sobre el split de test del dataset de tripletas. Sirve como referencia para estudiar el efecto de la capa FFN en MoE frente a alternativas densas dentro de un mismo presupuesto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capa feed-forward MoE (4 expertos enrutados, top-2) |
| Parametros totales | 33.579.520 |
| Parametros activos | 25.190.912 por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | vietnamita, japones, ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimension de modelo 512 y 8 cabezas de atencion. La innovacion principal reside en la capa feed-forward: en lugar de una FFN densa, utiliza una capa de mezcla de expertos con 4 expertos enrutados, seleccion top-2 y anchura oculta de 512 por experto. El router opera en float32 para mayor estabilidad numerica durante el entrenamiento. El vocabulario es de 16.384 tokens con BPE a nivel de byte, compartido entre vietnamita, japones e ingles, lo que evita fragmentaciones especificas por idioma y reduce el tamano del embedding.

El entrenamiento se realizo desde cero sobre el dataset belumind/en-vi-ja-curated-500k-triplets, con 114.291.660 tokens no-pad en 3 epocas y 9.933 pasos, con una tasa de aprendizaje maxima de 0,001. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un entrenamiento supervisado de traduccion con el formato de entrada `<|vi|> fuente <|en|>` o `<|ja|> fuente <|en|>`, tras el cual el modelo genera la traduccion y el token `<|eos|>`. El codigo de carga se distribuye en el directorio `code/part1/` del repositorio.

## Capacidades

- Traduccion vietnamita a ingles y japones a ingles con formato de prompt explicito mediante tokens de idioma.
- Generacion autoregresiva de texto en ingles como idioma de destino.
- Capacidad multilingue limitada a los tres idiomas del vocabulario compartido (vi, ja, en).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito (thinking mode), vision ni audio.
- El modelo esta disenado exclusivamente para la tarea de traduccion; no se ha evaluado en otras tareas generativas segun la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica del japones al ingles: el modelo puede procesar parrafos completos con el prefijo `<|ja|>` y generar la traduccion en ingles, adecuado para pipelines de localizacion de documentacion donde el japones es el idioma fuente.
- Traduccion de resenas y contenido generado por usuarios de vietnamita a ingles: util en plataformas de comercio electronico o foros que reciben contenido en vietnamita y necesitan moderacion o analisis en ingles.
- Prototipado de sistemas de traduccion en entornos academicos: su tamano reducido (33,6 M de parametros, repositorio de 0,1 GB) permite iterar rapidamente en experimentos de investigacion sobre arquitecturas MoE sin requerir infraestructura de GPU de gama alta.
- Generacion de datos sinteticos de traduccion para aumento de datasets: el modelo puede traducir grandes volumenes de texto vi→en y ja→en para crear corpus paralelos adicionales en tareas de entrenamiento posteriores.
- Evaluacion comparativa de arquitecturas FFN: al formar parte de una serie de cinco variantes que solo difieren en la capa feed-forward, sirve para estudios controlados sobre el impacto de MoE frente a FFN densa en tareas de traduccion de baja escala.
- Traduccion en tiempo real de mensajes cortos en aplicaciones de chat: con 25,2 M de parametros activos por token, la inferencia es ligera y puede ejecutarse en CPU o GPU consumer para traducir mensajes individuales vi→en o ja→en.
- Integracion en pipelines de preprocesamiento multilingue: el modelo puede normalizar contenido en vietnamita o japones a ingles antes de pasarlo a otros sistemas de NLP que solo operan en ingles.

## Benchmarks y rendimiento

Resultados sobre el split de test de 24.792 tripletas (49.584 traducciones), segun la model card:

| Metrica | vi→en | ja→en | Global |
|---|---|---|---|
| Perplejidad (tokens objetivo) | 3,375 | 4,327 | 3,821 |
| BLEU (greedy) | 43,79 | 34,07 | 38,97 |
| chrF (greedy) | 63,67 | 58,21 | 60,94 |

Firma sacreBLEU: `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.6.0`. No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la traduccion (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (33,6 M de parametros en fp32 ocupan aproximadamente 134 MB; en fp16 unos 67 MB), mas el coste del tokenizador y buffers de activacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al ser un modelo con codigo propio (directorio `code/part1/`) y pesos safetensors, el despliegue requiere cargar el modelo con `load_pretrained` del repositorio y el tokenizador con la libreria `tokenizers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abhirajratna/anlp-a2-moe-v3 | 33,6 M totales / 25,2 M activos | no disponible | MoE top-2, 4 expertos, decoder-only | no disponible | Hugging Face |
| Otros modelos de la serie ANLP A2 (variantes v1-v5) | no disponible | no disponible | FFN densa u otras variantes MoE | no disponible | Referenciados en la model card como parte de la misma serie |
| Modelos de traduccion vi→en y ja→en de escala reducida (p. ej. MarianMT) | no disponible en la informacion | no disponible | Transformer encoder-decoder | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento. La comparativa mas directa es con las otras cuatro variantes de la serie ANLP A2, que comparten arquitectura, datos y presupuesto de entrenamiento y solo difieren en la capa feed-forward.

## Limitaciones y advertencias

- Modelo de escala muy reducida (33,6 M de parametros) entrenado con 114 M de tokens; su calidad en dominios especializados o textos largos no esta documentada.
- Solo traduce hacia ingles; no soporta traduccion inversa (en→vi, en→ja) ni entre vietnamita y japones directamente.
- La longitud de contexto no esta especificada, lo que impide garantizar el comportamiento en documentos largos.
- No se especifica la licencia, por lo que el uso comercial queda en un limbo legal hasta que el autor la defina.
- Riesgo de alucinacion y de traducciones inexactas en terminologia tecnica o culturalmente especifica, dado el limitado presupuesto de entrenamiento.
- El formato de entrada es estricto (tokens `<|vi|>` o `<|ja|>` seguidos de la fuente y `<|en|>`), lo que exige respetar el esquema para obtener resultados correctos.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset curado de tripletas, puede heredar sesgos de dominio y de genero presentes en el corpus.
- El despliegue requiere cargar codigo propio del repositorio, lo que anade complejidad frente a modelos compatibles con ecosistemas estandar como transformers o vLLM.
- No hay garantias de soporte a largo plazo ni mantenimiento del repositorio, al tratarse de un artefacto academico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhirajratna/anlp-a2-moe-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
- Repositorio de codigo: incluido en el directorio `code/part1/` del propio repositorio de Hugging Face
- Paper, blog o demo: no disponible en la informacion proporcionada
