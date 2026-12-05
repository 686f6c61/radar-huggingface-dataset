# failed09/bashkir-roberta

## Resumen
BashkirRoBERTa es un modelo de lenguaje enmascarado (masked language modeling) monolingüe para el idioma baskir, desarrollado por el usuario failed09. Se trata de un encoder transformer de tipo RoBERTa con Pre-LayerNorm, de 50,04 millones de parámetros, pensado para tareas de fill-mask y como base para fine-tuning en tareas downstream del baskir. El modelo se publica bajo licencia Apache-2.0 e incluye pesos en safetensors para Transformers, así como grafos ONNX en FP32, FP16 e INT8 para inferencia en CPU y edge.

Su relevancia radica en que el baskir es un idioma de bajos recursos, con escasa representación en modelos multilingües generalistas. Este modelo ofrece un encoder especializado, ligero y desplegable en hardware modesto, con una ventana de contexto de 256 subtokens y un tokenizador SentencePiece de 16.384 tokens. El proyecto incluye además un modelo relacionado de reconocimiento de nombres de persona (NER), lo que sugiere un ecosistema pequeño pero orientado a aplicaciones concretas sobre texto baskir.

La arquitectura es un transformer encoder de 8 bloques, con tamaño oculto de 640, 10 cabezas de atención y feed-forward de 2.560. El modelo requiere código personalizado (`trust_remote_code=True`) por su implementación Pre-LayerNorm, y se distribuye junto con grafos ONNX optimizados para despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder Pre-LayerNorm (tipo RoBERTa) |
| Parametros totales | 50.040.320 (50,04 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 subtokens |
| Tipos de cuantizacion | FP32, FP16 e INT8 dinámica (grafos ONNX) |
| Idiomas soportados | baskir (ba) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de 8 bloques con Pre-LayerNorm, tamaño oculto de 640, 10 cabezas de atención y dimensión feed-forward de 2.560. La matriz de embeddings de salida está atada a la de entrada. El tokenizador es SentencePiece BPE con 16.384 tokens, y los identificadores de tokens especiales están fijados: `<pad>` 0, `<unk>` 1, `<s>` 2, `</s>` 3, `[CLS]` 4, `[SEP]` 5 y `[MASK]` 6. La arquitectura personalizada obliga a cargar el modelo con `trust_remote_code=True` en Transformers.

El preentrenamiento se realizó con masked language modeling dinámico sobre un corpus monolingüe de baskir compuesto por fuentes enciclopédicas, periodísticas y literarias, con una tasa de enmascaramiento del 15 % de subtokens. La model card menciona una tokenización SentencePiece unigram con vocabulario de 32.000 en el diagrama de método, lo que no coincide con los 16.384 tokens indicados en la tabla de arquitectura y en el nombre del fichero del tokenizador; conviene tratar este dato con cautela. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO. Tras el preentrenamiento se exportaron los grafos ONNX en FP32, FP16 e INT8 dinámica, y el grafo FP32 se verificó contra el modelo PyTorch original en varias longitudes de secuencia y tamaños de lote, con coincidencia en las predicciones top.

## Capacidades
- Predicción de tokens enmascarados (fill-mask) sobre texto en baskir.
- Generación de sugerencias de tokens a partir del contexto, útil para autocompletado o corrección asistida.
- Servir como encoder base para fine-tuning en tareas downstream del baskir (clasificación, NER, etc.).
- Inferencia en CPU y edge mediante los grafos ONNX en INT8 y FP16.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo de texto libre: solo predice tokens enmascarados.
- Capacidad multilingüe limitada al baskir; no se documenta soporte para ruso u otros idiomas.

## Casos de uso
- Autocompletado y sugerencia de palabras en editores de texto en baskir: el modelo predice el token enmascarado a partir del contexto, por lo que puede integrarse en un corrector o teclado predictivo que consulte el grafo INT8 en local.
- Enriquecimiento de corpus y anotación asistida: dado un texto baskir con huecos, el modelo propone candidatos que un humano revisa, acelerando la creación de datasets etiquetados.
- Fine-tuning para clasificación de textos periodísticos o enciclopédicos en baskir: el checkpoint safetensors sirve como inicialización para tareas de clasificación con pocos datos etiquetados.
- Extracción de nombres de persona en documentos: combinado con el modelo NER relacionado (bashkir-roberta-ner), que reutiliza este encoder, para pipelines de anonimización o indexación de entidades.
- Despliegue en dispositivos de bajos recursos: el grafo INT8 de 60,9 MB permite ejecutar fill-mask en CPU sin GPU, adecuado para aplicaciones de escritorio o servidores modestos.
- Investigación lingüística sobre el baskir: análisis de colocaciones y frecuencias mediante las distribuciones de probabilidad del modelo en contextos enmascarados.
- Prototipado rápido de aplicaciones NLP para baskir: al ser un modelo pequeño y con licencia Apache-2.0, se puede integrar en demos y productos sin coste de licencia.

## Benchmarks y rendimiento
El proyecto reporta resultados diagnósticos de MLM sobre un conjunto de evaluación enciclopédico en baskir reservado:

| Metrica | Valor |
|---|---|
| Top-1 accuracy (predicción de subtoken enmascarado) | 24,7 % |
| Top-5 accuracy (predicción de subtoken enmascarado) | 54,0 % |

Estos resultados son diagnósticos de MLM y no una medida general de comprensión del lenguaje, ya que una máscara puede representar una palabra completa o un fragmento de subtoken. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el modelo es muy pequeño; en FP32 ocupa unos 200 MB de pesos y en FP16 unos 121 MB. La inferencia en GPU requiere menos de 1 GB de VRAM en la práctica.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060 o superior es más que suficiente. Para entrenamiento o fine-tuning, una RTX 4090 o A100 acelera el proceso, aunque el modelo cabe en GPUs de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU mediante ONNX.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), ONNX Runtime (CPU, FP32/FP16/INT8), y potencialmente llama.cpp u Ollama no aplican porque no es un modelo generativo causal. vLLM y TGI no están orientados a este tipo de encoder.
- Latencia y throughput: no se han publicado cifras concretas. Por el tamaño (50 M de parámetros) y el contexto de 256 tokens, la latencia en CPU con INT8 es del orden de milisegundos por secuencia, adecuada para aplicaciones interactivas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| BashkirRoBERTa (failed09) | 50,04 M | 256 | baskir | Apache-2.0 | safetensors, ONNX |
| mBERT (bert-base-multilingual-cased) | 178 M | 512 | 104 idiomas (incluye baskir de forma limitada) | Apache-2.0 | safetensors, PyTorch |
| XLM-RoBERTa base | 278 M | 512 | 100 idiomas | MIT | safetensors, PyTorch |
| RuBERT / modelos eslavos | ~180 M | 512 | ruso y afines | variable | PyTorch |

BashkirRoBERTa es mucho más pequeño que los modelos multilingües, lo que reduce costes de inferencia y permite despliegue en CPU, a cambio de una menor cobertura y de estar especializado únicamente en baskir. Los modelos multilingües como mBERT o XLM-R ofrecen mayor contexto (512 tokens) y mejor rendimiento general, pero no están optimizados para el baskir y son considerablemente más pesados. No se dispone de comparaciones directas de rendimiento en baskir entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Solo se ha evaluado con precisión diagnóstica de MLM; no está fine-tuneado para ninguna tarea downstream.
- Una máscara puede corresponder a un subtoken parcial, no siempre a una palabra completa, lo que complica su uso directo en producción sin revisión.
- Las predicciones reflejan el corpus de entrenamiento y pueden favorecer formulaciones frecuentes o enciclopédicas, con riesgo de sesgo de dominio.
- El contexto es de solo 256 subtokens, insuficiente para documentos largos o conversaciones multi-turno.
- El modelo es monolingüe en baskir; no se documenta soporte para ruso, inglés u otros idiomas.
- Requiere `trust_remote_code=True` por la arquitectura personalizada, lo que implica ejecutar código del repositorio; conviene auditar dicho código antes de usarlo en producción.
- No se redistribuyen los textos de entrenamiento; las solicitudes de procedencia o retirada deben dirigirse al mantenedor.
- La discrepancia entre el vocabulario de 32.000 tokens del diagrama de método y los 16.384 tokens de la tabla y del tokenizador es una inconsistencia documental a tener en cuenta.
- Licencia Apache-2.0 permite uso comercial, pero al ser un modelo pequeño y poco evaluado, no se recomienda para producción crítica sin validación adicional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-roberta
- Modelo NER relacionado: https://huggingface.co/failed09/bashkir-roberta-ner
