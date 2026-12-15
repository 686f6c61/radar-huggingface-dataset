# MaklukGabut/GabutGPT-v2

## Resumen

GabutGPT-v2, apodado Bob, es un modelo de lenguaje de tipo decoder-only Transformer con aproximadamente 20 millones de parámetros, entrenado desde cero en PyTorch por el autor MaklukGabut como proyecto personal de aprendizaje. Es la segunda iteración de la serie GabutGPT (la primera, Leo, se entrenó con texto de Shakespeare en inglés) y está especializado en indonesio, con un vocabulario de 8.195 tokens mediante BPE a nivel de byte y una longitud de contexto de 1.024 tokens.

El modelo se entrenó sobre unos 627 millones de tokens de entrenamiento y 33 millones de validación procedentes de wikipedia, fineweb-2 y CulturaX, completando 9.300 pasos en una única GPU NVIDIA T4 en menos de tres horas. Alcanzó una pérdida de validación final de 3,287 y una perplejidad de 26,77, sin signos claros de sobreajuste. Es un modelo base experimental, no ajustado para instrucciones ni para conversación.

Su relevancia es principalmente educativa y de referencia: documenta de forma transparente el proceso completo de entrenamiento (incluidos fallos detectados y corregidos en la implementación de RoPE, inicialización de pesos y programación del learning rate), lo que lo convierte en un caso de estudio útil para quienes construyen modelos pequeños desde cero. No está pensado para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer; 6 capas, 8 cabezas, 512 dimensiones ocultas; FFN SwiGLU (1.024); RoPE; pre-LayerNorm; embeddings de entrada y salida compartidos |
| Parámetros totales | 19.965.440 según la model card; 24.161.280 según los metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (pesos publicados en float32) |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT para el código del proyecto; la licencia del modelo figura como "**" en el Hub, sin especificar |
| Formato de pesos | safetensors (float32, menos de 100 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only con 6 capas, 8 cabezas de atención, dimensión oculta de 512 y una red feed-forward SwiGLU de 1.024 unidades. Utiliza RoPE para codificación posicional, pre-LayerNorm y embeddings de entrada y salida atados. El tokenizador es BPE a nivel de byte con 8.192 tokens, que pasan a 8.195 tras añadir los tokens especiales. El entrenamiento se realizó en PyTorch desde cero durante 9.300 pasos, con tamaño de lote de 42 × 1.024 tokens, procesando aproximadamente 400 millones de tokens (unas 0,64 épocas del conjunto de entrenamiento) en 2 horas y 53 minutos sobre una NVIDIA T4.

La model card documenta tres correcciones importantes respecto a un primer experimento fallido: el layout incorrecto de RoPE (los ángulos se concatenaban en mitades en lugar de intercalarse con `angles.repeat_interleave(2, dim=-1)`, lo que rompía la preservación de normas vectoriales), la falta de inicialización de pesos (la pérdida inicial era de ~483 en lugar de ~ln(vocab) ≈ 9,0, corregida a 9,08) y el uso de un learning rate constante, al que se añadieron warmup y decaimiento coseno. También se amplió la evaluación de 5 a 50 lotes, se fijó dropout a 0 y se añadieron top-p y penalización por repetición a `generate()`.

## Capacidades

- Generación de texto en indonesio: produce frases fluidas y a menudo gramaticalmente razonables con decodificación por muestreo.
- Modelo base sin ajuste instruccional: no sigue instrucciones ni mantiene formato de chat.
- Coherencia limitada: con muestreo, la coherencia suele durar una o dos frases antes de derivar de tema.
- Repetición con decodificación greedy: entra en bucles que repiten la misma frase (puntuación Distinct 3-gram de 0,13–0,23 en indonesio).
- Generación en inglés deficiente: el modelo cambia a indonesio a mitad de frase porque los datos de entrenamiento son indonesios.
- Sin soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Sin etiquetas think ni capacidades multilingües más allá del indonesio.

## Casos de uso

- Estudio de entrenamiento de modelos desde cero: sirve como referencia reproducible para entender el impacto de RoPE, inicialización de pesos y programación del learning rate en un modelo de ~20M de parámetros.
- Experimentación educativa con tokenizadores BPE: el repositorio incluye `tokenizer.json` con 8.195 tokens, útil para practicar tokenización a nivel de byte en indonesio.
- Generación de texto breve en indonesio con fines de demostración: con muestreo (temperatura 0,8, top-k 40, top-p 0,9, penalización 1,1) produce fragmentos fluidos de una o dos frases, adecuados para pruebas de concepto.
- Benchmark de infraestructura de entrenamiento: el registro completo (`runs/GabutGPT-v2_training_log.txt`) permite validar pipelines de entrenamiento en GPU T4 con presupuestos de menos de tres horas.
- Base para ajuste fino experimental: al ser un modelo base pequeño con licencia MIT en el código, puede servir de punto de partida para probar técnicas de fine-tuning en indonesio, siempre con expectativas limitadas.
- Análisis de fallos de implementación: los ejemplos documentados de salidas repetitivas y alucinaciones (por ejemplo, nombres y años inventados) son material didáctico para auditar modelos pequeños.
- No se recomienda su uso en atención al cliente, generación de código, matemáticas, razonamiento multi-paso ni aplicaciones de producción, dado su tamaño, contexto de 1.024 tokens y ausencia de ajuste instruccional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas de entrenamiento y evaluación interna:

| Métrica | Valor |
|---|---|
| Pérdida de validación final (paso 9.300) | 3,2872 |
| Perplejidad de validación final | 26,77 |
| Pérdida de entrenamiento final | 3,2955 |
| Norma del gradiente durante el entrenamiento | 0,45–0,52 |
| Distinct 3-gram, greedy (indonesio) | 0,13–0,23 |
| Distinct 3-gram, muestreo promedio (indonesio) | 0,98 |
| Distinct 3-gram, greedy (inglés) | 0,17–0,28 |
| Distinct 3-gram, muestreo promedio (inglés) | 0,98 |

Evolución de la pérdida de validación por pasos: 4,0963 (1.000), 3,7400 (2.000), 3,6226 (3.000), 3,4966 (4.000), 3,5042 (5.000), 3,4475 (6.000), 3,3805 (7.000), 3,3491 (8.000), 3.3313 (9.000), 3,2872 (9.300). Un experimento anterior, con lote 80, contexto 512 y 13.000 pasos, se detuvo en una pérdida de validación de ~3,76.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (pesos de ~80 MB más buffers de activación para contexto de 1.024 tokens); inferior a 200 MB en cuantizaciones de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el propio entrenamiento se completó en una NVIDIA T4. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, e incluso GPUs integradas) y en dispositivos de borde.
- Opciones de despliegue: al publicarse solo en safetensors y con definición en `Bob.py`, la vía natural es PyTorch/Hugging Face Transformers; para llama.cpp, Ollama o vLLM sería necesario convertir los pesos a GGUF u otro formato, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles; por el tamaño (20M de parámetros) se espera inferencia en milisegundos por token en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GabutGPT-v2 (Bob) | ~20M | 1.024 | Indonesio | MIT (código); modelo sin especificar | Hugging Face |
| GabutGPT-v1 (Leo) | No disponible | No disponible | Inglés (Shakespeare) | No disponible | Serie del mismo autor |
| GabutGPT-v3 (Billy) | ~50M | No disponible | Indonesio | No disponible | En entrenamiento |
| GabutGPT-v4 (Nibble) | ~100M (planificado) | No disponible | Indonesio | No disponible | Planificado |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos de la misma serie, por lo que la comparativa con alternativas externas de tamaño comparable (por ejemplo, modelos base de ~20M de parámetros en otros idiomas) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Exactitud factual muy baja: la model card advierte explícitamente de que las frases pueden sonar fluidas pero la precisión factual es pobre, con nombres y años inventados en las pruebas.
- Modelo base, no instruccional: no sigue instrucciones ni mantiene conversaciones multi-turno.
- Contexto muy corto (1.024 tokens): insuficiente para documentos largos o diálogos extensos.
- Repetición severa con decodificación greedy: entra en bucles de frases idénticas; requiere muestreo con temperatura, top-k, top-p y penalización por repetición.
- Coherencia limitada a una o dos frases con muestreo; deriva temática frecuente.
- Multilingüismo inexistente: solo indonesio; en inglés cambia de idioma a mitad de frase.
- Sesgos conocidos: no documentados en la información disponible, pero el entrenamiento con datos web (fineweb-2, CulturaX) implica sesgos no auditados.
- Riesgo de alucinación alto, coherente con un modelo de 20M de parámetros y 400M de tokens procesados.
- Licencia del modelo sin especificar en el Hub ("**"); la licencia MIT cubre el código del proyecto, no necesariamente los pesos, por lo que el uso comercial de los pesos queda en zona gris.
- No apto para producción: proyecto personal experimental sin soporte ni mantenimiento garantizado.
- Discrepancia en el recuento de parámetros: 19.965.440 según la model card frente a 24.161.280 en los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaklukGabut/GabutGPT-v2
- Conjunto de datos wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Conjunto de datos fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Conjunto de datos CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
