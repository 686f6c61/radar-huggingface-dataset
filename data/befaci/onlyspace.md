# befaci/OnlySpace

## Resumen

OnlySpace, publicado por el usuario befaci en Hugging Face, es un modelo de lenguaje LSTM de dos capas y 2.702.995 parámetros cuyo tokenizador solo contiene caracteres de espacio en blanco: espacio, tabulador, salto de línea (`\n`), retorno de carro (`\r`) y la combinación `\r\n`. No procesa ningún otro carácter; su dominio es exclusivamente la estructura de la tabulación y los saltos de línea. La arquitectura, el vocabulario de 4.627 tokens y el corpus de entrenamiento están generados de forma determinista con semilla 42, lo que lo convierte en un experimento reproducible de modelado de lenguaje sobre un alfabeto reducido.

El modelo se entrenó sobre un corpus sintético de 1.500.000 tokens (1.350.000 de entrenamiento y 150.000 de validación) con secuencias de 96 tokens, en 4 épocas de AdamW y cosine annealing, alcanzando una pérdida de validación de 2,93973 al final. El repo incluye el script `train.py`, `convert.py` y pesos exportados a 8 formatos (PyTorch, safetensors, GGUF, Keras, MLX, JAX, Core ML, Diffusers y DDUF), más una integración con Transformers vía `auto_map`.

Su relevancia práctica es acotada: no es un modelo de propósito general, sino una pieza de análisis estructural de texto que puede usarse para detectar o imitar patrones de indentación y espaciado en código, ficheros de configuración o datos tabulados. Por su tamaño de 11 MB por checkpoint en F32, cabe en CPU y en cualquier GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (modelo de lenguaje autoregresivo) |
| Parametros totales | 2.702.995 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens de secuencia durante entrenamiento e inferencia |
| Tipos de cuantizacion | No disponible (los pesos publicados son F32); GGUF exportado sin cuantizaciones alternativas documentadas |
| Idiomas soportados | No disponible (el vocabulario solo cubre caracteres de espacio en blanco) |
| Licencia | Unlicense (dominio público) |
| Formato de pesos | PyTorch `.pt`, safetensors, GGUF, Keras `.keras`, MLX safetensors, JAX `.npz`, Core ML `.mlmodel`, Diffusers safetensors, DDUF |

Detalles internos: tamaño de embedding 128, tamaño oculto 256, batch 64, dropout 0,15 entre capas LSTM, AdamW con learning rate 3e-3 y weight decay 1e-4, schedule de cosine annealing en 4 épocas, semilla 42. Tokenizador greedy longest-match con tokens de un carácter, repeticiones de hasta 32, combinaciones cortas y patrones estructurados largos.

## Arquitectura y entrenamiento

El modelo es una LSTM de dos capas con embedding de 128 dimensiones y estado oculto de 256, seguida de una cabeza lineal que proyecta a los 4.627 tokens del vocabulario de espacio en blanco. Fue entrenada con PyTorch sobre secuencias sin solapamiento de 96 tokens, en 4 épocas con AdamW, weight decay 1e-4, learning rate inicial 3e-3 y cosine annealing hasta 0, con dropout de 0,15 entre capas LSTM. La pérdida de entrenamiento evolucionó de 6,47575 a 2,24058 y la de validación de 5,08245 a 2,93973.

Los datos de entrenamiento no provienen de texto real, sino de un generador sintético que crea patrones aleatorios de espacios en blanco: tokens individuales del vocabulario, secuencias alternas aleatorias, secuencias simétricas (`left + reversed(left)`), motivos repetidos, patrones anidados del tipo `a, b, c, b, a` y secuencias largas repetitivas. El corpus tiene 1.500.000 tokens (90 % train, 10 % validación) y es completamente determinista gracias a la semilla 42. No se aplicó RLHF, DPO ni ajuste por instrucciones. La innovación destacable es operativa más que arquitectónica: el modelo se exporta con `convert.py` a 8 formatos y cada exportación se verifica automáticamente (por ejemplo, la salida de Keras coincide con PyTorch con un error máximo de 6,68e-06, y la de Transformers con 0,00e+00).

## Capacidades

- Predicción del siguiente token de espacio en blanco en una secuencia de espacios, tabuladores, saltos de línea y retornos de carro.
- Tokenización y decodificación produciendo únicamente cadenas de espacio en blanco, preservando todas las entradas.
- Detección implícita de patrones estructurales de indentación, espaciado y retornos de carro aprendidos del corpus sintético.
- Inferencia tanto en formatos de Python (PyTorch, Keras, JAX, MLX) como en GGUF, Core ML y un adaptador compatible con `AutoModelForCausalLM` de Transformers.
- No soporta tool calling, agentes, razonamiento multi-paso, matemáticas, código con contenido no blanco, visión, audio ni multilenguaje.
- No dispone de modo de cadena de pensamiento ni etiquetas think en su card.
- Capacidad de generación autoregresiva con muestreo por temperatura y top-k (parámetros `temperature` y `top_k` expuestos en `generate`).
- El pipeline declarado en el Hub es `text-classification`, pero el contenido descrito corresponde a modelado de lenguaje sobre tokens de espacio en blanco.

## Casos de uso

- Normalización de indentación en ficheros de código: se puede alimentar al modelo con la secuencia de espacios entre tokens significativos y usar sus logits para clasificar si la indentación sigue un patrón usual de tabs o espacios y proponer correcciones.
- Detección de anomalías de formato en CSV, TSV y logs: el modelo marca como improbable una secuencia de espaciado inconsistente (por ejemplo, mezclar `\r\n` y `\n` o alternar tabs y espacios de forma irregular), sirviendo como módulo de linting barato en pipelines.
- Limpieza de documentos con origen mixto (Windows/Unix): identificando el patrón dominante de saltos de línea y aplicando la transformación más probable a todo el fichero.
- Extracción de "layout" en facturas o formularios en texto plano: las secuencias de espacios y tabulaciones son la única información de estructura y este modelo puede ayudar a inferir el patrón de columnas.
- Componente de un modelo mayor en pipeline de generación asistida de formato: dado un prefijo de tokens, generar la continuación de espacios y saltos más probable para pre-rellenar indentación en plantillas o ficheros de configuración.
- Herramienta educativa y de depuración: por su tamaño (2,7 M parámetros, 11 MB), el repo sirve para reproducir el flujo completo de entrenamiento, exportación a 8 formatos y validación numérica entre frameworks.
- Detección de patrones anómalos en corpus masivos de logs: procesar secuencias de espacios y retornos en muy poco tiempo (CPU) para agrupar documentos por su "huella" de formato.
- Generación sintética de datos de pruebas con patrones de espaciado controlados, útil para benchmarkear parsers y tokenizadores de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los únicos datos numéricos provienen del propio entrenamiento:

| Epoch | Train loss | Val loss | LR |
|---|---|---|---|
| 1 | 6,47575 | 5,08245 | 0,002561 |
| 2 | 3,83114 | 3,72729 | 0,001500 |
| 3 | 2,70687 | 3,11646 | 0,000439 |
| 4 | 2,24058 | 2,93973 | 0,000000 |

Rendimiento de exportaciones verificadas por `convert.py`: TensorFlow coincide con PyTorch con error máximo 6,68e-06; Transformers coincide con error máximo 0,00e+00.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11 MB por checkpoint F32, por lo que cabe ampliamente en cualquier GPU consumer y en CPU pura; las activaciones para secuencias de 96 tokens son despreciables.
- GPU recomendadas: no requiere GPU dedicada. Cualquier RTX consumer, NVIDIA A100, H100 o incluso CPU es suficiente; el entrenamiento completo tarda unos 9 segundos en una GPU CUDA según la card.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos unos pocos MB libres (RTX 3060, RTX 4090, GTX 1650, etc.).
- Opciones de despliegue: PyTorch, TensorFlow/Keras, JAX/Flax, MLX (Apple Silicon), Core ML (macOS), GGUF con llama.cpp u otros runners GGUF (no verificado en producción en la card), y Transformers (`AutoModelForCausalLM`). Para servicios en producción también puede envolverse en vLLM/TGI, aunque no se documenta explícitamente por la escasa relevancia práctica.
- Latencia y throughput: no disponibles en la información proporcionada, más allá de que el entrenamiento completo de 4 épocas tarda ~9 s en CUDA.

## Comparativa con modelos similares

No hay modelos comparables publicados en el ecosistema que se dediquen específicamente a modelar solo espacio en blanco con vocabulario cerrado de 4.627 tokens de espacio y saltos de línea. Se compara con alternativas genéricas de tamaño similar por curiosidad, pero ninguna ofrece la misma tarea:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| befaci/OnlySpace | 2,70 M | 96 tokens | Modelado de secuencias de espacio en blanco | Unlicense | Hugging Face (befaci/OnlySpace) |
| TinyStories-1M (Ronin et al.) | ~1 M | 512 tokens | Generacion de cuentos infantiles en ingles | MIT | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | Generacion de texto general en ingles | MIT | Hugging Face |
| char-level LSTM (varios) | < 5 M | variable | Generacion de caracteres en ingles | variable | Hugging Face |

La comparativa se limita a tamaño y contexto, ya que no existen resultados de benchmarks públicos de OnlySpace frente a los anteriores. En términos absolutos, OnlySpace es millones de veces más pequeño que GPT-2 small y su dominio es radicalmente más estrecho.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus es completamente sintético, generado a partir de reglas de patrones de espacios; no representa ninguna distribución real de código ni de texto. Cualquier patrón de indentación real que no aparezca en el generador estará subrepresentado.
- Riesgo de alucinación: alto en el sentido de que el modelo puede producir secuencias de espacios estadísticamente plausibles pero sin relación con el contenido real; no debería usarse para reconstruir información sobre texto significativo.
- Limitaciones de contexto: 96 tokens es un contexto muy corto; secuencias de indentación más largas tendrán que procesarse por ventanas.
- Idiomas: no disponible; el tokenizador solo contiene caracteres de espacio, por lo que excluye por diseño cualquier idioma.
- Licencia: Unlicense, sin restricciones para uso comercial; aun así, el autor no ofrece garantía de idoneidad ni soporte.
- Caveat importante para producción: el pipeline declarado en el Hub es `text-classification`, pero el modelo es en la práctica un LM de espacio en blanco; cualquier integración con `AutoModelForCausalLM` funciona según la card, pero conviene verificar la salida en versiones concretas de Transformers antes de usar en servicios reales.
- El Core ML no se ha ejecutado (solo se ha verificado que el spec se guarda y se relee); el runtime es exclusivo de macOS.
- El GGUF no incluye cuantizaciones documentadas; se recomienda validar con llama.cpp antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/befaci/OnlySpace
- Repositorio (ficheros `train.py`, `convert.py`, pesos exportados): https://huggingface.co/befaci/OnlySpace/tree/main
- No se han encontrado en la búsqueda web papers, blogs, repos adicionales ni demos asociados a este modelo.
