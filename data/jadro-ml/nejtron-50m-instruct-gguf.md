# Jadro-ML/Nejtron-50M-Instruct-GGUF

## Resumen

Nejtron-50M-Instruct-GGUF es la distribucion en formato GGUF de Nejtron-1-50M-Instruct, un modelo de lenguaje conversacional de 51,9 millones de parametros desarrollado por Jadro ML. Se trata de un modelo entrenado desde cero sobre historias infantiles sencillas (estilo TinyStories) y ajustado posteriormente con aproximadamente 20.000 conversaciones simples en ingles, orientado a generar respuestas basicas de chat y cuentos cortos.

Su relevancia radica en su tamano extremadamente reducido: los archivos cuantizados ocupan entre 10,4 MB y 104,1 MB, lo que permite ejecutarlo en el navegador (como en chat.jadroml.com con el archivo Q4_K_M) o en hardware muy limitado mediante llama.cpp, LM Studio u Ollama. Es un caso de estudio de modelos pequenos entrenados con datos sinteticos y de la degradacion progresiva de calidad segun el nivel de cuantizacion.

El modelo esta publicado bajo licencia Apache 2.0 y solo soporta ingles. No dispone de datos publicados sobre arquitectura interna, longitud de contexto o resultados numericos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 51.919.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer (numero de capas, dimensiones, mecanismo de atencion). Se sabe que el modelo base se entreno desde cero sobre historias infantiles sencillas (el tag indica TinyStories y el paper asociado es arXiv:2305.07759), y que despues se ajusto con unas 20.000 conversaciones simples en ingles. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion.

Las cuantizaciones (excepto F16 y Q8_0) se generaron con una importance matrix calculada sobre 1.500 de las conversaciones de entrenamiento. La tabla de tokens se mantiene a mayor precision en todas las variantes, lo que explica que los bits por peso reales sean superiores a los que sugiere el nombre del tipo de cuantizacion. Los archivos incluyen la plantilla de chat y se detienen en `<|end|>`; no anaden el token `<s>` al inicio del prompt, tal como se entreno el modelo.

## Capacidades

- Generacion de texto conversacional basica: saludos, respuestas a preguntas simples y consejos sencillos.
- Generacion de cuentos cortos e historias infantiles simples.
- Chat multi-turno limitado, condicionado por la ventana de contexto no documentada.
- Soporte de plantilla de chat integrada en los archivos GGUF.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Monolinguee en ingles; no se documenta soporte multilingue.

## Casos de uso

- Chat de demostracion en navegador: el archivo Q4_K_M (32,2 MB) se ejecuta integramente en el cliente mediante llama.cpp compilado a WebAssembly, como en chat.jadroml.com, sin instalacion ni backend.
- Prototipado y pruebas de pipelines de generacion de texto: su tamano minimo permite validar integraciones con llama.cpp, LM Studio u Ollama en cuestion de segundos y con recursos despreciables.
- Generacion de cuentos infantiles cortos: el modelo fue entrenado sobre historias sencillas, por lo que produce relatos breves coherentes dentro de ese dominio acotado.
- Educacion e investigacion sobre cuantizacion: la coleccion cubre todos los tipos de cuantizacion de llama.cpp hasta 1 bit, lo que permite estudiar la degradacion de calidad por nivel de compresion (de IQ2_XXS, que aun conversa, a Q1_0, roto).
- Aplicaciones embebidas con presupuesto de memoria minimo: variantes de 15-30 MB caben en microcontroladores con suficiente RAM o en entornos sin GPU.
- Evaluacion comparativa de modelos pequenos: sirve como referencia para estudiar el efecto de los datos de entrenamiento frente al tamano del modelo en tareas de generacion de historias.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card incluye graficas (no tabuladas) que indican que los modelos base de la familia Nejtron 1 escriben historias simples de forma comparable a otros modelos entrenados con historias y mejor que GPT-2, pero que en benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA) puntuan cerca del azar. En tareas de chat, la model card senala que Nejtron 1 queda por detras de otros modelos comparados (evaluacion manual de 30 preguntas por modelo Instruct, sin resultados numericos disponibles).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en todas las variantes; desde 10,4 MB (Q1_0) hasta 104,1 MB (F16) solo para pesos, mas la cache KV y el overhead del runtime.
- GPU recomendadas: cualquier GPU, incluida una RTX 4090, A100 o H100, aunque el modelo no las aprovecha; tambien funciona en CPU.
- Cabe en cualquier GPU consumer, incluso integradas, y en Raspberry Pi o dispositivos similares.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, y cualquier aplicacion basada en llama.cpp; el archivo Q4_K_M se ejecuta en navegador via WebAssembly.
- Latencia y throughput estimados: no disponibles. Por el tamano (51,9M de parametros) se espera generacion de decenas a cientos de tokens por segundo en CPU moderna, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-50M-Instruct-GGUF | 51,9M | no disponible | en | Apache 2.0 | GGUF |
| GPT-2 (124M) | 124M | 1.024 tokens | en | MIT | safetensors, GGUF (via conversiones) |
| TinyStories-33M (modelos de referencia del paper) | ~33M | no disponible | en | no disponible | no disponible |

La model card compara cualitativamente a los modelos base de Nejtron 1 con otros modelos entrenados en historias y con GPT-2, indicando mejor calidad en generacion de historias que GPT-2 y rendimiento cercano al azar en benchmarks estandar para ambos. No se dispone de comparativas numericas detalladas con alternativas concretas.

## Limitaciones y advertencias

- Conocimiento del mundo real muy limitado: en benchmarks estandar (HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA) el modelo puntua cerca del azar.
- Alto riesgo de alucinacion y de perdida de coherencia en conversaciones largas o temas fuera del dominio de historias infantiles.
- Solo ingles; no hay soporte documentado de otros idiomas.
- En chat queda por detras de modelos comparables segun la evaluacion manual del autor.
- Las cuantizaciones extremas degradan gravemente la calidad: IQ1_M e IQ1_S olvidan su identidad ("I am the Mosk Cloud"), y Q2_0 y Q1_0 estan rotos (word salad y repeticion de una palabra).
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- No apto para tareas de produccion que requieran precision factual, razonamiento, codigo o multilingue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-50M-Instruct-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Demo en navegador: https://chat.jadroml.com
- Paper TinyStories: https://arxiv.org/abs/2305.07759
