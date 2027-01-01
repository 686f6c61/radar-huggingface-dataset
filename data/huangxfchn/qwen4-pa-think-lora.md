# huangxfchn/qwen4-pa-think-lora

## Resumen

`qwen4-pa-think-lora` es un adaptador LoRA de tipo ExpertLoRA publicado por el usuario huangxfchn sobre el modelo base `Qwen4-35B-A3B-FP8`. Está especializado en preguntas y respuestas de texto sobre price action (acción del precio): dado un concepto, una regla o la descripción de un escenario de trading, el modelo genera primero un razonamiento interno y después una respuesta en texto, ambas en chino. Se trata de la segunda generación de una serie de adaptadores del mismo autor; la primera estaba orientada a leer gráficos y devolver señales en JSON, mientras que esta se centra en la respuesta textual razonada.

El adaptador entrena únicamente las capas de expertos del modelo base mediante `expert_lora.attach_expert_lora` con `target=experts`, lo que da un total de 922,7 millones de parámetros entrenables distribuidos en 40 bloques. El conjunto de datos son 5297 preguntas de entrenamiento y 311 de validación extraídas de manuales de price action (Al Brooks y un tutorial de velas japonesas), con 3 épocas y una longitud máxima de 5120 tokens.

Su relevancia es doble. Por un lado, muestra un caso de ajuste fino especializado en un dominio técnico muy concreto con consumo modesto de hardware: el entrenamiento completo se hizo en una RTX PRO 6000 de 96 GB en unas 15,3 horas. Por otro, documenta un problema práctico de despliegue con vLLM: el parser de razonamiento del modelo base exige que la salida incluya etiquetas think, y si el adaptador no las emite el campo `content` queda vacío y la respuesta se clasifica íntegramente como razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ExpertLoRA (PEFT) sobre modelo base MoE `Qwen4-35B-A3B-FP8`; target=`experts` |
| Parametros totales | 922,7 millones de parámetros entrenables en el adaptador (40 bloques, todos los expertos); parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible (el modelo base es A3B, pero no se detalla el reparto de activación) |
| Longitud de contexto | 5120 tokens de longitud máxima durante el entrenamiento; la longitud máxima observada en los datos es 999 tokens; contexto nativo del base: no disponible |
| Tipos de cuantizacion | FP8 en el modelo base (`Qwen4-35B-A3B-FP8`); cuantizaciones del adaptador: no disponible |
| Idiomas soportados | no disponible en metadatos (el material de la model card y los conjuntos de datos están en chino) |
| Licencia | other |
| Formato de pesos | safetensors (`weights/adapter_model.safetensors`, 1,8 GB), formato PEFT 3D, con `adapter_config.json` (r=16, alpha=32) |

## Arquitectura y entrenamiento

El adaptador se construye sobre un modelo base Mixture-of-Experts (`Qwen4-35B-A3B-FP8`) en FP8 y aplica ExpertLoRA solo sobre los expertos: 40 bloques completos de expertos, con rango 16, alpha 32 y dropout 0,0. La configuración de entrenamiento usa una tasa de aprendizaje de 1e-4 con decaimiento coseno, 3 % de warmup y clipping de 1,0; 3 épocas; tamaño de micro-lote 4 con acumulación de gradiente 4 (lote efectivo 16); semilla 42 y 1113 pasos totales (371 por época). La longitud máxima se fijó en 5120 tokens tras recibir la recomendación de revisión de qwen4-max el 30 de diciembre de 2026, que también subió la tasa de aprendizaje de 3e-5 a 1e-4, las épocas de 2 a 3 y redujo el lote efectivo de 32 a 16.

Los datos proceden de preguntas extraídas de material didáctico de price action (la serie de Al Brooks y un tutorial de velas japonesas), revisadas en varias rondas bajo el esquema ans_v5. El reparto por tipos de pregunta es: 2265 de patrones, 1403 de decisión, 1236 de terminología, 1008 de comparación y 15 de contraejemplo. La validación muestra `val_loss` de 1,6876 en la época 0, 1,6405 en la época 1 (mejor) y 1,6511 en la época 2, con indicios de sobreajuste en la tercera; por eso se despliega `lora_best.pt` (época 1) y no la última. El `train_loss` baja de 1,5460 a 1,1492. El entrenamiento se ejecutó en una RTX PRO 6000 de 96 GB en aproximadamente 15,3 horas.

El aspecto técnico más delicado es el formato de salida: las muestras del asistente incluyen etiquetas think alrededor del razonamiento y a continuación el texto de la respuesta. El parser de razonamiento de vLLM para Qwen4 arranca en estado REASONING y solo pasa a CONTENT al encontrar la etiqueta de cierre; sin ella, toda la salida se queda en el campo `reasoning` (el autor informa de que en una prueba del 31 de diciembre de 2026, con 8 preguntas, el campo de contenido quedó vacío en todas). El campo de vLLM donde se expone el razonamiento se llama `reasoning`.

## Capacidades

- Generación de texto en el dominio de price action: definición de conceptos, condiciones de reglas, comparación entre patrones y resolución de escenarios descritos en lenguaje natural.
- Modo de razonamiento explícito mediante etiquetas think: el modelo produce un razonamiento en chino antes de la respuesta final.
- Soporte de integración con vLLM mediante PEFT/LoRA, sirviendo el modelo base y el adaptador como dos identificadores de modelo en el mismo servidor.
- Razonamiento de varios pasos ligado al dominio: secuencia de decisión, orden de comprobación de condiciones y puntos propensos a error.
- Capacidades multilingües: no disponible (los datos y el prompt de sistema están en chino).
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Visión, audio u otras modalidades: no; el autor indica expresamente que es un adaptador de solo texto, frente a la generación anterior basada en lectura de gráficos.

## Casos de uso

- Asistente de formación en price action: responder dudas de alumnos sobre conceptos (polaridad, ventanas de soporte y resistencia, barrido de stops, estructuras de stop-loss) explicando primero el orden de razonamiento y después la respuesta. Encaja porque el adaptador se entrenó específicamente con preguntas de manual.
- Revisión de reglas de un sistema de trading: dada una regla escrita, pedir al modelo que identifique sus condiciones, excepciones y riesgos. La ronda de evaluación `hs_pa` (0,750 de media, 0,875 en el bloque de estructuras de stop-loss y take-profit) sugiere que este es su punto más fuerte.
- Apoyo a la decisión sobre escenarios descritos en texto: cuando no hay gráfico disponible y solo se puede narrar el contexto (tendencia, ubicación de máximos y mínimos, tipo de barra), el modelo devuelve un análisis con razonamiento trazable para auditar después.
- Generación de material didáctico: producir preguntas y respuestas de comparación entre patrones (tipo de pregunta mayoritario: 1008 de comparación en el conjunto de entrenamiento) para bancos de preguntas de formación.
- Validación de prompts con requisitos rígidos: no es su punto fuerte (la ronda `hs` con convenciones de prompt obtuvo 0,425), pero sirve para detectar qué convenciones externas faltan en un corpus antes de reentrenar.
- Serve de LoRA junto al modelo base en una pasarela vLLM: el autor monta el base como `qwen4-pa-pilot` y el adaptador como `pa_think` en el mismo servidor de 8095; útil para A/B entre base y especializado con la misma infraestructura.
- Detección de huecos de conocimiento en un corpus: el análisis del autor muestra que el modelo falla cuando el concepto existe pero es de baja frecuencia (死亡十字线 12 entradas frente a 十字线 138), lo que convierte al adaptador en herramienta para priorizar la ampliación de datos.

## Benchmarks y rendimiento

Evaluación propia del autor: 4 rondas × 60 preguntas = 240 preguntas, puntuación 1 correcto, 0,5 parcial, 0 incorrecto.

| Ronda | Fuente de preguntas | Bloques (20 cada uno) | Puntuación | Correctas / parciales / incorrectas |
|---|---|---|---|---|
| steven | Steven, 价格行为基础教学 | definición de conceptos / condiciones de regla / juicio de proceso | 0,483 | 16 / 26 / 18 |
| hs | v6, nivel de texto normativo | convenciones de lectura / reglas de dirección / juicio de escenario | 0,425 | 14 / 23 / 23 |
| hs_pa | Conocimiento PA subyacente a la decisión | dirección y terminología / estructuras de stop-loss y take-profit / juicio de escenario | 0,750 | 36 / 18 / 6 |
| jp_candlestick | 日本蜡烛图教程 | identificación de patrones / condiciones de regla / juicio de escenario | 0,800 | 43 / 10 / 7 |

No hay datos comparativos con modelos base ni con otros adaptadores en la información disponible; la única referencia interna es la ronda `jp_candlestick` en el bloque de condiciones de regla (0,925) y `hs_pa` en el bloque de estructuras de stop-loss y take-profit (0,875). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 1,8 GB en safetensors, pero la inferencia exige cargar el modelo base `Qwen4-35B-A3B-FP8`, por lo que los requisitos reales de VRAM los marca el base, no el LoRA.
- VRAM estimada para el base en FP8: no disponible en detalle; el autor lo sirvió en una RTX PRO 6000 de 96 GB junto con el adaptador y un identificador de modelo adicional.
- GPU recomendadas: RTX PRO 6000 de 96 GB (la usada por el autor), y modelos de gama equivalente con suficiente memoria; compatibilidad con A100, H100 o RTX 4090 no está documentada.
- Cabe en GPU de consumo: no documentado; la única referencia es hardware de 96 GB.
- Opciones de despliegue: vLLM, con soporte PEFT/LoRA (configuración r=16, alpha=32, target `experts`); llama.cpp, Ollama o TGI no están documentados.
- Latencia y rendimiento: no disponible.
- Consideración de despliegue: el parser de razonamiento de vLLM para Qwen4 debe recibir las etiquetas think en la salida; el autor constató que sin la etiqueta de cierre todo el texto se va al campo `reasoning`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `qwen4-pa-think-lora` (este) | Adaptador ExpertLoRA sobre base MoE en FP8 | 922,7 M entrenables en el LoRA | 5120 máx. en entrenamiento; máximo real de datos 999 | 0,425–0,800 en 4 rondas propias | other | Hugging Face, repo local del autor |
| `qwen4-pa-readbar-lora` (generación previa del mismo autor) | Adaptador LoRA; salida en JSON a partir de lectura de gráfico | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| `Qwen4-35B-A3B-FP8` (base) | Mixture-of-Experts en FP8 | no disponible | no disponible | no disponible en la información | no disponible | referenciado como modelo base |
| Otros adaptadores de price action de texto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Riesgo ligado a la licencia: la licencia figura como `other`; no se detallan condiciones de uso comercial ni alcance, por lo que hay que consultar el texto original antes de usar en producción.
- El modelo está entrenado para un dominio estrecho: price action y, por los datos, principalmente en chino; no hay datos sobre comportamiento fuera de dominio ni en otros idiomas.
- Pobreza en patrones de baja frecuencia: la evaluación señala fallos en la correspondencia nombre ↔ forma (风高浪大线 respondido como 蜻蜓十字线 o 墓碑十字线, 流星线 como 长下影线, dirección de la mecha del 墓碑十字线 invertida, confusiones entre 乌云盖顶, 上升窗口 y 红色三兵). Los conceptos están en los datos pero con recuentos bajos (风高浪大线 11, 流星线 10, 墓碑十字线 12, frente a 十字线 138 u 吞没 70).
- Huecos en los datos: hay preguntas de manual ausentes (por ejemplo, qué parte del 黄昏星 indica reversión: la estrella central); el modelo responde por sentido común y se equivoca.
- Falta de convenciones externas: en la ronda de convenciones de prompt se pasa 0,425 porque no aprendió las reglas del prompt (eje de precios, barra de señal = barra de entrada, lista de campos, ancla de -confidence, límites de RR) y las sustituciones por conocimiento general no son fiables.
- Riesgo de alucinación: no hay mediciones; en el dominio, el riesgo se concentra en atribuir propiedades a patrones con nombre parecido.
- Restricción de despliegue fuerte: sin etiquetas think se devuelve contenido vacío en vLLM; hay que fijar la plantilla de chat y probar el parser antes de exponer el servicio.
- Reproducción delicada: hay que limpiar el directorio de salida antes de reentrenar con datos nuevos (si no, `lora_latest.pt` continúa desde los pesos antiguos) y `--warm` solo sirve si la generación previa también contemplaba etiquetas think.
- Sobreadaptación en la tercera época (`val_loss` 1,6511 frente a 1,6405 de la época 1): la versión desplegada es la mejor por validación, no la última.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huangxfchn/qwen4-pa-think-lora
- Repositorio de modelos base del autor (referencia en la model card): `/home/ubuntub/qwen4/models/Qwen4-35B-A3B-FP8`
- Script de entrenamiento: `train/train_pa_text_v2.py` (incluido en el repositorio)
- Implementación de ExpertLoRA: `train/expert_lora.py` (incluida en el repositorio)
- Log de entrenamiento: `train/train_pa_v2_think.log`
- Evaluaciones: `eval/summary.json`, `eval/<key>_questions.json`, `eval/<key>_answers.json`, `eval/<key>_verdict.json`, `eval/<key>_report.html`
- Papers, blogs o demos adicionales: no disponible
