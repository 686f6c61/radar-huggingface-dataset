# MaklukGabut/GabutGPT-v2

## Resumen
GabutGPT-v2, tambien conocido como Bob, es un modelo de lenguaje de tipo decoder-only transformer con aproximadamente 20 millones de parametros, entrenado desde cero con PyTorch por el autor MaklukGabut. Forma parte de la serie GabutGPT, un proyecto personal para aprender a construir modelos de lenguaje, y se ha entrenado sobre un corpus en indonesio procedente de Wikipedia, FineWeb-2 y CulturaX.

Con una arquitectura de 6 capas y 8 cabezas de atencion, ventana de contexto de 1.024 tokens y un vocabulario BPE a nivel de byte de 8.195 tokens, Bob procesa secuencias cortas con un coste computacional muy reducido: el entrenamiento completo se realizo en 2 horas y 53 minutos sobre una sola GPU NVIDIA T4. El modelo se publica bajo licencia MIT y esta orientado a generacion de texto en indonesio, con resultados de fluidez razonables pero una fiabilidad factual muy limitada.

Su relevancia es didactica y de investigacion exploratoria: sirve como referencia practica para comprender el diseno de un transformer completo, los procesos de tokenizacion, el ciclo de entrenamiento y la evaluacion con perplexity sin necesidad de recursos de gran escala. No obstante, no cumple estandares de calidad para aplicaciones en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 6 capas, 8 cabezas, 512 dimensiones ocultas, SwiGLU, RoPE, pre-LayerNorm |
| Parametros totales | ~20 millones (19.965.440 segun la model card; 24.161.280 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) y definicion en PyTorch (`Bob.py`) |
| Vocabulario | 8.195 tokens, BPE a nivel de byte |
| Datos de entrenamiento | ~627 millones de tokens de entrenamiento y 33 millones de validacion |

## Arquitectura y entrenamiento
El modelo sigue un diseno clasico de transformer decoder-only con 6 capas, 8 cabezas de atencion y dimension oculta de 512, con una red feed-forward SwiGLU de 1.024 dimensiones. Emplea RoPE para codificacion posicional, pre-LayerNorm, dropout 0 y embeddings de entrada y salida compartidos (weight tying). El tokenizador es un BPE a nivel de byte con 8.192 tokens base, que pasan a 8.195 tras anadir tokens especiales.

El entrenamiento se llevo a cabo durante 9.300 pasos con batch size de 42 secuencias de 1.024 tokens, procesando aproximadamente 400 millones de tokens (unas 0.64 epocas del corpus). Se utilizo programacion de tasa de aprendizaje con warmup y decaimiento coseno. La perdida final de entrenamiento fue de 3,2955 y la de validacion de 3,2872 (perplexity 26,77), sin signos evidentes de sobreajuste. El autor documenta correcciones tecnicas relevantes respecto a un primer experimento fallido: disposicion de angulos RoPE, falta de inicializacion de pesos y tasa de aprendizaje constante.

## Capacidades
- Generacion de texto en indonesio sobre prompts cortos, con fluidez gramatical razonable durante una o dos frases.
- Continuacion de texto a partir de un prefijo, con decodificacion greedy o por muestreo (temperature, top-k, top-p y repetition penalty).
- No dispone de modo conversacional ni de ajuste para seguimiento de instrucciones: es un modelo base.
- No soporta tool calling, function calling, razonamiento en multiples pasos ni agentes.
- Generacion multilingue limitada: el ingles produce salidas pobres y mezcladas con indonesio.
- No incluye capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Aprendizaje de construccion de transformers: el repositorio incluye el script de definicion y entrenamiento (`Bob.py`), el fichero de configuracion y un registro completo del entrenamiento, lo que permite reproducir y estudiar el pipeline de principio a fin.
- Experimentos de tokenizacion BPE a nivel de byte: su vocabulario pequeno de 8.195 tokens sirve para analizar como afecta el tamano del vocabulario a la eficiencia en idiomas con morfologia rica como el indonesio.
- Validacion de tecnicas de decodificacion: las metricas de distinct-3-gram entre decodificacion greedy y muestreo permiten comparar el efecto de top-k, top-p y repetition penalty en modelos pequenos.
- Demostracion de correccion de errores en entrenamiento: la documentacion de los fallos de RoPE, inicializacion y tasa de aprendizaje es material didactico para identificar y diagnosticar fallos comunes.
- Prototipado de infraestructura de inferencia en GPU pequeña: un modelo de 20 millones de parametros en float32 ocupa unos 80 MB, ideal para pruebas de servidores de inferencia en hardware modesto o recursos compartidos.
- Generacion de texto sintetico en indonesio para tareas de aumento de datos o test de pipelines de evaluacion, asumiendo que el contenido no sera fiable factuamente.
- Investigacion sobre divergencia entre perdida de validacion y calidad textual: la perplexity de 26,77 contrasta con las alucinaciones documentadas, lo que sirve como caso de estudio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente metricas de entrenamiento y de calidad textual subjetiva.

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento final (paso 9.300) | 3,2955 |
| Perdida de validacion final | 3,2872 |
| Perplexity de validacion final | 26,77 |
| Perdida de validacion en paso 1.000 | 4,0963 (perplexity 60,12) |
| Norma de gradiente durante el entrenamiento | 0,45–0,52 |
| Distinct 3-gram, greedy (indonesio) | 0,13–0,23 |
| Distinct 3-gram, muestreo (indonesio) | 0,98 media |
| Distinct 3-gram, greedy (ingles) | 0,17–0,28 |
| Distinct 3-gram, muestreo (ingles) | 0,98 media |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 80 MB en float32 para los pesos; la memoria total en runtime depende del framework y de la longitud de la secuencia, pero se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM. El entrenamiento se realizo en una NVIDIA T4; el modelo es compatible con GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100 sin restricciones practicas.
- Cabe holgadamente en GPU de consumo y tambien en CPU.
- Opciones de despliegue: PyTorch nativo con la definicion `Bob.py` del repositorio; no se han probado ni documentado integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. No se han publicado mediciones de velocidad de generacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GabutGPT-v2 (Bob) | ~20 M | 1.024 | ~400 M tokens, indonesio | MIT | Hugging Face |
| GabutGPT-v1 (Leo) | No disponible | No disponible | Texto de Shakespeare, ingles | No disponible | Parte de la serie GabutGPT |
| GabutGPT-v3 (Billy) | ~50 M | No disponible | ~1.000 M tokens, indonesio, vocabulario 16k | No disponible | En entrenamiento en la fecha de la model card |
| GabutGPT-v4 (Nibble) | ~100 M (planificado) | No disponible | ~4.000 M tokens | No disponible | Planificado |
| GPT-2 pequeno | 124 M | 1.024 | 40 GB de texto, ingles | MIT | Hugging Face |

La comparativa se limita a los modelos de la propia serie y a GPT-2 pequeno por tener tamano y contexto similares. No se han publicado resultados de evaluacion de GabutGPT-v2 frente a modelos externos.

## Limitaciones y advertencias
- Alucinacion factual: el autor documenta explicitamente nombres y anos inventados en las salidas (por ejemplo, un supuesto fundador llamado Tyrannus Kinetislav en 1968).
- Coherencia limitada: incluso con muestreo, la coherencia suele mantenerse solo una o dos frases antes de derivar el tema.
- Repeticion con decodificacion greedy: entra en bucles y repite frases; es necesario usar muestreo con repetition penalty.
- Entrenamiento incompleto: solo se proceso el 0,64 de una epoca del corpus, lo que limita la calidad final.
- Idioma: el entrenamiento es exclusivamente en indonesio. Las salidas en ingles son pobres y pueden mezclar idiomas.
- Contexto corto: 1.024 tokens impiden tareas que requieran documentos largos o conversaciones extensas.
- No es un modelo conversacional: no interpreta instrucciones ni sigue formatos solicitados.
- Licencia MIT para el codigo y el proyecto: se permite uso comercial, pero no exime de las limitaciones tecnicas descritas.
- Modelo experimental sin benchmarks publicados ni pruebas de produccion: no se recomienda su uso en aplicaciones con requisitos de fiabilidad.
- Diferencia entre parametros: la model card indica 19.965.440 parametros y los metadatos del Hub 24.161.280; conviene verificar el conteo real antes de planificar recursos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MaklukGabut/GabutGPT-v2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
