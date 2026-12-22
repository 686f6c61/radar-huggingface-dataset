# JAlvarezMDN/jasbro-fakenews-2b

## Resumen

`jasbro-fakenews-2b` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-2B` desarrollado por JAlvarezMDN, entrenado para clasificar noticias en inglés como falsas o reales. Continúa el entrenamiento desde el adaptador oficial `simg-un/semillero-systemone-2b`, del que hereda la plantilla de prompt y la configuración de decisión. Se publica también una versión fusionada en `JAlvarezMDN/jasbro-fakenews-2b-merged`.

El adaptador no genera texto libre: funciona como modelo de decisión que lee los logits de las letras de opción (A, B) como siguiente token y aplica softmax con temperatura T = 1,07. En la pregunta de tipo `noul`, la opción A equivale a «sí» (la noticia es falsa), de modo que la probabilidad de falsedad se obtiene directamente del logit de esa opción.

Es relevante como ejemplo de ajuste fino ligero (16,8 M de parámetros entrenables, 37 minutos en una RTX 5050 de 8 GB) para una tarea de clasificación binaria con un modelo de 2B, aunque el propio autor advierte que WELFake es un conjunto fácil con atajos de estilo y fuente, por lo que el modelo no debe interpretarse como un detector general de desinformación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal (Qwen/Qwen3.5-2B) |
| Parametros totales | No disponible (adaptador LoRA de ~16,8 M parámetros entrenables; el modelo base no se incluye en el repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (estado truncado a 64 tokens de título + 384 tokens de cuerpo) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en bf16/fp16/float32 según dispositivo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B` con rango r = 16, alpha = 32 y dropout 0,05, en los módulos q, k, v, o, gate, up, down, in_proj y out_proj. Se entrenaron únicamente los pesos LoRA (~16,8 M parámetros); el resto del modelo queda congelado. La inferencia no usa generación autoregresiva: se extraen los logits de las letras de opción en la última posición y se normalizan con softmax a temperatura 1,07.

El entrenamiento usó solo el split de entrenamiento de WELFake: 1.200 ejemplos balanceados (600 falsas y 600 reales), con el prompt P1 («Decide whether the article is fake news, meaning fabricated or misleading content presented as genuine news reporting.») y estado compuesto por título (64 tokens) y cuerpo (384 tokens). Se realizó 1 época, 150 pasos, lote efectivo 8, learning rate 1e-4 con 10 % de calentamiento y decaimiento coseno, precisión bf16 y gradient checkpointing, con un ciclo de entrenamiento propio en PyTorch. La duración fue de unos 37 minutos en una RTX 5050 de 8 GB.

## Capacidades

- Clasificación binaria de noticias en inglés como falsas o reales mediante decisión por logits de opción.
- Modelo de decisión con formato de prompt fijo (`## State / ## Question / ## Options`), heredado del adaptador oficial `simg-un/semillero-systemone-2b`.
- Soporte de tres tipos de pregunta del framework original: `choice`, `noul` y `score`, con temperaturas específicas por tipo (1,07 para `noul`).
- No genera texto libre ni mantiene conversaciones multi-turno.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidad multilingüe limitada al inglés.
- No incluye modo de razonamiento explícito (el prompt se construye con `enable_thinking=False`).

## Casos de uso

- Filtrado preliminar de artículos en agregadores de noticias: el adaptador devuelve una probabilidad de falsedad a partir del título y el cuerpo, útil como primera señal para marcar contenidos sospechosos antes de revisión humana.
- Señal auxiliar en paneles de moderación de contenido: integrado como componente de un pipeline que combine varias fuentes, aporta una puntuación adicional sobre el estilo del texto.
- Investigación sobre ajuste fino ligero: sirve como referencia reproducible de LoRA sobre un modelo de 2B para tareas de clasificación con presupuesto de cómputo muy reducido (37 minutos en una GPU de 8 GB).
- Experimentos docentes sobre modelos de decisión: el formato de opciones A/B y la lectura de logits permiten ilustrar cómo adaptar un modelo causal a clasificación sin generar texto.
- Evaluación de sesgos de dataset: al compararse con una línea base TF-IDF + regresión logística (91,2 %), permite estudiar cuánto del rendimiento proviene de atajos de estilo y fuente en WELFake.
- Prototipado de clasificadores en inglés con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso en entornos comerciales internos, siempre que se respete el aviso de honestidad del autor.

## Benchmarks y rendimiento

Evaluación sobre 500 noticias de WELFake no vistas (250 falsas y 250 reales), con umbral 0,5:

| Condición | Acierto |
|---|---|
| Sin ayuda (prompt mínimo «Is this news article fake?») | 73,8 % |
| Con prompt P1 sin entrenar | 78,6 % |
| Este modelo (entrenado) | 99,0 % (IC 95 %: 98,0–99,8) |
| Referencia: TF-IDF + regresión logística | 91,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa ~16,8 M parámetros; el modelo base Qwen3.5-2B en bf16 requiere aproximadamente 4-5 GB de VRAM, más overhead de activaciones para secuencias de hasta ~450 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (el autor entrenó en una RTX 5050 de 8 GB). En GPUs Ampere o más nuevas se usa bf16; en T4 se recomienda fp16; en CPU, float32.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (RTX 3060, 4060, 4070, 5050, etc.).
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo (150 pasos, lote efectivo 8) tardó unos 37 minutos en una RTX 5050 de 8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en WELFake | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jasbro-fakenews-2b (este) | Base 2B + LoRA 16,8 M | No disponible | 99,0 % (500 ejemplos) | Apache 2.0 | Hugging Face (adaptador y versión fusionada) |
| TF-IDF + regresión logística | No aplica (modelo clásico) | No aplica | 91,2 % (mismo examen) | No disponible | Referencia del informe del proyecto |
| Qwen/Qwen3.5-2B sin ajustar | 2B | No disponible | 73,8 % (prompt mínimo) / 78,6 % (prompt P1) | No disponible | Hugging Face |
| simg-un/semillero-systemone-2b | Base 2B + LoRA | No disponible | No disponible para esta tarea | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un detector general de falsedad: aprende sobre todo el estilo y la fuente con que WELFake etiquetó, no si un hecho es verdadero.
- Solo se probó con WELFake; no hay evaluación con otras fuentes ni en otros idiomas distintos del inglés.
- WELFake es un conjunto fácil con atajos de estilo y de fuente: una línea base TF-IDF + regresión logística alcanza el 91,2 %, lo que relativiza la mejora aparente del 99,0 %.
- El CSV de WELFake en Kaggle tiene la etiqueta invertida respecto a su documentación (`label = 1` es falsa); el autor usó `label_fake = (label == 1)`.
- El modelo no genera texto: cualquier uso que requiera explicaciones o conversación multi-turno necesita un componente adicional.
- La plantilla de prompt (SYSTEM, HINT y formato `## State / ## Question / ## Options`) no debe modificarse; cambios en ella pueden degradar la calibración de los logits.
- La temperatura de softmax (1,07 para `noul`) proviene del modelo oficial de SIMG y debe respetarse para obtener probabilidades calibradas.
- Licencia Apache 2.0: uso comercial permitido, pero sin garantías y con la obligación de conservar avisos de licencia.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de falsos positivos y negativos en la clasificación, especialmente fuera de la distribución de WELFake.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/JAlvarezMDN/jasbro-fakenews-2b
- Versión fusionada: https://huggingface.co/JAlvarezMDN/jasbro-fakenews-2b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaptador oficial de partida: https://huggingface.co/simg-un/semillero-systemone-2b
- Dataset WELFake (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Informe del proyecto (`REPORT_FT.md`): mencionado en la model card, sin URL directa en la información proporcionada
