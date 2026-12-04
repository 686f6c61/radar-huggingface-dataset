# kevinerazo07/quijote-gpt

## Resumen

QuijoteGPT es un modelo de lenguaje de tipo GPT decoder-only entrenado desde cero por Kevin Erazo (Institución Universitaria del Putumayo, Colombia) como proyecto educativo de la asignatura de Inteligencia Artificial. Su objetivo no es competir con modelos generativos de propósito general, sino demostrar de forma reproducible el ciclo completo de entrenamiento de un transformer a pequeña escala: tokenización, definición de arquitectura, bucle de entrenamiento y evaluación.

El modelo opera a nivel de carácter sobre el texto de *Don Quijote de la Mancha* (Project Gutenberg, dominio público) y predice el siguiente carácter a partir de los 256 anteriores. Con 10.809.692 parámetros, 6 bloques transformer, 6 cabezas de atención y una dimensión de embedding de 384, se sitúa en la categoría de modelos de juguete (toy models) orientados al aprendizaje, no a producción.

Su relevancia es fundamentalmente pedagógica: el código está comentado en español, el entrenamiento completo cabe en 27,5 minutos en una GPU de portátil (RTX 5060 Laptop) y la licencia MIT permite reutilizar libremente tanto el código como los pesos. No dispone de afinado por instrucciones, RLHF ni DPO, por lo que no funciona como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT), 6 bloques, 6 cabezas de atencion, dim. de embedding 384 |
| Parametros totales | 10.809.692 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Espanol (castellano de la edicion de Project Gutenberg) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención causal, 6 bloques, 6 cabezas de atención y dimensión de embedding de 384, con dropout de 0,2. La tokenización es a nivel de carácter con un vocabulario de 92 símbolos derivado del corpus. La entrada es una secuencia de 256 caracteres y la salida es una distribución sobre el siguiente carácter.

El entrenamiento se realizó sobre el texto completo de *Don Quijote de la Mancha* (eBook n.º 2000 de Project Gutenberg, sin cabecera ni pie), con una división 90/10 entre entrenamiento y validación. Se usó AdamW con learning rate 1e-3, lotes de 64, 5000 pasos y precisión bf16 en una NVIDIA GeForce RTX 5060 Laptop GPU, con un tiempo total de 27,5 minutos. No hubo RLHF, DPO ni SFT: el modelo se limita al objetivo de modelado de lenguaje autorregresivo. La implementación está inspirada en nanoGPT y en la clase de Andrej Karpathy "Let's build GPT: from scratch, in code, spelled out".

## Capacidades

- Generación de texto carácter a carácter imitando el estilo, la ortografía y el ritmo del *Quijote*.
- Continuación de secuencias con contexto limitado a 256 caracteres.
- Reproducción de vocabulario y estructuras sintácticas típicas del español clásico del siglo XVII presente en el corpus.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de razonamiento (thinking mode), visión, audio ni otras modalidades.
- No sigue instrucciones ni responde preguntas: carece de afinado conversacional.
- Multilingüismo nulo fuera del vocabulario de 92 caracteres del corpus; cualquier símbolo ajeno se ignora.

## Casos de uso

- Docencia y formación en IA: sirve como ejemplo completo y reproducible de entrenamiento de un transformer desde cero, con código corto y comentado en español, ideal para asignaturas universitarias de aprendizaje automático.
- Experimentación con tokenización a nivel de carácter: permite estudiar empíricamente las diferencias entre tokenización por caracteres y por subpalabras en un corpus literario acotado.
- Generación de texto estilizado con fines creativos y demostrativos: útil para ilustrar cómo un modelo pequeño captura estilo y registro sin comprender el contenido.
- Pruebas de infraestructura de entrenamiento: con 27,5 minutos de entrenamiento en una GPU de portátil, es adecuado para validar pipelines de datos, checkpoints y métricas en entornos con recursos limitados.
- Reproducción de experimentos académicos: la licencia MIT y la disponibilidad de pesos y código facilitan la replicación de resultados (perplejidad de validación 3,14) en trabajos docentes.
- Base para ejercicios de ampliación: punto de partida para experimentos de fine-tuning, cambios de contexto, aumento de capas o comparación de hiperparámetros en cursos prácticos.
- Demostración de generación de texto en español clásico para talleres de humanidades digitales, siempre con la advertencia de que la salida pierde coherencia tras unas líneas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mejor perdida de validacion | 1,1455 (paso 3750) |
| Perplejidad de validacion | 3,14 |
| Tiempo de entrenamiento | 27,5 minutos (RTX 5060 Laptop GPU, bf16) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores corresponden exclusivamente al corpus de validacion del propio *Quijote*.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (10,8 M de parametros equivalen a unos 43 MB de pesos) y menos de 100 MB en bf16/fp16; el consumo real lo domina el runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio autor entrenó en una RTX 5060 Laptop. Tambien funciona en CPU sin problema apreciable.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.) e incluso en dispositivos de gama baja.
- Opciones de despliegue: inferencia directa con PyTorch usando el `model.py` del repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es compatible de forma nativa con llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo, la generación de unos cientos de caracteres debería completarse en fracciones de segundo en GPU y en pocos segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuijoteGPT | 10,8 M | 256 caracteres | Caracter-level, educativo, español | MIT | Hugging Face + GitHub |
| nanoGPT (Karpathy) | Configurable (tipicamente 10-125 M) | Configurable | Caracter-level, educativo, inglés | MIT | GitHub |
| Shakespeare char-level (ejemplos nanoGPT) | ~10 M | 256 caracteres | Caracter-level, educativo, inglés | MIT | GitHub |
| GPT-2 small | 124 M | 1024 tokens | Subword, propósito general | MIT | Hugging Face |

La comparación con nanoGPT y los ejemplos de Shakespeare es la más directa: QuijoteGPT aplica la misma receta a un corpus en español. Frente a GPT-2 small, la diferencia de escala (10,8 M frente a 124 M) y de tokenización hace que no sean comparables en calidad de generación ni en seguimiento de instrucciones. No se dispone de benchmarks comunes que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Modelo extremadamente pequeño: imita ortografía, vocabulario y ritmo del *Quijote*, pero no comprende lo que escribe y las frases pierden sentido tras unas pocas líneas.
- Vocabulario cerrado de 92 caracteres: cualquier símbolo ajeno al corpus se ignora, lo que limita su uso fuera del español clásico.
- No es un asistente: no sigue instrucciones, no responde preguntas y no mantiene conversaciones (sin SFT ni RLHF).
- Riesgo de reproducción literal de fragmentos del libro original, con posibles implicaciones si se usa en contextos creativos o comerciales sin revisión.
- Riesgo elevado de alucinación en el sentido de generar texto plausible pero sin coherencia semántica global.
- Contexto muy corto (256 caracteres), insuficiente para tareas que requieran memoria de documento.
- Licencia MIT: permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Sesgos derivados del corpus único: refleja el español del siglo XVII y la visión del mundo de la obra, sin filtros de contenido.
- No disponible en formatos GGUF ni integraciones con servidores de inferencia estándar, lo que limita su despliegue en stacks habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinerazo07/quijote-gpt
- Repositorio de código: https://github.com/kevindec0/quijote-gpt
- Texto fuente (Project Gutenberg, eBook n.º 2000): https://www.gutenberg.org/ebooks/2000
- nanoGPT (referencia): https://github.com/karpathy/nanoGPT
- Clase de referencia de Andrej Karpathy: https://www.youtube.com/watch?v=kCc8FmEb1nY
- Institución Universitaria del Putumayo (UniPutumayo): https://www.uniputumayo.edu.co
