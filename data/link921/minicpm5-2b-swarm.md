# link921/MiniCPM5-2B-Swarm

## Resumen
MiniCPM5-2B-Swarm es un ajuste fino por LoRA del modelo openbmb/MiniCPM5-2B, un transformer tipo LlamaForCausalLM de 2.57B parametros con vocabulario de 130.560 tokens y 128K de contexto. Lo publica el usuario link921 dentro del experimento SmolSwarm, una receta abierta para inyectar trazas de colaboracion multiagente (tablero compartido y llamadas a herramientas) en modelos pequenos. El corpus es el subconjunto `full_24k` de HuggingFaceSwarms/FineSwarms-Math: 2.595 trayectorias de entrenamiento (38,83M tokens) y 136 de validacion (2,14M tokens), separadas por `problem_id`.

El problema que aborda es llevar capacidades de trabajo en enjambre (publicar y leer mensajes en un tablero, invocar herramientas) a un modelo de 2B que se entrena en una unica GPU de 24 GB. Es relevante porque demuestra un criterio de publicacion transparente: el autor informa tanto de las mejoras (perdida de validacion en distribucion de 0,5381 a 0,4362; cifra de perplexidad 1,7128 a 1,5468) como de los retrocesos en un arnes de corto alcance (Team@4 baja del 29,2% al 21,9%). Es un checkpoint de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo LlamaForCausalLM (heredada de MiniCPM5-2B) |
| Parametros totales | Aproximadamente 2,57B (segun la model card del autor) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K (heredada de MiniCPM5-2B) |
| Tipos de cuantizacion | No se distribuyen variantes cuantizadas; pesos en BF16. El modelo es compatible con cuantizacion posterior mediante herramientas externas, pero no se documenta en la model card |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, fusionado tras LoRA) |

## Arquitectura y entrenamiento
La base es `openbmb/MiniCPM5-2B`, un transformer denso de ~2,57B parametros con vocabulario de 130.560 tokens y ventana de 128K. El ajuste se realizo con LoRA en BF16 (`r=32`, `alpha=64`) sobre todas las capas lineales (`q/k/v/o/gate/up/down`) y, posteriormente, los adaptadores se fusionaron en pesos BF16 independientes; no se han publicado detalles sobre la composicion del preentrenamiento de la base ni sobre si hubo RLHF o DPO.

El entrenamiento usa exact assistant-only loss masking: solo se supervisan los tokens del propio agente (bloques con etiquetas think, respuestas, llamadas `<function>` y `<|im_end|>`), mientras que las intervenciones de los companeros y las salidas de herramientas se enmascaran con `-100`. Las llamadas a herramientas se renderizan con el `chat_template.jinja` nativo de MiniCPM5-2B, en formato XML `<function name="..."><param name="...">...</param></function>`, con verificacion de ida y vuelta al 100% sobre 50 filas y 1.245 llamadas. La separacion de conjuntos por `problem_id` evita filtracion entre entrenamiento y validacion.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla de chat nativa.
- Razonamiento matematico de competicion (el corpus de entrenamiento es FineSwarms-Math y la evaluacion OOD usa MathArena/smallmath).
- Soporte de llamadas a herramientas mediante esquema estilo OpenAI (`board_post`, `board_read`, `run_python`) renderizado con `apply_chat_template`.
- Comportamiento multiagente: publicar y leer en un tablero compartido dentro de politicas tipo enjambre.
- Modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking=False`.
- Ejecucion de codigo Python como herramienta (siempre que el arnes externo la proporcione; el modelo no ejecuta codigo por si mismo).
- Multi-turno y contexto largo (hasta 128K en la arquitectura base), aunque no se han publicado pruebas especificas de recuperacion a largo plazo tras el ajuste.
- No dispone de vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada al ingles declarado en la model card.

## Casos de uso
- Resolucion colectiva de problemas matematicos: varios agentes con este checkpoint publican pasos intermedios en un tablero (`board_post`) y leen los resultados de los companeros (`board_read`), lo que en pruebas OOD multiplica por dos la proporcion de agentes que postean (del 38,5% al 77,1%). Requiere un arnes con rondas suficientes.
- Generacion de codigo asistida por ejecucion: el modelo puede emitir llamadas `run_python` y reutilizar la salida para corregir sus pasos, integr Puede encajarse en pipelines de evaluacion automatizada donde el arnes controle sandboxing y limites de tokens.
- Prototipado de arquitecturas de agentes en un portatil con GPU de 24 GB: el autor lo entreno en ese hardware, de modo que sirve para iterar sobre disenos de enjambre (tableros, rondas, presupuesto de tokens) sin infraestructura de cluster.
- Evaluacion de tecnicas de destilacion cruzada por LoRA: permite reproducir la comparativa entre perdida de validacion en distribucion y degradacion en arneses OOD, util para investigacion metodologica.
- Asistente matematico de un solo agente en contextos de baja latencia: con `enable_thinking=False` y presupuestos de 512-768 tokens, la precision Solo se mantuvo en el 25,0%, igual que la base, para consultas aritmeticas o de nivel escolar.
- Componente interno de un simulador de comunicacion multiagente: el incremento de publicaciones (de 1,88 a 4,12 por problema) lo hace util como generador de trazas colaborativas para analisis o para generar datos sinteticos.
- Enrutamiento por herramientas en flujos de automatizacion: la plantilla XML `<function>` verifica en ida y vuelta, por lo que puede usarse para probar parser de tool calling propios antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Perdida de validacion en distribucion (FineSwarms-Math, 136 problemas no vistos, enmascarado assistant-only, `max_seq_length=24.576`, CE fragmentada en `lm_head`):

| Modelo | eval_loss | Perplexity | Cambio relativo |
|---|---:|---:|---:|
| openbmb/MiniCPM5-2B (base) | 0,5381 | 1,7128 | — |
| MiniCPM5-2B-Swarm | 0,4362 | 1,5468 | −18,9% |

Evaluacion fuera de distribucion (MathArena/smallmath, subconjunto estratificado de 24 problemas, niveles 1-6; arnes local `max_rounds=4`, 768 tokens en Solo y 640 en Team@4, `temperature=0.7`, `top_p=0.95`, `enable_thinking=False`):

| Metodo | MiniCPM5-2B (base) | MiniCPM5-2B-Swarm |
|---|---:|---:|
| Solo | 25,0% | 25,0% |
| Team@4 (media de 4 agentes) | 29,2% | 21,9% |
| Majority@4 | 41,7% | 33,3% |
| Pass@4 | 45,8% | 33,3% |
| Tokens medios de salida en Solo | 648,6 | 751,7 |
| Tokens medios de salida en Team@4 | 4.547,2 | 4.978,1 |

Comportamiento en tablero (Team@4): porcentaje de agentes que publican al menos una vez aumenta del 38,5% al 77,1% y las publicaciones por problema pasan de 1,88 a 4,12. En contra, bajo el arnes local de 4 rondas y 640 tokens, `board_read` cae del 43,8% al 10,4%. La model card indica que los datos restantes de esa tabla quedaron truncados en el texto extraido.

## Requisitos de hardware
- VRAM estimada: los pesos BF16 de un modelo de ~2,57B parametros rondan los 5 GB en disco y en memoria; el repositorio ocupa 5,0 GB. La KV cache depende del contexto: con 128K tokens completos y un vocabulario de 130.560, la memoria de atencion crece de forma proporcional a la longitud efectiva, por lo que el contexto maximo no es viable en GPU de consumo sin tecnicas de cache comprimida.
- GPU recomendadas: card como la A100/H100 o L40S para contexto completo; en el arnes de evaluacion del autor, una GPU de portatil de 24 GB fue suficiente para entrenar y evaluar con presupuestos de 640-768 tokens.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en BF16 para inferencia de contexto corto; en GPU de 16 GB o menos sera necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: `transformers` (libreria declarada, con `trust_remote_code=True`), text-generation-inference y endpoints compatibles segun los tags; el formato safetensors permite conversion a llama.cpp/Ollama y vLLM, aunque la model card no aporta recetas ni pesos GGUF publicados.
- Latencia y throughput: no se han publicado mediciones. Los unicos datos relacionados son las medias de tokens generados: 751,7 por respuesta en Solo y 4.978,1 por ejecucion Team@4 en el arnes OOD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Swarm (este) | ~2,57B | 128K | eval_loss 0,4362 en FineSwarms-Math; Solo 25,0% en smallmath OOD | Apache 2.0 | Hugging Face, sin cuantizaciones |
| openbmb/MiniCPM5-2B | ~2,57B | 128K | eval_loss 0,5381 en FineSwarms-Math; Solo 25,0%; Team@4 29,2% | Apache 2.0 | Hugging Face, es el modelo base |
| SmolSwarm-9B (citado por el autor) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Referencia nombrada; no se aportan cifras |
| Alternativas de ~2B (p. ej. familia Qwen2.5) | No disponible en la informacion | No disponible | No disponible | No disponible | No se documenta comparativa en la model card |

## Limitaciones y advertencias
- Es una publicacion de investigacion y experimento: el autor la etiqueta explicitamente como "Research & Experiment Release" y no como modelo oficial SmolSwarm.
- Degradacion en arneses de corto alcance: en el arnes local de 4 rondas y 640 tokens, Team@4 cae del 29,2% al 21,9%, Majority@4 del 41,7% al 33,3% y Pass@4 del 45,8% al 33,3%.
- Sesgo de comportamiento: el modelo gasta el presupuesto de tokens publicando en el tablero antes de leer a sus companeros y concluir, lo que hunde `board_read` del 43,8% al 10,4%.
- Evaluacion con muestra muy pequena (24 problemas) y sin `enable_thinking`, por lo que los porcentajes tienen alta varianza.
- Parametros no verificados: Hugging Face indica que el recuento de parametros es de alcance no verificado; el dato de 2,57B procede de la model card del autor.
- Idioma: solo ingles declarado; no hay evaluacion en castellano y el comportamiento fuera del ingles no esta documentado.
- Alucinacion: no se han publicado tasas; al ser un ajuste por SFT sobre trayectorias sinteticas de enjambre, existe riesgo de imitar el estilo del corpus (publicaciones en tablero, etiquetas think) aunque la pregunta no lo requiera.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset tienen sus propios terminos que conviene revisar. Se recomienda citar y validar con la base (openbmb/MiniCPM5-2B) antes de desplegar en produccion.
- Requiere `trust_remote_code=True` en `transformers`, lo que implica ejecutar codigo del repositorio.
- Dataset de entrenamiento derivado de competiciones matematicas: puede presentar sesgo hacia problemas de estilo competicion y hacia el formato XML de herramientas de MiniCPM5.
- Cero descargas y cero likes en el momento de la consulta: sin comunidad que haya validado el checkpoint.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/link921/MiniCPM5-2B-Swarm
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Receta SmolSwarm: https://github.com/huggingface/smol-swarm
- Dataset de evaluacion OOD: https://huggingface.co/datasets/MathArena/smallmath
