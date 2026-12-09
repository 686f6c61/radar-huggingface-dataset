# chibubu/gelatin-v1-pred-only

## Resumen

Gelatin v1 (predictor-only) es un modelo de audio-lenguaje desarrollado por Chibuzor Okocha (usuario chibubu) que acompaña al trabajo "Does Learned Boundary Prediction Improve Audio Tokenization?", aceptado en ICASSP 2027. El modelo aborda un problema concreto de la tokenizacion de audio: determinar dinamicamente cuantos tokens de audio asignar a cada segmento de la senal, en lugar de usar una tasa fija. Para ello incorpora un predictor de fronteras entrenable sobre un encoder de audio congelado.

La arquitectura combina un encoder HTSAT-AudioSet de 768 dimensiones (congelado), un predictor de fronteras aprendido con 128 dimensiones ocultas y objetivo de 32 tokens, un proyector lineal de 768 a 576 (congelado) y el modelo de lenguaje SmolLM2-135M (congelado). Solo el predictor de fronteras se entrena, lo que convierte a esta variante en un experimento de ablacion centrado exclusivamente en el aprendizaje de fronteras, sin bonus de entropia.

El modelo es relevante como evidencia empirica de que la prediccion de fronteras aprendida mejora ligeramente la tokenizacion de audio frente a la linea base Mellow v0: gana 0,9 puntos en MMAU y 0,011 en CIDEr sobre AudioCaps, aunque pierde en Clotho. Con un presupuesto de 128 tokens, es un modelo de investigacion mas que un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio HTSAT-AudioSet + predictor de fronteras + proyector lineal + LLM SmolLM2-135M (todos congelados salvo el predictor) |
| Parametros totales | no disponible (el checkpoint completo pesa 640 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de 128 tokens de audio) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (.ckpt), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue un diseno modular de audio-lenguaje en tres etapas. Primero, un encoder HTSAT-AudioSet de 768 dimensiones extrae representaciones de audio y permanece congelado. Segundo, un predictor de fronteras aprendido (128 dimensiones ocultas, temperatura 1.0, objetivo de 32 tokens) decide como segmentar la representacion de audio en tokens. Tercero, un proyector lineal de 768 a 576, tambien congelado, adapta la salida al espacio de entrada del LLM SmolLM2-135M, que igualmente esta congelado.

El entrenamiento se realizo en modo predictor-only sobre el checkpoint base Mellow v0, usando el split completo de entrenamiento de ReasonAQA (aproximadamente 968.000 pares pregunta-respuesta), con Adam a learning rate 1e-3, schedule coseno, precision bfloat16 y 2 epocas con early stopping (paciencia 3). La ablacion clave consiste en fijar `entropy_bonus_weight=0.0`: eliminar el regularizador de entropia mejoro el aprendizaje de fronteras, lo que constituye el hallazgo central del paper.

## Capacidades

- Generacion de texto condicionada por audio (audio-text-to-text).
- Comprension de audio y respuesta a preguntas sobre contenido sonoro (dataset ReasonAQA).
- Descripcion de audio (captioning), evaluada con CIDEr en AudioCaps y Clotho.
- Razonamiento sobre audio en tareas de benchmark MMAU.
- Tokenizacion adaptativa de audio mediante fronteras aprendidas con presupuesto de 128 tokens.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades de vision, audio de entrada si, salida de audio no documentada.

## Casos de uso

- Investigacion en tokenizacion de audio: sirve como punto de comparacion reproducible para estudiar si la prediccion de fronteras aprendida mejora la eficiencia de tokens frente a tasas fijas.
- Ablaciones academicas: al entrenar solo el predictor, permite aislar el efecto del componente de fronteras sin interferencia del ajuste del LLM o del proyector.
- Descripcion automatica de audio en ingles: genera captions de clips sonoros, util para etiquetado de archivos de audio en catalogos pequenos.
- Respuesta a preguntas sobre audio: puede emplearse en prototipos de QA sobre grabaciones (por ejemplo, identificar eventos sonoros concretos) con el dataset ReasonAQA como referencia.
- Evaluacion de eficiencia de tokens: con un presupuesto fijo de 128 tokens, es util para medir el compromiso entre calidad y coste computacional en pipelines de audio.
- Baseline para nuevos experimentos: al estar bajo licencia MIT y con checkpoint publico, sirve de punto de partida para quienes investigan audio-tokenization con LLMs pequenos.
- Prototipos de bajo coste: el uso de SmolLM2-135M congelado permite desplegar el modelo en hardware modesto para pruebas exploratorias, no para produccion.

## Benchmarks y rendimiento

| Metrica | Gelatin v1 (predictor-only) | Mellow Baseline (v0) |
|---|---|---|
| MMAU Accuracy | 36,1% | 35,2% |
| AudioCaps CIDEr | 0,390 | 0,379 |
| Clotho CIDEr | 0,235 | 0,246 |
| Presupuesto de tokens | 128 | 128 |

Los resultados muestran una mejora modesta en MMAU (+0,9 puntos) y AudioCaps (+0,011 CIDEr), pero un retroceso en Clotho (-0,011 CIDEr). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo pesa 640 MB; en bfloat16 o fp16 la huella de pesos ronda 1,3 GB, mas overhead de activaciones. Una GPU con 4-8 GB de VRAM deberia ser suficiente para inferencia en precision completa.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente dado el tamano reducido; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (.ckpt) con config.yaml, no como safetensors ni GGUF. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI; el despliegue requeriria cargar el checkpoint con el codigo del repositorio GitHub del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMAU | AudioCaps CIDEr | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gelatin v1 (predictor-only) | no disponible (LLM 135M + encoder) | no disponible (128 tokens audio) | 36,1% | 0,390 | MIT | Hugging Face |
| Mellow v0 (baseline) | no disponible | no disponible | 35,2% | 0,379 | no disponible | checkpoint base citado |
| Gelatin v1 Zero-Shot | no disponible | no disponible | no disponible | no disponible | MIT (presumible) | Hugging Face |

La comparativa se limita a las variantes del propio proyecto, ya que la informacion proporcionada no incluye otros modelos de audio-lenguaje comparables con datos de rendimiento.

## Limitaciones y advertencias

- Rendimiento limitado: 36,1% de accuracy en MMAU indica una capacidad de razonamiento sobre audio baja en terminos absolutos.
- Solo ingles: el modelo no soporta otros idiomas.
- Retroceso en Clotho: pierde 0,011 CIDEr frente a la linea base, por lo que no mejora de forma uniforme.
- Modelo de investigacion: es una ablacion predictor-only, no un sistema pulido para produccion.
- Despliegue no estandar: no hay pesos en safetensors ni GGUF, ni integracion con frameworks de inferencia habituales; requiere el codigo del repositorio.
- Riesgo de alucinacion: al usar un LLM de 135M congelado, la generacion puede ser imprecisa o inventar contenido no presente en el audio.
- Sesgos: no documentados en la model card; el dataset ReasonAQA condiciona el dominio y la distribucion de los datos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia de los componentes base (HTSAT, SmolLM2) por separado.
- Fecha de publicacion futura (ICASSP 2027) y modelo creado en 2026: la madurez y validacion externa son limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/chibubu/gelatin-v1-pred-only
- Repositorio GitHub: https://github.com/unruli/Gelatin
- Variante zero-shot: https://huggingface.co/chibubu/gelatin-v1-zero-shot
- Modelo base Mellow: https://huggingface.co/chibubu/gelatin-base-mellow
