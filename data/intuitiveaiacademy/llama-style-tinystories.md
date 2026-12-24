# IntuitiveAIAcademy/llama-style-tinystories

## Resumen

Llama-style-tinystories es un modelo de lenguaje de tipo decoder-only de 124.288.512 parametros desarrollado por IntuitiveAIAcademy. Se trata de una reconstruccion de GPT-2 small en la que se han sustituido los bloques clasicos por los componentes que emplea Llama 3 (RoPE, RMSNorm y SwiGLU), y que se ha entrenado desde cero sobre el conjunto TinyStories, una coleccion de cuentos infantiles cortos generados por GPT-3.5 y GPT-4.

No es un modelo de Meta ni contiene pesos de Llama: es un modelo docente pensado para el curso de fundamentos de LLM de IntuitiveAIAcademy y lo bastante pequeno como para entrenarse en una sola sesion en una GPU T4 gratuita de Colab. Con 12 capas, ancho 768, 12 cabezas de query y 4 cabezas de key/value, 50.257 tokens de vocabulario (tokenizador GPT-2) y 512 tokens de longitud maxima vista en entrenamiento, su interes ahora es didactico: permite comparar arquitectonicamente un transformer estilo Llama frente a un GPT-2 clasico con el mismo presupuesto de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 124.288.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (maximo visto en entrenamiento) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en safetensors, compatibles con cuantizacion a 8 y 4 bits mediante herramientas estandar |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Otras especificaciones de arquitectura declaradas por el autor:

| Componente | Valor |
|---|---|
| Capas | 12 |
| Ancho (d_model) | 768 |
| Cabezas de query | 12 |
| Cabezas de key/value | 4 |
| Posiciones | RoPE, base 500.000 |
| Normalizacion | RMSNorm |
| Feed-forward | SwiGLU, 2.416 features |
| Sesgos | Ninguno |
| Vocabulario | 50.257 tokens (tokenizador GPT-2) |
| Embedding de entrada y capa de salida | Tabla compartida (tied embeddings) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo replica la estructura de GPT-2 small (12 capas, 768 de ancho, embeddings atados) pero adopta los componentes de Llama 3: codificacion posicional rotatoria RoPE con base 500.000, normalizacion RMSNorm, activacion SwiGLU con 2.416 features en la red feed-forward, ausencia de sesgos en las capas lineales y atencion con 12 cabezas de query frente a 4 cabezas de key/value, es decir, atencion grouped-query. El vocabulario es el del tokenizador GPT-2 (50.257 tokens), cuyos archivos provienen de openai-community/gpt2 bajo licencia MIT.

El entrenamiento parte de pesos aleatorios sobre aproximadamente 24,7 millones de tokens del dataset TinyStories. La ejecucion completa consta de 1.500 actualizaciones, con 32 ventanas de 512 tokens por actualizacion, y duro 32,9 minutos en una Colab T4. Se uso AdamW con learning rate pico de 0,0003, 100 pasos de warmup, decaimiento coseno hasta una decima parte del pico y weight decay de 0,1, con semilla 42. La perdida en la particion de validacion de TinyStories es de 1,8266, frente a 1,9744 del modelo gpt2-small-tinystories entrenado con exactamente los mismos tokens y en el mismo orden. No se emplearon tecnicas de RLHF ni DPO; el entrenamiento es puramente de modelado de lenguaje autorregresivo.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada a continuaciones de cuentos infantiles simples.
- Prosa narrativa corta con personajes y dialogos, al estilo de TinyStories.
- Continuacion de prompts (prompt completion) con el pipeline de text-generation de transformers.
- Compatible con text-generation-inference y con endpoints compatibles segun los tags del Hub.
- No dispone de modo de razonamiento, tool calling, function calling ni soporte de agentes.
- No tiene capacidades de vision, audio ni multimodalidad.
- No responde preguntas, no sigue instrucciones y no proporciona hechos.
- Multilingue: no; solo ingles.

## Casos de uso

- Docencia de fundamentos de LLM: el modelo sirve para ilustrar de forma practica las diferencias entre un transformer estilo GPT-2 y uno estilo Llama (RoPE, RMSNorm, SwiGLU, GQA) comparando dos modelos entrenados con el mismo dataset y presupuesto.
- Practica de entrenamiento en hardware gratuito: con ~24,7 millones de tokens y 32,9 minutos en una T4, es un banco de pruebas realista para que estudiantes ejecuten un ciclo completo de preentrenamiento en una sesion de Colab.
- Experimentos de scaling laws a escala reducida: permite repetir barridos de learning rate, warmup o numero de actualizaciones con coste minimo y medir el impacto en la perdida de validacion.
- Comparacion de arquitecturas con presupuesto fijo: la diferencia de perdida (1,8266 frente a 1,9744) con los mismos tokens y orden permite analizar el efecto de los componentes de Llama en un modelo de 124 millones de parametros.
- Generacion de texto de relleno para pruebas de infraestructura: sirve para validar pipelines de transformers, servidores de inferencia o integraciones de endpoints sin coste de GPU.
- Prototipado de interfaces de escritura creativa: util como base para demos de continuacion de cuentos en talleres o aplicaciones educativas, siempre con la advertencia de que la coherencia narrativa es limitada.
- Investigacion sobre tokenizacion: al usar el tokenizador GPT-2 con 50.257 tokens y un vocabulario identico al de GPT-2, facilita comparaciones controladas entre checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion reportado por el autor es la perdida en la particion de validacion de TinyStories:

| Modelo | Tokens de entrenamiento | Perdida de validacion (TinyStories) |
|---|---|---|
| IntuitiveAIAcademy/llama-style-tinystories | ~24,7 millones | 1,8266 |
| IntuitiveAIAcademy/gpt2-small-tinystories | ~24,7 millones (mismos tokens y orden) | 1,9744 |

Ambos modelos se entrenaron una sola vez con semilla 42, por lo que el autor advierte de que no es posible cuantificar la variabilidad debida a la semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) unos 0,5 GB de pesos; en fp16/bf16 alrededor de 0,25 GB. Con cuantizacion a 8 bits cabria en unos 125 MB y a 4 bits en unos 65 MB, mas la memoria del contexto (512 tokens, despreciable).
- GPU recomendadas: cualquier GPU moderna, desde una T4 (la usada por el autor para entrenar) hasta A100, H100 o RTX 4090, donde el modelo queda sobradamente holgado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada actual; tambien puede ejecutarse en CPU sin problemas.
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference (TGI) y endpoints compatibles, segun los tags del repositorio. Tambien es viable exportarlo a GGUF para llama.cpp u Ollama, aunque no hay conversiones oficiales publicadas.
- Latencia y throughput: no disponible en la informacion proporcionada. El unico dato temporal es el del entrenamiento (32,9 minutos en una T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IntuitiveAIAcademy/llama-style-tinystories | 124,3 M | 512 tokens | Ingles | MIT | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| IntuitiveAIAcademy/gpt2-small-tinystories | ~124 M (GPT-2 small) | 512 tokens en entrenamiento | Ingles | No disponible | Hugging Face |
| GPT-2 small (openai-community/gpt2) | 124 M | 1.024 tokens | Ingles (multilingue limitado) | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Ingles (principalmente) | Apache 2.0 | Hugging Face |

El rendimiento no es directamente comparable entre estos modelos salvo en el caso de gpt2-small-tinystories, donde la perdida de validacion (1,9744 frente a 1,8266) favorece al modelo estilo Llama en el mismo presupuesto de tokens. Los benchmarks de MMLU, HumanEval o GSM8K no estan publicados para ninguno de los dos modelos TinyStories de IntuitiveAIAcademy, y no cabe esperar que nombres de coherencia conversacional de modelos como TinyLlama-1.1B se alcancen con un modelo entrenado solo con cuentos.

## Limitaciones y advertencias

- Solo escribe cuentos infantiles simples en ingles; no responde preguntas, no sigue instrucciones y no aporta datos factua.
- Coherencia narrativa limitada: el autor advierte de que el modelo pierde a menudo el rastro de quien hace que, con errores de atribucion de acciones y de logica narrativa.
- Sesgos: no se ha evaluado el sesgo ni la generacion de contenido danino, por lo que no hay garantias al respecto.
- Contexto: la generacion queda limitada a 512 tokens porque el entrenamiento nunca excedio esa longitud; prompts mas largos o continuaciones mas extensas degradan el resultado.
- Alucinacion: al ser un modelo de modelado de lenguaje puro sin alineacion, no debe usarse para informacion factual ni se puede asumir veracidad.
- Uso comercial: la licencia MIT lo permite, pero su naturaleza docente y su bajo rendimiento lo hacen inadecuado para producir contenido en produccion.
- Advertencia de seguridad: el modelo no es un modelo de Meta ni contiene pesos de Llama; el nombre hace referencia al estilo arquitectonico, no a un producto oficial.
- Dataset: TinyStories procede de textos generados por GPT-3.5 y GPT-4 y se publica bajo CDLA-Sharing-1.0, una licencia distinta de la MIT del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IntuitiveAIAcademy/llama-style-tinystories
- Modelo de comparacion: https://huggingface.co/IntuitiveAIAcademy/gpt2-small-tinystories
- Curso de Intuitive AI Academy: https://www.intuitiveai.academy
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Notebook de entrenamiento y comparacion: https://colab.research.google.com/drive/1oyD_irlotxTKFGtKLHTrQHT05fJFwzhX
- Paper de Llama 3: https://arxiv.org/abs/2407.21783
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- Tokenizador GPT-2: https://huggingface.co/openai-community/gpt2
