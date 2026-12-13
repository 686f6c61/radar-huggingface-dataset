# Lapqka88/Stad-AI-25M-RU-Dialogue

## Resumen

Stad AI 25M · RU Dialogue es un modelo de lenguaje conversacional en ruso desarrollado por el usuario Lapqka88 (bajo la marca Stad AI). No se trata de un entrenamiento desde cero, sino de un ajuste fino supervisado (SFT) sobre el checkpoint instruct de Squeal Studio (`squeal_ai_20m-instruct`). El objetivo declarado del experimento es comprobar hasta qué punto un modelo de apenas 25 millones de parámetros puede mantener intercambios cortos en ruso y recordar detalles de la réplica anterior.

El modelo parte de la arquitectura Qwen2 (8 capas, hidden size 352, 8 cabezas de atención con 4 KV heads, vocabulario BPE de 24.000 tokens) y amplía la anchura SwiGLU de cada capa de 1.024 a 1.600, añadiendo 4.866.048 parámetros a los 20.084.064 originales. El contexto máximo es de 1.024 tokens, incluida la respuesta, y el formato de prompt es `User: ...\nBot:`.

Es relevante como caso de estudio de ajuste fino de bajo coste: todo el entrenamiento se ejecutó en CPU con BF16 autocast, sobre un conjunto de 3.398 pares sintéticos de diálogo corto en ruso. Su utilidad práctica es muy limitada y el propio autor advierte de que no debe usarse para decisiones consecuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 8 capas, hidden size 352, 8 cabezas de atencion, 4 KV heads (GQA), SwiGLU ampliado de 1.024 a 1.600 |
| Parametros totales | 24.950.112 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (incluida la respuesta) |
| Tipos de cuantizacion | No disponible (solo se documenta ejecucion en BF16/CPU) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Qwen2 con 8 capas. La innovacion estructural consiste en ampliar la anchura de las proyecciones SwiGLU (`gate_proj`, `up_proj`, `down_proj`) en las ocho capas: las nuevas filas de `gate_proj` y `up_proj` se inicializan aleatoriamente y las columnas correspondientes de `down_proj` se ponen a cero, de modo que antes del entrenamiento la funcion de la capa se preserva hasta precision numerica. El vocabulario BPE es de 24.000 tokens y la matriz de embeddings compartida con la capa de salida permanece congelada durante el ajuste.

El entrenamiento es un SFT sobre respuestas del asistente y el token EOS, sin computar perdida en turnos de usuario ni en el relleno. Se usa AdamW con beta = (0.9, 0.95), weight decay 0.01, gradient clipping 1.0, warmup seguido de decaimiento coseno, batch 12, longitud maxima 128, learning rate pico 0.00021 y semilla 2512, todo en BF16 autocast sobre CPU con 1 hilo. El conjunto de datos nuevo es GlayAI Tiny-Russian-Dialogs (CC BY 4.0, 2026) mas dialogos sinteticos originales: 3.398 pares de entrenamiento y 172 de validacion tras filtrado y deduplicacion por pregunta normalizada. El paso seleccionado (80 de 80) proceso 960 ejemplos con repeticiones (35.441 tokens con prompts, 19.020 tokens objetivo) y redujo la NLL de validacion de 3,9981 a 2,1846 nats/token sobre 32 ejemplos y 668 tokens objetivo. Los datos heredados del modelo base (cultura_ru_edu, fineweb2_ru, Wikipedia rusa y ru_turbo_alpaca) corresponden a la historia de los pesos originales, no a este ajuste.

## Capacidades

- Generacion de texto conversacional breve en ruso, orientada a intercambios de una o pocas replicas.
- Recuerdo limitado de detalles del turno anterior (el autor propone probar con el nombre de una mascota), aunque sin garantia.
- Seguimiento de un formato de prompt fijo (`User: ...\nBot:`).
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No dispone de vision, audio ni modo thinking.
- Multilingue: no; unicamente ruso.
- El script de chat incluido mantiene hasta tres pares de replicas y limita la respuesta a 48 tokens, con penalizacion de repeticiones.

## Casos de uso

- Demostracion educativa de ajuste fino: sirve para ilustrar en un curso o taller como se amplia una capa SwiGLU y se ejecuta un SFT completo en CPU con presupuesto minimo, inspeccionando la curva de NLL de validacion.
- Pruebas de infraestructura de inferencia: util para validar pipelines de transformers, safetensors y tokenizers en entornos sin GPU antes de desplegar modelos mayores.
- Prototipado de interfaces de chat: permite montar un chatbot de juguete en ruso para probar el diseno de UI, el manejo de `/reset` y el formateo de turnos sin coste de computo.
- Investigacion sobre olvido y repeticion en modelos diminutos: sus fallos documentados (invencion de hechos, perdida de hilo, confusion de nombres) lo hacen util como caso negativo en estudios de calidad conversacional.
- Generacion de respuestas de relleno en corpus sinteticos: puede producir replicas cortas en ruso para aumentar datos de entrenamiento de otros sistemas, siempre con revision humana.
- Evaluacion comparativa de tecnicas de decodificacion: al ser tan pequeno, permite barrer configuraciones de temperatura, penalizacion de repeticiones y longitud maxima en segundos y en CPU.
- No es adecuado para atencion al cliente real, generacion de codigo, matematicas ni ninguna tarea con consecuencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta una evaluacion superficial sobre 24 dialogos fijos con decodificacion codiciosa y hasta 48 tokens: 4 respuestas de la modelo original y 4 de Stad AI superaron comprobaciones por palabras y forma de respuesta, sin que ello mida correccion semantica.

| Metrica | Valor |
|---|---|
| NLL de validacion (inicio) | 3,9981 nats/token |
| NLL de validacion (paso 80) | 2,1846 nats/token |
| Ejemplos de validacion | 32 (668 tokens objetivo) |
| Comprobaciones superficiales superadas | 4 de 24 dialogos (igual que el modelo base) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (aproximadamente 50 MB de pesos mas overhead de activaciones y contexto); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el autor documenta ejecucion en CPU con PyTorch 2.8.0, transformers 4.57.3, safetensors 0.6.2 y tokenizers 0.22.1.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de VRAM (GTX 1050, RTX 3060, etc.), aunque la CPU es suficiente.
- Opciones de despliegue: transformers en local con el script `chat.py` incluido; compatible con text-generation-inference y endpoints segun los tags del Hub, aunque no se documenta configuracion especifica. No se mencionan soportes de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles; el entrenamiento se ejecuto con 1 hilo de CPU, lo que sugiere inferencia viable en tiempo interactivo para respuestas de 48 tokens, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Stad AI 25M · RU Dialogue | 24,95 M | 1.024 | Ruso | Apache 2.0 | SFT sobre Squeal Studio; evaluacion superficial |
| Squeal Studio squeal_ai_20m-instruct | 20,08 M | No disponible | Ruso | Apache 2.0 | Modelo base; mismos resultados en las 24 pruebas |
| Squeal Studio squeal_ai_20m-base | 20,08 M | No disponible | Ruso | Apache 2.0 | Checkpoint preentrenado sin ajuste instruct |

No se dispone de datos de benchmarks comparables entre estos modelos; la unica comparacion publicada es la de las 24 comprobaciones superficiales, en la que ambos empatan con 4 aciertos.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede repetirse, inventar hechos, olvidar el contexto o dar respuestas sin relacion; no debe usarse para decisiones consecuentes.
- La perdida de validacion mide prediccion de siguiente token sobre respuestas de referencia, no calidad conversacional ni veracidad.
- La evaluacion se limita a comprobaciones superficiales por palabras y forma en 24 dialogos; no hay evaluacion semantica.
- Riesgo alto de alucinacion y de perdida de hilo conversacional por el tamano y el contexto de 1.024 tokens.
- Solo soporta ruso; no hay capacidades multilingues.
- Algunos pares de entrenamiento y validacion pueden solaparse por reformulaciones, lo que infla la senal de validacion.
- El conjunto de datos nuevo es sintetico y pequeno (3.398 pares), con posible sesgo de estilo y de dominio.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion real.
- No se documentan cuantizaciones ni soporte en runtimes alternativos a transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lapqka88/Stad-AI-25M-RU-Dialogue
- Modelo base (instruct): https://huggingface.co/Squeal-Studio/squeal_ai_20m-instruct/tree/bf66069713ab0e27d98472f69d11b341f20863dd
- Modelo base preentrenado: https://huggingface.co/Squeal-Studio/squeal_ai_20m-base/tree/434433350233558ebe25a16782e361b2f1fd3d19
- Dataset Tiny-Russian-Dialogs (GlayAI): https://huggingface.co/datasets/GlayAI/Tiny-Russian-Dialogs/tree/8ceef3fe594c112d5518c06709d2ce4fe9e5f441
- Dataset ru_turbo_alpaca (IlyaGusev): https://huggingface.co/datasets/IlyaGusev/ru_turbo_alpaca
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- PyTorch CPU wheels: https://download.pytorch.org/whl/cpu
