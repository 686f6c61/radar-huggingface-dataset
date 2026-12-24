# mgrev/Kirinki-Global

## Resumen

Kirinki-Global es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por mgrev (con origen en FeanorLabs) como un ajuste fino con cuantización consciente (QAT) del modelo base CohereLabs/cohere-transcribe-2.0-nano. Cuenta con 442,5 millones de parámetros y está diseñado específicamente para su despliegue en dispositivos Apple (macOS e iOS), incluyendo extensiones de teclado y Apple Neural Engine. Resuelve el problema de la transcripción multilingüe en local con un tamaño reducido: el bundle Core ML comprimido ocupa 135,11 MB frente a los 886,56 MB del safetensors original, una compresión de 6,56 veces.

El modelo cubre 12 idiomas (inglés, español, francés, alemán, italiano, portugués, polaco, chino, japonés, coreano, árabe y vietnamita) con identificación automática de idioma o prompting explícito. Su rasgo técnico más distintivo es el control nativo de disfluencias mediante tokens de prompt verbatim y clean, que permiten conservar o eliminar muletillas en una sola pasada sin modelos de post-edición adicionales. Está pensado para aplicaciones de dictado, subtitulado y transcripción en tiempo real en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de codificador-decodificador de ASR (derivado de Cohere Transcribe 2.0 Nano), con cuantización consciente QAT (paletizado Lloyd-Max 2/3/4 bits) |
| Parametros totales | 442.536.960 (safetensors sin buffers; 442.929.624 no-buffer sin atar; 459.314.200 contando la LM head atada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | lut2, lut3, lut4 (paletizado de 2/3/4 bits con agrupamiento por canal pgc16); deduplicación de embeddings atados KEBD v1 en instalación |
| Idiomas soportados | en, es, fr, de, it, pt, pl, zh, ja, ko, ar, vi (core12) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1.0 GB); bundle Apple Core ML de 135,11 MB comprimido (DEFLATE-1) |

## Arquitectura y entrenamiento

Kirinki-Global parte del modelo CohereLabs/cohere-transcribe-2.0-nano y aplica un ajuste fino con cuantización consciente (QAT) sobre 3.800,82 horas de audio distribuidas en 906 shards con diversidad de hablantes. La compresión combina un paletizado Lloyd-Max guiado por sensibilidad estructural en 2, 3 y 4 bits (esquema Ch2: A-R2-embed3 + ffn_only_2.65MB), una deduplicación de embeddings atados en tiempo de instalación (KEBD v1) y la eliminación de las TimingHeads no utilizadas. El resultado reduce el safetensors de 886,56 MB a un bundle Core ML de 135,108 MB (DEFLATE-1) o 134,757 MB (DEFLATE-6), es decir 141,78 MB sin comprimir.

El modelo incorpora dos modos de control de disfluencias mediante prompts de un solo token: verbatim (conserva las muletillas) y clean (las elimina). Para el ajuste se emplean conjuntos como google/fleurs, hf-audio/open-asr-leaderboard, amaai-lab/DisfluencySpeech y openslr/librispeech_asr. La inferencia en Apple Silicon aprovecha el Neural Engine, con enrutado automático mediante MLComputePlan. No se han detallado en la información disponible los datos exactos de entrenamiento respecto a RLHF/DPO ni la composición completa del dataset.

## Capacidades

- Reconocimiento automático del habla multilingüe en 12 idiomas con un único modelo.
- Identificación automática de idioma en una sola pasada (language=None → token unklang) y prompting explícito de idioma (token en, token zh, etc.).
- Control nativo de disfluencias: modo verbatim (conserva muletillas, F1 de muletillas de 0,945) y modo clean (elimina el 93,3 % de muletillas en una pasada).
- Ejecución en Apple Neural Engine y Apple Silicon (macOS e iOS), incluida extensión de teclado.
- Capacidades específicas: eliminación de disfluencias, cuantización QAT, despliegue Core ML, subtitulado/transcripción en tiempo real.
- Compatibilidad con endpoints (tag endpoints_compatible) y biblioteca transformers.
- Soporte de decodificación con tokens de control tipo timing/timestamp mediante los mecanismos heredados del modelo base.

## Casos de uso

- Dictado y teclado por voz en iOS: el modelo cabe en el presupuesto de memoria de una extensión de teclado (56,28 MiB de phys_footprint y latencia P50 de 113,5 ms), lo que permite transcripción en tiempo real en el propio dispositivo sin salida a la nube.
- Transcripción en app de notas de macOS: con un bundle Core ML de 135 MB y enrutado al Neural Engine, se ejecuta a 128,1x RTFx en Mac M3 Pro, adecuado para procesar grabaciones largas de reuniones localmente.
- Subtitulado de vídeo multilingüe: la identificación automática de idioma y los 12 idiomas cubiertos permiten generar subtítulos sin configurar el idioma por pista.
- Limpieza de transcripciones de entrevistas: el modo clean elimina el 93,3 % de las muletillas en una sola pasada con 9,10 % de WER, lo que evita un modelo de post-edición separado.
- Transcripción literal para análisis forense o de calidad de voz: el modo verbatim preserva las muletillas con F1 de 0,945, útil cuando el contenido exacto del habla es relevante.
- Asistentes de voz y accesibilidad en dispositivos antiguos: el enrutado automático mediante MLComputePlan permite ejecutar en iPhone 11 Pro (A13 Bionic, 4 GB de RAM) entre 14,82x y 16,90x RTFx dentro de 77,14 MiB de phys_footprint.
- Pipelines de datos de investigación: la licencia Apache-2.0 facilita el uso en entornos de investigación y producción sin restricciones comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| FLEURS test core12 (auto_lid) | Macro Error Rate (WER/CER), 8.897 clips | 6,12 |
| FLEURS test core12 (explicit_lang) | Macro Error Rate (WER/CER), 8.897 clips | 6,09 |
| Open ASR v1.18.0 (7-set avg) | Macro WER verbatim, 69.884 clips | 6,27 |
| LibriSpeech clean | Test-Clean WER, 2.620 clips | 1,96 |
| LibriSpeech other | Test-Other WER, 2.939 clips | 4,03 |
| DisfluencySpeech test (verbatim) | WER vs transcript_a, 250 clips | 2,82 (Filler F1 0,945) |
| DisfluencySpeech test (clean) | WER vs transcript_c, 250 clips | 9,10 (93,3 % de eliminación de muletillas) |

Métricas de hardware declaradas por el autor:

| Plataforma | Métrica |
|---|---|
| Mac M3 Pro (ANE) | 128,1x RTFx; 53,44 MiB phys_footprint + 213,81 MiB neural_nofootprint |
| iPhone 15 Pro (A17 Pro) | 92,66x–103,85x RTFx; 312,06 MiB phys_footprint |
| Extensión de teclado iOS (5 s, cpuOnly) | 34,27x P50 RTFx; 113,5 ms P50; 56,28 MiB pico |
| iPhone 11 Pro (A13 Bionic, 4 GB) | 14,82x–16,90x RTFx; 77,14 MiB pico |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en benchmark, solo frente a la referencia FP16/8-bit del modelo base en tamaño.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle Core ML comprimido ocupa 135,11 MB y, en inferencia, el phys_footprint va de 53,44 MiB (M3 Pro ANE) a 312,06 MiB (iPhone 15 Pro en app principal); en extensión de teclado el pico es 56,28 MiB.
- GPU/plataformas recomendadas: Apple Silicon (M3 Pro con Neural Engine) y dispositivos iOS con Neural Engine (iPhone 15 Pro, A17 Pro); también funcional en iPhone 11 Pro (A13 Bionic).
- Cabe en hardware de consumo: sí, en hardware Apple de gama alta y dispositivos móviles; es el objetivo principal del modelo.
- Opciones de despliegue: Core ML (formatos lut2/lut3/lut4), execution en Apple Neural Engine mediante MLComputePlan; compatible también con transformers y endpoints Hugging Face (tag endpoints_compatible).
- Latencia/throughput: 128,1x RTFx en Mac M3 Pro; 92,66x–103,85x RTFx en iPhone 15 Pro; 34,27x P50 con 113,5 ms de latencia P50 en extensión de teclado; 14,82x–16,90x RTFx en iPhone 11 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirinki-Global | 442,5 M | no disponible | FLEURS core12 WER 6,09; LibriSpeech clean 1,96 | Apache-2.0 | HF (mgrev/Kirinki-Global), Core ML |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | 459,3 M (incl. LM head atada) | no disponible | Referencia FP16/8-bit del autor; no se detalla benchmark comparativo | no disponible en la informacion | HF |
| Otros ASR multilingues (p. ej. Whisper large-v3, SeamlessM4T) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa frente a alternativas no está disponible en la información proporcionada más allá de la referencia al modelo base; se recomienda consultar el Open ASR Leaderboard para situar el resultado de 6,27 % de WER en el promedio de 7 conjuntos.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor con el campo verified=false; no hay verificación independiente.
- Solo se cubren 12 idiomas (core12); idiomas fuera de esa lista no están soportados.
- Alto riesgo de alucinación y de errores en audio ruidoso o con solapamiento de hablantes, como en cualquier modelo ASR; el WER en condiciones difíciles no se reporta de forma específica.
- El modo clean puede eliminar contenido relevante además de muletillas, con un WER de 9,10 frente a transcrito literal; conviene validar en el dominio de uso.
- La cuantización de 2/3/4 bits (lut2/lut3/lut4) puede degradar la precisión frente al modelo base FP16 en acentos o idiomas poco representados.
- No se detalla en la información disponible la longitud máxima de audio ni el manejo de segmentos largos.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo deriva de un modelo base cuya licencia y términos de entrenamiento deben verificarse por separado.
- Despliegue orientado a Apple Core ML; no es un modelo pensado para GPUs CUDA ni para entornos web de servidor sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/mgrev/Kirinki-Global
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- FLEURS: https://huggingface.co/datasets/google/fleurs
- DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
