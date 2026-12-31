# fengraoyaoshi/HMH-Vision-Nano-EDU

## Resumen

HMH Vision Nano EDU es un clasificador de imagenes binario desarrollado por el usuario fengraoyaoshi, disenado como material educativo para acompanar el diagrama de arquitectura del runtime nativo HMH Vision 0.1.1. El modelo acepta una imagen y devuelve una puntuacion entre dos etiquetas: `horizontal` (0) y `vertical` (1), eligiendo siempre una de las dos incluso ante imagenes no relacionadas. Cuenta con 10.621.952 parametros en precision FP32 y se exporta como un unico fichero `model.hmv` de 42.487.906 bytes.

Su relevancia no reside en el rendimiento en tareas reales, sino en servir de ejemplo reproducible y verificable de un transformer de vision completo con ventana de atencion local mas enlaces globales, pesos compartidos entre bloques y un pipeline de datos sinteticos incluido en el repositorio. El modelo se entrena sobre patrones de rayas generados procedimentalmente (64 x 64 en escala de grises, redimensionados a 224 x 224 RGB) y no ofrece garantia alguna sobre imagenes naturales, reconocimiento Braille ni uso asistivo.

La ficha refleja la informacion disponible en la model card y los metadatos de Hugging Face; los campos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer con atencion por ventanas mas enlaces globales y feed-forward con compuerta |
| Parametros totales | 10.621.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 197 tokens inclusive el token global aprendido (imagen 224 x 224 RGB, parches 16 x 16) |
| Tipos de cuantizacion | no disponible; solo se distribuye exportacion FP32 de inferencia |
| Idiomas soportados | en, zh (etiquetas de documentacion; la tarea es de clasificacion visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | HMHVIS01 (`model.hmv`), formato binario nativo del runtime HMH; no compatible con Transformers |

Detalles adicionales de configuracion: anchura del modelo 512, anchura del feed-forward con compuerta 1.536, 8 cabezas de atencion con ventanas de 7 x 7 mas enlaces globales (9.997 aristas por cabeza), y 3 bloques distintos reutilizados en 2 pasadas (6 llamadas en total).

## Arquitectura y entrenamiento

El modelo es un transformer de vision con token global aprendido que procesa 197 tokens tras dividir la imagen de 224 x 224 en parches de 16 x 16. La atencion combina ventanas locales de 7 x 7 con enlaces globales, lo que produce 9.997 conexiones por cabeza con 8 cabezas. El bloque feed-forward tiene anchura 1.536 con activacion de compuerta, y la red comparte pesos: tres bloques distintos se aplican en dos pasadas completas, lo que reduce el numero de parametros almacenados frente a una pila de seis bloques independientes.

El entrenamiento se realizo sobre datos sinteticos generados por `stripe_benchmark.py`: patrones de rayas de 64 x 64 en escala de grises con grosor, espaciado, fase, polaridad, deriva y ruido de pixel variables. Cada par de imagenes comparte parametros de escena y ambas orientaciones permanecen en el mismo split. El runtime copia el canal gris a los tres canales RGB, aplica redimensionado bilineal y normaliza los pixeles a [-1, 1]. La configuracion de entrenamiento fue de 48 pasos, batch 8, semilla 42 y tasa de aprendizaje 0,00012, ejecutada en una GTX 1080 Ti con kernels CUDA FP32 publicos y AdamW en host. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Clasificacion de imagen en dos clases: `horizontal` (indice 0) y `vertical` (indice 1), con devolucion de `top 2` puntuaciones.
- Inferencia determinista sobre patrones de rayas sinteticos con ruido, deriva y variaciones de fase.
- Ejecucion mediante binario C++17 nativo en backend CUDA (FP32) o CPU.
- Inspeccion del modelo con el subcomando `inspect`, que lee el layout de tensores y las etiquetas desde la cabecera HMV.
- Reproduccion completa del entrenamiento y de la evaluacion mediante `stripe_benchmark.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de modo thinking ni de capacidades de vision generalista mas alla de la clasificacion binaria entrenada.
- Multilingue solo en el sentido de que la documentacion se ofrece en ingles y chino; la tarea no implica procesamiento linguistico.

## Casos de uso

- Docencia de arquitecturas de vision transformer: el modelo permite seguir paso a paso el diagrama de arquitectura del runtime HMH, con los mismos 197 tokens y el mismo encoder que el ejemplo de diez clases, sustituyendo la cabeza por una de dos clases.
- Verificacion de instalaciones CUDA y del runtime HMH: al ser un fichero pequeno con SHA-256 publicado, sirve para comprobar que la cadena de compilacion C++17 y los kernels CUDA producen resultados deterministas.
- Generacion y validacion de conjuntos de datos sinteticos: el generador incluido permite estudiar como afectan grosor, espaciado, deriva y ruido a la accuracy de un clasificador, sin depender de conjuntos externos.
- Pruebas de reproducibilidad y evaluacion de funcionalidad: los comandos documentados reproducen el entrenamiento desde cero y evaluan sobre splits independientes generados con semillas distintas.
- Estudio de comparticion de pesos: la reutilizacion de 3 bloques en 2 pasadas permite medir el impacto en precision de reducir parametros frente a una pila convencional de seis bloques.
- Hook educativo en pipelines de CI/CD: la descarga con `hf download` y el chequeo de digest pueden integrarse como smoke test de un entorno de desarrollo con GPU.
- Demostracion de atencion por ventanas con enlaces globales: util para ilustrar costes de atencion (9.997 aristas por cabeza) y comparar con atencion completa sobre 197 tokens.

## Benchmarks y rendimiento

| Split | Correct | Accuracy | Entropia cruzada media |
|---|---:|---:|---:|
| Validacion | 128/128 | 100,00 % | 7,18146e-09 |
| Test independiente | 128/128 | 100,00 % | 2,62966e-09 |

Cada split contiene 64 semillas de escena independientes renderizadas en dos orientaciones (128 imagenes). El pool de entrenamiento tiene 512 imagenes. La evaluacion se realizo sobre el fichero exportado real en CUDA FP32. El autor advierte que estos resultados miden una tarea sintetica muy estrecha y no aportan evidencia sobre precision en imagenes naturales, calidad de reconocimiento Braille ni seguridad en uso asistivo. No se han publicado benchmarks comparativos (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja dado el tamano del modelo (10,6 M de parametros en FP32, fichero de 42,5 MB); no se documenta cifra de VRAM concreta.
- GPU recomendadas: la model card cita una GTX 1080 Ti para el entrenamiento; cualquier GPU con soporte CUDA FP32 puede ejecutar la inferencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU NVIDIA con CUDA, incluida la propia GTX 1080 Ti citada.
- Opciones de despliegue: binario C++17 nativo del runtime HMH (`hmh-vision`, backend CUDA o CPU). No es compatible con vLLM, llama.cpp, Ollama, TGI ni pipelines de Transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Exportacion: solo FP32 de inferencia; el checkpoint completo con estado AdamW no se distribuye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMH Vision Nano EDU | 10.621.952 | 224 x 224 RGB, 197 tokens | 100 % en tarea sintetica de rayas (128/128) | Apache 2.0 | Hugging Face, runtime HMH |
| HMH Vision (otras tallas del mismo repo) | no disponible | no disponible | no disponible | Apache 2.0 (segun repo padre) | Hugging Face |
| ViT clasico (referencia de literatura) | no disponible en esta info | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada; la comparativa con la familia ViT queda limitada a que el propio ejemplo de diez clases del runtime HMH comparte encoder y numero de tokens, pero se carece de sus cifras concretas.

## Limitaciones y advertencias

- El modelo solo distingue `horizontal` y `vertical` y siempre devuelve una de esas dos etiquetas, incluso ante imagenes no relacionadas con rayas.
- Los resultados de 100 % de accuracy proceden de datos sinteticos generados con el mismo generador para entrenamiento, validacion y test; no deben extrapolarse a imagenes naturales, Braille real ni aplicaciones asistivas.
- El autor declara explicitamente que no hay evidencia de precision en imagenes naturales, calidad de reconocimiento Braille ni seguridad en uso asistivo.
- Dependencia total del runtime nativo HMH: el fichero HMVHVIS01 no se carga con Transformers y requiere compilar el binario C++17.
- El vocabulario de idiomas (en, zh) corresponde a la documentacion; no hay capacidades linguisticas mas alla de la clasificacion.
- Solo se distribuye exportacion FP32 de inferencia; continuar el entrenamiento exige regenerar el checkpoint completo, que no esta publicado.
- Riesgo de sobreajuste al generador: con 48 pasos de entrenamiento y 512 imagenes sinteticas, la generalizacion fuera de la distribucion de datos es practicamente nula.
- Licencia Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre con inclusion de la licencia, retencion de avisos y marcado de ficheros modificados; las dependencias de terceros y datos externos conservan sus propios terminos.
- El resultado puede variar segun hardware, compiladores y orden de operaciones en coma flotante, segun advierte el propio autor.
- Sesgos conocidos: no se documentan; no obstante, al ser un modelo de tarea binaria sintetica, los sesgos relevantes son los de su generador (polaridad, fase, ruido), no sesgos sociales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-Vision-Nano-EDU
- Runtime HMH Vision: https://huggingface.co/fengraoyaoshi/HMH-Vision
- Pesos (`model.hmv`): https://huggingface.co/fengraoyaoshi/HMH-Vision-Nano-EDU/resolve/main/model.hmv?download=true
- Configuracion (`config.json`): https://huggingface.co/fengraoyaoshi/HMH-Vision-Nano-EDU/blob/main/config.json
- Diagrama de arquitectura: https://huggingface.co/fengraoyaoshi/HMH-Vision/resolve/main/docs/architecture-en.png
- Codigo del generador: https://huggingface.co/fengraoyaoshi/HMH-Vision-Nano-EDU/blob/main/stripe_benchmark.py
- Licencia: https://huggingface.co/fengraoyaoshi/HMH-Vision-Nano-EDU/blob/main/LICENSE
