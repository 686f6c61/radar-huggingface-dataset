# brittnismith/politeness-twitter-xlm-roberta-base-sentiment-s1

## Resumen

`politeness-twitter-xlm-roberta-base-sentiment-s1` es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de `cardiffnlp/twitter-xlm-roberta-base-sentiment`, un encoder multilingüe basado en XLM-RoBERTa entrenado originalmente sobre publicaciones de Twitter/X. El autor, `brittnismith`, lo publica como un experimento de clasificación orientado a la detección de cortesía en texto breve, presumiblemente tuits, aunque la model card no explicita la tarea exacta ni las etiquetas de salida.

El modelo cuenta con 278.045.186 parámetros en pesos completos y un repositorio de 1,1 GB en formato safetensors, compatible con la librería `transformers` y con el pipeline `text-classification`. Su relevancia es limitada: se trata de un artefacto de investigación con cero descargas y cero valoraciones en el momento de la consulta, sin licencia declarada ni idiomas documentados, por lo que debe tratarse como un prototipo reproducible más que como un componente listo para producción.

Al estar construido sobre una base multilingüe de Twitter, hereda la capacidad de procesar texto social en varios idiomas, si bien el autor no ha publicado la lista concreta de idiomas soportados ni la composición del conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) con cabeza de clasificación de secuencias |
| Parametros totales | 278.045.186 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de XLM-RoBERTa, no documentada en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | No disponibles (el modelo base es multilingüe) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `cardiffnlp/twitter-xlm-roberta-base-sentiment`, un encoder XLM-RoBERTa con 278 millones de parámetros adaptado al dominio de Twitter/X. Se entrenó con el `Trainer` de `transformers` durante 3 épocas, con `learning_rate` de 2e-05, `train_batch_size` y `eval_batch_size` de 8, semilla 1, optimizador `ADAMW_TORCH_FUSED` con betas (0,9; 0,999) y epsilon 1e-08, y planificador lineal. El conjunto de entrenamiento aparece como `None` en la model card, por lo que no se conoce su tamaño, composición ni procedencia.

La evolución del entrenamiento muestra una pérdida de validación de 0,3558 en la época 1 (paso 217), 0,4678 en la época 2 (paso 434) y 0,4962 en la época 3 (paso 651), con precisiones de 0,9119, 0,9067 y 0,9016 respectivamente. El patrón indica sobreajuste a partir de la primera época: la pérdida de validación empeora de forma sostenida mientras la precisión cae ligeramente, por lo que la época 1 sería el punto de control más prometedor. No se documenta ningún tipo de RLHF, DPO ni innovación técnica adicional.

## Capacidades

- Clasificación de texto breve (pipeline `text-classification`), orientada según el nombre del modelo a la detección de cortesía en publicaciones de Twitter/X.
- Procesamiento multilingüe heredado del modelo base XLM-RoBERTa, aunque sin lista de idiomas confirmada por el autor.
- Inferencia por encoder con salida de logits por clase; el número y nombre de etiquetas no están documentados.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo de razonamiento, visión, audio ni capacidades de agente.
- Compatible con `transformers` y con la infraestructura de endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Moderación de comunidades en redes sociales: el modelo puede clasificar publicaciones breves en categorías de cortesía o descortesía para priorizar revisiones humanas, aprovechando su ajuste específico sobre texto de Twitter/X.
- Análisis de sentimiento y tono en investigación académica: útil para estudios de comunicación política o sociología digital que necesiten etiquetar corpus de tuits con un encoder ligero y reproducible.
- Filtrado previo en pipelines de atención al cliente: al ser un encoder de 278 millones de parámetros, puede ejecutarse en CPU o GPU modesta para descartar mensajes hostiles antes de pasarlos a un modelo generativo mayor.
- Detección de toxicidad y abuso en foros: combinado con un clasificador adicional, sirve como primera capa de cribado sobre mensajes cortos multilingües.
- Etiquetado asistido de datasets: para construir conjuntos de entrenamiento de mayor tamaño en tareas de cortesía o sentimiento, usando el modelo como anotador automático con revisión humana posterior.
- Monitorización de reputación de marca: clasificación por lotes de menciones en redes para medir la evolución del tono a lo largo del tiempo.

## Benchmarks y rendimiento

El autor no ha declarado resultados en el `model-index` (lista vacía). Los únicos datos disponibles son las métricas de validación registradas durante el entrenamiento:

| Epoca | Paso | Perdida de validacion | Precision |
|---|---|---|---|
| 1.0 | 217 | 0,3558 | 0,9119 |
| 2.0 | 434 | 0,4678 | 0,9067 |
| 3.0 | 651 | 0,4962 | 0,9016 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, F1 por clase, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos más activaciones; en fp16/bf16 rondaría los 560 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo (GTX 1650, RTX 3050, etc.) y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con pipeline `text-classification`, exportación a ONNX, o servidores de inferencia compatibles con modelos de Hugging Face (TGI, aunque el modelo es pequeño para aprovechar TGI). No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles. Por el tamaño del encoder, se espera del orden de milisegundos por secuencia en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brittnismith/politeness-twitter-xlm-roberta-base-sentiment-s1 | 278 M | No disponible | Clasificacion de cortesía en texto breve | No disponible | Hugging Face (0 descargas) |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | ~278 M | No disponible | Sentimiento multilingüe en Twitter | No disponible en esta ficha | Hugging Face (modelo base ampliamente usado) |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens (RoBERTa base) | Sentimiento en inglés | No disponible en esta ficha | Hugging Face |
| xlm-roberta-base | ~278 M | 512 tokens | Modelo base multilingüe | MIT (según ficha pública de XLM-R) | Hugging Face |

El modelo aquí descrito se diferencia de su base principalmente por el ajuste fino en la tarea de cortesía, pero carece de documentación de licencia, idiomas y etiquetas, lo que dificulta una comparación rigurosa frente a alternativas consolidadas como los clasificadores de sentimiento de CardiffNLP.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue.
- Idiomas no documentados: aunque el modelo base es multilingüe, no se confirma qué idiomas cubre el ajuste fino ni con qué calidad.
- Conjunto de entrenamiento desconocido (`None` en la model card): no se puede evaluar el sesgo ni la representatividad de los datos.
- Sobreajuste evidente: la pérdida de validación empeora entre la época 1 y la 3, por lo que el checkpoint final no es necesariamente el mejor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos fuera de dominio (por ejemplo, registros formales o textos largos).
- Sin métricas por clase ni matriz de confusión: la precisión global de 0,90 puede ocultar un rendimiento pobre en clases minoritarias.
- Artefacto con cero descargas y cero valoraciones: no hay evidencia de uso en producción ni validación independiente.
- Etiquetas de salida no documentadas: es necesario inspeccionar `config.json` para conocer el número y nombre de clases antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brittnismith/politeness-twitter-xlm-roberta-base-sentiment-s1
- Modelo base: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- Documentación de XLM-RoBERTa en `transformers`: https://huggingface.co/docs/transformers/model_doc/xlm-roberta
