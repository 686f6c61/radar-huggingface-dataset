# DLTAI/DLT-Chat-Thai-Talk-98M

## Resumen
DLT-Chat-Thai-98M es un modelo de lenguaje conversacional en tailandes desarrollado por DLTAI, entrenado desde cero ("from-scratch") sobre la arquitectura GPT-2 de tipo decoder-only. Con 97.933.824 parametros (97,9 millones), 12 capas, 768 dimensiones de ocultas y ventana de contexto de 768 tokens, esta disenado para mantener charlas casuales multi-turno en tailandes con un formato de chat muy especifico.

El modelo se distribuye en safetensors en FP16 y en GGUF (F16 y Q8_0), con licencia Apache 2.0, y esta pensado para aprendizaje y demostracion de entrenamiento desde cero en una lengua poco representada en los corpus de preentrenamiento habituales. Su autor advierte explicitamente de que no sirve como fuente de hechos, ni para calculos, codigo o decisiones medicas, legales o financieras: el modelo puede equivocarse, inventar contenido, escribir con faltas o responder fuera de lugar.

Su relevancia actual es metodologica y de investigacion mas que de producto: muestra que es viable entrenar y afinar un chat en tailandes con un presupuesto minimo (una ventana de 768 tokens y 80 tokens de generacion recomendados) y con cuantizaciones aptas para dispositivos moviles, incluido Termux. No obstante, su utilidad esta acotada a conversacion superficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, entrenado desde cero |
| Parametros totales | 97.933.824 (97,9 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 tokens |
| Tipos de cuantizacion | FP16 (safetensors); GGUF F16 y Q8_0 |
| Idiomas soportados | Tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Detalles adicionales de arquitectura: 12 capas, 12 cabezas de atencion, hidden size 768, FFN 3072, vocabulario de 16.000 tokens con tokenizacion BPE a nivel de byte.

## Arquitectura y entrenamiento
El modelo es una pila de 12 bloques transformer decoder-only con atencion causal, 12 cabezas y un MLP de 3072 unidades, siguiendo la configuracion clasica de GPT-2 pero con un vocabulario reducido de 16.000 tokens BPE byte-level para el tailandes. No emplea atencion lineal, capas recurrentes, MoE ni decodificacion especulativa: es una implementacion convencional de GPT-2 sin innovaciones de eficiencia.

El entrenamiento consta de tres fases segun la model card: (1) preentrenamiento desde cero con aproximadamente 40.000 conversaciones en tailandes con alto nivel de frases repetidas; (2) un entrenamiento adicional para que el modelo aprenda a detenerse despues de cada respuesta, cerrando con el token especial de fin; (3) un ajuste supervisado (SFT) con 8.000 conversaciones refinadas extraidas de los datos originales, mas unas 1.400 muestras de reformulacion/peticion de disculpa cuando no sabe algo. No se menciona RLHF ni DPO.

El formato de chat es obligatorio y muy rigido: los turnos se construyen con `<|end|>importante: el autor usa el token especial end delante del texto del usuario, seguido de la etiqueta "AI:" para la respuesta, y cada turno se separa con ese mismo token; el modelo para cuando genera el token de fin. Si se introduce otro formato, las respuestas degeneran.

## Capacidades
- Generacion de texto conversacional en tailandes, turno a turno, con control de parada mediante el token especial de fin.
- Estilo de chat informal con sistema de apelacion y cortesia en tailandes ("ครับ", "นะครับ"), que aparece en los ejemplos de la card.
- Respuestas breves acotadas a los 80 tokens nuevos recomendados, con temperatura 0,3-0,6, top_k 40 y repetition penalty 1,1.
- Reconocimiento de contexto multi-turno muy limitado: la ventana es de 768 tokens en total.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, matematica, generacion de codigo fiable, vision ni audio.
- Capacidades multilingues: solo tailandes; no hay evidencia de manejo de otros idiomas.
- No tiene modo de "pensamiento" ni etiquetas think.

## Casos de uso
- Prototipado de chat conversacional en tailandes: permite levantar un servicio de chat experimental con el formato de la card y la plantilla de chat incluida en el repositorio, sirviendo para validar pipeline de inferencia en tailandes antes de pasar a un modelo mayor.
- Investigacion sobre entrenamiento desde cero para lenguas de bajos recursos: util como base reproducible para comparar tecnicas de tokenizacion BPE byte-level, fases de SFT y parada por token especial en la practica.
- Aprendizaje con llama.cpp y Termux: la card documenta explicitamente su ejecucion en llama-server, incluido Android via Termux, con GGUF F16 o Q8_0; sirve para entender cómo compilar, servir y ajustar parametros de muestreo en entornos moviles.
- Pruebas de cuantizacion GGUF: al ser un modelo de 98M, se puede usar como banco de pruebas para evaluar calidad relativa FP16 frente a Q8_0 y para medir efectos de temperature, top_k y repetition penalty sin gran coste computacional.
- Demostraciones educativas de chat template: ideal para mostrar a estudiantes de NLP cómo un chat template rigido condiciona el comportamiento del modelo y por qué el modelo falla si se ignora la plantilla.
- Generacion de respuestas de ocio y disculpas controladas: la model card indica que el SFT incluyo unas 1.400 muestras para pedir perdon cuando no se sabe algo; se puede usar como ejemplo de que un ajuste pequeno modifica un comportamiento de rechazo, aunque el autor avisa que no siempre lo aplica.
- Fine-tuning posterior de bajo coste en tailandes: sus 98M parametros se adaptan con LoRA en una sola GPU consumer, y puede emplearse como punto de partida para tareas concretas del dominio tailandes (aunque no hay evidencia publicada de ello).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas similares; solo muestra ejemplos cualitativos de respuestas reales generadas sin muestreo aleatorio, en los que el modelo responde con cortesia a saludos y quejas y pide disculpas ante preguntas sobre agujeros negros o sumas basicas.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,2 GB en FP16 (98M parametros a 2 bytes), ~0,1 GB en Q8_0 y ~0,4 GB con buffers de contexto vecinales; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integrada. Cualquier RTX, incluso de gamas bajas, ejecuta el modelo sin problemas.
- Cabe sobradamente en GPU consumer (RTX 3060, 4060, 4070, 4090, etc.) y en smartphones via Termux con llama.cpp. Con 98M parametros el coste en memoria es minimo.
- Opciones de despliegue: llama.cpp / llama-server (documentado por el autor, con soporte Termux), llama.cpp derivados como PocketPal, y Transformers (AutoModelForCausalLM y AutoTokenizer). Tambien aparece en los tags endpoints_compatible y text-generation-inference.
- Latencia y throughput: no se han publicado mediciones. La longitud de secuencia esta acotada a 768 tokens y el max_new_tokens recomendado es 80, lo que limita el coste cada turno.
- Configuracion recomendada (segun el autor): temperatura 0,3-0,6, top_k 40, repetition penalty 1,1 (valores menores de 1 producen bucles), max new tokens 80, contexto 768, system prompt vacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Observaciones |
|---|---|---|---|---|---|
| DLT-Chat-Thai-98M | 97,9M | 768 | Tailandes | Apache 2.0 | Entrenado desde cero en GPT-2, chat casual |
| GPT-2 small | 124M | 1024 | Ingles | Apache 2.0/MIT segun version | Muy superior en corpus, pero no entrenado para chat ni tailandes |
| SmolLM2-135M | ~135M | 2048 | Ingles | Apache 2.0 | Modelo pequeno moderno de HuggingFace; sin tailandes |
| Modelos tailandeses tipo Typhoon | no disponible | no disponible | Tailandes | no disponible | Existen modelos tailandeses de mayor tamano, pero no hay datos comparables en la informacion disponible |

No hay comparativa cuantitativa disponible; las cifras de los modelos alternativos pertenecen a modelos conocidos de referencia y no deben interpretarse como comparacion de rendimiento con DLT-Chat-Thai-98M.

## Limitaciones y advertencias
- La model card advierte en mayusculas: solo para charla casual y aprendizaje. No usar para buscar hechos, calcular, escribir codigo ni para decisiones de salud, legales, financieras o de seguridad.
- Conocimiento del mundo practicamente inexistente: responde solo a lo que se parece al dominio de los datos de entrenamiento.
- Memoria conversacional deficiente: olvida lo dicho en turnos anteriores, agravado por la ventana de 768 tokens.
- Respuestas incorrectas, inventadas, con errores ortograficos o fuera de la pregunta, segun el propio autor.
- No pide disculpas de forma consistente cuando no sabe algo; a veces alucina en lugar de declinar.
- Los estilos de despedida y la personalidad no son estables.
- No ha habido una evaluacion de seguridad sistematizada.
- El formato de chat es obligatorio: si no se usa `<|end|>` y el prefijo "AI:" con la plantilla del repositorio, las respuestas se corrompen. En aplicaciones de chat (PocketPal u otras) hay que configurar la app para que use la plantilla del archivo GGUF y no la suya propia.
- Solo tailandes; sin soporte de otros idiomas, codigo, matematicas ni tool calling.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias de calidad y seguridad del autor hacen desaconsejado cualquier despliegue comercial sin evaluacion adicional.

## Enlaces
- Hugging Face: https://huggingface.co/DLTAI/DLT-Chat-Thai-98M
- Repositorio oficial de pesos y archivos GGUF: https://huggingface.co/DLTAI/DLT-Chat-Thai-98M/tree/main
- Autor: DLTAI (https://huggingface.co/DLTAI)
- Documentacion de llama.cpp (inferencia mencionada en la card): no disponible (sin enlace directo en la informacion proporcionada)
