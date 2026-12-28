# jejeso/Tiny-FI-5.9M

## Resumen

Tiny-FI-5.9M es un modelo de lenguaje en finés entrenado desde cero (inicialización aleatoria sobre PyTorch/NumPy puro, sin pesos preentrenados) por el autor jejeso. Emplea una arquitectura de decodificador estilo Llama con RMSNorm, RoPE, SwiGLU y embeddings ligados, con 5.910.272 parámetros y una ventana de contexto de 256 tokens. Se trata de un experimento de chat con formato ChatML pensado como demostración técnica, no como modelo de producción.

El modelo se entrenó íntegramente en NumPy puro (forward, backward y AdamW implementados manualmente) durante unos 275 minutos en la CPU de un móvil con 4 hilos, acumulando 3.971 pasos de optimizador sobre 30.591 ejemplo de conversación procedentes de dos datasets propios: `jejeso/suomi-instruct-2747` y una muestra estratificada de `jejeso/suomi-synth-instruct-250k`. Su relevancia es principalmente didáctica: demuestra que es posible entrenar un decodificador Llama funcional desde cero sin frameworks de deep learning y con recursos de hardware mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings ligados) |
| Parametros totales | 5.910.272 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nombres compatibles con Llama) |

Detalles adicionales de configuracion: 6 capas (`num_hidden_layers=6`), `hidden_size=256`, `num_attention_heads=8`, `intermediate_size=704`, `vocab_size=4258`, `tie_word_embeddings=true`.

## Arquitectura y entrenamiento

El modelo es un transformer de decodificador de 6 capas con normalizacion RMSNorm, codificacion posicional rotatoria (RoPE, variante `half`), activacion SwiGLU en el bloque feed-forward de 704 unidades ocultas y pesos de embedding/computacion ligados. El vocabliario es un tokenizador personalizado de palabras y caracteres (palabras mas frecuentes + respaldo por caracteres) que no es compatible con `AutoTokenizer`. El formato de prompt es ChatML con los tokens especiales `im_start`, `im_end` y `pad`.

El entrenamiento se realizo desde inicializacion aleatoria (semilla 42) implementando forward, backward y AdamW en NumPy puro. Se usaron 30.591 conversaciones (2.591 de `jejeso/suomi-instruct-2747` y 28.000 de la muestra estratificada de `jejeso/suomi-synth-instruct-250k`), con entropia cruzada por token sobre toda la conversacion, tasa de aprendizaje 0,0015 con calentamiento lineal y decaimiento coseno, `weight_decay=0,05`, recorte de gradiente global 1,0 y tamano de lote de 4 conversaciones. Se ejecutaron 3.971 pasos de optimizador y el entrenamiento se detuvo por un limite de tiempo de 275 minutos durante la epoca 1 (`stopped_early=true`). No se empleo RLHF, DPO ni ajuste por refuerzo.

Perdidas reportadas por el autor: evaluacion original (156 ejemplos) con perdida de secuencia completa 2,0483 y perdida en tokens de asistente 2,7455; validacion sintetica (1.000 ejemplos) con 1,1869 y 1,3522; evaluacion combinada retenida (1.156 ejemplos) con 1,3331 y 1,7208; test sintetico (1.000 ejemplos) con 1,1911 y 1,3443.

## Capacidades

- Generacion de texto en fines en formato ChatML mediante decodificacion autoregresiva (glotona o con temperatura).
- Conversacion multirrobo limitada a 256 tokens de contexto, con una o dos respuestas cortas en practica.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento de cadena profunda.
- Capacidad aritmetica y de calculo practicamente nula: las muestras del autor muestran respuestas erroneas ("18 + 43 = 500").
- Capacidad de traduccion muy limitada: las muestras muestran respuestas desviadas ("Englanniksi: please!").
- No soporta vision, audio ni modalidades adicionales.
- No incluye modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Ejercicio didactico de implementacion: sirve para ensenar los componentes de un decodificador Llama (RMSNorm, RoPE, SwiGLU, embeddings ligados) y para reproducir su entrenamiento en NumPy puro sin dependencias de PyTorch.
- Experimentacion en hardware muy limitado: permite entrenar e inferir un LM completo en la CPU de un telefonil o en un portatil sin GPU, util para cursos y talleres sobre LLMs desde cero.
- Estudio de tokenizadores personalizados: su tokenizador de palabras y caracteres (4.258 tokens) permite analizar el efecto de vocabularios pequenos en idiomas de baja digitalizacion como el fines.
- Prueba de pipelines de generacion en streaming: su peso minimo facilita integrar bucles de generacion autoregresiva en entornos donde no se disponga de frameworks de aprendizaje profundo.
- Base para fine-tuning de investigacion: con 5.91 M de parametros y licencia Apache 2.0, puede partir como modelo base en experimentos de ajuste sobre datos de dominio en fines de baja escala.
- Demostracion educativa de ChatML: sirve para explicar la construccion de prompts con roles (`user`, `assistant`) y tokens especiales `im_start` e `im_end`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas estandar). El autor unicamente reporta perdidas de entropia cruzada:

| Conjunto de evaluacion | Perdida secuencia completa | Perdida tokens de asistente | Ejemplos |
|---|---|---|---|
| Evaluacion original | 2,0483 | 2,7455 | 156 |
| Validacion sintetica | 1,1869 | 1,3522 | 1.000 |
| Evaluacion combinada retenida | 1,3331 | 1,7208 | 1.156 |
| Test sintetico | 1,1911 | 1,3443 | 1.000 |

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB para los pesos en float32 (5,91 M de parametros x 4 bytes), sin necesidad de cuantizacion.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU de escritorio, portatil o incluso telefonil.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso integradas) con uso practicamente nulo de memoria.
- Opciones de despliegue: el repositorio incluye `tiny_lm.py` y `np_llama.py` con inferencia en NumPy puro; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI, y no se incluye codigo de PyTorch.
- Latencia y throughput: no disponible como dato medido; por el tamano y la ventana de 256 tokens se espera una latencia muy baja en CPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny-FI-5.9M | 5,91 M | 256 | Finés | Apache 2.0 | Hugging Face |
| Tiny-FI-1.5M (mismo autor) | ~1,5 M | No disponible | Finés | No disponible | No disponible en la busqueda |
| TurkuNLP GPT finlandes | No disponible | No disponible | Finés | No disponible | No disponible |

No se dispone de datos de benchmarks comparables publicados para Tiny-FI-5.9M ni de sus alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es muy pequeno (5,91 M de parametros) y se entreno con 3.971 pasos dentro de un presupuesto de 275 minutos en CPU de telefonil; no compite con modelos de gran escala.
- La mayoria de los datos de entrenamiento son sinteticos y basados en plantillas; el modelo tiende a repetir patrones en contextos inadecuados.
- El conocimiento se limita a los datos de entrenamiento: no conoce acontecimientos recientes y no calcula ni programa de forma fiable.
- Las muestras del autor muestran respuestas agramaticales, repetitivas, fuera de tema o factualmente erroneas; no debe usarse como fuente fiable ni para decisiones importantes.
- La ventana de contexto de 256 tokens limita drasticamente conversaciones y documentos largos.
- El tokenizador es personalizado y no compatible con `AutoTokenizer`; requiere usar `TinyTokenizer`.
- La licencia Apache 2.0 permite uso comercial, pero el entrenamiento se detuvo prematuramente y el modelo no esta validado para produccion.
- Riesgo elevado de alucinacion y de deriva del tema en conversaciones.

## Enlaces

- Hugging Face: https://huggingface.co/jejeso/Tiny-FI-5.9M
- Dataset `jejeso/suomi-instruct-2747`: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Dataset `jejeso/suomi-synth-instruct-250k`: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
