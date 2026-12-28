# eieihihi/kivmo-chinese-tts-100M-v2

## Resumen

Kivmo Chinese TTS 100M V2 es un modelo de síntesis de voz (text-to-speech) en mandarín desarrollado por el usuario eieihihi, publicado en Hugging Face bajo el identificador `eieihihi/kivmo-chinese-tts-100M-v2`. Convierte texto en chino en audio WAV mono a 24 kHz con una única voz femenina de mandarín estándar, y puede ejecutarse tanto en CPU como en GPU CUDA una vez descargados los pesos y las dependencias, sin necesidad de grabaciones de referencia ni de modelo profesor en tiempo de inferencia.

La versión V2 se apoya en una base denominada R24S y se distribuye en dos variantes: pesos originales de 96,52 MB e INT8 cuantizado de 49,57 MB, lo que explica la denominación "100M" (peso original por debajo de 100 MB; memoria de ejecución y dependencias aparte). El modelo se presenta explícitamente como resultado de destilación de conocimiento (*knowledge distillation*), lo que sugiere que se ha comprimido un sistema mayor para obtener un generador pequeño y desplegable en entornos con recursos limitados.

Su relevancia práctica radica en el tamaño reducido y en la posibilidad de ejecución offline: encaja en escenarios de síntesis local en dispositivos sin GPU dedicada y en pipelines de audio en tiempo real donde el consumo de memoria es un factor crítico. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz orientada a destilación de conocimiento (detalle de bloques no disponible) |
| Parámetros totales | No disponible (el nombre indica 100M, pero la card aclara que se refiere al peso en MB, no al número de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-audio; no se documenta ventana de contexto) |
| Tipos de cuantización | Original en safetensors e INT8 |
| Idiomas soportados | Chino (zh); mandarín estándar, con ejemplos de lectura mixta chino-inglés |
| Licencia | No disponible |
| Formato de pesos | Safetensors (pytorch); variante INT8 |
| Frecuencia de salida | 24 kHz, mono, WAV |
| Tamaño de pesos | 96,52 MB (original) / 49,57 MB (INT8) |
| Voces | Una única voz femenina |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna más allá de etiquetarla como un modelo de síntesis de voz con pipeline `text-to-speech`, librería PyTorch y un enfoque de destilación de conocimiento. La card indica que, tras la descarga de pesos y dependencias, el modelo funciona en local sin requerir modelo profesor ni muestras de referencia, lo que es coherente con un sistema destilado a partir de un TTS de mayor tamaño y ejecutado en modo inferencia pura.

Tampoco se documentan el número de tokens de audio ni la composición del dataset de entrenamiento, ni fases de RLHF o DPO. Sí se menciona una versión previa V1 y una base denominada R24S sobre la que se construye V2, así como control de parámetros de generación: los ejemplos comparan original e INT8 usando el mismo texto, velocidad, estilo y semilla. La salida del sistema es audio WAV a 24 kHz en un único canal y para una sola voz femenina en mandarín.

## Capacidades

- Síntesis de voz en mandarín estándar a partir de texto en chino, con salida WAV mono a 24 kHz.
- Ejecución tanto en CPU como en GPU CUDA, sin necesidad de GPU dedicada.
- Funcionamiento completamente offline tras descargar pesos y dependencias.
- Destilación de conocimiento: no requiere modelo profesor en inferencia.
- Control de parámetros de generación como velocidad, estilo y semilla, según los ejemplos de la card.
- Manejo de texto mixto chino-inglés (se muestra un ejemplo con "PDF" y "WiFi").
- No se documenta soporte de tool calling, agentes, razonamiento multimodal, visión ni audio de entrada.

## Casos de uso

- Avisos y notificaciones locales en dispositivos: el modelo cabe en pocas decenas de megabytes (49,57 MB en INT8) y funciona en CPU, por lo que es apto para sistemas embebidos o aplicaciones de escritorio que necesiten locuciones en mandarín sin conexión a internet.
- Lectura de contenidos para accesibilidad: conversión de texto a voz para usuarios con discapacidad visual o para lectura de artículos en aplicaciones en chino, aprovechando la ejecución offline y la ausencia de servidores externos.
- Generación de audio para contenidos informativos breves: narración de titulares, resúmenes o avisos con una voz femenina consistente, donde el tamaño reducido permite procesar lotes en máquinas modestas.
- Prototipado de asistentes de voz: integración como capa de TTS en pipelines conversacionales en mandarín, con reproducción rápida al no requerir descarga de modelos adicionales.
- Integración de términos en inglés en español/chino mixto dentro de anuncios o interfaces: la card muestra compatibilidad con lectura mixta chino-inglés, útil en mensajes con siglas, marcas o nombres técnicos.
- Automatización de locuciones en procesos de CI o tareas programadas: generación de ficheros WAV por lotes en entornos sin GPU, con dos variantes (original e INT8) para balancear fidelidad y tamaño.
- Generación de narraciones para material educativo o cuentos: los ejemplos incluyen cuentos infantiles y diálogos cotidianos, adecuados para contenido de lectura infantil con una única voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card solo documenta tamaños de pesos y duraciones de audio de los ejemplos (entre 3,11 y 9,42 segundos), sin métricas objetivas como MOS, WER ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de pesos de 96,52 MB (original) o 49,57 MB (INT8), la huella de memoria es muy reducida y compatible con entornos sin GPU.
- GPU recomendadas: compatible con cualquier GPU con soporte CUDA; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, dada la reducción de tamaño de pesos; no se detalla en qué tarjetas.
- Opciones de despliegue: ejecución directa con PyTorch (librería declarada), en CPU o CUDA. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La card muestra duraciones de audio de salida (3,11 s a 9,42 s) pero no tiempos de inferencia medidos.

## Comparativa con modelos similares

No se dispone de información comparativa en la fuente para modelos de TTS en mandarín de tamaño similar. Se indica "no disponible".

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kivmo Chinese TTS 100M V2 | 96,52 MB original / 49,57 MB INT8 | No disponible | Sin benchmarks | No disponible | Hugging Face (eieihihi) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Voz única femenina: no permite cambiar de voz ni de género, lo que limita su uso cuando se requiere diversidad de locutores.
- Solo mandarín: aun con lectura mixta chino-inglés en ejemplos, no se documenta soporte de otros idiomas.
- Licencia no disponible: no se especifican las condiciones de uso comercial, por lo que es imprescindible contactar al autor antes de desplegarlo en producción.
- Sin benchmarks objetivos: no hay métricas de calidad (MOS) ni de inteligibilidad (WER) que permitan evaluar su fidelidad frente a alternativas.
- Sin detalles de entrenamiento: se desconoce la composición del dataset, lo que impide evaluar sesgos de origen o cobertura de dominios.
- Riesgo de alucinación auditiva o pronunciación incorrecta en términos desconocidos (siglas, nombres propios) no documentado.
- Documentación incompleta en la card proporcionada: faltan secciones sobre entrenamiento, licencia y requisitos, y el contenido mostrado finaliza en el ejemplo 06.
- Repositorio recién publicado (28-12-2026) con 0 descargas y 0 likes: sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M-v2
- Pesos: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M-v2/tree/main
- Código de inferencia: https://github.com/ClarkWain/kivmo-chinese-tts-100M-v2
- Versión V1: https://github.com/ClarkWain/kivmo-chinese-tts-100M
- Demostración de audio (montaje 10 segmentos): https://cdn.jsdelivr.net/gh/ClarkWain/kivmo-chinese-tts-100M-v2@audio/samples/all.mp3
