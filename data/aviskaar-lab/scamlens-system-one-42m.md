# aviskaar-lab/scamlens-system-one-42m

## Resumen

ScamLens System One 42.2M es un clasificador binario de mensajes fraudulentos (etiquetas `scam` y `safe`) desarrollado por Aditya Karnam Gururaj Rao y Arjun Jaggi bajo el sello aviskaar-lab. El modelo está diseñado específicamente para el contexto indio: cubre inglés, hindi en escritura devanagari y hinglish (hindi romanizado), e incluye mensajes SMS de código mixto, un escenario habitual en campañas de fraude por SMS y mensajería en la India.

Técnicamente es un transformer decoder-only de 42,2 millones de parámetros, con arquitectura de estilo Qwen (12 capas, tamaño oculto 512, GQA con 8 cabezas de consulta y 2 de clave-valor, SwiGLU, RMSNorm, QK-norm y RoPE) al que se añade una cabeza lineal de clasificación sobre el estado oculto final promediado. El tokenizador, el decoder y la cabeza se entrenaron desde cero en un único Apple M4 Pro Mac mini, con datos de licencia permisiva para uso comercial (fineweb-edu y ai4bharat/sangraha).

Su relevancia radica en la combinación de tamaño reducido, latencia muy baja (3,6 ms p95 por mensaje en Apple M4 Pro), ventana de contexto de 256 tokens y licencia MIT, lo que permite desplegarlo en el propio dispositivo o en servidores modestos para filtrar mensajes sospechosos en tiempo real. El autor publica además una variante en ensemble de 12 modelos (4 folds × 3 semillas) y un checkpoint base para ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con cabeza lineal de clasificación (12 capas, hidden size 512, 8 cabezas Q / 2 KV con GQA, SwiGLU 1.408, RMSNorm, QK-norm, RoPE θ=10.000, embeddings atados) |
| Parametros totales | 42,2 M (modelo individual); 12 × 42,2 M en el ensemble |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors para MLX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés, hindi (devanagari) y hinglish (hindi romanizado) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas con atención causal, dimensión oculta de 512, 8 cabezas de consulta y 2 de clave-valor (atención de consulta agrupada), FFN SwiGLU de dimensión 1.408, normalización RMSNorm con QK-norm, embeddings posicionales rotatorios (RoPE con θ = 10.000) y embeddings de entrada y salida atados. Sobre el estado oculto final promediado (mean pooling) se aplica una cabeza lineal que produce una probabilidad sobre las clases `safe` y `scam`. La entrada se enmarca con el token de fin de texto al principio y al final, y se trunca a 256 tokens.

El tokenizador es un BPE a nivel de byte de 16.384 tokens, entrenado para preservar las marcas combinantes del devanagari (aproximadamente 3,07 caracteres hindi por token). Todo el pipeline —tokenizador, decoder y cabeza— se entrenó desde cero en un Apple M4 Pro Mac mini usando Zorp RL Studio sobre MLX, con datos de HuggingFaceFW/fineweb-edu y ai4bharat/sangraha. Se publican tres semillas independientes del clasificador ajustado (`seed0`, `seed1`, `seed2`), un ensemble de 12 modelos (4 folds cruzados × 3 semillas) y un checkpoint base del decoder (causal LM, paso 30.518) sin cabeza, pensado para ajuste posterior o probing. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación binaria de mensajes como `scam` o `safe` con salida de probabilidad calibrada (ECE ≈ 0,012 en los modelos individuales).
- Detección de fraude en SMS y mensajes de texto en inglés, hindi (devanagari) y hinglish, incluyendo texto de código mixto.
- Manejo de mensajes cortos con truncado a 256 tokens, adecuado para SMS, notificaciones y mensajes de mensajería instantánea.
- Modo ensemble opcional de 12 modelos con umbral de decisión calibrado (media de p(scam) ≥ 0,67794) para reducir falsos positivos.
- Checkpoint base de decoder causal disponible para ajuste fino o extracción de características.
- No soporta generación de texto libre, tool calling, agentes, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de SMS fraudulentos en el propio dispositivo: el modelo cabe en un Apple M4 Pro y procesa mensajes en 3,6 ms p95, por lo que puede integrarse en una app de mensajería o en el sistema operativo para marcar mensajes sospechosos antes de que el usuario interactúe con ellos.
- Pasarela de seguridad para operadores de telecomunicaciones: clasificación en lote de mensajes SMS entrantes en inglés, hindi y hinglish para bloquear campañas de phishing (por ejemplo, avisos falsos de KYC o de bloqueo de SIM) antes de su entrega.
- Protección de banca móvil y billeteras digitales: análisis de mensajes y notificaciones que llegan al usuario para alertar de intentos de suplantación de entidades bancarias, aprovechando la calibración del modelo para fijar umbrales de alerta con una tasa de falsos positivos del 2,1 % (0,85 % en ensemble).
- Moderación en plataformas de mensajería y redes sociales: preclasificación de mensajes directos y publicaciones para priorizar la revisión humana, con la ventaja de cubrir hinglish, que los clasificadores multilingües genéricos suelen tratar mal.
- Enrutado en centros de atención al cliente: detección automática de mensajes fraudulentos reenviados por clientes para escalarlos a un equipo de fraude sin revisión manual previa.
- Investigación y monitorización de campañas de fraude: uso del checkpoint base y de las probabilidades del clasificador para estudiar patrones lingüísticos de estafas en corpus de SMS en hindi e inglés.
- Componente en pipelines de seguridad con umbral configurable: al devolver una probabilidad continua, permite ajustar el punto de corte según el coste de falsos positivos y falsos negativos de cada despliegue.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el holdout de BharatScamBench (4.352 mensajes; etiquetas aún no verificadas por anotadores humanos):

| Metrica | Valor | Verificado |
|---|---|---|
| Macro F1 (modelo individual, media de 3 semillas) | 0,978 | No |
| Tasa de falsos positivos (modelo individual, media de 3 semillas) | 0,021 | No |
| ROC AUC (modelo individual, semilla 0) | 0,9965 | No |
| Macro F1 (ensemble de 12 modelos) | 0,982 | No |
| Tasa de falsos positivos (ensemble de 12 modelos) | 0,0085 | No |

El autor advierte de que estas cifras proceden de etiquetas tomadas de los datasets de origen o asignadas por código, no verificadas por humanos. En una primera revisión ciega de 100 mensajes del holdout, los revisores coincidieron con 45 de 46 etiquetas de fraude pero discreparon en 17 de 36 etiquetas de legítimo, por lo que existe ruido de etiquetado y la adjudicación está en curso.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 42,2 M de parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 170 MB, y en FP16/BF16 unos 85 MB. El repositorio ocupa 2,7 GB porque incluye los 12 modelos del ensemble y el checkpoint base.
- GPU recomendadas: el modelo está publicado para MLX, por lo que el entorno objetivo es Apple Silicon (el autor reporta 3,6 ms p95 por mensaje en un Apple M4 Pro). No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, con holgura, en cualquier Mac con Apple Silicon; el tamaño de pesos es compatible con GPUs de consumo de gama baja, aunque no hay soporte oficial fuera de MLX.
- Opciones de despliegue: librería MLX con el script `scamlens_mlx.py` incluido en el repositorio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,6 ms p95 por mensaje en Apple M4 Pro (modelo individual); no se publica throughput agregado.

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de clasificación de fraude en SMS para el contexto indio con datos públicos de rendimiento. Como referencia estructural, se puede comparar con clasificadores transformer pequeños de propósito general, aunque no hay cifras verificables:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScamLens System One 42.2M | 42,2 M | 256 tokens | Clasificación scam/safe (en, hi, hinglish) | MIT | Hugging Face, MLX |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las métricas publicadas no están verificadas por anotadores humanos; el propio autor señala ruido de etiquetado en el holdout (17 de 36 etiquetas de legítimo disputadas en la revisión ciega inicial). Deben tratarse como resultados de validación, no como garantías de despliegue.
- Ventana de contexto muy corta (256 tokens): los mensajes más largos se truncan, lo que puede perder señales de fraude al final del texto.
- Cobertura lingüística limitada a inglés, hindi en devanagari y hinglish; no se documenta rendimiento en otras lenguas indias ni en inglés con variantes regionales.
- El modelo solo clasifica; no genera explicaciones ni justifica sus decisiones, lo que dificulta la auditoría de falsos positivos en producción.
- Dependencia de MLX y Apple Silicon: la librería declarada es MLX y no se documentan pesos en formatos estándar (GGUF, ONNX) para otros entornos.
- Riesgo de sesgo derivado de los datos de entrenamiento (fineweb-edu y sangraha) y de las etiquetas de origen, no auditadas; no se han publicado análisis de sesgo por género, región o nivel socioeconómico.
- Licencia MIT para pesos y código, por lo que el uso comercial está permitido, pero el autor no ofrece garantías ni soporte.
- El umbral de decisión del ensemble (0,67794) está calibrado para el holdout concreto; en otros dominios o distribuciones conviene recalibrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/aviskaar-lab/scamlens-system-one-42m
- Código del modelo (GitHub, aviskaar/models): https://github.com/aviskaar/models/tree/main/scamlens
- Zorp RL Studio: https://github.com/aviskaar/zorp
- MLX (framework): https://github.com/ml-explore/mlx
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset ai4bharat/sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Paper en arXiv: en moderación en el momento de la publicación (sin URL disponible)
