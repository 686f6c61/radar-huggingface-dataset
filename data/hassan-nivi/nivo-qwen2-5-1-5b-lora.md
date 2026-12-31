# hassan-nivi/nivo-qwen2.5-1.5b-lora

## Resumen

NIVO 1.5B es un adaptador LoRA (entrenado con QLoRA en 4 bits) publicado por el usuario hassan-nivi sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su objetivo es ajustar la persona de un asistente personal arabófono llamado "NIVO", con respuestas concisas, pasos prácticos, bloques de código funcionales y un tono natural de árabe egipcio, manteniendo el inglés como idioma secundario cuando resulta necesario.

El adaptador se distribuye como repo PEFT de aproximadamente 0,1 GB, con rango LoRA r=16, alpha=32 y dropout de 0,05 sobre un transformer decoder-only de 1.500 millones de parámetros. Al heredar la arquitectura y la ventana de contexto de Qwen2.5-1.5B-Instruct, el conjunto es ligero y desplegable en hardware de consumo, lo que lo sitúa como una alternativa de bajo coste para prototipos de asistentes en árabe.

Su relevancia actual es limitada pero ilustrativa: se trata de un checkpoint experimental (primera ronda de entrenamiento) cuyas propias notas indican fallos en identidad, cartas de disculpa e itinerarios turísticos, con una versión v6 en preparación entrenada sobre 1.341 ejemplos corregidos. Sirve como caso de estudio de ajuste fino de bajo rango para personalización de estilo y dominio en modelos pequeños multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA r=16, alpha=32, dropout=0,05 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento QLoRA en 4 bits; inferencia en float32, bfloat16 o cuantizacion del modelo base (no se detallan formatos) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El ajuste se realizó con QLoRA en 4 bits y una configuración LoRA de rango 16, alpha 32 y dropout 0,05, según la model card. El repo ocupa 0,1 GB, coherente con un adaptador de bajo rango más los ficheros de configuración PEFT.

Los datos de entrenamiento proceden de ejemplos de estilo de la persona "NIVO", orientados a un asistente árabe personal con respuestas concisas y código operativo. La model card menciona que la versión v6, en entrenamiento en el momento de la publicación, utiliza 1.341 ejemplos corregidos. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en árabe (con preferencia por el árabe egipcio) e inglés.
- Estilo de asistente personal: respuestas concisas y pasos prácticos.
- Generación de código en bloques funcionales, orientada a tareas de programación cotidianas.
- Explicaciones científicas breves y resolución de preguntas técnicas sencillas.
- Redacción de textos concretos como cartas de disculpa o itinerarios turísticos (aunque la model card advierte de que en esta versión son poco fiables).
- Conversación multiturno mediante plantilla de chat de Qwen (`apply_chat_template`), sin que se documente tool calling, function calling ni modos de razonamiento explícitos.
- No se documenta soporte de visión, audio ni capacidades de agente o razonamiento multi-paso.

## Casos de uso

- Prototipado de asistentes en árabe: el adaptador puede integrarse en una aplicación de chat para dar respuestas concisas en árabe egipcio sobre el modelo base Qwen2.5-1.5B-Instruct, con una ventana de contexto heredada del modelo base.
- Generación de ejemplos de código en contextos de formación: los bloques de código que produce sirven para demostraciones docentes o para validar pipelines de respuestas de código en árabe.
- Atención al cliente en árabe para pymes: con preguntas frecuentes simples y respuestas cortas, encaja en despliegues de bajo presupuesto sobre GPU de consumo.
- Creación de plantillas de itinerarios turísticos: la model card lo menciona como caso de uso previsto, aunque advierte de su falta de fiabilidad en la versión actual.
- Redacción de cartas de disculpa y comunicaciones formales breves en árabe: uso documentado por el autor, sujeto a revisión humana por los errores reportados.
- Evaluación comparativa de técnicas LoRA/QLoRA: al ser un adaptador pequeño y con documentación explícita de hiperparámetros, es útil como referencia académica para medir el impacto del bajo rango en personalización de estilo.
- Experimentos de ajuste multilingüe árabe-inglés en entornos con VRAM reducida, combinando el adaptador con el modelo base cuantizado en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente una evaluación interna sobre 10 preguntas de referencia (identidad, disculpa, itinerario turístico con número de días, código y explicación científica), sin cifras públicas.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en float32 para el modelo base de 1,5B, o en torno a 1–2 GB con cuantización en 4 u 8 bits, sin datos oficiales publicados.
- GPU recomendadas: la model card sugiere bfloat16 con `device_map="cuda"` en una GPU de 16 GB como configuración rápida; también puede ejecutarse en GPU de gama consumer de 8 GB o superior.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores con cuantización.
- Opciones de despliegue: PEFT + Transformers en Python (procedimiento documentado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia: la model card indica que en CPU la respuesta tarda entre 10 y 30 segundos; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NIVO 1.5B LoRA (este) | 1,5B base + LoRA r=16 | no disponible | Apache 2.0 | Hugging Face, peft, experimental |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens segun su model card publica (no confirmado en esta ficha) | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Adaptadores LoRA arabes sobre Qwen2.5-1.5B de terceros | 1,5B base + LoRA variable | no disponible | variable | Hugging Face, disponibilidad heterogenea |
| Modelos arabofonos especificos como AceGPT o Jais (tamanos mayores) | 7B a 13B | variable | variable | Hugging Face |

La comparación directa con adaptadores árabes concretos queda limitada por la ausencia de datos de rendimiento públicos del autor. Frente al modelo base, la única diferencia documentada es el ajuste de persona y estilo, con un número reducido de ejemplos.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card advierte de errores en identidad, cartas de disculpa e itinerarios turísticos.
- Conocimiento general limitado por el tamaño de 1,5B: los temas especializados o recientes requieren búsqueda externa.
- Riesgo de respuestas largas con repeticiones; el autor recomienda instrucciones de concisión o límites de número de puntos.
- Riesgo de alucinación alto en hechos, fechas, normas o datos técnicos no presentes en el entrenamiento.
- Idiomas restringidos a árabe e inglés; el dialecto dominante es el árabe egipcio, con menor cobertura de otros dialectos.
- Contexto y capacidades de inferencia no documentados para el adaptador; no se especifican opciones de tool calling ni formatos de cuantización listos para producción.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero la model card pide citar la fuente si se publica una versión ajustada.
- No se documenta evaluación reproducible fuera de las 10 preguntas internas del autor.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/hassan-nivi/nivo-qwen2.5-1.5b-lora
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Libreria PEFT: https://huggingface.co/docs/peft/index
