# Enkodo01/wikilm-100m

## Resumen

wikilm-100m es un modelo de lenguaje de 100,7 millones de parametros entrenado desde cero por el autor independiente Enkodo01 sobre la Wikipedia en ingles exclusivamente. Forma parte del proyecto wikilm, cuyo objetivo es construir modelos de lenguaje pequenos paso a paso para estudiar el entrenamiento cuando los datos son limitados. Es el modelo mas grande de esa familia y se distribuye con la arquitectura de Llama, por lo que carga directamente con transformers.

El modelo emplea una arquitectura transformer decoder-only de 12 capas y anchura 768, con atencion de 12 cabezas de consulta que comparten 4 cabezas clave/valor, MLP SwiGLU de tamano oculto 2048, normalizacion RMSNorm e embedding atado a la capa de salida. El contexto es de 2048 tokens y el tokenizador es un BPE a nivel de byte de 32.768 tokens entrenado sobre Wikipedia.

Su relevancia es fundamentalmente metodologica: demuestra que un modelo de 100 millones de parametros puede entrenarse en una unica RTX 4090 en aproximadamente 23 horas y alcanzar un bits per byte de 0,881 en validacion, muy por debajo de GPT-2 124M (1,094) en el dominio de Wikipedia. No obstante, el propio autor advierte que esta ventaja refleja el ajuste al dominio de entrenamiento y no una superioridad general: en los benchmarks estandar, GPT-2 y Pythia-160M superan al modelo en todas las tareas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 100.682.496 (100,7M); 75,5M sin el embedding |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Llama: 12 capas, anchura 768, atencion con 12 cabezas de consulta que comparten 4 cabezas clave/valor (GQA), embeddings rotatorios (RoPE), MLP SwiGLU con tamano oculto 2048, RMSNorm sin sesgos y embedding atado a la capa de salida. El tokenizador es un BPE a nivel de byte de 32.768 tokens entrenado sobre Wikipedia.

El entrenamiento uso el volcado de Wikipedia en ingles de noviembre de 2023 (dataset `wikimedia/wikipedia`, `20231101.en`), excluyendo paginas de desambiguacion, articulos de menos de 500 caracteres, duplicados exactos y secciones finales como Referencias. El split de entrenamiento contiene 4.040 millones de tokens, sobre los que el modelo realizo 2,5 epocas (10.100 millones de tokens procesados) en 19.260 pasos de 2^19 tokens. La tasa de aprendizaje se mantiene en 2e-3 durante 2 epocas y decae a 2e-4 en los ultimos 3.852 pasos, siguiendo un schedule warmup-stable-decay (1 - sqrt). El optimizador combina Muon para las matrices internas de los bloques y AdamW para el embedding y las normas. Las secuencias de 2048 tokens se construyen empaquetando articulos de extremo a extremo, manteniendo la atencion dentro de cada articulo. Todo el entrenamiento se ejecuto en una unica RTX 4090 en bf16 durante aproximadamente 23 horas.

## Capacidades

- Generacion de texto en ingles con estilo enciclopedico, continuando texto a partir de un prefijo.
- Modelo base sin ajuste por instrucciones: no responde preguntas ni sigue instrucciones.
- Razonamiento factual limitado: en 169 hechos escritos a mano, situa la respuesta correcta en primer lugar entre las respuestas de la misma relacion en el 73% de los casos (frente al 58% de GPT-2 124M y el 10% por azar).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Token especial `<|eos|>` al inicio de cada texto, que separa articulos durante el entrenamiento.

## Casos de uso

- Investigacion sobre entrenamiento con datos limitados: el modelo y su codigo permiten reproducir y extender los experimentos de ablacion del proyecto wikilm sobre como afectan las decisiones de arquitectura y schedule cuando el corpus es pequeno.
- Estudio de ajuste al dominio: sirve como caso controlado para medir cuanto mejora un modelo cuando se entrena exclusivamente sobre el dominio de evaluacion (Wikipedia), comparando el bpb de validacion con modelos de proposito general.
- Generacion de texto enciclopedico sintetico: puede producir parrafos con estilo de Wikipedia para tareas de aumento de datos o pruebas de pipelines, siempre que no se requiera veracidad factual.
- Baseline para modelos pequenos: util como referencia de 100M parametros en experimentos academicos de eficiencia de entrenamiento en hardware de consumo.
- Docencia y divulgacion: su tamano reducido y su entrenamiento en una sola GPU lo hacen adecuado para explicar el ciclo completo de entrenamiento de un LLM.
- Pruebas de infraestructura de inferencia: al cargar con transformers y ocupar 0,4 GB, es util para validar despliegues de text-generation-inference o entornos de evaluacion antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Bits per byte en el split de validacion (12.949 articulos reservados):

| Modelo | Val bpb |
|---|---:|
| GPT-2 124M | 1,094 |
| wikilm-100m | 0,881 |

Precision zero-shot en porcentaje, con los prompts de lm-evaluation-harness de EleutherAI:

| Modelo | Datos de entrenamiento | LAMBADA | HellaSwag (norm) | ARC-Easy | PIQA | BLiMP |
|---|---|---:|---:|---:|---:|---:|
| wikilm-100m | Wikipedia, 10,1B tokens | 25,4 | 29,1 | 40,2 | 56,2 | 74,8 |
| GPT-2 124M | WebText, 40 GB | 33,7 | 31,3 | 43,9 | 63,1 | 82,5 |
| Pythia-160M | the Pile, 300B tokens | 33,6 | 30,6 | 44,9 | 61,2 | 78,3 |

En la tarea de hechos escritos a mano (169 casos), el modelo acierta la respuesta correcta en primer lugar en el 73% de los casos, frente al 58% de GPT-2 124M y el 10% esperado por azar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en bf16 para los pesos (100,7M parametros); con cache KV para 2048 tokens el uso total se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna; el entrenamiento se realizo en una RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (carga directa), text-generation-inference (el modelo declara compatibilidad con endpoints), y conversion a GGUF para llama.cpp u Ollama no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| wikilm-100m | 100,7M | 2048 | CC BY-SA 4.0 | Val bpb 0,881 en Wikipedia; LAMBADA 25,4 |
| GPT-2 124M | 124M | 1024 | MIT (pesos publicados por OpenAI) | LAMBADA 33,7; HellaSwag 31,3; PIQA 63,1 |
| Pythia-160M | 160M | 2048 | Apache 2.0 | LAMBADA 33,6; HellaSwag 30,6; PIQA 61,2 |

wikilm-100m es el mas pequeno de los tres y el unico entrenado exclusivamente sobre Wikipedia. Su ventaja en bits per byte se limita al dominio de entrenamiento; en el resto de benchmarks queda por detras de GPT-2 124M y Pythia-160M. Su licencia CC BY-SA 4.0 es mas restrictiva que la MIT o Apache 2.0 de los alternativas.

## Limitaciones y advertencias

- Alucinacion factual severa: el autor documenta que el texto generado suena a Wikipedia pero inventa los hechos con frecuencia (por ejemplo, atribuye el diseno de la Torre Eiffel a Jean Nouvel).
- Modelo base sin ajuste por instrucciones: continua texto y no responde preguntas; en los fenomenos de BLiMP basados en preguntas esta al nivel del azar.
- Solo ingles y estilo enciclopedico, con conocimiento limitado a noviembre de 2023 y los sesgos y lagunas de Wikipedia.
- Ventana de contexto de solo 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Licencia CC BY-SA 4.0: impone obligaciones de atribucion y comparticion bajo la misma licencia, lo que puede ser incompatible con usos comerciales cerrados.
- Modelo de investigacion: el autor indica explicitamente que no esta pensado para ninguna aplicacion en produccion.
- Sin datos publicados sobre cuantizacion ni sobre rendimiento en despliegues de alta concurrencia.

## Enlaces

- Hugging Face: https://huggingface.co/Enkodo01/wikilm-100m
- Repositorio del proyecto wikilm: https://github.com/Enkodo01/wikilm
- Dataset de entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- lm-evaluation-harness de EleutherAI: https://github.com/EleutherAI/lm-evaluation-harness
