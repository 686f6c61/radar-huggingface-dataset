# KrynexAI/Tiny-FI-15.8M

## Resumen

Tiny-FI-15.8M es un modelo de lenguaje para finlandes entrenado desde cero —sin pesos preentrenados— por el autor KrynexAI, con implementacion completa en NumPy puro (forward, backward y AdamW), sin PyTorch. Sigue una arquitectura tipo Llama decoder-only con RMSNorm, RoPE, SwiGLU y embeddings ligados, y cuenta con 15.797.376 parametros distribuidos en 8 capas, hidden size 384, 8 cabezas de atencion y FFN de 1024.

El modelo se presenta como una demo experimental de chat en formato ChatML con un tokenizador propio de 4.258 tokens (palabras frecuentes mas fallback por caracteres) y una ventana de contexto de solo 256 tokens. Su relevancia es mas metodologica que practica: demuestra que es posible entrenar un transformer completo en CPU de telefono con NumPy puro, aunque el resultado esta claramente infraentrenado.

No es un modelo de produccion. El propio autor advierte que las respuestas pueden ser repetitivas, incoherentes o factualmente incorrectas, y que el modelo rinde peor que su version anterior Tiny-FI-5.9M por haber recibido menos pasos efectivos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, tied embeddings) |
| Parametros totales | 15.797.376 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | Finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nombres compatibles con Llama); tokenizer.json propio, no compatible con AutoTokenizer |

## Arquitectura y entrenamiento

El modelo es un decoder-only denso de 8 capas con hidden size 384, 8 cabezas de atencion, FFN de 1024 y vocabulario de 4.258 tokens. Usa RMSNorm, RoPE (variante "half" en la implementacion de referencia), activacion SwiGLU y embeddings ligados (tie_word_embeddings=true). La inicializacion es aleatoria con semilla 42 y no parte de ningun modelo preentrenado.

El entrenamiento se realizo integramente en NumPy puro (forward, backward y AdamW con clipping global de gradiente 1.0), con learning rate 0.001 (warmup lineal y decaimiento coseno), weight decay 0.05 y batch de 4 conversaciones por paso. Los datos son `jejeso/suomi-instruct-2747` (2.591 ejemplos de entrenamiento) mas una muestra estratificada de 28.000 ejemplos de `jejeso/suomi-synth-instruct-250k`, para un total de 30.591 ejemplos. La perdida es cross-entropy de siguiente token sobre toda la conversacion. Se completaron 2.585 pasos de optimizador en unos 289 minutos activos en CPU de telefono con 4 hilos, y el entrenamiento se detuvo por limite de tiempo durante la epoca 1 (`stopped_early=true`), con una reanudacion desde checkpoint tras una terminacion del proceso. No se documenta RLHF ni DPO.

Las metricas de evaluacion publicadas son: en el eval original (156 ejemplos), perdida de secuencia completa 2,2749 y perdida en tokens de asistente 3,1489; en validacion sintetica (1.000 ejemplos), 1,2566 y 1,7132 respectivamente; en el conjunto combinado held-out (1.156 ejemplos), 1,4294 y 2,0930; y en el test sintetico (1.000 ejemplos), 1,2651 y 1,7129.

## Capacidades

- Generacion de texto en finlandes en formato de chat ChatML (etiquetas `im_start` e `im_end`).
- Dialogo de un turno o varios turnos cortos, limitado por la ventana de 256 tokens.
- Generacion con decodificacion greedy (`temperature=0.0`) y soporte de tokens de parada (PAD, im_start, im_end).
- Tokenizacion propia basada en palabras frecuentes con fallback por caracteres, mediante `TinyTokenizer`.
- Inferencia en NumPy puro sin dependencias de PyTorch, con clases `LlamaNumpy` y `load_safetensors`.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio, modo de razonamiento extendido ni multilingue fuera del finlandes.

## Casos de uso

- Docencia y formacion en entrenamiento desde cero: el repositorio incluye implementacion completa en NumPy, util para explicar backprop, AdamW y decodificacion autoregresiva sin la abstraccion de frameworks.
- Experimentos de tokenizadores personalizados: sirve como banco de pruebas para comparar tokenizadores de palabras y caracteres en un modelo minimo.
- Validacion de pipelines de entrenamiento en CPU: permite comprobar que un flujo completo (datos, entrenamiento, evaluacion, guardado safetensors) funciona en hardware muy limitado.
- Investigacion sobre infraentrenamiento: las metricas y muestras documentadas ofrecen un caso controlado de modelo detenido por presupuesto de tiempo, util para estudiar curvas de perdida y colapso de generacion.
- Base para fine-tuning didactico: al incluir pesos safetensors con nombres compatibles con Llama y un cargador NumPy, se puede emplear en ejercicios de ajuste supervisado en entornos sin GPU.
- Generacion de texto en demostraciones offline: al ejecutarse en NumPy puro, puede integrarse en scripts o entornos restringidos donde instalar PyTorch no es viable, siempre que se acepte la calidad experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo hay metricas de perdida del propio autor:

| Evaluacion | Ejemplos | Perdida secuencia completa | Perdida tokens de asistente |
|---|---|---|---|
| Eval original | 156 | 2,2749 | 3,1489 |
| Validacion sintetica | 1.000 | 1,2566 | 1,7132 |
| Combinado held-out | 1.156 | 1,4294 | 2,0930 |
| Test sintetico | 1.000 | 1,2651 | 1,7129 |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 15,8 M de parametros; a 4 bytes por parametro son unos 63 MB en fp32 y unos 32 MB en fp16. Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: innecesarias; el autor lo entreno en CPU de telefono con 4 hilos.
- Compatible con GPUs consumer basicas (por ejemplo, cualquier RTX o GTX con suficiente memoria para la ventana de 256 tokens), aunque el codigo publicado es NumPy puro y no usa GPU.
- Opciones de despliegue: solo la libreria NumPy incluida (`tiny_lm.py`, `np_llama.py`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y el tokenizador propio no es compatible con AutoTokenizer.
- Latencia y throughput: no disponibles de forma sistematica; el dato indirecto es el coste de entrenamiento (289 minutos en CPU de telefono) y la generacion greedy de 64 tokens en los ejemplos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Tiny-FI-15.8M | 15.797.376 | 256 | fi | Apache 2.0 | Infraentrenado; perdida combinada 1,4294 en secuencia completa |
| Tiny-FI-5.9M (mismo autor) | ~5,9 M | No disponible | fi | Apache 2.0 (inferida por el ecosistema del autor) | El autor indica que puntua mejor que Tiny-FI-15.8M en eval |
| Otros modelos tiny finlandeses from-scratch | No disponible | No disponible | fi | No disponible | No disponible |

El unico comparable documentado es Tiny-FI-5.9M del mismo autor, que segun la model card obtiene mejores resultados de evaluacion que la version de 15,8 M porque recibio mas pasos efectivos de entrenamiento.

## Limitaciones y advertencias

- Modelo infraentrenado: 2.585 pasos de optimizador con una interrupcion y reanudacion; el autor lo califica explicitamente de `stopped_early=true`.
- Las muestras greedy publicadas muestran repeticiones extensas, deriva de contenido y respuestas incoherentes (por ejemplo, a preguntas sobre la capital de Finlandia o sobre sumas aritmeticas).
- Sesgos: no documentados de forma especifica, pero los datos son mayoritariamente sinteticos y basados en plantillas, lo que induce repeticion de patrones en contextos inadecuados.
- Riesgo de alucinacion alto y absoluto: el modelo no tiene conocimiento fiable de hechos, no maneja eventos recientes y no calcula ni programa de forma consistente.
- Ventana de contexto muy reducida (256 tokens), lo que impide conversaciones largas o tareas con contexto extenso.
- Tokenizador propio incompatible con AutoTokenizer, lo que complica la integracion en herramientas estandar del ecosistema Hugging Face.
- Restricciones de licencia: Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el autor advierte que no debe emplearse como fuente fiable ni para decisiones importantes.
- No adecuado para produccion: es una demo experimental, sin datos de calidad en benchmarks estandar ni pruebas de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KrynexAI/Tiny-FI-15.8M
- Dataset de instrucciones finlandes: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Dataset sintetico de instrucciones finlandes: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Paper, blog o demo adicionales: no disponible
