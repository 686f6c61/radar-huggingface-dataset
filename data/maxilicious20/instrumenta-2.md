# Maxilicious20/Instrumenta-2

## Resumen

Instrumenta-2 es un modelo de generacion de musica instrumental a partir de texto, desarrollado por el usuario Maxilicious20 y publicado bajo licencia Apache-2.0. Se construye sobre la arquitectura MusicGen (`MusicgenForConditionalGeneration`) de Meta, pero entrenado desde cero: el autor no parte de pesos preentrenados de MusicGen, sino que entrena un decodificador autorregresivo de unos 126 millones de parametros sobre audio instrumental, reutilizando como componentes congelados el codificador de texto `google-t5/t5-base` y el tokenizador de audio `facebook/encodec_32khz`.

El modelo genera hasta 20 segundos de audio mono a 32 kHz a partir de una descripcion textual en lenguaje natural. Su relevancia radica en que demuestra que es posible entrenar un generador de musica texto-a-audio funcional con hardware de consumo (una unica RTX 4060 de 8 GB de VRAM), lo que lo convierte en un caso interesante para investigadores que quieran reproducir o adaptar el pipeline sin grandes recursos de computo.

El repositorio ocupa 1,2 GB y los pesos estan en formato safetensors, con 294.507.590 parametros totales contando los componentes congelados. Es un modelo de nicho, con muy poca traccion en la comunidad (34 descargas y 0 likes en el momento de la consulta), pensado para generacion de fragmentos instrumentales cortos mas que para produccion musical completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador autorregresivo de 4 codebooks (MusicGen), con cross-attention sobre T5-base y tokenizador EnCodec 32 kHz |
| Parametros totales | 294.507.590 (incluye componentes congelados) |
| Parametros activos | No aplica (no es MoE); decodificador de aproximadamente 126M |
| Longitud de contexto | No disponible (condicionamiento por texto; generacion limitada a 20 s de audio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el codificador T5-base es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MusicGen: un decodificador Transformer autorregresivo que predice tokens de audio organizados en 4 codebooks, condicionado mediante cross-attention por embeddings de texto de T5-base (congelado) y decodificado a forma de onda con EnCodec a 32 kHz (tambien congelado). El decodificador propio tiene aproximadamente 126 millones de parametros. La generacion produce 50 fotogramas por segundo, de modo que `max_new_tokens=1003` equivale a 20 segundos de audio (frames = max_new_tokens - 3).

El entrenamiento se realizo en dos etapas: primero un preentrenamiento desde cero sobre clips de audio instrumental, y despues un ajuste supervisado (SFT) sobre pares texto-audio descriptivos. Todo el entrenamiento se llevo a cabo en una NVIDIA GeForce RTX 4060 con 8 GB de VRAM, lo que constituye el dato tecnico mas destacable del proyecto. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de musica instrumental a partir de descripciones textuales en lenguaje natural (estilo, instrumentacion, ambiente).
- Salida de audio mono a 32 kHz con duracion maxima de 20 segundos por pasada.
- Control de la generacion mediante `guidance_scale` (clasificador libre de guia) y muestreo estocastico (`do_sample`).
- Condicionamiento semantico via T5-base, lo que permite descripciones relativamente detalladas de timbre e instrumentacion.
- Integracion directa con el pipeline `text-to-audio` de la libreria `transformers`.
- No soporta voces ni estructuras de cancion con multiples secciones.
- No dispone de tool calling, capacidades de agente ni modos de razonamiento explicitos.
- Seguimiento limitado de instrucciones de tempo (BPM) o tonalidad.

## Casos de uso

- Prototipado rapido de bandas sonoras: generar fragmentos instrumentales de hasta 20 s para maquetas de videojuegos o videos, iterando prompts con distintos `guidance_scale` para explorar variaciones de estilo.
- Generacion de loops para produccion musical: crear bucles instrumentales cortos que se puedan recortar y repetir en un DAW, aprovechando la coherencia interna del modelo dentro de la ventana de 20 s.
- Investigacion y docencia sobre modelos generativos de audio: al estar entrenado desde cero en hardware de consumo, sirve como caso reproducible para estudiar el pipeline MusicGen completo (T5 + EnCodec + decodificador).
- Fine-tuning sobre dominios musicales concretos: su licencia Apache-2.0 y su tamano contenido permiten reentrenar o adaptar el decodificador a generos especificos con recursos modestos.
- Ambientacion sonora en aplicaciones interactivas: generar musica de fondo instrumental bajo demanda en funcion de parametros de escena descritos en texto.
- Generacion de datasets sinteticos de audio: producir clips instrumentales etiquetados para aumentar corpus de entrenamiento de otros modelos de clasificacion o etiquetado musical.
- Pruebas de concepto en entornos con GPU de gama media: su huella de memoria permite desplegarlo en estaciones de trabajo con una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (1,2 GB en safetensors) y los aproximadamente 126M parametros del decodificador, se espera que quepa holgadamente en GPUs consumer de 8 GB o menos, aunque no se confirma en la informacion proporcionada.
- GPU de entrenamiento documentada: NVIDIA GeForce RTX 4060 (8 GB VRAM).
- GPU recomendadas para inferencia: no especificadas; por tamano, cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente, incluyendo RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: previsiblemente si, aunque el dato no esta confirmado oficialmente.
- Opciones de despliegue: pipeline `text-to-audio` de `transformers` (documentado); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Instrumenta-2 | 294,5M totales (~126M decodificador) | 20 s de audio | Apache-2.0 | Hugging Face |
| MusicGen (Meta) | Variantes de 300M a 3.3B | Hasta 30 s (variantes grandes) | Codigo MIT, pesos CC-BY-NC | Hugging Face / GitHub |
| AudioLDM 2 | No disponible | No disponible | CC-BY-NC-SA | Hugging Face |

La comparativa se limita a estos datos porque la informacion proporcionada no incluye benchmarks ni especificaciones detalladas de los modelos alternativos. Frente a MusicGen, Instrumenta-2 destaca por su licencia permisiva (Apache-2.0) y su menor tamano, a costa de una ventana de generacion mas corta y sin capacidades vocales.

## Limitaciones y advertencias

- Duracion maxima de 20 segundos por pasada, insuficiente para canciones completas o estructuras con varias secciones.
- Disenado exclusivamente para musica instrumental: no genera voces ni letras.
- El seguimiento de instrucciones de tempo (BPM) y tonalidad es limitado, segun el propio autor.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre un dataset no descrito, puede reproducir sesgos de estilo o instrumentacion presentes en los datos.
- Riesgo de alucinacion en el sentido de generar audio incoherente o que no se corresponda con el prompt, especialmente con descripciones ambiguas.
- Idiomas soportados no documentados; el comportamiento con prompts en castellano no esta verificado.
- Aunque la licencia es Apache-2.0, el componente `facebook/encodec_32khz` tiene sus propias condiciones que conviene revisar antes de un uso comercial.
- Proyecto con muy poca validacion externa (34 descargas, 0 likes): no hay evidencia de calidad en produccion ni de estabilidad mas alla de la model card.
- No se especifican requisitos de memoria ni latencia, lo que dificulta planificar un despliegue sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxilicious20/Instrumenta-2
- Codificador de texto: https://huggingface.co/google-t5/t5-base
- Tokenizador de audio: https://huggingface.co/facebook/encodec_32khz
- Documentacion del pipeline text-to-audio de transformers: https://huggingface.co/docs/transformers/main/en/main_classes/pipelines#transformers.TextToAudioPipeline
