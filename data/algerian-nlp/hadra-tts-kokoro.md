# algerian-nlp/Hadra-TTS-kokoro

## Resumen

EL-HARRACHI-Lite es un modelo de síntesis de voz (text-to-speech) multihablante de 82 millones de parámetros, adaptado por el colectivo Algerian NLP (Kamel Touati) a partir de `hexgrad/Kokoro-82M`. Su objetivo es generar voz natural en dariya argelina (`arq`), la variante dialectal del árabe hablada en Argelia, con soporte parcial de code-switching hacia el francés, un fenómeno lingüístico habitual en el norte de África. El modelo cubre un nicho poco atendido por los sistemas TTS comerciales, que suelen priorizar árabe estándar moderno o dialectos del Golfo y Egipto.

Técnicamente hereda la arquitectura de Kokoro: StyleTTS2 como generador acústico, un codificador fonético PL-BERT de 12 capas y un vocoder iSTFTNet, con salida mono a 24 kHz y 80 canales mel. Incorpora tres embeddings de hablante preentrenados (`kahwa`, `rawi`, `loubna`) que permiten inferencia sin audio de referencia, y una tabla de 178 fonemas IPA ampliada con símbolos propios del dariya (oclusiva uvular /q/, oclusiva velar sonora /ɡ/, fricativas faríngeas).

Su relevancia radica en tres factores: el tamaño reducido (0,3 GB de repositorio), la licencia Apache-2.0 que permite uso comercial sin restricciones y la inclusión de voces con perfiles fonológicos diferenciados. La contrapartida es que el autor declara explícitamente que no se han realizado evaluaciones perceptivas formales (MOS, WER de ida y vuelta, similitud de hablante), por lo que la calidad subjetiva permanece sin cuantificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M: StyleTTS2 + PL-BERT de 12 capas + vocoder iSTFTNet |
| Parametros totales | 82 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa fonemas por fragmento, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos en `.pth`; no se documentan variantes GGUF, ONNX ni INT8) |
| Idiomas soportados | `arq` (dariya argelina) y `ar` (árabe); code-switching hacia francés en préstamos léxicos |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth` (`kokoro_arabic.pth`) y tensores de voz `.pt` (`voices/*.pt`) |

## Arquitectura y entrenamiento

El modelo reutiliza el checkpoint de Kokoro-82M y lo adapta al dariya argelino. La pila consta de un codificador fonético PL-BERT de 12 capas que transforma la secuencia de fonemas IPA en representaciones contextuales, un generador StyleTTS2 que produce el espectrograma mel y un vocoder iSTFTNet que lo convierte en onda de audio a 24 kHz. La tabla de fonemas tiene 178 posiciones y el `config.json` mapea de forma nativa `ɡ` (índice 92), `q` (59), `v` (64) y `p` (58); los símbolos faríngeos `ʕ` y `ħ` se parchean a los índices 7 y 8 mediante una modificación documentada del vocabulario.

El ajuste se realizó sobre tres colecciones de audio argelino publicadas por `oddadmix`: `arabic-audio-collection-algerian-kahwa-postcast`, `arabic-audio-collection-algerian-loubna-stories` y `arabic-audio-collection-algerian-rawi`. No se especifican en la información disponible el número de horas de audio, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en TTS). Cada personaje vocal se materializa como un vector de estilo de dimensiones `[510, 1, 256]` almacenado en `voices/*.pt`, lo que permite cambiar de voz sin recargar el modelo acústico. El pipeline de inferencia requiere un preprocesado manual que translitera grafemas árabes a IPA y sustituye préstamos franceses por su transcripción fonética.

## Capacidades

- Síntesis de voz multihablante en dariya argelina con tres voces integradas: `kahwa` (presentadora urbana energética, velocidad recomendada 1,08×), `rawi` (narrador grave de la Casbah, 0,88×) y `loubna` (narradora femenina melódica, 1,00×).
- Generación de audio a 24 kHz mono en formato WAV, sin necesidad de audio de referencia en tiempo de inferencia.
- Soporte de code-switching limitado: el pipeline de ejemplo incluye un diccionario de préstamos franceses frecuentes (`c'est bon`, `rendez-vous`, `permis`, `bureau`, `wifi`, etc.) con su transcripción IPA.
- Fonología dialectal específica: distingue la oclusiva uvular /q/ (marcador de `rawi`) de la oclusiva velar sonora /ɡ/ (marcador de `kahwa`), además de fricativas faríngeas y consonantes prestadas del francés (`v`, `p`).
- Control de velocidad de habla mediante el parámetro `speed` del pipeline.
- Segmentación por patrón de salto de línea (`split_pattern`) para procesar textos largos en fragmentos.
- No dispone de tool calling, razonamiento multi-paso, visión ni modo de pensamiento: es un modelo puramente acústico.

## Casos de uso

- **Locución de pódcasts y boletines en dariya**: el modelo está entrenado sobre material de pódcast argelino, de modo que la voz `kahwa` reproduce el ritmo conversacional rápido propio de ese formato. Se usaría para generar introducciones, resúmenes o versiones en audio de artículos escritos en dariya.
- **Audiolibros y narración de relatos**: la voz `rawi` está ajustada sobre un corpus de historias y emplea pausas medidas y un registro grave, adecuado para narrativa larga. La segmentación por saltos de línea permite procesar capítulos completos por bloques.
- **Accesibilidad para contenido digital argelino**: conversión de textos administrativos, noticias locales o documentación comunitaria a voz, aprovechando que el repositorio ocupa solo 0,3 GB y puede ejecutarse en CPU sin GPU dedicada.
- **Prototipado de asistentes conversacionales dialectales**: al no requerir audio de referencia, se puede integrar en un pipeline de diálogo que encadene ASR en dariya, un LLM y este TTS para la respuesta hablada, con la voz `loubna` como opción neutra.
- **Doblaje y localización de contenido educativo**: sustitución de pistas de voz en vídeos formativos para el mercado argelino, con control de velocidad para ajustar la locución a la duración del clip original.
- **Investigación en fonética y dialectología del norte de África**: la tabla de 178 fonemas y el mapeo explícito de grafemas a IPA permiten estudiar la realización de /q/ frente a /ɡ/ y evaluar la cobertura del inventario fonético del dariya.
- **Generación de material de aprendizaje de idiomas**: creación de pares texto-audio para vocabulario y frases hechas en dariya, con tres timbres distintos para variar la exposición del estudiante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks perceptivos en la información disponible. El autor declara explícitamente que las pruebas MOS, el WER/CER de ida y vuelta mediante ASR y la similitud de hablante están sin medir, y que no se ha evaluado ninguna partición de test frente a `algerian-nlp/EL-HARRACHI` ni a líneas base externas.

La única evaluación disponible son diagnósticos automáticos de señal acústica sobre 75 generaciones (25 prompts en 5 niveles de estrés, sintetizados con las tres voces):

| Metrica de senal | Baseline sin ajustar / colapsado | EL-HARRACHI-Lite |
|---|---:|---:|
| Energía de formantes de habla (< 2 kHz) | 5,4 % – 8,5 % | 93,5 % |
| Suelo de ruido en alta frecuencia (> 4 kHz) | 77,9 % – 85,1 % | 3,9 % |
| Centroide espectral | 6.700 – 7.800 Hz | 576 – 996 Hz |
| Contorno de tono (F0) | ~6,88 Hz (plano) | 100 – 250 Hz |
| Tasa de clipping de la onda | picos discontinuos | 0,0 % (pico 0,20 – 0,65) |

Estos datos indican que la señal generada concentra energía en la banda de formantes del habla y carece de clipping, pero no sustituyen una prueba perceptual de inteligibilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 82 M de parámetros del modelo acústico, más el codificador PL-BERT y el vocoder; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes o baja latencia, una RTX 4090 o A100 resultan sobredimensionadas. El modelo también funciona en CPU, como muestra el propio código de ejemplo (`"cuda" if torch.cuda.is_available() else "cpu"`).
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB de VRAM o más (GTX 1650, RTX 3060, RTX 4060, etc.), e incluso en placas integradas para inferencias puntuales.
- Opciones de despliegue: el paquete oficial `kokoro` con `KModel` y `KPipeline`, más `torch`, `soundfile` y `huggingface_hub`. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del checkpoint (0,3 GB de repositorio) sugiere tiempos de carga reducidos, pero no se publican cifras de RTF ni de audio generado por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EL-HARRACHI-Lite | 82 M | Audio 24 kHz; sin ventana de contexto definida | `arq`, `ar` con préstamos franceses | Apache-2.0 | Hugging Face, pesos `.pth` |
| hexgrad/Kokoro-82M (modelo base) | 82 M | Audio 24 kHz | Principalmente inglés y otros idiomas soportados por Kokoro | Apache-2.0 | Hugging Face, pesos `.pth` |
| algerian-nlp/EL-HARRACHI | no disponible en la información | Audio; no disponible | `arq` | no disponible en la información | Hugging Face |
| XTTS-v2 (Coqui) | no disponible en la información | Clonación de voz con audio de referencia | Multilingüe amplio | Coqui Public Model License (no comercial) | Hugging Face |

La comparación con XTTS-v2 es relevante porque este último ofrece clonación de voz zero-shot, mientras que EL-HARRACHI-Lite fija tres voces preentrenadas a cambio de una huella de memoria mucho menor y una licencia permisiva para uso comercial. Frente a su modelo base Kokoro, la diferencia principal es la cobertura del dariya y la tabla de fonemas ampliada; no se dispone de métricas comparativas de calidad entre ambos.

## Limitaciones y advertencias

- Ausencia total de evaluación perceptual: no hay MOS, WER/CER de ida y vuelta ni similitud de hablante, de modo que la inteligibilidad real del dariya sintetizado no está cuantificada.
- El pipeline requiere un preprocesado manual y frágil: la transliteración de grafemas árabes a IPA y el diccionario de préstamos franceses son listas cerradas incluidas en el ejemplo, no un componente entrenado; el texto fuera de esas listas puede producir pronunciaciones incorrectas.
- Cobertura dialectal limitada: el modelo se ajustó sobre tres corpus argelinos concretos y no se documenta su comportamiento con otras variantes del árabe magrebí (marroquí, tunecino) ni con árabe estándar moderno.
- Riesgo de alucinación acústica: como todo modelo TTS, puede generar prosodia o fonemas no presentes en la entrada, especialmente con textos largos sin segmentar; el autor recomienda usar `split_pattern` para fragmentar.
- Sesgos de hablante: solo hay tres voces (dos masculinas y una femenina, según los perfiles descritos), lo que limita la diversidad de género, edad y registro.
- Restricciones de licencia: los pesos son Apache-2.0, pero el modelo base Kokoro y los corpus de audio de origen pueden tener condiciones propias que conviene verificar antes de un despliegue comercial.
- Sin soporte documentado de cuantización ni de formatos alternativos (GGUF, ONNX), lo que dificulta el despliegue en entornos sin PyTorch.
- El repositorio se actualizó por última vez en noviembre de 2026 y cuenta con una única interacción social, señal de un ecosistema de validación todavía muy incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/Hadra-TTS-kokoro
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio del paquete de inferencia Kokoro: https://github.com/hexgrad/kokoro
- Dataset de pódcast argelino: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset de relatos argelinos: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
- Dataset de narración argelina: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
- Modelo predecesor del mismo colectivo: https://huggingface.co/algerian-nlp/EL-HARRACHI
- Paper de StyleTTS2: https://arxiv.org/abs/2306.07691
