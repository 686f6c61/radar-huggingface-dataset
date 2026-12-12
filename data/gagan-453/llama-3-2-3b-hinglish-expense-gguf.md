# Gagan-453/Llama-3.2-3B-hinglish-expense-GGUF

## Resumen

Llama-3.2-3B-hinglish-expense es un ajuste fino supervisado del modelo meta-llama/Llama-3.2-3B-Instruct orientado a una tarea muy concreta: la extraccion de gastos a partir de mensajes informales en hinglish (mezcla de hindi y ingles escrita en alfabeto latino) y en ingles. El modelo recibe texto coloquial del tipo "kal raat dinner 1.2k, 4 logo mein split" y devuelve un JSON con los campos de gasto (importe, concepto, categoria, fecha y reparto), copiando literalmente los fragmentos de texto original. Lo desarrolla Gagan-453 y se distribuye en formato GGUF cuantizado Q4_0, con el adaptador LoRA original en MLX incluido en el repositorio.

La relevancia del modelo es practica: demuestra que un ajuste fino pequeno (LoRA de rango 16 sobre un modelo de 3.200 millones de parametros) puede superar a un modelo generalista de 8.000 millones en una tarea de extraccion de informacion code-mixed, con menor latencia. En la evaluacion del autor sobre 89 mensajes reales de WhatsApp, el modelo alcanza un 0,82 de exact match frente al 0,80 de Llama-3.1-8B-Instruct con prompt de 6 ejemplos y el 0,56 del propio Llama-3.2-3B-Instruct sin ajustar.

Se trata de un modelo especializado y no de proposito general: la model card indica explicitamente que debe usarse con el prompt de sistema exacto del entrenamiento, temperatura 0 y el esquema JSON del proyecto. Su publico objetivo son desarrolladores que construyan asistentes de finanzas personales o bots de contabilidad para usuarios que escriben en hinglish.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA fusionado |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct; el autor no la especifica) |
| Tipos de cuantizacion | Q4_0 (pesos) con embeddings de tokens en q8_0, generado con `llama-quantize --pure`; existe tambien la version Q8_0 mencionada en la evaluacion |
| Idiomas soportados | hindi e ingles (hinglish en alfabeto latino exclusivamente) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF (model-Q4_0.gguf, 2,0 GB) y adaptador LoRA en MLX (rank 16) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212 millones de parametros. Sobre el se aplico un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y aplicado a todas las proyecciones lineales, entrenado durante 2 epocas con learning rate 2e-4, scheduler coseno, 3 % de warmup y batch efectivo de 16. La perdida se calcula unicamente sobre la respuesta (loss on the answer only), lo que concentra el aprendizaje en el formato JSON de salida. El entrenamiento se realizo con MLX en un Apple M5 y el adaptador se fusiono posteriormente en los pesos base antes de cuantizar a GGUF.

El conjunto de datos de entrenamiento (data v2) consta de aproximadamente 8.400 ejemplos totalmente sinteticos. Se compone de mensajes generados a partir de plantillas con lexicos de hinglish e incluye negativos dificiles (mensajes que hablan de dinero pero no son gastos del autor), ademas de mensajes redactados por un Qwen2.5-14B local a partir de etiquetas fijadas de antemano y conservados solo si superaban la validacion. El autor verifico que no hubiera solapamiento de n-gramas entre entrenamiento y test. No se menciona RLHF ni DPO; es un ajuste fino supervisado puro.

## Capacidades

- Extraccion de informacion estructurada: convierte mensajes coloquiales en JSON con los campos `is_expense`, `items`, `amount`, `item`, `category`, `date` y `split`.
- Manejo de code-mixing hinglish-ingles: reconoce expresiones como "kal raat", "4 logo mein split" o "1.2k" dentro de la misma frase.
- Copia literal de fragmentos (spans): los valores de importe, concepto y fecha se copian exactamente del mensaje original, lo que facilita la trazabilidad.
- Deteccion de negativos: distingue gastos propios de menciones de dinero que no son gasto del autor (alguien mas paga, planes, precios).
- Resolucion de repartos: identifica el numero de personas y si el autor esta incluido en el split.
- Generacion de texto conversacional basica, heredada del modelo base, aunque no es su proposito principal.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes de finanzas personales para usuarios hinglish: el modelo procesa mensajes de WhatsApp en lenguaje informal y devuelve registros de gasto estructurados que una capa de codigo determinista convierte en entradas de contabilidad. Su exact match de 0,82 sobre mensajes reales lo hace viable para este flujo.
- Bots de contabilidad en grupos de WhatsApp: permite capturar gastos compartidos ("4 logo mein split") y registrar automaticamente el reparto entre participantes, con latencia mediana de 245 ms en GPU de portatil.
- Clasificacion previa de bandeja de entrada: el campo `is_expense` actua como filtro para separar mensajes con gasto real de conversaciones sobre dinero que no implican desembolso del autor.
- Extraccion en local y con privacidad: al distribuirse en GGUF Q4_0 de 2,0 GB, puede ejecutarse en portatiles sin enviar mensajes personales a servicios en la nube; el autor reporta 419 ms de latencia mediana en CPU con 4 hilos.
- Preprocesado para pipelines de datos financieros: la salida JSON con spans literales permite auditar cada extraccion contra el texto fuente antes de persistirla.
- Prototipado rapido de productos para el mercado indio: sirve como componente de extraccion en MVPs de apps de gastos compartidos, con un coste de inferencia bajo gracias al tamano de 3B.
- Investigacion en extraccion de informacion code-mixed: el par modelo + dataset sintetico + evaluacion con intervalos de confianza sirve de referencia metodologica para tareas similares en otras mezclas de idiomas.

## Benchmarks y rendimiento

Evaluacion del autor sobre 89 mensajes reales de WhatsApp con mencion de dinero (privados, nunca usados en entrenamiento). Exact match significa que todos los campos del registro son correctos, incluida la clasificacion "no es gasto".

| Modelo | Exact match [IC 95 %] | Latencia p50, GPU de portatil M5 |
|---|---|---|
| Llama-3.2-3B-Instruct, prompt de 6 ejemplos | 0,56 [0,46-0,67] | 479 ms |
| Llama-3.1-8B-Instruct, prompt de 6 ejemplos | 0,80 [0,71-0,88] | 624 ms |
| Este modelo (Q4_0) | 0,82 [0,74-0,90] | 245 ms |

La version Q8_0 obtiene la misma puntuacion (0,82). En CPU con 4 hilos, la latencia p50 es de 419 ms. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_0 (fichero de 2,0 GB mas overhead de contexto y cache KV); en Q8_0 se situaria en torno a 3,5-4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; el autor evalua en la GPU de un Apple M5. Para despliegues con concurrencia, una RTX 4090 o A100 quedan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales (RTX 3060 12 GB, RTX 4060, RTX 4090) y en Apple Silicon via MLX o llama.cpp.
- Opciones de despliegue: llama.cpp / llama-server (comando documentado por el autor con `--jinja`), Ollama, y cualquier runtime compatible con GGUF; el adaptador MLX permite reentrenamiento o inferencia en Apple Silicon.
- Latencia y throughput: p50 de 245 ms en GPU M5 y 419 ms en CPU con 4 hilos para mensajes de WhatsApp tipicos; no se documenta throughput agregado con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GGUF Q4_0) | 3,2 B | no disponible | 0,82 | Llama 3.2 Community | Hugging Face, 0 descargas |
| Llama-3.2-3B-Instruct (6-shot) | 3,2 B | 128k (modelo base) | 0,56 | Llama 3.2 Community | Ampliamente disponible |
| Llama-3.1-8B-Instruct (6-shot) | 8,0 B | 128k (modelo base) | 0,80 | Llama 3.1 Community | Ampliamente disponible |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos frente a otros extractores especializados en hinglish. La ventaja del modelo ajustado es doble: mejor exact match que un modelo generalista el doble de grande y menos de la mitad de latencia.

## Limitaciones y advertencias

- Principal modo de error: falsos positivos en conversaciones sobre dinero que no son gasto del autor (alguien mas paga, planes, precios).
- Puede omitir un segundo item cuando aparece despues de un item con split, patron ausente en los datos de entrenamiento.
- Evaluacion sobre los mensajes de una sola persona (n = 89), con intervalos de confianza amplios; la generalizacion a otros usuarios no esta demostrada.
- Solo cubre hinglish en alfabeto latino; no procesa devanagari ni otras mezclas de idiomas.
- Requiere el prompt de sistema exacto del entrenamiento, temperatura 0 y el esquema JSON del proyecto; usarlo fuera de ese formato degrada la salida.
- Riesgo de alucinacion en campos no presentes en el mensaje (fechas o importes inferidos), aunque el diseno de copia de spans lo mitiga parcialmente.
- Licencia Llama 3.2 Community: uso comercial permitido con condiciones (atribucion "Built with Llama", politica de uso aceptable y limite de 700 millones de usuarios mensuales para el licenciatario); revisar LICENSE y USE_POLICY.md antes de desplegar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los resultados del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gagan-453/Llama-3.2-3B-hinglish-expense-GGUF
- Repositorio del proyecto: https://github.com/Gagan-453/hinglish-expense-extractor
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
