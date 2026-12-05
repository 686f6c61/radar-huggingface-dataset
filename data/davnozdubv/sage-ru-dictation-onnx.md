# davnozdubv/sage-ru-dictation-onnx

## Resumen

sage-ru-dictation-onnx es un modelo ligero de posprocesamiento de texto para sistemas de reconocimiento automático del habla (ASR) en ruso, desarrollado por el usuario davnozdubv. No es un modelo generativo de propósito general, sino un corrector especializado que recibe la transcripción cruda de un motor ASR (el autor cita GigaAM v3) y devuelve el texto con puntuación, mayúsculas, corrección ortográfica y normalización de términos técnicos. Está afinado a partir de ai-forever/sage-fredt5-distilled-95m, un modelo T5 destilado de 95 millones de parámetros de la familia FRED-T5 del consorcio ai-forever.

Su relevancia práctica radica en el tamaño y el formato: los pesos se distribuyen en ONNX con cuantización dinámica INT8, con un encoder de unos 43 MB y un decoder de unos 148 MB, lo que permite ejecutar el pipeline completo en CPU sin GPU. En una Apple M2 Pro con ONNX Runtime y 4 hilos, el autor reporta una latencia media por enunciado de unos 96 ms y una carga del modelo de unos 350 ms. Esto lo hace adecuado para dictado en tiempo real, aplicaciones de escritorio o servicios con presupuesto de cómputo muy limitado.

La model card documenta dos iteraciones recientes (stage 4 y stage 5, de noviembre de 2026) centradas en reducir las ediciones innecesarias sobre texto ya limpio, un problema típico de los correctores generativos. La licencia es MIT, heredada del modelo base, y el repositorio ocupa 0,6 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.); las únicas métricas disponibles son las de evaluación interna del autor sobre dictados reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (FRED-T5 destilado) |
| Parametros totales | 95 millones (modelo base ai-forever/sage-fredt5-distilled-95m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinamica (QUInt8) en los pesos del transformer; lm_head en FP32 |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_model.int8.onnx, decoder_model.int8.onnx) + tokenizer.json (BPE rápido) |

## Arquitectura y entrenamiento

El modelo es un T5 encoder-decoder de 95 millones de parámetros, destilado por ai-forever a partir de la familia FRED-T5 y especializado aquí en una tarea de secuencia a secuencia: tomar una transcripción ASR ruidosa y producir la versión corregida. La exportación a ONNX aplica cuantización dinámica INT8 a los pesos del transformer, manteniendo la proyección final del vocabulario (`/lm_head/MatMul`) en FP32 para evitar artefactos con tokens poco frecuentes. El tokenizador es un BPE rápido de unos 5 MB, compatible con la librería Rust `tokenizers` y con Python.

El entrenamiento se documenta en dos etapas. La stage 4 se entrenó durante 3 épocas en una Colab T4 sobre una mezcla diseñada para no sobrescribir texto ya puntuado: aproximadamente un 30 % de pares identidad, corrupción ligera de comas y guiones conservando los signos de final de frase, fragmentos truncados, unas 3000 frases conversacionales limpias generadas por DeepSeek y los pares sintéticos anteriores eliminando aquellos que invertían un `?` o un `.` existente. La stage 5 se entrenó desde el modelo base (no desde la stage 4, que dio peores resultados al seguir afinándose) durante 3 épocas con learning rate 4e-5 en una Colab L4, usando la mezcla "segura": los datos de stage 4 sin las corrupciones de marca y puntuación, más unas 23 000 frases conversacionales limpias generadas por DeepSeek.

El autor incluye además un diccionario de formas verbales rusas (`ru_lemmas.fst`, 4 MB) construido a partir de OpenCorpora vía pymorphy3, con 3,06 millones de formas mapeadas a hasta tres identificadores de lema. Este diccionario alimenta una capa de guarda a nivel de palabra que rechaza sustituciones por palabras distintas (`арбитр` → `арбитраж`) pero acepta otra forma del mismo lema (`уменьшение` → `уменьшению`) y correcciones de palabras desconocidas. No se documenta el uso de RLHF ni DPO; el entrenamiento es supervisado sobre pares sintéticos y reales.

## Capacidades

- Restauración de puntuación en ruso (`. , ? ! — :`) y de mayúsculas iniciales de frase.
- Distinción entre preguntas directas (`?`) e indirectas o imperativas (`.`).
- Corrección de erratas, errores fonéticos del ASR, repeticiones de palabras y terminaciones gramaticales rusas mal reconocidas.
- Normalización de transliteraciones cirílicas de términos técnicos y de marca al alfabeto latino: `дипсик 4 1 флэш` → `DeepSeek 4.1 Flash`, `гитхаб` → `GitHub`, `гугл колаб` → `Google Colab`, `оннкс рантайм` → `ONNX Runtime`, `пайторч` → `PyTorch`, `апи` → `API`.
- Preservación de texto ya limpio sin ediciones innecesarias (89 % de frases limpias intactas en la evaluación de stage 5).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un corrector texto a texto.
- Capacidad multilingüe limitada al ruso, con inserción de términos latinos en el texto de salida.

## Casos de uso

- Dictado en tiempo real en aplicaciones de escritorio: el modelo procesa cada enunciado en unos 96 ms de media en CPU, por lo que puede insertarse entre el motor ASR y el campo de texto del usuario sin introducir una latencia perceptible.
- Posprocesamiento de transcripciones de reuniones: convierte el flujo continuo de GigaAM u otro ASR en actas legibles con puntuación y mayúsculas, manteniendo las frases ya correctas sin reescrituras.
- Subtitulado automático de vídeo en ruso: la baja latencia por fragmento permite generar subtítulos con puntuación básica en pipelines por segmentos, ejecutándose en el mismo servidor CPU que el ASR.
- Asistentes de voz y altavoces inteligentes: al caber en CPU y ocupar menos de 200 MB en INT8, puede desplegarse en dispositivos con recursos limitados para limpiar la transcripción antes de pasarla al módulo de intenciones.
- Normalización de términos técnicos en documentación generada por voz: útil en entornos de desarrollo donde el dictado produce transliteraciones como `гитхаб` o `пайторч` que deben aparecer como `GitHub` o `PyTorch`.
- Corrección de notas clínicas o de campo dictadas: el modelo restaura terminaciones gramaticales y puntuación en texto ruso, reduciendo el trabajo de revisión manual, siempre con la guarda de diccionario activada para evitar sustituciones semánticas.
- Preprocesado para pipelines de NLP posteriores: al entregar texto puntuado y con mayúsculas, mejora la calidad de etapas siguientes como análisis sintáctico, traducción automática o extracción de entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas internas de evaluación sobre 200 dictados reales de GigaAM y 300 frases retenidas generadas por DeepSeek:

| Metrica | Stage 4 | Stage 5 |
|---|---|---|
| Puntuacion compuesta (autotrain/eval_round.py) | 68,96 | 75,56 |
| Frases limpias dejadas intactas | 88 % | 89 % |
| Terminacion de palabra rota restaurada (con guarda) | 55 % | 69 % |
| Palabras danadas en dictados reales | 7 | 4 |
| Transliteracion de marcas, sintetico (con guarda) | 65 % | 62 % |

Además, la stage 4 reportó frente a la stage 3: 88 % frente a 63 % de frases limpias intactas, 54 % frente a 37 % de terminaciones restauradas exactamente y 44/200 frente a 67/200 de dictados reales modificados. En velocidad, el autor mide en Apple M2 Pro con ONNX Runtime CPU y 4 hilos: carga del modelo de unos 350 ms y latencia media por enunciado de unos 96 ms (mínimo 47 ms, máximo 149 ms).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario documentado; el modelo está pensado para CPU. En GPU, los pesos INT8 ocupan del orden de 190 MB más el tokenizador y el estado de ejecución.
- GPU recomendadas: no se documentan; cualquier GPU con soporte de ONNX Runtime o CUDA serviría, pero el caso de uso declarado es CPU.
- Cabe en cualquier equipo consumer: el encoder ocupa unos 43 MB y el decoder unos 148 MB en INT8, más unos 5 MB de tokenizador; el repositorio completo es de 0,6 GB.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` es la vía documentada; el formato ONNX permite también otros runtimes compatibles, aunque el autor solo valida ONNX Runtime.
- Latencia y throughput: carga de unos 350 ms y latencia media de unos 96 ms por enunciado en Apple M2 Pro con 4 hilos; no se reporta throughput agregado ni cifras en otras plataformas.
- El diccionario de guarda `ru_lemmas.fst` añade 4 MB y se usa a nivel de palabra en el postprocesado, no dentro del grafo ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| sage-ru-dictation-onnx | 95 M | No disponible | Puntuacion y correccion ASR en ruso | MIT | ONNX INT8 |
| ai-forever/sage-fredt5-distilled-95m | 95 M | No disponible | Modelo base FRED-T5 destilado | No disponible en la informacion | Safetensors (presumible, no confirmado) |
| Correctores ASR rusos comerciales | No disponible | No disponible | Puntuacion y correccion | Propietaria | API |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada. La comparación con el modelo base es directa en arquitectura y tamaño, pero no se documentan aquí sus métricas ni su licencia exacta.

## Limitaciones y advertencias

- El modelo puede ocasionalmente eliminar palabras de relleno o entrar en bucles con entradas muy cortas, según advierte el propio autor.
- Para uso en producción, el autor recomienda aceptar solo ediciones de puntuación, mayúsculas y terminaciones de la misma raíz mediante alineación a nivel de palabra, y conservar el signo de final de frase original.
- La transliteración de marcas en datos sintéticos bajó del 65 % al 62 % entre stage 4 y stage 5, por lo que la normalización de términos técnicos no es perfecta.
- El alcance lingüístico se limita al ruso; no hay soporte multilingüe ni de otros idiomas distintos de la inserción de términos latinos.
- No se documentan sesgos específicos, pero al ser un modelo entrenado con datos sintéticos generados por DeepSeek y pares de un corpus ASR concreto, puede heredar sesgos de esos datos.
- Riesgo de alucinación acotado por la tarea (corrección texto a texto), pero existe riesgo de sustitución semántica, mitigado parcialmente por la guarda de diccionario.
- La licencia MIT permite uso comercial, pero el diccionario derivado de OpenCorpora está sujeto a CC BY-SA 3.0, lo que conviene revisar si se redistribuye.
- No se documenta la longitud máxima de contexto soportada, lo que impide garantizar el comportamiento con entradas muy largas.
- El pipeline de referencia es un bucle de decodificación greedy en Python; no se documenta decodificación especulativa ni optimizaciones de beam search.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davnozdubv/sage-ru-dictation-onnx
- Modelo base: https://huggingface.co/ai-forever/sage-fredt5-distilled-95m
- Repositorio de entrenamiento y exportación: https://github.com/davnozdu/speechcorrector
- Paquete `tokenizers` (Rust/Python): https://github.com/huggingface/tokenizers
