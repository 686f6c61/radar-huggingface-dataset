# algerian-nlp/Hadra-TTS-kokoro

## Resumen

Hadra-TTS-kokoro es un modelo de síntesis de voz (text-to-speech) multi-locutor de 82 millones de parámetros, desarrollado por el colectivo algerian-nlp y publicado bajo el identificador `algerian-nlp/Hadra-TTS-kokoro`. Está adaptado desde `hexgrad/Kokoro-82M` (arquitectura StyleTTS2 con codificador PL-BERT de 12 capas y vocoder iSTFTNet) para dar soporte al dialecto argelino (darija, código `arq`) con capacidad de alternancia de código (code-switching) hacia el francés. La model card lo denomina también EL-HARRACHI-Lite.

El modelo incorpora tres voces o personas integradas en el propio repositorio (`kahwa`, `rawi` y `loubna`), con embeddings de estilo de dimensiones `[510, 1, 256]`, y genera audio WAV mono a 24 kHz con 80 canales mel. No requiere audio de referencia en el momento de la inferencia, lo que simplifica su despliegue en producción. El tamaño del repositorio es de 0,3 GB, lo que lo hace muy ligero frente a otros sistemas TTS neuronales.

Su relevancia actual radica en que cubre un hueco poco atendido: la síntesis de voz de calidad para darija argelina, una variante del árabe con escasa representación en los modelos TTS multilingües comerciales. La evaluación perceptiva formal (MOS, WER/CER por round-trip ASR y similitud de locutor) está declarada como no medida en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (StyleTTS2 + PL-BERT de 12 capas + vocoder iSTFTNet) |
| Parámetros totales | 82 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | `arq` (darija argelina), `ar` (árabe); alternancia de código con francés |
| Licencia | `algerian-nlp-community-model-1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Checkpoint PyTorch (`.pth`) y tensores de voz (`.pt`); `config.json` |
| Frecuencia de muestreo de salida | 24 kHz mono, 80 canales mel |
| Vocabulario fonético | Tabla de 178 posiciones IPA/puntuación en `config.json` |
| Locutores | 3 personas integradas: `kahwa` (id 0), `rawi` (id 1), `loubna` (id 2) |
| Modelo base | `hexgrad/Kokoro-82M` |
| Autor | Kamel Touati, Algerian NLP Collective |
| Descargas | 473 |
| Likes | 1 |
| Tamaño del repositorio | 0,3 GB |
| Fecha de creación | 2026-11-17 |
| Última actualización | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Kokoro-82M, que combina un modelo acústico StyleTTS2 con un codificador de lenguaje fonético PL-BERT de 12 capas y un vocoder neuronal iSTFTNet que produce la forma de onda final. El vocabulario de entrada es una tabla de 178 posiciones IPA y signos de puntuación definida en `config.json`, que mapea de forma nativa los fonemas `ɡ` (posición 92), `q` (posición 59), `v` (posición 64) y `p` (posición 58). La model card documenta además un parche de posiciones para las fricativas faríngeas: `ʕ` (ع) se mapea a la posición 7 y `ħ` (ح) a la posición 8. El pipeline de inferencia convierte texto en darija a IPA mediante una tabla de sustituciones árabe-IPA y un diccionario de préstamos franceses transcritos fonéticamente.

Los datos de entrenamiento provienen de tres colecciones de audio argelino del usuario `oddadmix`: `arabic-audio-collection-algerian-kahwa-postcast`, `arabic-audio-collection-algerian-loubna-stories` y `arabic-audio-collection-algerian-rawi`. La información disponible no detalla el número total de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Las tres personas vocales corresponden a perfiles diferenciados: `kahwa` (presentadora urbana energética, velocidad recomendada 1,08×, foco en la oclusiva velar sonora /ɡ/), `rawi` (narrador tradicional de la Casbah, velocidad 0,88×, foco en la oclusiva uvular /q/) y `loubna` (narradora femenina, velocidad 1,00×, equilibrio fonético panargelino).

## Capacidades

- Síntesis de voz multi-locutor con tres personas integradas y sin necesidad de audio de referencia.
- Generación de audio a 24 kHz en formato WAV mono con 80 canales mel.
- Soporte del dialecto argelino (darija, `arq`) y del árabe estándar (`ar`).
- Alternancia de código (code-switching) hacia el francés mediante un diccionario de préstamos transcritos a IPA (por ejemplo, `c'est bon`, `rendez-vous`, `le médecin`, `wifi`).
- Control de velocidad de habla por locutor (valores recomendados entre 0,88× y 1,08×).
- Conversión de texto a fonemas IPA mediante tablas de sustitución árabe-IPA configurables.
- Segmentación de texto por patrones de salto de línea para síntesis de pasajes largos.
- No dispone de soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración de historias en darija: la persona `loubna` (velocidad 1,00×) está diseñada para narración femenina articulada, y el modelo segmenta pasajes largos mediante `split_pattern`, lo que permite narrar capítulos completos sin audio de referencia.
- Podcasts y boletines informativos en argelino: la persona `kahwa` (velocidad 1,08×) simula una presentadora urbana de ritmo rápido, adecuada para generar resúmenes de noticias o aperturas de podcast con cadencia conversacional.
- Contenido educativo y cultural sobre Argelia: la persona `rawi` (velocidad 0,88×) reproduce un narrador tradicional con pausas medidas, útil para relatos históricos, cuentos populares o material divulgativo sobre la Casbah.
- Atención al cliente y avisos automatizados en darija: al ser un modelo de 82 millones de parámetros y 0,3 GB, puede desplegarse en infraestructura modesta para generar mensajes de voz pregrabados o respuestas dinámicas en dialecto argelino.
- Accesibilidad y lectura de textos para hablantes de darija: convierte texto escrito en árabe o darija a voz inteligible, con alternancia natural de préstamos franceses frecuentes en el habla cotidiana argelina.
- Doblaje y locución para vídeo corto en redes sociales: la generación rápida en 24 kHz y la posibilidad de elegir entre tres timbres permiten producir locuciones para piezas de vídeo vertical sin estudio de grabación.
- Prototipado de asistentes de voz regionales: el pipeline `KPipeline` + `KModel` de la librería `kokoro` facilita integrar el modelo en prototipos de asistentes conversacionales con salida de voz en darija.
- Investigación en TTS de bajos recursos: el checkpoint `kokoro_arabic.pth` y los tensores de voz permiten ajuste fino acústico e inspección de los vectores latentes de locutor para estudiar adaptación de dialectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks perceptivos o de inteligibilidad (MOS, WER/CER por round-trip ASR, similitud de locutor) en la información disponible. La model card indica explícitamente que estas métricas están sin medir y que no se ha evaluado ninguna partición de test contra `algerian-nlp/EL-HARRACHI` ni contra líneas base externas.

Sí se documentan diagnósticos acústicos automáticos sobre 75 generaciones (25 prompts, 5 niveles de estrés, tres personas):

| Métrica de señal | Línea base sin ajustar / colapsada | EL-HARRACHI-Lite |
|---|---:|---:|
| Energía de formantes de habla (< 2 kHz) | 5,4% – 8,5% | 93,5% |
| Suelo de ruido de alta frecuencia (> 4 kHz) | 77 (dato truncado en la información disponible) | 3,9% |
| Recorte (clipping) | No disponible | 0,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82 millones de parámetros en precisión de 32 bits el peso ronda los 0,33 GB, por lo que la huella en GPU es muy reducida (del orden de 1 GB o menos incluyendo activaciones y vocoder).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el código de ejemplo selecciona `cuda` si está disponible y `cpu` en caso contrario.
- Cabe en GPU de consumo: sí, en cualquier tarjeta consumer moderna (por ejemplo, series RTX 20/30/40, GTX 16xx) e incluso en CPU para generación por lotes pequeños.
- Opciones de despliegue: la librería `kokoro` (`KModel` + `KPipeline`) con `torch`, `huggingface_hub` y `soundfile`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hadra-TTS-kokoro (EL-HARRACHI-Lite) | 82 M | Texto fonético IPA (178 posiciones) | `arq`, `ar`, code-switching con francés | `algerian-nlp-community-model-1.0` | Hugging Face, 473 descargas |
| hexgrad/Kokoro-82M | 82 M | Texto fonético IPA | Multilingüe (árabe estándar entre otros) | No disponible en la información | Hugging Face (modelo base) |
| algerian-nlp/EL-HARRACHI | No disponible | No disponible | `arq` | No disponible | Hugging Face (referencia citada en la model card) |
| Otros TTS para darija | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base y a la variante `EL-HARRACHI` citada por el autor; no se dispone de datos de rendimiento ni de especificaciones completas de las alternativas.

## Limitaciones y advertencias

- La evaluación perceptiva formal (MOS, inteligibilidad por ASR round-trip, similitud de locutor) no se ha medido; el rendimiento real en producción es desconocido más allá de los diagnósticos acústicos automáticos.
- No se ha evaluado contra particiones de test retenidas ni contra líneas base externas.
- El modelo está especializado en darija argelina y árabe; su cobertura de otros dialectos árabes o de árabe estándar formal no está documentada.
- La alternancia de código con francés depende de un diccionario manual de préstamos transcritos a IPA; los préstamos no incluidos en ese diccionario pueden pronunciarse de forma incorrecta.
- El parche de posiciones para las fricativas faríngeas (`ʕ` → 7, `ħ` → 8) debe aplicarse manualmente en el vocabulario del modelo; omitirlo degrada la pronunciación de esos fonemas.
- La licencia `algerian-nlp-community-model-1.0` es una licencia comunitaria personalizada; deben revisarse sus términos antes de cualquier uso comercial, y se aplican además las condiciones del modelo base `hexgrad/Kokoro-82M`.
- Riesgo de alucinación acústica y artefactos en entradas fuera de dominio (texto no-darija, símbolos no mapeados en la tabla IPA) no cuantificado.
- Sesgos de locutor y de género no evaluados; las tres personas integradas cubren perfiles limitados (dos masculinos y uno femenino).
- El repositorio tiene un único "like" y 473 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/algerian-nlp/Hadra-TTS-kokoro
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Licencia comunitaria: https://huggingface.co/algerian-nlp/EL-HARRACHI-Lite/resolve/main/LICENSE-MODEL
- Variante EL-HARRACHI citada: https://huggingface.co/algerian-nlp/EL-HARRACHI-Lite
- Dataset kahwa podcast: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-kahwa-postcast
- Dataset loubna stories: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-loubna-stories
- Dataset rawi: https://huggingface.co/datasets/oddadmix/arabic-audio-collection-algerian-rawi
