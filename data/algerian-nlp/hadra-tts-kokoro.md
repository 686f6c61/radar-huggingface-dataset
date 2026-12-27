# algerian-nlp/Hadra-TTS-kokoro

## Resumen
Hadra-TTS-kokoro (publicado también como EL-HARRACHI-Lite) es un modelo ligero de síntesis de voz neuronal multi-locutor de 82 millones de parámetros desarrollado por el Algerian NLP Collective (Kamel Touati). Está adaptado a partir de `hexgrad/Kokoro-82M`, cuya arquitectura combina StyleTTS2, un modelo de lenguaje fonético PL-BERT de 12 capas y un vocoder iSTFTNet, y está especializado en darija argelina (`arq`) con soporte de alternancia de código en francés. El problema que aborda es la ausencia de voces TTS de calidad para una variedad dialectal árabe con muy pocos recursos, un caso frecuente en el norte de África.

El modelo incluye tres personas vocales preinstaladas (`kahwa`, `rawi` y `loubna`) que producen audio mono a 24 kHz sin necesidad de audio de referencia en inferencia, lo que simplifica su despliegue en aplicaciones conversacionales. Su relevancia actual radica en que ocupa un hueco poco cubierto: TTS dialectal árabe con tamaño reducido (repositorio de aproximadamente 0,3 GB) ejecutable en hardware modesto.

Conviene señalar que la model card indica explícitamente que no existen evaluaciones perceptivas formales (MOS, inteligibilidad por ASR ni similitud de locutor) y que las únicas métricas disponibles son diagnósticos acústicos automáticos sobre 75 generaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (StyleTTS2 + PL-BERT de 12 capas + vocoder iSTFTNet) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de síntesis de voz; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arq (darija argelina), ar; alternancia de código en francés |
| Licencia | algerian-nlp-community-model-1.0 ("other"), con términos upstream aplicables |
| Formato de pesos | PyTorch `.pth` (`kokoro_arabic.pth`) y vectores de estilo `voices/*.pt`; `config.json` |

Otros datos de la ficha estática: pipeline `text-to-speech`, tamaño del repositorio 0,3 GB, 534 descargas, 1 me gusta, creado el 17 de noviembre de 2026 y actualizado el 26 de diciembre de 2026.

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Kokoro-82M: un sintetizador StyleTTS2 con un codificador de texto basado en PL-BERT de 12 capas que convierte fonemas IPA en representaciones, seguido de un decodificador acústico y un vocoder iSTFTNet que genera audio mono a 24 kHz con 80 canales mel. La tabla de vocabulario tiene 178 posiciones IPA/puntuación definidas en `config.json`; la model card documenta un parche para los símbolos faríngeos (`ʕ` en el índice 7 y `ħ` en el índice 8) y la presencia nativa de `ɡ`, `q`, `v` y `p`.

El checkpoint `kokoro_arabic.pth` se ha adaptado sobre el modelo base `hexgrad/Kokoro-82M` para darija argelina. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si se emplearon técnicas de optimización por preferencias como RLHF o DPO. Las tres personas vocales se almacenan como tensores de estilo con forma `[510, 1, 256]` en `voices/kahwa.pt`, `voices/rawi.pt` y `voices/loubna.pt`, y cada una se asocia a una velocidad recomendada: 1,08× para `kahwa`, 0,88× para `rawi` y 1,00× para `loubna`.

## Capacidades
- Síntesis de voz multi-locutor en darija argelina con tres personas integradas (`kahwa`, `rawi`, `loubna`) y perfiles fonológicos diferenciados (oclusiva velar sonora /ɡ/, oclusiva uvular /q/ y equilibrio fonético panargelino, respectivamente).
- Soporte de alternancia de código con francés mediante un diccionario de préstamos transcritos a IPA incluido en la model card (por ejemplo, `c'est bon`, `rendez-vous`, `permis`, `bureau`, `wifi`).
- Generación de audio a 24 kHz en mono en formato WAV mediante la librería `kokoro` (`KPipeline` y `KModel`).
- Conversión documentada de grafemas árabes argelinos (گ, ڤ, پ, ع, ح, خ, ش, ج) a símbolos IPA.
- Segmentación de texto por saltos de línea mediante `split_pattern` para frases largas.
- Control de velocidad de habla por locutor.
- No dispone de visión, audio de entrada, tool calling ni razonamiento multi-paso; su única modalidad es texto a voz.

## Casos de uso
- Atención al cliente telefónica en darija: integración en centralitas o IVR con respuestas pregrabadas dinámicamente generadas en dialecto, uso adecuado porque el modelo no requiere audio de referencia y puede producir múltiples voces desde un único checkpoint.
- Locución de noticias y boletines locales: la persona `rawi` (0,88×) ofrece una cadencia pausada apta para narrativa informativa; `kahwa` (1,08×) encaja en formatos tipo pódcast urbano.
- Audiolibros y narración de cuentos en árabe argelino: `loubna` aporta una voz femenina articulada con velocidad neutra (1,00×) para capítulos largos.
- Accesibilidad y lectores de pantalla para dispositivos en hogares argelinos: el tamaño de 82 millones de parámetros permite ejecutar la inferencia en CPU, lo que facilita la integración en aplicaciones de escritorio o móviles con recursos limitados.
- Generación de avisos institucionales con préstamos franceses: el diccionario de alternancia de código cubre términos administrativos frecuentes (`bureau`, `permis`, `rendez-vous`), útil en mensajes de servicios públicos.
- Demostraciones y prototipos de asistentes conversacionales dialectales: al cargarse con `KPipeline` y librerías estándar (`kokoro`, `torch`, `soundfile`), se puede montar una demo en minutos sin GPU dedicada.
- Datos sintéticos para entrenamiento de ASR en darija: las tres personas permiten ampliar la diversidad de locutores en corpus de voz, aunque la ausencia de métricas de inteligibilidad obliga a validar con un ASR de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks formales (MOS, WER/CER por ASR round-trip ni similitud de locutor) en la información disponible. La model card indica explícitamente que esas evaluaciones están sin medir y que no existe una partición de test reservada comparada con `algerian-nlp/EL-HARRACHI` ni con líneas base externas.

Los únicos datos cuantitativos disponibles son diagnósticos acústicos automáticos sobre 75 generaciones (25 prompts × 3 personas):

| Metrica de señal | Linea base colapsada | EL-HARRACHI-Lite |
|---|---:|---:|
| Energia en formantes de voz (< 2 kHz) | 5,4 % – 8,5 % | 93,5 % |
| Ruido de alta frecuencia (> 4 kHz) | 77,9 % – 85,1 % | 3,9 % |
| Centroide espectral | 6.700 – 7.800 Hz | 576 – 996 Hz |
| Contorno de tono (F0) | ~6,88 Hz (plano) | 100 – 250 Hz |

La model card menciona además un 0,0 % de clipping en las comprobaciones automáticas.

## Requisitos de hardware
- VRAM estimada: no se publica cifra oficial; con 82 millones de parámetros en precisión de 32 bits los pesos ocupan aproximadamente 0,33 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más de VRAM y también en CPU.
- GPUs recomendadas: cualquier GPU NVIDIA moderna (RTX 3060, RTX 4090, A100, H100) acelera notablemente la síntesis; no necesita GPU de centro de datos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual e incluso en CPU, dado el diseño de Kokoro.
- Opciones de despliegue: librería `kokoro` (`KModel` y `KPipeline`) con PyTorch; descarga de pesos mediante `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplica a un modelo TTS con vocoder).
- Latencia y throughput: no disponibles. La model card no proporciona tiempos por segundo de audio ni mediciones de RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hadra-TTS-kokoro (EL-HARRACHI-Lite) | 82 M | TTS 24 kHz, 3 locutores, darija | Sin MOS ni WER; solo diagnósticos acústicos | algerian-nlp-community-model-1.0 | Hugging Face, 534 descargas |
| `hexgrad/Kokoro-82M` (modelo base) | 82 M | TTS multilingüe con múltiples voces | Evaluaciones del upstream (no detalladas aquí) | no disponible en la información | Hugging Face |
| `algerian-nlp/EL-HARRACHI` | no disponible | TTS en darija | No evaluado frente a este modelo en la información | no disponible | Hugging Face (referenciado en la model card) |
| Otros TTS en árabe estándar | no disponible | TTS | no disponible | no disponible | no disponible |

La comparación se limita a lo documentado: el modelo base Kokoro-82M comparte arquitectura y tamaño, mientras que la variante EL-HARRACHI (sin sufijo Lite) aparece citada como línea base y destino de evaluación compartida en el repositorio del autor.

## Limitaciones y advertencias
- Ausencia de evaluación perceptiva: no hay MOS, pruebas de escucha, WER/CER por ASR ni similitud de locutor; los únicos indicadores son métricas acústicas automáticas, insuficientes para garantizar calidad en producción.
- Riesgo de alucinación fonética o articulatoria: al tratarse de un TTS, pueden aparecer pronunciaciones incorrectas en palabras fuera del diccionario de préstamos franceses o en grafías no cubiertas por el mapeo IPA.
- Cobertura limitada de la alternancia de código: el diccionario francés es finito y explícito; términos no listados se pronunciarán según las reglas de conversión aplicadas por el usuario.
- Sesgos dialectales: el modelo está orientado a darija argelina panargelina; no cubre marroquí, tunecino ni árabe estándar fuera de la tabla fonética heredada de Kokoro.
- Licencia restrictiva: `algerian-nlp-community-model-1.0`, fuera de las licencias estándar (Apache, MIT); es imprescindible revisar el archivo LICENSE-MODEL antes de uso comercial o redistribución, y se aplican además los términos upstream de Kokoro.
- Vocabulario fonético con parches manuales: la model card documenta un ajuste manual de los índices de `ʕ` y `ħ`, lo que añade un paso frágil en el pipeline si se actualiza `config.json`.
- No apto para clonación de voz: las tres personas son embeddings fijos y no se documenta soporte de referencia de audio para clonar voces nuevas.
- Sin datos de latencia ni throughput: no se puede planificar dimensionado de infraestructura a partir de la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/Hadra-TTS-kokoro
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo relacionado (EL-HARRACHI): https://huggingface.co/algerian-nlp/EL-HARRACHI-Lite
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-HARRACHI-Lite/resolve/main/LICENSE-MODEL
- Librería de inferencia mencionada: paquete PyPI `kokoro` (sin URL directa en la información disponible)
- Repositorio del colectivo: no disponible en la información proporcionada
