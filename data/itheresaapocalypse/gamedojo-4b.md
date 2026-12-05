# iTheresaApocalypse/GameDojo-4B

## Resumen

GameDojo-4B es un ajuste fino (finetune) del modelo Qwen3.5-4B desarrollado por el autor independiente iTheresaApocalypse, orientado específicamente a la actuación como agente en videojuegos en tiempo real. El modelo parte de la base vision-lenguaje de Qwen y se especializa mediante el dataset GameDojo, un benchmark y conjunto de datos publicado por un consorcio académico (Tsinghua University, Universidad de la Academia China de Ciencias, NUS, Universidad de Macao y Universidad de Hong Kong) para evaluar agentes interactivos en entornos de videojuego.

El modelo resuelve el problema de la toma de decisiones secuencial en pantalla: recibe observaciones visuales (image-text-to-text) y produce acciones de control compatibles con interfaces de tipo computer-use. Con 4.539.265.536 parámetros totales y un repositorio de 9,1 GB en safetensors, está pensado para investigación en agentes de juego y computer-use, no para despliegue comercial genérico.

Es relevante ahora porque la línea Qwen3.5 aporta una base multimodal compacta y porque GameDojo representa uno de los primeros benchmarks dedicados a agentes interactivos en videojuegos, un área donde los modelos generalistas suelen fallar por falta de razonamiento temporal y control preciso. La licencia no está declarada en la información disponible, lo que limita su uso en producción sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de ajuste | THUSI-Lab/GameDojo |
| Tamano del repo | 9,1 GB |
| Descargas / likes | 277 / 6 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer multimodal con capacidad de procesar entradas de imagen y texto (pipeline image-text-to-text). No se dispone de información detallada sobre el número de capas, dimensión oculta, mecanismo de atención ni sobre si incorpora innovaciones como atención lineal o decodificación especulativa; estos datos no están publicados en la información disponible.

El entrenamiento consiste en un ajuste fino supervisado sobre el dataset THUSI-Lab/GameDojo, orientado a la actuación como agente en videojuegos. La model card referencia cuatro artículos (arXiv:2611.30771, 2605.09965, 2610.28698 y 2611.18397) que probablemente documentan el benchmark, el dataset y metodologías de agentes, pero no se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la estrategia de alineación ni el proceso de anotación de acciones.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de observaciones visuales (image-text-to-text).
- Actuación como agente en videojuegos: interpretación de fotogramas y emisión de acciones de control.
- Soporte de computer-use: interacción con interfaces gráficas mediante acciones derivadas de la observación de pantalla.
- Razonamiento multi-paso orientado a la consecución de objetivos dentro de un entorno interactivo.
- Conversación multi-turno (tag conversational), adecuada para mantener estado a lo largo de una partida.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue mediante APIs compatibles con el ecosistema transformers.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en agentes de videojuego: el modelo sirve como política de referencia para evaluar el benchmark GameDojo, permitiendo comparar estrategias de percepción-acción en entornos interactivos con observaciones visuales reales.
- Automatización de pruebas de videojuegos (QA): un agente basado en GameDojo-4B puede jugar secuencias repetitivas y detectar fallos de comportamiento, aprovechando su capacidad de interpretar fotogramas y emitir acciones de control.
- Computer-use en entornos de escritorio: el modelo puede operar interfaces gráficas para tareas de automatización (rellenar formularios, navegar menús) gracias a su pipeline image-text-to-text y su entrenamiento orientado a acciones.
- Generación de agentes NPC con percepción visual: integrado en un bucle de juego, puede producir respuestas y decisiones contextualizadas a partir de la escena renderizada, útil en prototipos de investigación.
- Evaluación comparativa de modelos multimodales: al ser un finetune de Qwen3.5-4B sobre GameDojo, permite medir la ganancia del ajuste frente a la base en tareas de agente interactivo.
- Docencia y reproducción de experimentos: su tamaño compacto (4,5B parámetros) y formato safetensors facilitan la reproducción de resultados del paper GameDojo en laboratorios con recursos limitados.
- Análisis de trayectorias de juego: el modelo puede generar descripciones y justificaciones de acciones para auditar políticas de agentes en investigación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 9-10 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16 GB para contexto moderado.
- Cuantización a 8 bits: en torno a 5-6 GB de VRAM; a 4 bits: en torno a 3-4 GB, aunque no se confirman formatos de cuantización publicados.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue con contexto largo y batches; RTX 4090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en RTX 3090/4080 con cuantización; en GPUs de 8-12 GB requeriría cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameDojo-4B | 4,54B | no disponible | Agente de videojuego multimodal (finetune de Qwen3.5-4B) | no disponible | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Multimodal generalista | según Qwen | Hugging Face |
| GameDojo (benchmark/dataset) | no aplica | no aplica | Benchmark de agentes interactivos | no disponible | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de integrarlo en producción.
- Idiomas soportados no especificados: el comportamiento multilingüe es incierto y podría degradarse fuera del inglés o chino.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B, puede heredar sesgos de la base, pero no hay información específica.
- Riesgo de alucinación: no cuantificado; en tareas de agente, una acción incorrecta puede tener consecuencias en el entorno (por ejemplo, en computer-use sobre sistemas reales).
- Longitud de contexto no disponible: limita la planificación a largo plazo en partidas o flujos de trabajo extensos.
- Especialización estrecha: el ajuste sobre GameDojo puede reducir el rendimiento en tareas generales de texto o visión respecto a la base.
- Sin datos de benchmarks: no es posible verificar empíricamente su calidad frente a alternativas.
- Repositorio pequeño (277 descargas, 6 likes): comunidad reducida, menor soporte y validación externa.
- Fecha de creación futura (2026-11-21) en los metadatos: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iTheresaApocalypse/GameDojo-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset y benchmark: https://huggingface.co/datasets/THUSI-Lab/GameDojo
- Paper GameDojo (arXiv): https://arxiv.org/abs/2611.30771
- Paper en Hugging Face: https://huggingface.co/papers/2611.30771
- Página del proyecto: https://gamedojo-benchmark.github.io/
- Repositorio GitHub: https://github.com/THUSI-Lab/GameDojo
- Papers adicionales referenciados: https://arxiv.org/abs/2605.09965, https://arxiv.org/abs/2610.28698, https://arxiv.org/abs/2611.18397
