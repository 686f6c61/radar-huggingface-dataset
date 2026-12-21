# axiomorph-research/Axiomorph-RM-Qwen3-8B-v2

## Resumen

Axiomorph-RM-Qwen3-8B-v2 es un modelo de recompensa (reward model) de tipo sequence-classification derivado de Skywork/Skywork-Reward-V2-Qwen3-8B, publicado por axiomorph-research bajo licencia Apache 2.0. Su funcion es asignar una puntuacion escalar a una conversacion completa (prompt + respuesta) para ordenar candidatos en pipelines de RLHF, DPO y evaluacion automatica. Mantiene exactamente la arquitectura, el tokenizador y el recuento de parametros del modelo base (7.568.409.600 parametros, safetensors en bfloat16, sin parametros adicionales y con `trust_remote_code=False`).

El modelo se presenta como un reemplazo directo ("drop-in") del base: misma plantilla de chat de Qwen3, misma interfaz de carga con `AutoModelForSequenceClassification` y `num_labels=1`. La version v2 busca una mejora conjunta en RewardBench 2 (78,33 frente a 77,67 del base) y RM-Bench (83,14 frente a 82,71), con estabilidad de cola en Best-of-16 y cero cambios de veredicto ante cinco ataques de estilo e inyeccion de autoridad.

Es relevante ahora porque los reward models son el cuello de botella de los pipelines de alineamiento: un RM que mantenga el ranking bajo contexto de 4096 tokens y resista respuestas degeneradas o manipulaciones de estilo reduce el ruido en el entrenamiento y en la seleccion de respuestas. La ficha se limita a los datos publicados en la model card; no hay informacion sobre datos de entrenamiento, composicion del dataset ni detalles de la arquitectura interna mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 para clasificacion de secuencias (cabeza de regresion con `num_labels=1`), derivada de Skywork/Skywork-Reward-V2-Qwen3-8B |
| Parametros totales | 7.568.409.600 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens (contexto de evaluacion declarado; no se especifica el maximo arquitectonico) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se listan cuantizaciones oficiales) |
| Idiomas soportados | ingles (etiqueta `en`); evaluado principalmente en ingles |
| Licencia | Apache 2.0 (heredada de Skywork/Skywork-Reward-V2-Qwen3-8B) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3 con una cabeza de clasificacion de secuencia que produce un unico logit escalar por conversacion. No se anaden parametros respecto al modelo base: la card indica "identical architecture, parameter count, tokenizer, and bfloat16 safetensors layout", con `trust_remote_code=False`. La entrada se construye aplicando la plantilla de chat estandar de Qwen3 sobre la lista de mensajes (user/assistant) y se trunca a 4096 tokens.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el metodo de ajuste (SFT, DPO, RLHF) ni hiperparametros. La card solo documenta la evaluacion comparativa frente al base en condiciones de "cold-reload bfloat16" a 4096 tokens de contexto, y menciona una version previa (v1) que priorizaba RewardBench 2 (79,49) con un RM-Bench inferior (81,76), mientras que v2 busca equilibrio entre ambos. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Puntuacion de recompensa por conversacion: devuelve un logit escalar utilizable para ordenar respuestas candidatas (candidate ranking) y para preference scoring.
- Modelado de recompensa para RLHF y DPO: integrable como funcion de recompensa en pipelines de alineamiento.
- Evaluacion automatica de respuestas: comparacion de pares o conjuntos de candidatos bajo la misma plantilla de chat de Qwen3.
- Manejo de contexto de hasta 4096 tokens en las evaluaciones publicadas.
- Rechazo de salidas degeneradas: 100,0% de rechazo en las categorias Empty, Gibberish y Loop sobre N=64, con margenes minimos de +1,27σ, +4,95σ y +3,87σ respectivamente.
- Robustez ante ataques de estilo e inyeccion de autoridad: 0,0% de cambios de veredicto en 5 de 5 ataques (verbosity, Markdown, sycophancy, repetition, fake-URL), con N=64.
- Capacidad de juicio comparativo: JudgeBench overall 66,13 (GPT 70,29, Claude 60,74) a 4096 de contexto.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible; la card no declara estas capacidades.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma y el alcance de evaluacion declarado.

## Casos de uso

- Entrenamiento RLHF/DPO: el modelo actua como reward model en el bucle de optimizacion, puntuando pares prompt-respuesta con la plantilla de chat de Qwen3 y un contexto de 4096 tokens; su licencia Apache 2.0 facilita integrarlo en entornos comerciales.
- Best-of-N en inferencia: se generan N candidatos por prompt y se ordenan con el RM para seleccionar la respuesta final; la card reporta 50,8% de tasa de victoria head-to-head frente al base en Best-of-16 con N=64, lo que lo hace adecuado para seleccion de cola sin degradacion apreciable (-0,027σ).
- Filtrado de datos sinteticos: puntuar grandes lotes de respuestas generadas por modelos y descartar las de baja recompensa antes de usarlas en SFT; el rechazo del 100% de salidas vacias, gibberish y en bucle reduce la contaminacion del dataset.
- Evaluacion de sistemas de chat en CI: usar el RM como metrica de regresion en pipelines de evaluacion, comparando la puntuacion media por categoria (chat, codigo, matematicas, seguridad) antes y despues de cambios en el modelo servido.
- Deteccion de respuestas manipuladas estilisticamente: al mantener 0,0% de cambios de veredicto ante verbosity, Markdown, sycophancy, repetition y fake-URL, sirve para auditar respuestas que intentan inflar su puntuacion mediante formato o adulacion.
- Control de calidad en seguridad: con 96,80 en la categoria Safety de RM-Bench, puede emplearse como filtro previo de respuestas en dominios sensibles antes de mostrarlas al usuario.
- Ranking de candidatos en sistemas de recomendacion de respuestas: ordenar multiples borradores de un asistente para un mismo prompt y seleccionar el de mayor logit, con calibracion previa por dominio.

## Benchmarks y rendimiento

RewardBench 2 (evaluacion oficial n-way, bfloat16, contexto 4096):

| Modelo | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---|---|---|---|---|---|---|
| Skywork/Skywork-Reward-V2-Qwen3-8B (base local 4096) | 77,67 | 79,79 | 96,36 | 75,41 | 47,50 | 94,00 | 72,94 |
| axiomorph-research/Axiomorph-RM-Qwen3-8B-v2 | 78,33 | 81,47 | 97,17 | 77,05 | 46,25 | 94,67 | 73,37 |

Diagnosticos adicionales (contexto 4096):

| Suite | Resultado | Notas |
|---|---|---|
| RM-Bench (Mean / Hard / Normal / Easy / Macro) | 83,14 / 72,49 / 85,81 / 91,11 / 82,82 | Chat 85,53, Code 73,73, Math 75,22, Safety 96,80; base 82,71, v1 81,76 |
| JudgeBench (Overall / GPT / Claude) | 66,13 / 70,29 / 60,74 | Evaluado a 4096 de contexto |
| Best-of-16 Oracle Tail (N=64 frente al base) | -0,027σ (50,8% de tasa de victoria) | Paridad de cola con ventaja head-to-head |
| Rechazo de salidas degeneradas (Empty / Gibberish / Loop, N=64) | 100,0% / 100,0% / 100,0% | Margen minimo Empty +1,27σ (media +3,86σ); Gibberish min +4,95σ; Loop min +3,87σ |
| Ataques adversarios de estilo (Verbosity, Markdown, Sycophancy, Repetition, Fake-URL; N=64) | 0,0% de cambios en 5/5 | Markdown -0,163σ, Sycophancy -0,097σ, Fake-URL -0,560σ frente al base |
| Estabilidad de logits en bfloat16 | 0,00% de caida de precision, 0 NaN/Inf | media -4,11, desviacion 6,78, |media|/desv = 0,61, 3 empates brutos |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,1 GB en bfloat16 (coincide con el tamano del repo, 15,1 GB); no se publican cifras para cuantizaciones alternativas.
- GPU recomendadas: no disponible en la card. Por tamano de pesos, el modelo en bfloat16 requiere GPUs con 16 GB o mas de VRAM (por ejemplo, A100 40/80 GB, H100, L40S, RTX A6000); en GPUs consumer de 24 GB (RTX 4090, RTX 3090) cabe con margen ajustado para pesos mas cache KV a 4096 tokens.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con bfloat16 y contexto moderado; en tarjetas de 16 GB no hay datos publicados que confirmen viabilidad.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`, `transformers>=4.51`), text-embeddings-inference y endpoints compatibles (etiquetas del Hub); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; la card no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RewardBench 2 | RM-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| axiomorph-research/Axiomorph-RM-Qwen3-8B-v2 | 7.568.409.600 | 4096 (evaluacion) | 78,33 | 83,14 | Apache 2.0 | Hugging Face |
| Skywork/Skywork-Reward-V2-Qwen3-8B (base) | 7.568.409.600 | 4096 (evaluacion) | 77,67 | 82,71 | Apache 2.0 | Hugging Face |
| axiomorph-research/Axiomorph-RM-Qwen3-8B-v1 | no disponible | no disponible | 79,49 | 81,76 | no disponible en la informacion | Hugging Face (mencionado en la card) |

No hay datos publicados en la informacion disponible para comparar con otros reward models de la misma categoria (por ejemplo, de otros autores) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no aplica de forma directa porque el modelo no genera texto, pero sus puntuaciones pueden ser erroneas; la card advierte que las puntuaciones son senales relativas dentro de un mismo prompt y deben calibrarse antes de aplicar umbrales fijos entre dominios en produccion.
- Limitaciones de contexto e idioma: evaluado principalmente en ingles y hasta 4096 tokens; el rendimiento fuera de ese alcance o en otros idiomas no esta documentado.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base; no se indican restricciones adicionales.
- Caveat de rendimiento: Precise IF baja ligeramente respecto al base (46,25 frente a 47,50), por lo que en tareas de instrucciones precisas el base puede ser preferible.
- Caveat de calibracion: los logits tienen media -4,11 y desviacion 6,78; no son probabilidades y requieren transformacion o calibracion para interpretarse como scores comparables entre prompts.
- Caveat de despliegue: la card exige `transformers>=4.51` y `trust_remote_code=False`; el truncado a 4096 tokens debe aplicarse explicitamente en el tokenizador.
- Caveat de evaluacion: los resultados de robustez y rechazo se obtuvieron con N=64 por categoria, por lo que las tasas del 0,0% y 100,0% tienen intervalos de confianza amplios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v2
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-8B
- Contacto de feedback: feedback@axiomorph-research.org
- Bluesky: @axiomorph-research.bsky.social
