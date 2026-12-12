# farefaine/qal-xlarge

## Resumen

Qal xlarge es un modelo de lenguaje de tipo GPT entrenado desde cero para tigriña (ti), una lengua semítica etíope de bajos recursos. Lo desarrolla farefaine como parte de la serie "Building Qal", que entrena cinco tamanos con los mismos datos, tokenizer y receta para permitir comparaciones controladas. La variante xlarge cuenta con 69,4 millones de parametros, 8 capas, 12 cabezas de atencion y una dimension de embedding de 768.

El modelo aborda el problema de la escasez de recursos linguisticos para tigriña: la mayoria de los LLM disponibles apenas cubren este idioma. Qal se plantea como un modelo fundacional pequeno que pueda servir de base para tareas posteriores de generacion de texto y fine-tuning en tigriña, con un vocabulario BPE de 8.192 tokens adaptado al idioma.

La relevancia actual radica en su caracter abierto (licencia CC BY-SA 4.0) y en la publicacion de checkpoints intermedios de entrenamiento, lo que facilita estudiar la dinamica del entrenamiento en regimen de bajos recursos. Su ventana de contexto es muy limitada (128 tokens) y no ha sido ajustado para seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (8 capas, 12 cabezas, dim 768) |
| Parametros totales | 69.367.296 (69,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | Tigriña (ti) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

Otros datos: vocabulario de 8.192 tokens (BPE), embeddings posicionales aprendidos y absolutos, tamano del repo de 1,1 GB, 93 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Qal xlarge es un transformer decoder-only de tipo GPT-2, con embeddings posicionales absolutos aprendidos (una tabla indexada por posicion, igual que la de tokens) en lugar de posiciones relativas o rotatorias. El tokenizer es un BPE de 8.192 tokens entrenado para tigriña. El entrenamiento se realizo con BF16 en una sola GPU, AdamW (betas 0,9 y 0,99), weight decay 0,1, dropout 0,1, batch de 192 secuencias de 128 tokens y un pico de learning rate de 0,0015 con schedule warmup-stable-decay.

El corpus es una version limpiada de `farefaine/tigrinya-pretraining`, de unos 79 millones de tokens por epoca, compuesto principalmente por texto periodistico. Se entrenaron 120 epocas (385.116 pasos): las primeras 20 provienen de una ejecucion previa de 30 epocas y el resto continua desde ese checkpoint, manteniendo el learning rate hasta la epoca 96 y decayendo despues. No se documenta RLHF, DPO ni ajuste por instrucciones. El repo conserva revisiones intermedias (`pre-decay`, `30ep-final`, `epoch-20`) con sus perdidas de validacion, lo que permite analizar el efecto del decaimiento del learning rate: la perdida baja de aproximadamente 3,20 al inicio del decaimiento a 2,79 al final.

## Capacidades

- Generacion de texto autoregresiva en tigriña, con muestreo por temperatura (el ejemplo de la model card usa temperatura 0,8).
- Modelo de lenguaje base: predice el siguiente token, sin modo de razonamiento ni instrucciones.
- Capacidades multilingues: solo tigriña; no se documenta soporte de otros idiomas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene vision, audio ni modo de pensamiento.
- No incluye etiquetas think ni ningun formato de chat.

## Casos de uso

- Investigacion sobre modelos de lenguaje de bajos recursos: sirve como linea base reproducible (cinco tamanos con la misma receta) para estudiar escalado y dinamica de entrenamiento en tigriña.
- Fine-tuning para tareas downstream en tigriña: clasificacion de texto, etiquetado o generacion especifica tras ajuste supervisado, aprovechando que es un modelo pequeno y entrenable en una sola GPU.
- Generacion de texto asistida en tigriña: completar frases o parrafos cortos en contextos de menos de 128 tokens, con revision humana obligatoria.
- Evaluacion de tokenizers para lenguas semiticas: su vocabulario BPE de 8.192 tokens permite comparar la eficiencia de tokenizacion frente a tokenizers multilingues genericos.
- Docencia y divulgacion: el codigo y los checkpoints intermedios hacen de Qal un caso practico para explicar el entrenamiento de un transformer desde cero.
- Experimentos de decodificacion y perplexity: util para medir el efecto de estrategias de muestreo y schedules de learning rate en un modelo pequeno y controlado.
- Prototipado de correctores o autocompletado de frases cortas: con la ventana de 128 tokens, encaja en tareas de sugerencia de texto acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta perdida y perplexity del modelo de lenguaje:

| Split | Loss | Perplexity |
|---|---|---|
| Validacion | 2,786 | 16,2 |
| Test | 2,805 | 16,5 |

Perdidas de validacion de las revisiones intermedias: `pre-decay` aproximadamente 3,21; `30ep-final` 2,935; `epoch-20` aproximadamente 3,32.

## Requisitos de hardware

- VRAM para inferencia: el modelo completo pesa unos 69,4 M de parametros (aproximadamente 139 MB en FP16/BF16 y unos 278 MB en FP32); cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna, desde una GTX 1650 o RTX 3060 hasta A100/H100; el entrenamiento se hizo en una sola GPU con BF16.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas actuales e incluso en CPU para inferencia.
- Opciones de despliegue: el codigo oficial usa PyTorch y la clase `GPT` del repositorio `farefaine/qal`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles; al ser un modelo de 8 capas y contexto de 128 tokens, la latencia esperada es muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Qal xlarge | 69,4 M | 128 | Tigriña | CC BY-SA 4.0 | Entrenado desde cero, sin ajuste por instrucciones |
| Qal large | 55,3 M | no disponible | Tigriña | no disponible en la informacion | Misma serie y receta; permite comparacion controlada |
| Otros tamanos de la serie Qal | no disponible | no disponible | Tigriña | no disponible en la informacion | Cinco tamanos en total, mismo data y tokenizer |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Fiabilidad factual baja: entrenado con unos 79 M de tokens de texto mayoritariamente periodistico; produce tigriña fluida pero no es fiable para hechos.
- No esta ajustado para seguir instrucciones; no debe usarse como asistente conversacional sin fine-tuning previo.
- Ventana de contexto muy corta (128 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo cubre tigriña; no hay capacidades multilingues documentadas.
- Hereda los sesgos de sus fuentes de datos (texto periodistico publico).
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones para productos propietarios.
- Riesgo de alucinacion elevado por el tamano y la naturaleza del corpus; requiere supervision humana en cualquier uso en produccion.
- Dependencia del codigo del repositorio GitHub para cargar los pesos; no hay integracion estandar con librerias de inferencia populares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-xlarge
- Coleccion Qal: https://huggingface.co/collections/farefaine/qal
- Variante large: https://huggingface.co/farefaine/qal-large
- Repositorio de codigo: https://github.com/farefaine/qal
- README del repositorio: https://github.com/farefaine/qal/blob/main/README.md
- Serie de blogs "Building Qal": https://fanus.dev/blogs
- Articulo sobre la construccion del modelo: https://farefaine.substack.com/p/417-building-qal-how-i-built-a-gpt
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- TLMD (Gaim, Yang & Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park & Park, 2023): https://github.com/fgaim/TiQuAD
