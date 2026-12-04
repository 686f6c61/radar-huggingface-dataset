# loom-ai-org/qwen3-tts-12hz-0.6b-loom

## Resumen

Qwen3-TTS 12Hz 0.6B Loom es una exportación al formato GGUF de loom.cpp del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-Base de Qwen (Alibaba). No se trata de un modelo nuevo ni de un ajuste fino: los pesos son idénticos al original y el repositorio empaqueta los mismos parámetros en el formato autodescriptivo de loom.cpp, que incluye las topologías de grafo, el tokenizador y el script controlador necesarios para ejecutarlo con el motor loom.cpp y la librería loom-py.

El modelo es un componente de la familia 10 de loom.cpp: un "talker" de text-to-codes que recibe texto y una voz de referencia y emite tokens de códec neuronal, no audio. Para obtener la forma de onda hay que encadenarlo con el repositorio hermano qwen3-tts-tokenizer-12hz-loom, que actúa como códec. Esta separación permite reutilizar un único códec con todas las variantes y tamaños del talker, y tratar los tokens como un intermedio útil (cacheable, editable, decodificable en otro lugar).

Su relevancia práctica está en que ofrece clonación de voz multilingüe (diez idiomas) con un modelo de 1.030 millones de parámetros y licencia Apache 2.0, ejecutable mediante un runtime ligero alternativo a transformers, con soporte de streaming y un modo de clonación de mayor fidelidad basado en ICL (in-context learning) que incorpora la transcripción del clip de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker de síntesis de voz basado en transformer (Qwen3-TTS), exportado a grafo GGUF de loom.cpp; emite tokens de códec en 16 codebooks |
| Parametros totales | 1.030.394.442 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la ventana se mide en frames de audio a 12,5 por segundo; el clip de referencia consume frames del prompt) |
| Tipos de cuantizacion | No disponible (el repo publica GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF único autodescriptivo (generado con loom-exporter) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de su naturaleza de "talker" de Qwen3-TTS: un modelo generativo que, dado un texto y una representación de voz de referencia, produce tokens de un códec neuronal a una tasa de 12,5 frames por segundo (12 Hz nominales), con 16 codebooks por frame. La voz de referencia se procesa mediante un codificador de hablante que extrae un x-vector de 1024 dimensiones; el checkpoint no incluye tabla de hablantes (`spk_id` vacío), por lo que la clonación es el único modo de uso.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El modo ICL de mayor fidelidad sugiere que el modelo fue entrenado para condicionarse sobre la transcripción y los tokens de códec del clip de referencia, tratándolos como si el modelo los hubiera pronunciado. La exportación a loom.cpp preserva los pesos sin modificaciones e incorpora en el propio GGUF el grafo, el tokenizador y el driver, de modo que el motor no necesita código específico por modelo.

## Capacidades

- Síntesis de voz a partir de texto con clonación de voz zero-shot mediante un clip de referencia de pocos segundos.
- Salida en tokens de códec (16 codebooks, frame-major, 12,5 frames por segundo), no en audio directo.
- Modo ICL de mayor fidelidad: acepta `ref_audio` y `ref_tokens` (transcripción tokenizada) para condicionar la generación.
- Multilingüe en diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Streaming: los tokens se emiten a medida que se generan y el códec los decodifica por piezas encadenadas (ADR-102 de loom.cpp).
- Reutilización de x-vector precalculado (1024 floats) para evitar recalcular el codificador de hablante.
- Control de muestreo: `seed` para reproducibilidad, `temperature=0` para decodificación greedy que reproduce exactamente transformers.
- Interfaz de bajo nivel (`model.infer`) que pasa argumentos directamente al driver embebido en el GGUF.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de modalidad texto-a-códigos.

## Casos de uso

- Clonación de voz para doblaje y localización: con un clip de referencia del hablante y el texto traducido a cualquiera de los diez idiomas soportados, el modelo genera tokens que el códec convierte en audio con la timbre del hablante original. Adecuado por su soporte multilingüe y su coste de inferencia bajo (1.030 M de parámetros).
- Generación de audiolibros y contenido narrado: el modo ICL con transcripción del clip permite fijar el estilo y la prosodia de una voz concreta y aplicarla a textos largos, encadenando fragmentos y decodificándolos por streaming.
- Asistentes de voz en tiempo real: la emisión en streaming de tokens a 12,5 frames por segundo, combinada con la decodificación por piezas del códec, permite empezar a reproducir audio antes de completar la frase, lo que reduce la latencia percibida en pipelines conversacionales.
- Preproducción y prototipado de voces en videojuegos: al no requerir tabla de hablantes, basta con un clip de referencia para generar variantes de diálogo de un personaje; los tokens pueden cachearse y editarse antes de decodificar, lo que facilita iterar sobre el guion sin regenerar el audio completo.
- Investigación en códecs neuronales y representaciones de voz: al separar talker y códec, los tokens intermedios son un objeto de estudio directo (análisis de codebooks, edición de tokens, decodificación con otro códec compatible) sin necesidad de pasar por la forma de onda.
- Integración en aplicaciones de accesibilidad: lectura de texto a voz con la propia voz del usuario a partir de una grabación corta, útil para personas que pierden la capacidad de hablar y quieren conservar su timbre; el requisito de un clip de pocos segundos y la licencia Apache 2.0 facilitan el despliegue.
- Evaluación comparativa de runtimes: al ser una exportación de pesos idénticos, sirve para medir el rendimiento de loom.cpp frente a transformers con el mismo modelo, incluyendo la reproducibilidad exacta en modo greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, el checkpoint tiene 1.030 millones de parámetros; en fp16 ocuparía en torno a 2 GB de pesos, y el repositorio completo pesa 20,5 GB, lo que sugiere que incluye múltiples variantes o artefactos adicionales.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090) ni requisitos mínimos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tamaño de parámetros sería plausible en GPUs de consumo con memoria suficiente, pero no hay datos oficiales.
- Opciones de despliegue: loom.cpp con la librería loom-py (`pip install -U "loom-py-rt[hub]>=1.0.0"`), que carga el GGUF desde el Hub mediante `loom.Model.from_pretrained`. Requiere además el códec `loom-ai-org/qwen3-tts-tokenizer-12hz-loom` para obtener audio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo genera a 12,5 frames de audio por segundo de salida y soporta streaming, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el propio modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base es la alternativa directa (mismos pesos, ejecutable con transformers en lugar de loom.cpp); el resto de comparaciones con otros sistemas TTS de clonación queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3-tts-12hz-0.6b-loom | 1.030 M | No disponible | Apache 2.0 | GGUF (loom.cpp) | Exportación del base; requiere códec aparte |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0.6 B (nominal) | No disponible | Apache 2.0 | Safetensors (transformers) | Modelo original; incluye el códec en el mismo checkpoint |
| Otros TTS de clonación | No disponible | No disponible | No disponible | No disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- El modelo no produce audio: emite tokens de códec. Sin el repositorio qwen3-tts-tokenizer-12hz-loom no hay forma de obtener una forma de onda, y ambos deben coincidir en el ancho de frame (`codec.n_codebooks`), algo que el runtime verifica.
- No existe tabla de hablantes (`spk_id` vacío): la clonación es el único modo, siempre con un clip de referencia o un x-vector precalculado.
- El clip de referencia debe muestrearse a 24 kHz, la frecuencia que espera el codificador de hablante; hay que remuestrear en la entrada.
- El clip de referencia consume frames del prompt a 12,5 por segundo, lo que limita la longitud útil del contexto disponible para el texto a sintetizar.
- Los identificadores de idioma son numéricos (por ejemplo, 2050 para inglés) y la model card remite a la sección de limitaciones para el resto; no se listan todos en la información disponible.
- Por defecto el modelo muestrea con la configuración de generación propia; para resultados reproducibles hay que fijar `seed` o usar `temperature=0` (greedy), que reproduce transformers exactamente.
- Riesgo de alucinación y artefactos de pronunciación: no se documentan métricas de calidad ni evaluaciones de fidelidad de clonación; no hay datos sobre sesgos de hablante, acento o idioma.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; conviene verificar igualmente las condiciones del modelo original y del códec asociado, así como las implicaciones legales y éticas de la clonación de voz (consentimiento del hablante, suplantación de identidad).
- El modelo es una exportación de pesos sin modificar: cualquier limitación del modelo base se hereda íntegramente.
- La librería `loom-py-rt` y el motor loom.cpp son proyectos propios del exportador; la información disponible no detalla su madurez, soporte ni compatibilidad de plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-ai-org/qwen3-tts-12hz-0.6b-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Códec asociado: https://huggingface.co/loom-ai-org/qwen3-tts-tokenizer-12hz-loom
- Motor loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Librería loom-py: https://github.com/loom-ai-org/loom-py
