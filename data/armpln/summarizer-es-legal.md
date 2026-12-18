# armpln/summarizer-es-legal

## Resumen

`armpln/summarizer-es-legal` es un modelo BART encoder-decoder afinado para resumen abstractivo de sentencias del Tribunal Constitucional español en materia de divorcio, separación y derecho de familia. Lo desarrolla el usuario `armpln` como ejercicio práctico de fine-tuning de un modelo secuencia-a-secuencia, partiendo de `mrm8488/bart-legal-base-es`, un BART preentrenado sobre textos legales en español y sin ajuste posterior para ninguna tarea concreta.

El modelo recibe el texto completo de una sentencia y genera un resumen breve que imita la estructura de las síntesis de referencia del dataset `albertgd/legal-divorce-es` (encabezados como *Descriptive Synthesis* y *Summary*). Cuenta con 140.804.896 parámetros y un límite de entrada de 1.024 tokens impuesto por la arquitectura BART, insuficiente para la mayoría de sentencias del corpus, que promedian 2.189 tokens y alcanzan hasta 5.312.

Su relevancia es limitada y de carácter experimental: el propio autor lo declara no apto para uso legal profesional. El interés técnico reside en documentar de forma transparente un caso de fine-tuning con un dataset muy pequeño (117 ejemplos de entrenamiento, 26 de test) y en exponer con claridad los artefactos de evaluación asociados, como la inflación de ROUGE por plantilla o la invención de números de recurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (encoder-decoder, transformer) |
| Parametros totales | 140.804.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada; 512 tokens de salida durante el entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mrm8488/bart-legal-base-es |
| Dataset de entrenamiento | albertgd/legal-divorce-es |
| Tamano del repositorio | 0,6 GB |
| Libreria | transformers |
| Pipeline | summarization (etiqueta del Hub; la pipeline se elimino en transformers v5) |

## Arquitectura y entrenamiento

El modelo es un BART estándar de tipo encoder-decoder, heredado de `mrm8488/bart-legal-base-es`, preentrenado sobre textos legales en español. El ajuste se realizó sobre el dataset `albertgd/legal-divorce-es`, compuesto por 168 sentencias anonimizadas del Tribunal Constitucional español sobre divorcio, separación y derecho de familia. La entrada es la columna `text` (texto íntegro de la sentencia) truncada a 1.024 tokens, y el objetivo es la columna `sintesis` (resumen de referencia) truncada a 512 tokens, límite que cubre el 76 % de los resúmenes de entrenamiento. El dataset no traía particiones predefinidas, por lo que se dividió en 117 ejemplos de entrenamiento, 25 de validación y 26 de test mediante dos llamadas a `train_test_split` con semilla 42.

El entrenamiento empleó 25 épocas, learning rate de 3e-05, batch size efectivo de 16 (4 por dispositivo con 4 pasos de acumulación de gradientes), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y precisión mixta nativa (AMP). La mejor pérdida de validación registrada fue 1,9508 en la época 15; la pérdida de entrenamiento final fue 1,9569. No se aplicaron técnicas de alineación como RLHF o DPO, ni innovaciones de decodificación especulativa o atención lineal: el modelo se genera con decodificación por búsqueda en haz (`num_beams=4`).

## Capacidades

- Resumen abstractivo de textos legales en español, con salida estructurada según la plantilla del dataset de referencia.
- Generación de texto condicionada a una entrada larga (hasta 1.024 tokens), aunque con truncado obligado en sentencias reales.
- Reproducción fiable de la estructura de plantilla de las síntesis (*Descriptive Synthesis* y *Summary*) gracias al ajuste sobre resúmenes con formato fijo.
- Captura del resultado principal de la sentencia en la mayoría de los casos (por ejemplo, que un recurso es desestimado).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe no documentada: el modelo está ajustado exclusivamente para español.
- No dispone de modo de razonamiento explícito (etiquetas think), visión, audio ni otras modalidades.

## Casos de uso

- Prototipado académico de resumen legal: el modelo sirve para practicar el fine-tuning de modelos secuencia-a-secuencia sobre corpus jurídicos y para estudiar cómo se comporta un BART pequeño en un dominio especializado con pocos datos.
- Generación de borradores de síntesis para revisión humana: en un flujo interno de un despacho o departamento jurídico, el modelo puede producir un primer resumen de una sentencia que un profesional revisa y corrige antes de su uso, aprovechando que reproduce la estructura esperada.
- Indexación y etiquetado preliminar de documentos: los resúmenes generados pueden alimentar un buscador o un sistema de clasificación temática como texto auxiliar, siempre que no se tomen como fuente de verdad jurídica.
- Estudio de artefactos de evaluación en NLP: el modelo es un caso útil para analizar cómo una plantilla fija infla las métricas ROUGE y cómo el truncado de entradas largas degrada la calidad del resumen.
- Investigación sobre truncado y ventana de contexto en BART: permite medir empíricamente el impacto de perder el final de la sentencia (donde residen el razonamiento y el fallo) frente a modelos con contextos mayores.
- Docencia y formación en ingeniería de modelos: sirve como ejemplo reproducible de pipeline de entrenamiento con `Trainer`, AMP, acumulación de gradientes y partición manual de un dataset sin splits.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (evaluación sobre 26 sentencias de test no vistas, con `num_beams=4` y `max_new_tokens=512`) son los siguientes:

| Metrica | Valor |
|---|---|
| Test loss | 1,9891 |
| ROUGE-1 | 46,26 |
| ROUGE-2 | 32,99 |
| ROUGE-L | 41,14 |
| ROUGE-Lsum | 42,20 |

El model-index oficial no incluye resultados adicionales (`results: []`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte explícitamente de que las cifras ROUGE están parcialmente infladas por la plantilla fija de los resúmenes de referencia y de que el conjunto de evaluación es muy pequeño (26 ejemplos).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,56 GB solo para pesos (140,8 M de parámetros), más memoria de activaciones y caché del decodificador; en la práctica cabe con holgura en cualquier GPU con 2 GB o más.
- VRAM estimada en FP16/BF16: alrededor de 0,28 GB para pesos, con margen amplio para secuencias de 1.024 tokens.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU para inferencia puntual. Para entrenamiento, el autor usó batch size 4 con acumulación de gradientes, lo que indica que el ajuste cabe en GPUs de gama media con 8-16 GB.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM.generate` (método recomendado por el autor, ya que la pipeline `summarization` se eliminó en transformers v5). No hay evidencia de conversión a GGUF ni de soporte en llama.cpp u Ollama; vLLM y TGI no están documentados para este modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| armpln/summarizer-es-legal | 140,8 M | 1.024 tokens | no disponible | Hub de Hugging Face | Ajustado a 117 sentencias del TC sobre divorcio |
| mrm8488/bart-legal-base-es | no disponible | no disponible | no disponible | Hub de Hugging Face | Modelo base sin ajuste de tarea; preentrenado en textos legales en español |
| Modelos BART en español de uso general (p. ej. BART-base-es) | ~140 M (orden de magnitud) | 1.024 tokens | no disponible | Hub de Hugging Face | No especializados en dominio legal; no verificados en esta búsqueda |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto y disponibilidad; los benchmarks de los modelos alternativos no están documentados aquí.

## Limitaciones y advertencias

- Solo se lee el principio de cada sentencia: BART admite como máximo 1.024 tokens de entrada y todas las sentencias del dataset lo superan (media de 2.189 tokens, máximo de 5.312). El modelo nunca ve el final del texto, donde suelen estar el razonamiento jurídico y el fallo.
- Riesgo de invención de detalles: en el conjunto de test el modelo produjo un número de recurso incorrecto (96/1987 en lugar de 607/1987). No deben confiarse números de caso, fechas ni otros datos específicos de los resúmenes generados.
- Resúmenes potencialmente incompletos: suele capturar el resultado principal (por ejemplo, que un recurso es desestimado), pero puede omitir parte de los fundamentos jurídicos recogidos en el resumen de referencia.
- Métricas ROUGE parcialmente infladas por la plantilla: los resúmenes de referencia siguen una estructura fija con encabezados y frases recurrentes; el modelo reproduce bien esa estructura, lo que eleva ROUGE aunque el contenido específico no sea plenamente correcto.
- Dataset muy pequeño: 117 ejemplos de entrenamiento y 26 de test, por lo que las métricas pueden variar considerablemente.
- Resúmenes de referencia largos truncados: los objetivos se limitaron a 512 tokens durante el entrenamiento, lo que cubre el 76 % de los resúmenes de entrenamiento.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- Uso profesional no recomendado: el autor indica explícitamente que el modelo no es apto para uso legal profesional y no debe emplearse como fuente de información jurídica sin revisión humana.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: ajustado exclusivamente para español; no hay evaluación multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armpln/summarizer-es-legal
- Modelo base: https://huggingface.co/mrm8488/bart-legal-base-es
- Dataset de entrenamiento: https://huggingface.co/datasets/albertgd/legal-divorce-es
- Guía del curso de Hugging Face sobre summarization: https://huggingface.co/learn/llm-course/en/chapter7/5
