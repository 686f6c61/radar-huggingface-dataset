# kammakamma/KammaStreak

## Resumen

KammaStreak (KAMMA-AST-03) es una red neuronal convolucional desarrollada por KammaKamma para detectar trazas rectas de luz en recortes (cutouts) de imágenes del Zwicky Transient Facility (ZTF). El modelo clasifica recortes de 63 × 63 píxeles formados por tres canales (imagen científica, de referencia y de diferencia) y devuelve una probabilidad de que exista una traza o un cruce. Con unas 343.000 ponderaciones, es un modelo muy pequeño, pensado para ejecutarse en CPU.

La relevancia del modelo radica en su caso de uso astronómico concreto: filtrar falsos positivos y detectar satélites, aviones o destellos en alertas de ZTF. Se entrenó con recortes reales de cuatro noches de noviembre de 2026 con trazas artificiales superpuestas, y se evaluó en una noche distinta. Las tasas reportadas por el autor (98 % para trazas largas, 96 % para trazas cortas y 88 % para chorros unilaterales con un 0,1 % de falsas alarmas) son notables, pero deben interpretarse con cautela porque las trazas son simuladas.

El modelo se publica bajo licencia CC BY 4.0 para pesos y textos, y MIT para el código. El repositorio de Hugging Face no contiene pesos visibles en la información disponible (tamaño del repo: 0,0 GB), por lo que la disponibilidad práctica de los artefactos queda por verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) para clasificación de imágenes |
| Parametros totales | ~343.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (documentación; el modelo no procesa texto) |
| Licencia | CC BY 4.0 (pesos y textos); MIT (código) |
| Formato de pesos | safetensors |
| Entrada | Tensor de forma (n, 3, 63, 63): ciencia, referencia y diferencia |
| Salida | Vector de probabilidades por clase; solape `1 - p[:, 0]` |

## Arquitectura y entrenamiento

El modelo es una red convolucional de aproximadamente 343.000 ponderaciones que procesa recortes de 63 × 63 píxeles con tres canales (imagen científica, de referencia y de diferencia) de las alertas de ZTF. La salida es una distribución de probabilidad sobre clases, de la que se deriva una puntuación de traza mediante `1 - p[:, 0]`. El autor no detalla el número de capas, los tipos de convolución ni otros hiperparámetros en la información disponible.

El entrenamiento se realizó con recortes reales de cuatro noches de ZTF de noviembre de 2026 a los que se superpusieron trazas artificiales; la evaluación se hizo en una quinta noche. Los umbrales de falsas alarmas reportados son: con un 0,1 % de falsas alarmas (puntuación por encima de 0,9612), detección del 98 % para trazas largas, 96 % para trazas cortas y 88 % para chorros unilaterales; con un 1 % de falsas alarmas (por encima de 0,6974), 99,6 %, 99,2 % y 95 % respectivamente.

## Capacidades

- Clasificación binaria/multiclase de recortes astronómicos de ZTF de 63 × 63 píxeles.
- Detección de trazas rectas largas y cortas, y de chorros unilaterales.
- Detección de cruces u otras estructuras lineales (según la puntuación `1 - p[:, 0]`).
- Inferencia en CPU con numpy, torch, safetensors y huggingface_hub.
- No incluye generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No hay modo de razonamiento (thinking) ni soporte de audio u otras modalidades.

## Casos de uso

- Filtrado de alertas de ZTF: integrar el modelo en un pipeline que cargue los recortes de cada alerta y descarte automáticamente candidatos con puntuación alta de traza, reduciendo el volumen de revisión humana.
- Detección de satélites en tránsito: aplicar el modelo a recortes de noches concretas para marcar imágenes probablemente contaminadas por satélites antes de análisis fotométrico.
- Control de calidad de imágenes: usar la puntuación de traza como indicador de artefactos lineales (satélites, aviones, rayos cósmicos) para excluir recortes de estudios de variabilidad.
- Triaje de seguimiento astronómico: priorizar recortes con trazas para su comprobación manual con una segunda detección o con una trayectoria de satélite conocida, tal como advierte el autor.
- Validación de detectores de trazas en pipelines de investigación: servir como línea base rápida en CPU frente a la que comparar modelos más grandes de detección de satélites.
- Etiquetado asistido de datos: usar las puntuaciones como preetiquetado automático para construir un conjunto de entrenamiento de trazas reales, que luego se corrige manualmente.
- Inferencia por lotes en entornos sin GPU: por su tamaño (343.000 parámetros) y su soporte de CPU, puede ejecutarse en nodos de cómputo modestos o en estaciones de trabajo de observatorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta las siguientes tasas de detección con falsas alarmas controladas:

| Tasa de falsas alarmas | Umbral de puntuación | Trazas largas | Trazas cortas | Chorros unilaterales |
|---|---|---|---|---|
| 0,1 % | > 0,9612 | 98 % | 96 % | 88 % |
| 1 % | > 0,6974 | 99,6 % | 99,2 % | 95 % |

## Requisitos de hardware

- VRAM: estimación no disponible en la información proporcionada; con ~343.000 parámetros el modelo es extremadamente pequeño y cabe holgadamente en cualquier GPU consumer, aunque el autor indica que funciona en CPU.
- GPU recomendadas: no hay recomendaciones publicadas; el modelo está diseñado para ejecutarse en CPU sin GPU.
- Cabe en GPU consumer: sí, con amplio margen, dado su tamaño.
- Opciones de despliegue: inferencia directa con PyTorch, numpy, safetensors y huggingface_hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. El autor no cita alternativas para detección de trazas en recortes de ZTF, por lo que la comparativa queda como no disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaStreak (KAMMA-AST-03) | ~343.000 | No aplica | 98 % / 96 % / 88 % a 0,1 % FA | CC BY 4.0 (pesos), MIT (código) | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las trazas de entrenamiento y prueba son simuladas; los impactos reales observados en dos noches correspondían a satélites y fallos de imagen, por lo que el rendimiento en trazas reales no está validado.
- Una traza en una sola imagen no constituye un descubrimiento: requiere una segunda detección o una trayectoria de satélite conocida para confirmarse.
- No se detallan sesgos conocidos, pero el entrenamiento con solo cuatro noches de noviembre de 2026 limita la diversidad de condiciones de observación.
- El modelo solo procesa recortes de 63 × 63 píxeles en las unidades originales de ZTF; no acepta otras resoluciones ni formatos sin adaptación.
- El repositorio en Hugging Face aparece con tamaño 0,0 GB, por lo que la disponibilidad efectiva de los pesos safetensors debe verificarse antes de usarlo en producción.
- La documentación está en inglés y el modelo no tiene capacidades lingüísticas.
- Licencia CC BY 4.0: exige atribución; el crédito solicitado por el autor es el texto indicado en la model card. El código es MIT.
- El autor advierte que el modelo se creó con ayuda de IA (Claude), lo que puede ser relevante para trazabilidad y revisión metodológica.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaStreak
- GitHub (modelos, tests y lista de exclusiones): https://github.com/KammaKamma/kamma-models
- Zwicky Transient Facility: https://www.ztf.caltech.edu/
