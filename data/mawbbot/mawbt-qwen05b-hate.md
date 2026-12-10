# mawbbot/mawbt-qwen05b-hate

## Resumen

mawbt-qwen05b-hate es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-0.5B, desarrollado por mawbbot (MawbT / MawbSwarm) dentro de una cadena automatizada de adaptadores especializados por tarea. Su funcion es la clasificacion de toxicidad en tres clases discretas: discurso de odio dirigido a un grupo protegido, lenguaje ofensivo sin grupo objetivo y texto neutro. El modelo no genera texto libre: dado un fragmento corto de texto (tipicamente un tuit), emite un unico digito entre 1 y 3 que codifica la clase predicha.

El adaptador se presenta como el undecimo de una familia de LoRA ortogonales entre si (sentimiento, ABSA, emocion, rating, topico, tipo de pregunta, identificacion de idioma, intencion, resumen), lo que lo convierte en una pieza de un pipeline de moderacion de contenido mas amplio. Se entrena sobre el dataset `mawbbot/hate_speech_coarse`, derivado de `tdavidson/hate_speech_offensive`, con 3000 ejemplos de entrenamiento y 60 de validacion disjunta.

La relevancia practica del modelo es limitada por su tamano (base de 0,5 mil millones de parametros) y por su dominio de aplicacion restringido a ingles y a una taxonomia de tres clases. Aun asi, su licencia MIT y su bajo coste de inferencia lo hacen util como componente ligero de filtrado previo en sistemas de moderacion, siempre que se respete estrictamente el formato de prompt con el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=8, alpha=16) |
| Parametros totales | 0,5 mil millones (modelo base Qwen/Qwen2.5-0.5B); adaptador LoRA de rango bajo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (max_len de entrenamiento); contexto nativo del base no especificado en la informacion disponible |
| Tipos de cuantizacion | no especificado en la model card; el base Qwen2.5-0.5B admite fp16 y cuantizaciones de la comunidad (GGUF, AWQ, GPTQ) no documentadas para este adaptador |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 montado sobre Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento se realizo en precision mixta fp16 con gradient checkpointing, batch de 2 y longitud maxima de 384 tokens, durante 1500 pasos, alcanzando una perdida final de 0,0074 en aproximadamente 2423 segundos sobre una NVIDIA Quadro P2200 (arquitectura Pascal). No se documenta el uso de RLHF ni DPO; el ajuste es supervisado sobre pares prompt-respuesta de un solo digito.

La innovacion tecnica principal no esta en la arquitectura sino en el protocolo de entrenamiento e inferencia: el adaptador se entreno con la plantilla de chat de Qwen, de modo que el turno de usuario es `HEAD + "TEXT: <texto>"`. La model card advierte explicitamente que la inferencia debe envolver el prompt con `apply_chat_template` exactamente igual que en entrenamiento; un prompt sin plantilla degrada la salida a continuacion de texto libre en lugar de emitir el digito de clase. El dataset de entrenamiento contiene 3000 ejemplos (1000 por clase, barajados) y el holdout disjunto 60 ejemplos (20 por clase).

## Capacidades

- Clasificacion de toxicidad en tres clases: discurso de odio (1), lenguaje ofensivo (2) y neutro (3), emitida como un unico digito.
- Deteccion de discurso de odio dirigido a grupos protegidos por raza, religion, genero, orientacion sexual, discapacidad o nacionalidad.
- Distincion entre lenguaje ofensivo generico (profanidad, insultos sin grupo objetivo) y discurso de odio dirigido.
- Clasificacion de textos cortos, tipicamente publicaciones de redes sociales o tuits.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No soporta vision, audio ni modalidades distintas de texto.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Moderacion previa de comentarios en foros y redes sociales: el adaptador clasifica cada mensaje en una de las tres categorias de toxicidad antes de pasarlo a un moderador humano o a un filtro automatico, aprovechando su bajo coste de inferencia (base de 0,5B) para procesar grandes volumenes en tiempo real.
- Filtrado de conjuntos de datos de entrenamiento: se puede usar para etiquetar y descartar ejemplos toxicos de corpus de texto antes de entrenar otros modelos, con la ventaja de que su taxonomia de tres clases es directamente accionable.
- Triaje en sistemas de atencion al usuario: clasificar mensajes entrantes de usuarios para derivar los casos de discurso de odio a un equipo de confianza y seguridad, y los de lenguaje ofensivo a un flujo de moderacion estandar.
- Investigacion en deteccion de discurso de odio: como linea base ligera y reproducible para comparar contra modelos de mayor tamano en experimentos academicos sobre el dataset `tdavidson/hate_speech_offensive`.
- Componente de un pipeline de clasificacion multi-tarea: al ser ortogonal a los otros diez adaptadores de la familia MawbT, puede combinarse con ellos (sentimiento, emocion, intencion) para enriquecer el analisis de cada mensaje con multiples etiquetas.
- Pre-filtrado en produccion con recursos limitados: al caber en GPUs de consumo y requerir poca VRAM, es adecuado para despliegues en el borde o en servidores modestos donde no es viable ejecutar un modelo de moderacion de mayor tamano.
- Monitorizacion de comunidades online: procesar lotes de mensajes historicos para detectar picos de toxicidad y generar informes agregados por periodo.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son los del holdout disjunto de 60 ejemplos del dataset `mawbbot/hate_speech_coarse`:

| Metrica | Modelo base (sin adaptador) | LoRA (este adaptador) |
|---|---|---|
| Precision (accuracy) | 0,000 (0/60) | 0,783 (47/60) |
| Perplejidad | 92,458 | 1,290 |
| Distribucion de predicciones | no disponible | {'1': 27, '2': 16, '3': 17} |
| Cobertura de clases | no disponible | 3/3 clases predichas |
| Perdida final de entrenamiento | no aplica | 0,0074 |

El modelo base sin adaptador obtiene una precision nula porque emite tokens no validos en lugar de digitos de clase. El adaptador supera el umbral de mayoria uniforme (0,333) y cubre las tres clases en sus predicciones. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a una tarea de clasificacion de toxicidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp16 para el modelo base de 0,5B mas el adaptador LoRA; menos de 1 GB si se cuantiza el base a 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA Quadro P2200 (Pascal, 5 GB), lo que indica que GPUs de gama baja son suficientes.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Opciones de despliegue: `transformers` con `peft` (metodo documentado por el autor), y potencialmente vLLM, TGI o llama.cpp si se fusiona el adaptador con el base y se convierte a los formatos correspondientes, aunque estas rutas no estan documentadas en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo de 1500 pasos tardo unos 2423 segundos en una Quadro P2200, lo que sugiere una inferencia por ejemplo del orden de decenas de milisegundos en hardware similar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-hate | 0,5B (base) + LoRA | 384 tokens | Clasificacion de toxicidad en 3 clases (adaptador) | MIT | Hugging Face |
| Qwen/Qwen2.5-0.5B | 0,5B | 32K tokens (nativo) | Modelo generativo generalista | Apache 2.0 | Hugging Face |
| Adaptadores de la familia MawbT (sentiment, emotion, intent, etc.) | 0,5B (base) + LoRA | 384 tokens | Clasificacion de otras dimensiones | MIT | Hugging Face |

La comparativa con clasificadores de toxicidad dedicados de mayor tamano (por ejemplo, variantes de BERT o modelos de la familia Jigsaw) no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-0.5B se incluye como referencia por ser el sustrato del adaptador, no como alternativa funcional: sin el adaptador no realiza la tarea de clasificacion.

## Limitaciones y advertencias

- Entrenado sobre una taxonomia gruesa de tres clases procedente de un unico conjunto de tuits anotados por multitud; otras taxonomias de toxicidad (Jigsaw, Perspective) quedan fuera de distribucion.
- Precision de aproximadamente 0,78 sobre un holdout de solo 60 ejemplos, lo que implica un margen de error amplio y una estimacion con alta varianza.
- La frontera entre discurso de odio y lenguaje ofensivo es intrinsecamente difusa, lo que genera errores dificiles de eliminar con este tamano de modelo.
- Requiere el formato de prompt exacto con la plantilla de chat de Qwen y una respuesta de un solo digito; entradas en formato libre reducen la precision de forma significativa.
- Solo soporta ingles; textos en otros idiomas no estan cubiertos.
- Riesgo de sesgos heredados del dataset de origen (`tdavidson/hate_speech_offensive`), que puede sobrerrepresentar ciertos grupos o registros linguisticos.
- Riesgo de alucinacion en el sentido de emitir un digito de clase incorrecto o no valido ante entradas anomalas o muy largas.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre las decisiones de moderacion derivadas recae en el integrador; no debe usarse como unico criterio para sancionar a usuarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-hate
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/mawbbot/hate_speech_coarse
- Dataset de origen: https://huggingface.co/datasets/tdavidson/hate_speech_offensive
- Libreria PEFT: https://huggingface.co/docs/peft
