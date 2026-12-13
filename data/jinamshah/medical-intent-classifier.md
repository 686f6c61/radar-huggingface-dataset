# Jinamshah/medical-intent-classifier

## Resumen

Medical Intent Classifier v2 es un modelo de clasificación de texto (text-classification) desarrollado por Jinamshah, cuyo objetivo es mapear mensajes cortos de un chatbot sanitario a una de 26 intenciones predefinidas, incluyendo una clase explícita `out_of_scope` para rechazar consultas ajenas al dominio. Está afinado a partir de `sentence-transformers/all-MiniLM-L6-v2`, un transformer encoder de 22,7 millones de parámetros, y se distribuye en formato ONNX fp32 para inferencia ligera. El modelo resuelve el enrutamiento de intenciones en la primera capa de un asistente conversacional de síntomas: dado un turno de usuario, devuelve la intención (por ejemplo `headache`, `fever` o `greeting`), lo que permite dirigir la conversación al flujo adecuado.

El proyecto se presenta explícitamente como un trabajo de portafolio y aprendizaje, no como un sistema clínico: el autor advierte que no diagnostica nada y que no es apto para triaje. Su relevancia práctica está en el plano de la ingeniería: demuestra que un encoder pequeño (MiniLM-L6) supera a DistilBERT base en esta tarea concreta (0,947 frente a 0,936 de accuracy en test) con un tercio de los parámetros, y que el resultado se puede servir como un grafo ONNX de bajo coste computacional.

El contexto de entrenamiento combina patrones sintéticos propios para intenciones de síntomas con CLINC150 para saludos, despedidas, agradecimientos, preguntas de capacidades y consultas fuera de dominio. El modelo solo soporta inglés y su ventana de entrada está limitada a mensajes cortos de chatbot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L6, 6 capas), cabeza de clasificación sobre embedding de frase; exportado a ONNX |
| Parametros totales | 22,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card solo indica una `max length` en `model_meta.json`, sin cifra) |
| Tipos de cuantizacion | el artefacto publicado es fp32; no se documentan variantes cuantizadas |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`), tokenizer WordPiece en `tokenizer.json` |
| Clases de salida | 26 intenciones, incluida `out_of_scope` |
| Entradas ONNX | `input_ids`, `attention_mask`, `token_type_ids` (int64, `[batch, seq]`) |
| Salida ONNX | `logits` |
| Tamano del repositorio | 0,2 GB |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |
| Dataset | clinc/clinc_oos (CLINC150, CC BY 3.0) mas patrones propios |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo MiniLM con 6 capas y 22,7 millones de parámetros, tomado de `all-MiniLM-L6-v2` y adaptado mediante fine-tuning supervisado a una tarea de clasificación de 26 clases. Sobre la representación del token de pooling se aplica una cabeza de clasificación que produce los `logits` de las 26 intenciones. El modelo se exporta a ONNX en fp32 con tres entradas estándar de tokenización WordPiece y una única salida de logits, lo que simplifica su integración en runtimes de inferencia sin dependencia de PyTorch.

Los datos de entrenamiento combinan dos fuentes: patrones escritos por el autor para las intenciones de síntomas (fiebre, tos, dolor de cabeza, náuseas, erupción cutánea, etc.) y CLINC150 para las intenciones conversacionales (saludos, agradecimientos, despedidas, preguntas de capacidades) y para las consultas fuera de dominio, respetando la partición train/validation/test original de CLINC. El autor reconoce que parte de los datos de test de síntomas proceden del mismo autor que los de entrenamiento, por lo que esas cifras pueden ser optimistas. No se documenta en la información disponible el uso de RLHF, DPO ni de una función de pérdida distinta de la entropía cruzada estándar para clasificación. El único mecanismo adicional destacable es un paso de calibración de temperatura (T = 1,082) con umbral de confianza 0,49 para derivar mensajes de baja confianza a un fallback, guardado en `serving.json`.

## Capacidades

- Clasificación de intención en 26 clases para mensajes cortos de chatbot sanitario.
- Detección explícita de consultas fuera de dominio mediante la clase `out_of_scope`.
- Enrutamiento de síntomas frecuentes: alergia, dolor de espalda, dolores corporales, resfriado, congestión, tos, diarrea, mareo, dolor de oído, fatiga, fiebre, gripe, dolor de cabeza, insomnio, náuseas y vómitos, falta de aire, erupción cutánea, dolor de garganta, dolor de estómago y dolor de muelas.
- Clasificación de turnos conversacionales: saludo, despedida, agradecimiento, pregunta sobre capacidades y `how_are_you`.
- Calibración de confianza con temperatura y umbral para derivar a fallback los mensajes dudosos.
- Inferencia en ONNX con entradas y salidas documentadas, apta para servir sin PyTorch.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- No soporta multilingüismo: solo inglés.

## Casos de uso

- Enrutamiento de intención en la primera capa de un chatbot de síntomas: el modelo recibe el turno del usuario y devuelve la clase de síntoma, que el orquestador usa para seleccionar el flujo de preguntas o el contenido informativo correspondiente. Su tamaño (22,7 M) permite ejecutarlo en cada mensaje sin coste apreciable.
- Filtrado de consultas fuera de dominio: la clase `out_of_scope` y el umbral calibrado (0,49) permiten descartar mensajes que no son de salud o que el modelo no reconoce, evitando respuestas erróneas en dominios no cubiertos.
- Preprocesado de bajo coste en pipelines ONNX: al publicarse como grafo ONNX fp32 con tokenizer WordPiece, se puede integrar en servicios con ONNX Runtime o en un contenedor ligero sin dependencias de PyTorch, reduciendo el tamaño de la imagen de despliegue.
- Clasificación de mensajes en sistemas de encuestas o formularios de salud: etiquetar automáticamente textos cortos de pacientes (motivo de consulta) en categorías de síntoma para analítica agregada, sin uso diagnóstico.
- Detección de turnos conversacionales en asistentes: separar saludos, agradecimientos y despedidas del contenido clínico permite gestionar el estado de la conversación y cerrar sesiones de forma limpia.
- Base para experimentación y evaluación de clasificadores: el repositorio incluye un registro de métricas y comparativas con BiLSTM y DistilBERT, útil como referencia reproducible para quien quiera evaluar encoders pequeños en tareas de clasificación de intenciones.
- Componente de un sistema de derivación a recursos: clasificar la consulta y redirigirla a contenido educativo o a un profesional cuando la intención lo requiera, siempre con revisión humana y sin función de triaje.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la partición de test del dataset v2 (n = 673), evaluados una sola vez tras seleccionar el modelo en validación:

| Metrica | Valor |
|---|---|
| Accuracy, 26 intenciones | 0,947 (IC 95 %: 0,927 a 0,961) |
| Macro F1 / weighted F1 | 0,942 / 0,947 |
| Accuracy en frases de test de CLINC150 (n = 388) | 0,941 |
| Accuracy en frases de test escritas para el proyecto (n = 285) | 0,954 |
| Extremo a extremo con fallback de baja confianza (T = 1,082, umbral 0,49) | 0,944 |
| Mensajes fuera de dominio rechazados | 0,960 |

Comparativa de modelos sobre la misma partición:

| Modelo | Parametros | Accuracy validacion | Accuracy test | Macro F1 test |
|---|---|---|---|---|
| BiLSTM + attention (desde cero) | 16,6 M | 0,757 | 0,741 | 0,551 |
| DistilBERT base, fine-tuned | 67,0 M | 0,946 | 0,936 | 0,931 |
| MiniLM-L6, fine-tuned (este modelo) | 22,7 M | 0,956 | 0,947 | 0,942 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que la tarea no es de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el grafo ONNX de 22,7 M de parámetros (unos 91 MB de pesos), más el espacio de activaciones, que es mínimo con lotes pequeños y secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una NVIDIA T4, L4 o RTX 3060 es más que suficiente. También funciona en CPU con ONNX Runtime, que es el escenario natural para este tamaño.
- Cabe en cualquier GPU de consumo, incluidas las integradas y placas como Raspberry Pi para inferencia por CPU.
- Opciones de despliegue: ONNX Runtime (recomendado, es el formato publicado), y conversión a otros runtimes ONNX compatibles; no se publican pesos en safetensors ni GGUF, por lo que llama.cpp u Ollama no aplican directamente sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU y sub-milisegundo por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy test (misma particion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medical Intent Classifier v2 (MiniLM-L6) | 22,7 M | no disponible | 0,947 | Apache 2.0 | ONNX en Hugging Face |
| DistilBERT base fine-tuned | 67,0 M | 512 tokens (estandar del modelo base) | 0,936 | Apache 2.0 (modelo base) | no disponible como artefacto en este proyecto |
| BiLSTM + attention desde cero | 16,6 M | no disponible | 0,741 | no disponible | no disponible |

La comparación se limita a los tres modelos evaluados por el autor en la misma partición; no se dispone de datos de otros clasificadores de intenciones sanitarias comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico ni un sistema de triaje: el autor indica explícitamente que no diagnostica y que no es seguro para triaje.
- Una sola intención por mensaje: "fiebre y tos" recibe una única etiqueta, lo que pierde información en mensajes con síntomas múltiples.
- No cubre intenciones de lesiones: frases como "me he roto la pierna" se clasifican mal.
- Las preguntas sobre síntomas ("¿cuánto dura la gripe?") reciben la recomendación general del síntoma, no una respuesta específica.
- Las frases de emergencia se gestionan con una comprobación basada en reglas en la aplicación, no con este modelo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en mensajes ambiguos o fuera de la distribución de entrenamiento.
- Sesgos conocidos: no se documentan análisis de sesgo por subgrupo demográfico o dialecto; el entrenamiento se apoya en patrones sintéticos del autor y en CLINC150, lo que puede introducir sesgo de estilo.
- Limitación de idioma: solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y CLINC150 tienen sus propias condiciones (CLINC150 es CC BY 3.0), que deben respetarse en la redistribución.
- Caveat de producción: las métricas sobre frases de síntomas escritas por el mismo autor pueden ser optimistas; conviene validar con datos reales antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jinamshah/medical-intent-classifier
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio de código y registro de métricas: https://github.com/Jinam-Shah/Medical-Intent-Classifier
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
