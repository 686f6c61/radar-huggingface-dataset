# Eperson/eperson-voice

## Resumen

Eperson/eperson-voice es un modelo de síntesis de voz (text-to-speech) de un solo hablante especializado en portugués de Brasil (pt-BR), con un estilo de narración didáctico y coloquial de acento carioca. Lo desarrolla el usuario Eperson de Hugging Face mediante un ajuste fino (fine-tuning) de Qwen/Qwen3-TTS-12Hz-1.7B-Base sobre aproximadamente 7,7 horas de su propia voz grabadas para vídeos educativos de filosofía, física y matemáticas.

El modelo parte de la arquitectura Qwen3-TTS de 12 Hz, con 1.916.676.352 parámetros totales (1,7B en bf16, unos 4,5 GB de pesos; el repositorio ocupa 12,2 GB) y genera audio mono a 24 kHz a partir de texto en pt-BR. El entrenamiento se realizó con LoRA (rango 32, alpha 64) sobre las proyecciones de atención y MLP del talker y del predictor de códigos, con los pesos fusionados en un checkpoint completo que no requiere adaptadores adicionales.

Su relevancia radica en dos puntos: ofrece una voz real, natural y consistente en portugués brasileño —un recurso escaso frente a las voces genéricas de modelos multilingües— y lo hace bajo licencia Apache 2.0, lo que permite uso comercial y modificación sin restricciones de tipo research-only. Sus limitaciones son explicitadas por el autor: un único hablante, un único estilo y ausencia de métricas de calidad formales más allá de pruebas de escucha y comprobación automática de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS-12Hz (codec a 12,5 frames/s sobre transformer) |
| Parametros totales | 1.916.676.352 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica bf16; el repo pesa 12,2 GB) |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Salida | Audio mono a 24 kHz |
| Pipeline | text-to-speech |
| Hablantes | 1 (identificador de hablante `eperson`) |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base |
| Descargas | 1.165 |
| Creado / actualizado | 2026-11-11 / 2027-01-01 |

## Arquitectura y entrenamiento

Eperson/eperson-voice hereda la arquitectura Qwen3-TTS-12Hz, un sistema de síntesis con un componente "talker" y un predictor de códigos acústicos que opera a 12,5 frames por segundo (de ahí el nombre 12Hz), lo que equivale a unos 40 segundos de habla con un límite de 500 tokens nuevos. Sobre ese modelo base se aplicó un LoRA de rango 32 y alpha 64 sobre todas las proyecciones de atención y MLP del talker y del predictor de códigos, con tasa de aprendizaje 1e-4, decaimiento coseno, 2 épocas, tamaño de lote efectivo 8 y precisión bf16. Los pesos LoRA se fusionaron en el checkpoint final, de modo que el modelo se despliega como un checkpoint regular sin adaptador externo.

Los datos de entrenamiento suman 7,7 horas en 3.026 segmentos de 3 a 15 segundos, cortados en pausas naturales de la narración del autor, más 318 frases guionizadas con nombres de personajes de cómic, películas, préstamos lingüísticos y vocabulario cotidiano. Todo el audio se grabó a 24 kHz mono y se limpió con DeepFilterNet; las transcripciones provienen de los tiempos de palabra de Whisper (y del guion en las frases guionizadas). Se empleó un único clip de referencia fijo para todas las filas. Un detalle técnico relevante: el script oficial `sft_12hz.py` de Qwen3-TTS no se usó por bugs conocidos (falta de `text_projection`, doble desplazamiento de etiquetas y desalineación de frames del predictor de códigos), y en su lugar se aplicó un paso forward de entrenamiento corregido.

## Capacidades

- Síntesis de voz en portugués de Brasil con acento carioca y estilo narrativo didáctico y coloquial.
- Generación con identificador de hablante explícito (`speaker="eperson"`), pensada para narración explicativa.
- Control de parámetros de muestreo: `temperature`, `top_k`, `top_p`, `repetition_penalty` y semilla fijable para tomas reproducibles.
- Salida de audio mono a 24 kHz en formato WAV mediante `soundfile` o `qwen-tts`.
- Funciona en GPU CUDA o CPU (en CPU, con velocidad reducida).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No soporta visión, audio de entrada ni otras modalidades.
- No es multilingüe: no está entrenado para otros idiomas distintos del pt-BR.

## Casos de uso

- Narración de vídeos educativos en portugués de Brasil: el modelo se entrenó con la voz del autor para vídeos de filosofía, física y matemáticas, de modo que reproduce fielmente el timbre y la entonación de esas grabaciones; ideal para mantener coherencia de marca en una serie pedagógica.
- Locución de artículos y newsletters en audio: la salida a 24 kHz mono con estilo conversacional encaja en la generación de versiones habladas de textos largos dividiendo el guion en frases y concatenando los fragmentos con pausas breves, según recomienda el propio autor.
- Audiolibros y cuentos en pt-BR: el modelo maneja nombres propios y palabras poco frecuentes (se incluyeron 318 frases de cómic y cine en el entrenamiento), lo que reduce las mispronunciaciones típicas de locuciones sintéticas en narrativa.
- Accesibilidad y lectores de pantalla para contenidos en portugués brasileño: sustituye voces TTS genéricas por una voz natural de acento carioca en aplicaciones de lectura, siempre con control de semilla para estabilizar la prosodia.
- Prototipado de asistentes de voz en pt-BR: al ser un checkpoint completo Apache 2.0 con API de Python (`qwen-tts`), se puede integrar en una primera versión de un asistente conversacional antes de contratar voces grabadas.
- Ejemplos sonoros para investigación en habla sintética: el repositorio incluye la carpeta `samples/` con frases fuera del conjunto de entrenamiento, útil para evaluar la generalización del modelo y como referencia para estudios de detección de audio sintético.
- Doblaje o material formativo de bajo coste: con consentimiento del autor y divulgación de que el audio es sintético, permite generar locuciones de apoyo para cursos, tutoriales y documentación técnica en pt-BR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no hay métricas de calidad más allá de pruebas de escucha y una comprobación automática de transcripción, y advierte de que los resultados varían entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6 GB libres en GPU según el autor (pesos en bf16 de unos 4,5 GB).
- GPU recomendadas: no especificadas por el autor; por el tamaño del modelo caben tarjetas de gama media como RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores. No hay datos publicados sobre A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? Sí, con al menos 6 GB de VRAM libres; el autor indica que también funciona en CPU pero con lentitud.
- Opciones de despliegue: la vía documentada es Python 3.10+ con `pip install -U qwen-tts soundfile torch` y `Qwen3TTSModel.from_pretrained(..., attn_implementation="sdpa")`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia estructural, el codec produce 12,5 frames por segundo (unos 40 s de audio con 500 tokens nuevos) y el despliegue se recomienda con `device_map="cuda:0"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eperson/eperson-voice | 1,7B (1.916.676.352) | No disponible | pt-BR | Apache 2.0 | Hugging Face (transformers, safetensors) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7B | No disponible | Multilingüe (según Qwen3-TTS) | Apache 2.0 | Hugging Face |
| Alternativas TTS en pt-BR | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación de la información disponible es con el modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base, del que hereda arquitectura, tamaño y licencia: eperson-voice sustituye la capacidad multilingüe y multi-hablante del base por una voz concreta en pt-BR y un estilo cerrado de narración. No se han encontrado datos de benchmark ni comparativas con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Un único idioma (pt-BR), un único hablante y un único estilo de habla (narración explicativa). No hace otros idiomas, otras voces ni emociones actuadas.
- Pausas extrañas ocasionales a mitad de frase, sobre todo alrededor de comas.
- Nombres propios raros y extranjerismos pueden pronunciarse mal, incluidos algunos de los nombres de cómic del conjunto de entrenamiento.
- No hay métricas objetivas de calidad (tipo MOS): solo pruebas de escucha y comprobación automática de transcripción, con variabilidad entre semillas; el autor recomienda generar varias tomas y quedarse con la mejor.
- Riesgo de alucinación auditiva y de prosodia errática: el consejo del autor es escribir el texto tal como se pronuncia, con números y años en palabras, y dividir el guion en frases de hasta unos 15 segundos.
- Debe usarse `language="Auto"`: pasar `"Portuguese"` añade una etiqueta de idioma que el modelo no vio en el ajuste fino.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución, siempre que se cumplan las condiciones de la licencia y la atribución al modelo base de Qwen (Alibaba Cloud).
- Consideración ética: el modelo reproduce la voz de una persona real. El autor pide explícitamente no emplearlo para suplantar a nadie, engañar a oyentes ni atribuir palabras a esa persona, y recomienda declarar que el audio es sintético cuando pueda confundirse con una grabación.
- En producción, conviene fijar la semilla para tomas reproducibles y prever una etapa de revisión humana o de ASR para detectar palabras mal pronunciadas antes de publicar.
- Los datos de cuantización y de requisitos de memoria para formatos reducidos no están documentados; el repositorio ocupa 12,2 GB pese a los 4,5 GB de pesos bf16, por los demás artefactos incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eperson/eperson-voice
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Carpeta `samples/` del repositorio (ejemplos de audio fuera del entrenamiento): https://huggingface.co/Eperson/eperson-voice/tree/main/samples
- Librería `qwen-tts` (instalación vía `pip install -U qwen-tts`)
- Modelo `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (Qwen, Alibaba Cloud): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
