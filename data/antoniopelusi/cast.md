# antoniopelusi/cast

## Resumen

CAST (Character-Awaiting Small Transformer) es un modelo de lenguaje pequeño de 105.426.432 parámetros, entrenado desde cero por antoniopelusi sobre el conjunto de datos CAST-dataset. Es un modelo base en inglés sin identidad propia, disenado para ser especializado en un personaje mediante fine-tuning: el autor publica la version base y nueve variantes convertidas en personajes (Beethoven, Caesar, Cleopatra, Hermione, Martin Luther King, Newton, Socrates, Spartacus y Voldemort).

Arquitectonicamente es un transformer decoder-only de 14 capas con un tamano oculto de 768, 12 cabezas de atencion (64 dimensiones por cabeza), activaciones GELU con capa feed-forward de 4x el tamano oculto, Pre-LayerNorm y embeddings rotatorios (RoPE). Su longitud de contexto es de 1.472 tokens y emplea un vocabulario de 8.192 tokens BPE a nivel de byte que incluye los tokens especiales `|pad|`, `|im_start|` e `|im_end|`.

Su relevancia radica en dos factores practicos: por un lado, la publicacion de los pesos en GGUF y su compatibilidad con Ollama y llama.cpp permite ejecutarlo en CPU o en cualquier GPU domestica; por otro lado, la existencia de una demo de chat que funciona integramente en el navegador y el hecho de que todas las materias primas (dataset, codigo de entrenamiento y log completo) sean publicas lo convierten en un caso de estudio riguroso de entrenamiento from-scratch de modelos pequenos. El modelo base se distribuye bajo licencia Apache 2.0, mientras que los modelos de personaje se limitan a uso no comercial mediante CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX), Pre-LayerNorm, RoPE |
| Parametros totales | 105.426.432 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.472 tokens |
| Tipos de cuantizacion | F16 (matrices en float16, resto en float32); Q4_0 para los modelos de personaje (bloques de 32 valores de 4 bits + escala por bloque, LayerNorm y sesgos en float32) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 para el modelo base; CC BY-NC 4.0 para los nueve modelos de personaje |
| Formato de pesos | GGUF (cast-F16.gguf y cast-Q4_0_&lt;character&gt;.gguf); tambien safetensors segun las etiquetas del repositorio |

Detalle adicional: capas 14, hidden size 768, 12 cabezas de atencion con head size 64, feed-forward con GELU a 4x hidden size, embeddings de entrada y salida atados (tied), vocab de 8.192 tokens BPE a nivel de byte con token de pad y tokens de ChatML. Tamano del repositorio: 1.0 GB. Fichero base F16: 224 MB; cada fichero de personaje Q4_0: 64 MB.

## Arquitectura y entrenamiento

CAST es un transformer decoder-only con la disposicion de GPT-NeoX: 14 capas, proyecciones de atencion y feed-forward con sesgo, normalizacion Pre-LayerNorm y codificacion posicional mediante RoPE. Los embeddings de entrada y de salida estan atados. En el GGUF los sesgos de atencion y feed-forward exigidos por GPT-NeoX se almacenan como ceros y el embedding atado se guarda duplicado, por lo que herramientas que cuentan tensores reportan mas de 105.426.432 parametros. El modelo genera token a token prediciendo la continuacion de una conversacion escrita con la plantilla ChatML (`<|im_start|>role`, salto de linea, mensaje, `<|im_end|>`, salto de linea) y termina generando `<|im_end|>`.

El entrenamiento se realizo integramente desde cero sobre CAST-dataset en dos etapas. La etapa 1 se ejecuto sobre texto, historias y algunas conversaciones, alcanzando una loss de validacion de 2.113 al final. La etapa 2 se centro principalmente en conversaciones, con una pequena repeticion (replay) de texto e historias, cerrando con una loss de validacion de 2.164, lo que corresponde a una perplejidad de aproximadamente 8.7. No se menciona en la informacion disponible el uso de RLHF ni DPO, ni el numero exacto de tokens de entrenamiento. El codigo de entrenamiento y el log completo (`training.log`) estan publicados en el repositorio de GitHub del autor.

Los modelos de personaje se obtuvieron por fine-tuning del modelo base sobre los ficheros de personaje de CAST-dataset (nueve personajes). El entrenamiento se ejecuta en precision completa y el resultado se convierte a Q4_0, con matrices de peso en bloques de 32 valores de 4 bits mas una escala por bloque, y vectores de LayerNorm y sesgos en float32.

## Capacidades

- Generacion de texto en ingles en formato conversacional con plantilla ChatML y parada explicita mediante el token `<|im_end|>`.
- Modelo base sin identidad, pensado como punto de partida para fine-tuning hacia un rol o personaje concreto.
- Nueve variantes de personaje ya entrenadas: Beethoven, Caesar, Cleopatra, Hermione, Martin Luther King, Newton, Socrates, Spartacus y Voldemort.
- Capacidad multilingue: no, el modelo solo soporta ingles.
- Soporte de tool calling o function calling: no disponible; no se documenta en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento se centra en conversacion de un solo turno o multi-turno corto con plantilla ChatML.
- Vision, audio y modo de razonamiento explicito: no disponibles.
- Compatibilidad con ecosistema Ollama y llama.cpp gracias al formato GGUF y a la arquitectura GPT-NeoX.
- Demo de chat ejecutable integramente en el navegador.

## Casos de uso

- Personajes conversacionales ligeros: los nueve modelos fine-tuned permiten desplegar un bot con voz de personaje concreto (Newton, Socrates, Beethoven, etc.) en un fichero de 64 MB, ejecutable con `ollama run antoniopelusi/cast:<personaje>`.
- Aplicaciones de chat en el navegador: la demo oficial demuestra que el modelo base puede correr en el cliente sin backend, algo util para prototipos interactivos o paginas estaticas donde no se quiere exponer una API.
- Educacion y demostraciones de entrenamiento from-scratch: con dataset, codigo de entrenamiento y `training.log` publicos, el modelo sirve como ejercicio reproducible para cursos de NLP y para ensenar el ciclo completo de preentrenamiento mas fine-tuning.
- Generacion de dialogos sinteticos en ingles: al estar entrenado especificamente sobre conversaciones con plantilla ChatML, puede utilizarse para producir pares de dialogo en ingles con estructura controlada de roles.
- Base para fine-tuning de nicho: por su tamano (105 M de parametros) y su licencia Apache 2.0, es viable afinar el modelo base en una GPU domestica para un dominio restringido antes de decidir si se necesita un modelo mayor.
- Despliegue en entornos sin GPU: al existir versiones GGUF, puede ejecutarse en CPU con llama.cpp o Ollama para tareas de chat de baja concurrencia donde la latencia no es critica.
- Banco de pruebas de cuantizacion: dispone de pesos F16 y Q4_0 para el mismo modelo base, lo que permite comparar perdida de calidad entre cuantizaciones en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos de calidad son las losses de validacion:

| Etapa | Loss de validacion | Perplejidad |
|---|---|---|
| Etapa 1 (texto, historias y algunas conversaciones) | 2.113 | no disponible de forma explicita |
| Etapa 2 (mayoritariamente conversaciones, con replay) | 2.164 | aproximadamente 8.7 |

No se proporcionan datos de MMLU, HumanEval, GSM8K ni de ninguna otra bateria estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero base F16 ocupa 224 MB, de modo que en F16 las necesidades de memoria son inferiores a 1 GB y el modelo cabe en cualquier GPU moderna; cada modelo de personaje en Q4_0 ocupa 64 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no se requiere A100, H100 ni similares. Tambien es viable ejecutarlo en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales e incluso en hardware integrado, dado que el fichero mas grande pesa 224 MB.
- Opciones de despliegue: Ollama (`ollama run antoniopelusi/cast` y sus tags de personaje), llama.cpp (el fichero GGUF usa la arquitectura GPT-NeoX), y la demo web del autor que ejecuta el modelo en el navegador.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni descripciones de modelos alternativos concretos, por lo que la comparativa se limita a los parametros conocidos de CAST frente a alternativas del mismo orden de tamano. Los valores de rendimiento de los modelos alternativos no estan disponibles en la informacion proporcionada y no se inventan.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| CAST (antoniopelusi) | 105.426.432 | 1.472 tokens | Apache 2.0 (base); CC BY-NC 4.0 (personajes) | GGUF en Hugging Face, Ollama, demo web | Loss 2.164 en validacion (ppl ~8.7); sin benchmarks publicos |
| Modelos SLM comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto muy corta (1.472 tokens), lo que restringe conversaciones multi-turno largas y el procesamiento de documentos extensos.
- Unico idioma soportado: ingles; no hay evaluacion ni entrenamiento documentado en castellano u otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al tratarse de un modelo de 105 M de parametros entrenado desde cero, la fidelidad factual no esta garantizada y el autor advierte implicitamente que los modelos de personaje son imitaciones entrenadas sobre datos de conversacion.
- Licencia de los nueve modelos de personaje: CC BY-NC 4.0, solo uso no comercial, porque parte de sus datos de entrenamiento tiene esa restriccion. Solo el modelo base es Apache 2.0.
- Sesgos: no se documenta ningun analisis de sesgos en la informacion proporcionada; al entrenarse sobre un dataset propio y conversacional, el modelo puede heredar las caracteristicas y sesgos de ese corpus.
- Comportamiento de chat ligado a la plantilla: el modelo espera el formato ChatML con tokens especiales concretos; un uso fuera de esa plantilla puede producir generaciones degeneradas.
- Los ficheros GGUF de GPT-NeoX almacenan sesgos de atencion y feed-forward a cero y duplican el embedding atado, por lo que herramientas de conteo de tensores informan de mas de 105.426.432 parametros; hay que tenerlo en cuenta si se automatiza el inventario de pesos.
- El autor senala explicitamente que el recuento de parametros no esta verificado y que no debe inferirse el tamano de los pesos ni la VRAM a partir de el; en esta ficha se han usado los tamanos de fichero documentados en la model card.
- No hay soporte documentado de tool calling ni de agentes, por lo que no es adecuado para pipelines de automatizacion que requieran llamadas a funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniopelusi/cast
- Dataset CAST-dataset: https://huggingface.co/datasets/antoniopelusi/cast-dataset
- Demo de chat en el navegador: https://antoniopelusi.github.io/cast/
- Repositorio de codigo y log de entrenamiento: https://github.com/antoniopelusi/cast
- Licencia CC BY-NC 4.0 de los modelos de personaje: https://creativecommons.org/licenses/by-nc/4.0/
- Ficheros de personaje del dataset: https://huggingface.co/datasets/antoniopelusi/cast-dataset
