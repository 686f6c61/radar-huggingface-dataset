# deryana/nekopara-gpt-sovits

## Resumen

`deryana/nekopara-gpt-sovits` es un repositorio de modelos de clonación de voz basados en GPT-SoVITS v2, ajustados de forma individual para los ocho personajes principales de la franquicia NEKOPARA (Fraise, Chocola, Vanilla, Azuki, Maple, Coconut, Cinnamon y Shigure). Lo publica el usuario `deryana` y se apoya en el dataset propio `deryana/nekopara-jp-en-speech`, filtrado para excluir clips marcados como adultos (`is_adult == False`) y con un umbral de similitud de 0,80 (salvo Fraise, con coincidencias 1:1 de `vol4/after`).

El conjunto de entrenamiento limpio suma 8.703 clips, equivalentes a 661,76 minutos (unas 11,03 horas) de audio. Cada personaje dispone de dos pesos: un modelo SoVITS (`s2_train`) para la síntesis de voz y un modelo GPT Text2Semantic (`s1_train`) para la predicción de tokens semánticos, entrenados en Google Colab con una Tesla T4 de 15 GB de VRAM y `batch_size=4`. El repositorio ocupa 2,7 GB.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de fine-tuning de TTS con clonación de voz zero-shot sobre un corpus multilingüe japonés-inglés, con ajustes de inferencia verificados mediante CER (Faster-Whisper) y similitud de hablante (Resemblyzer). No es un modelo de propósito general, sino un artefacto de investigación personal y no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2: SoVITS (`s2_train`) para síntesis de voz + GPT Text2Semantic (`s1_train`) para predicción de tokens semánticos |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; la model card recomienda inferencia en FP32 (`is_half = False`) para evitar zumbido y siseo del vocoder en FP16 |
| Idiomas soportados | `ja`, `en` (etiquetados). GPT-SoVITS soporta nativamente `zh`, `ja`, `en`, `ko` y `yue`; los ejemplos en indonesio usan katakana japonés como solución experimental |
| Licencia | no disponible como licencia formal; la model card declara uso personal, educativo y de investigación no comercial únicamente |
| Formato de pesos | `.pth` (SoVITS) y `.ckpt` (GPT), más clips de referencia `ref.wav` en `refs/` |
| Tamaño del repositorio | 2,7 GB |
| Personajes incluidos | 8 (Fraise, Chocola, Vanilla, Azuki, Maple, Coconut, Cinnamon, Shigure) |
| Datos de entrenamiento | 8.703 clips, 661,76 minutos (11,03 horas) |
| Hardware de entrenamiento | Google Colab, Tesla T4 (15 GB VRAM), `batch_size=4` |

## Arquitectura y entrenamiento

GPT-SoVITS v2 combina dos componentes entrenados por separado. El módulo SoVITS (`s2_train`) actúa como decodificador acústico y vocoder, mientras que el módulo GPT (`s1_train`) modela la secuencia de tokens semánticos a partir del texto y del audio de referencia, lo que permite la clonación de voz con pocos segundos de muestra. Cada personaje tiene sus propios pesos: por ejemplo, Fraise usa `nekopara_fraise_e8_s1544.pth` (11,2 minutos de entrenamiento) y `nekopara_fraise-e12.ckpt` (8,1 minutos); Shigure, con 1.880 clips y 156,43 minutos, emplea `nekopara_shigure_e8_s3776.pth` (56,5 minutos) y `nekopara_shigure-e12.ckpt` (15,9 minutos).

El corpus se filtró para excluir contenido adulto y se limitó a coincidencias con similitud igual o superior a 0,80, salvo Fraise, que usa coincidencias directas 1:1 de `vol4/after` con similitud 1,0. El ajuste se realizó sobre la base preentrenada de GPT-SoVITS v2, sin información disponible sobre el número total de tokens de texto vistos ni sobre el uso de RLHF o DPO. Como innovaciones prácticas destacan el ajuste fino por personaje con pesos independientes, el uso de clips de referencia neutros optimizados (`ref.wav` de 3,5 a 6,0 s, RMS aproximado de 0,13 a 0,16) y la auditoría automatizada de calidad mediante CER y similitud de hablante. Con esa auditoría, Fraise pasó de CER 0,024 a 0,000 y similitud 0,882; Maple de CER 0,260 a 0,100 y similitud 0,878; Chocola de CER 0,234 a 0,194 y similitud 0,907; y Coconut de similitud 0,890 a 0,896.

## Capacidades

- Síntesis de voz (TTS) con clonación de voz por personaje a partir de un clip de referencia de 3,5 a 6,0 segundos.
- Generación de habla en japonés e inglés para los ocho personajes entrenados.
- Preservación de rasgos prosódicos propios de cada personaje (cadencia, tono, energía), con diferencias notables entre ellos según la model card.
- Soporte nativo de GPT-SoVITS para chino, japonés, inglés, coreano y cantonés; el repositorio solo aporta pesos ajustados para japonés e inglés.
- Experimentos con fonética en katakana japonesa para aproximar indonesio, documentados en la model card.
- Control de parámetros de inferencia: `speed_factor`, `top_k`, `top_p`, `temperature`, `repetition_penalty` y método de troceado de texto.
- No es un modelo de lenguaje: no realiza generación de texto, razonamiento, código, matemáticas, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Doblaje amateur de escenas de NEKOPARA: se puede generar voz para diálogos nuevos en japonés o inglés usando el clip de referencia verificado de cada personaje, con `speed_factor = 1.0` y salida remuestreada a 44.100 Hz PCM_16 para reproductores de escritorio.
- Investigación en clonación de voz con pocos datos: el repositorio documenta un flujo completo de fine-tuning en T4 con filtrado por similitud, auditoría CER y similitud de hablante, útil como referencia metodológica para experimentos con corpus pequeños y multilingües.
- Evaluación de técnicas de ajuste de prosodia: los personajes marcados para revisión futura (Fraise, Chocola, Maple, Coconut) permiten comparar el efecto de `e4` frente a `e8`, la selección de clip de referencia y el ajuste de tono sobre la calidad percibida.
- Generación de avisos o locuciones en aplicaciones personales no comerciales: con 11 horas de audio distribuido entre ocho voces, se pueden producir mensajes cortos en japonés o inglés para proyectos de aficionado, siempre que no haya monetización.
- Estudio de artefactos de vocoder y cuantización: la recomendación explícita de inferencia en FP32 frente a FP16 permite reproducir el efecto del zumbido y siseo del vocoder y medir su impacto en CER.
- Análisis de robustez multilingüe: los ejemplos en japonés, inglés y el experimento en indonesio con katakana sirven para estudiar la degradación de la pronunciación cuando el idioma objetivo no está en los datos de entrenamiento.
- Prototipado de interfaces de voz para personajes virtuales en entornos de investigación: integración de los pesos `.pth` y `.ckpt` en un pipeline local de GPT-SoVITS para pruebas de interacción conversacional con voz sintetizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM. La model card sí reporta métricas internas de calidad de síntesis obtenidas con Faster-Whisper (CER) y Resemblyzer (similitud de hablante) tras el ajuste de clips de referencia:

| Personaje | CER antes | CER después | Similitud de hablante |
|---|---|---|---|
| Fraise | 0,024 | 0,000 | 0,882 |
| Maple | 0,260 | 0,100 | 0,878 |
| Chocola | 0,234 | 0,194 | 0,907 |
| Coconut | no disponible | no disponible | 0,890 -> 0,896 |

No hay datos de CER ni de similitud para Vanilla, Azuki, Cinnamon y Shigure en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una Tesla T4 de 15 GB con `batch_size=4`, y la inferencia en FP32 requiere más memoria que en FP16.
- GPU recomendadas: no disponible; el autor solo documenta la Tesla T4 de Google Colab como entorno de entrenamiento.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; GPT-SoVITS se ejecuta habitualmente en GPU de consumo, pero el repositorio no aporta mediciones.
- Opciones de despliegue: el repositorio está orientado a GPT-SoVITS v2 (`s2_train` y `s1_train`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Almacenamiento: 2,7 GB para el repositorio completo.
- Configuración de inferencia recomendada: `is_half = False` (FP32), `text_split_method = "cut0"`, `speed_factor = 1.0`, `top_k = 8–10`, `top_p = 1.0`, `temperature = 0.72–0.78`, `repetition_penalty = 1.35`, salida remuestreada a 44.100 Hz PCM_16.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `deryana/nekopara-gpt-sovits` | GPT-SoVITS v2, 8 voces ajustadas | ja, en (nativo zh/ja/en/ko/yue) | Uso personal y no comercial (sin licencia formal) | Hugging Face, repo de 2,7 GB | Fine-tuning sobre corpus de 11,03 h, filtrado sin contenido adulto |
| GPT-SoVITS v2 base | GPT-SoVITS v2 sin ajuste | zh, ja, en, ko, yue | Según el proyecto original (no verificada aquí) | Repositorio público de GPT-SoVITS | Clonación zero-shot genérica, sin voces de personajes |
| XTTS-v2 (Coqui) | TTS con clonación zero-shot | Multilingüe (16 idiomas) | Coqui Public Model License (no comercial) | Hugging Face | Alternativa multilingüe con clonación de voz; no dispone de voces ajustadas de NEKOPARA |
| Bark (Suno) | TTS generativo | Multilingüe | MIT | Hugging Face | Genera voz y otros sonidos; sin ajuste específico por personaje en este repositorio |

La comparación cuantitativa de parámetros, contexto y rendimiento no está disponible, ya que ninguno de los modelos alternativos publica métricas directamente comparables con las CER y de similitud de hablante reportadas aquí.

## Limitaciones y advertencias

- Licencia: no hay licencia formal declarada; la model card restringe el uso a fines personales, educativos y de investigación no comercial, y prohíbe vender, redistribuir comercialmente o monetizar las salidas.
- Derechos de autor: los personajes, voces, guiones y marcas de NEKOPARA pertenecen a sus titulares; el uso de las voces sintetizadas puede infringir derechos aunque el uso sea personal.
- Sesgos y calidad desigual: cuatro personajes (Vanilla, Azuki, Cinnamon y Shigure) se consideran listos para uso directo, mientras que Fraise, Chocola, Maple y Coconut están marcados para ajuste futuro de clip de referencia, prosodia o pasos de checkpoint.
- Riesgo de artefactos de audio: la inferencia en FP16 produce zumbido y siseo del vocoder; se recomienda FP32. El método `cut5` introduce pausas antinaturales en diálogos con `……` o `！`, y cambiar `speed_factor` desactiva el procesado por buckets y genera artefactos de estiramiento temporal.
- Limitaciones de idioma: los pesos están ajustados solo para japonés e inglés; el indonesio se aproxima con katakana japonés de forma experimental y sin garantías de inteligibilidad.
- Casos límite: Shigure presenta un problema menor con kanji en frases japonesas muy largas.
- Riesgo de alucinación en el sentido de TTS: no aplica como en un LLM, pero la síntesis puede producir pronunciaciones incorrectas o prosodia inadecuada en texto fuera de dominio; las métricas CER reportadas solo cubren los clips de referencia auditados.
- Restricciones de producción: el repositorio no incluye pipeline, licencia comercial, ni datos de latencia o throughput, por lo que no es apto para despliegues en producción sin una evaluación adicional.
- Contenido: el entrenamiento excluyó clips marcados como adultos, pero no se documenta un filtro de contenido en las salidas generadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/deryana/nekopara-gpt-sovits
- Dataset de entrenamiento: https://huggingface.co/datasets/deryana/nekopara-jp-en-speech
- Muestras de audio de Fraise: https://huggingface.co/deryana/nekopara-gpt-sovits/resolve/main/gpt-sovits/fraise/samples/01_ja_short.wav (y archivos `02_ja_long.wav`, `03_ja_intonation.wav`, `04_en_short.wav`, `05_en_long.w` en la misma carpeta `samples/`)
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
