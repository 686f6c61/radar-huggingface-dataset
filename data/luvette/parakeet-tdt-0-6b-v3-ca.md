# luvette/parakeet-tdt-0.6b-v3-ca

## Resumen

parakeet-tdt-0.6b-v3-ca es una especialización en inglés canadiense del modelo de reconocimiento automático del habla nvidia/parakeet-tdt-0.6b-v3, publicada por el usuario luvette. Se trata de un ajuste fino con LoRA sobre la red de predicción y la cabeza conjunta del modelo base, fusionado posteriormente en los pesos, que mantiene intacta la arquitectura ParakeetForTDT y el recuento de parámetros (627.057.286). El objetivo no es mejorar la precisión de transcripción, sino forzar la salida hacia la ortografía y terminología canadienses (colour, centre, behaviour, program en lugar de programme).

El modelo resulta relevante para equipos que generan transcripciones destinadas a publicación en Canadá y necesitan coherencia ortográfica sin postprocesado adicional. El precio de esa coherencia es un aumento pequeño pero estadísticamente significativo del WER: del 6,68 % al 7,14 % en el conjunto de test sellado (18 hablantes, 2.026 clips), una regresión de +0,46 puntos porcentuales que persiste incluso normalizando la ortografía, lo que descarta que sea un artefacto de colour/color.

Con 627 millones de parámetros, ventana de contexto propia de un modelo CTC/TDT de ASR y un footprint idéntico al original, cualquier despliegue que ejecute el modelo base puede ejecutar esta variante sin cambios de infraestructura. La licencia es CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ParakeetForTDT (Token-and-Duration Transducer), estructuralmente idéntica al modelo base |
| Parámetros totales | 627.057.286 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada (pesos en safetensors, ejecutable en float32) |
| Idiomas soportados | inglés (en), con especialización en inglés canadiense (en-CA) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (librería transformers) |
| Vocabulario | 8192 tokens + blank |
| Duraciones del cabezal TDT | [0, 1, 2, 3, 4] |
| Tamaño del repositorio | 2,5 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura ParakeetForTDT del original: un transductor token-and-duration que predice simultáneamente tokens y duraciones discretas, con vocabulario de 8192 tokens más blank y un conjunto de duraciones [0, 1, 2, 3, 4]. La adaptación se realizó mediante LoRA aplicado a la red de predicción y a la cabeza conjunta, posteriormente fusionado en los pesos finales, de modo que el tokenizador, el vocabulario y el cabezal de duración permanecen sin cambios y el footprint es idéntico al del modelo base.

El entrenamiento empleó 33.075 clips con acento canadiense procedentes de 345 hablantes de Mozilla Common Voice 17 (licencia CC0-1.0), con transcripciones convertidas a ortografía canadiense mediante un diccionario congelado y versionado (ca-en-spelling-1.0.0, 109 entradas). Se usó texto del Canadian Hansard únicamente como fuente léxica. Se experimentó con voz sintética de Kokoro-82M, pero no se incluyó en el modelo final. Los splits están disjuntos por hablante por construcción: 345 hablantes de entrenamiento, 103 de desarrollo y 18 de test sellado, con cero solapamiento verificado sobre identificadores de hablante y rutas de clip.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto transcrito.
- Preferencia por ortografía canadiense: colour, centre, behaviour, neighbourhood, flavour.
- Delimitación frente al inglés británico: program (no programme), tire (no tyre), aluminum (no aluminium).
- Distinción morfológica nombre/verbo: a good practice frente a to practise; a licence frente a to license.
- Preservación de puntuación y mayúsculas (100 % en condiciones limpias y 15 dB de SNR).
- Procesamiento de audio de formato largo (evaluado con enunciados de ~28,4 s).
- Robustez comparable al modelo base en condiciones de ruido (SNR 15 dB y 5 dB).
- No soporta francés de Quebec, lenguas indígenas ni code-switching.

## Casos de uso

- Subtitulado y transcripción para medios canadienses: el modelo genera texto con ortografía canadiense de forma nativa, lo que evita una pasada de normalización posterior en flujos de publicación editorial en Canadá.
- Dictado y accesibilidad en entornos corporativos canadienses: mantiene puntuación y mayúsculas al 100 % en condiciones limpias, requisito habitual en herramientas de accesibilidad y actas de reuniones.
- Generación de actas de organismos públicos: la terminología y grafía canadienses reducen el trabajo de corrección en documentos oficiales, aunque conviene revisar el ~18 % de oportunidades que aún salen en forma no aceptable.
- Transcripción de llamadas de atención al cliente: con RTF de ~0,005 en condiciones limpias y degradación controlada a 15 dB, es viable para procesar grandes volúmenes de audio en lote.
- Preetiquetado de corpus para entrenamiento de ASR: sirve como generador de transcripciones iniciales con grafía canadiense que luego se corrigen manualmente.
- Investigación sociolingüística: permite comparar sistemáticamente la preferencia ortográfica del modelo frente al base (81,7 % frente a 62,4 % en formas aceptables) en estudios de variación del inglés canadiense.
- Despliegue en infraestructura existente: al compartir footprint y arquitectura con el modelo base, se puede sustituir uno por otro sin cambios en el pipeline de inferencia.

## Benchmarks y rendimiento

Test sellado (18 hablantes, 2.026 clips):

| Métrica | Original | Este modelo | Cambio |
|---|---|---|---|
| WER convencional | 6,68 % | 7,14 % | +0,46 pp (peor, significativo) |
| WER normalizado por ortografía | 6,57 % | 7,03 % | +0,46 pp (peor) |
| Ortografía canadiense: formas aceptables | 62,4 % | 81,7 % | +19,3 pp |
| Ortografía canadiense: formas preferidas | 51,6 % | 65,6 % | +14,0 pp |

Split de desarrollo: 83,1 % / 67,7 % (ortografía / preferencia) frente a 61,3 % / 52,4 % del base.

Bootstrap pareado a nivel de hablante sobre WER canadiense: +0,57 pp, IC 95 % [+0,33, +0,99], P(peor) = 1,000.

Dictado de formato largo (~28 s):

| Condición | WER original | WER este modelo | Puntuación | Mayúsculas |
|---|---|---|---|---|
| Limpio | 5,53 % | 6,45 % | 100 % / 100 % | 100 % / 100 % |
| SNR 15 dB | 8,61 % | 10,04 % | 95 % / 95 % | 100 % / 100 % |
| SNR 5 dB | 19,67 % | 19,57 % | 100 % / 95 % | 100 % / 100 % |

Latencia (RTF, enunciados de ~28,4 s):

| Condición | RTF original | RTF este modelo | Diferencia |
|---|---|---|---|
| Limpio | 0,00565 | 0,00513 | ~9 % más rápido |
| SNR 15 dB | 0,00514 | 0,00511 | dentro del ruido (~1 %) |
| SNR 5 dB | 0,00533 | 0,00522 | dentro del ruido (~2 %) |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 627 millones de parámetros; en float32 ocupa aproximadamente 2,5 GB de pesos, más overhead de activaciones y del procesador de audio.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM libre en float32; A100, H100, L40S y RTX 4090 son sobradas para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 y superiores con margen amplio.
- Opciones de despliegue: transformers con ParakeetForTDT y AutoProcessor; el autor no documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de ~0,005 en condiciones limpias, lo que equivale a procesar unas 200 veces más rápido que tiempo real en el hardware de referencia del autor (no especificado).
- Nota: el autor advierte explícitamente de que la mejora de velocidad en condiciones limpias no se replica a mayor ruido y no debe tratarse como una ventaja de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (test) | Ortografía canadiense | Licencia |
|---|---|---|---|---|---|
| luvette/parakeet-tdt-0.6b-v3-ca | 627 M | no disponible | 7,14 % | 81,7 % aceptable / 65,6 % preferida | CC-BY-4.0 |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M | no disponible | 6,68 % | 62,4 % / 51,6 % | no disponible en la información proporcionada |
| Whisper large-v3 | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación directa más fiable es contra el modelo base, del que este es un ajuste fino: misma arquitectura, mismos parámetros y mismo footprint, con una regresión de 0,46 pp en WER a cambio de +19,3 pp en formas ortográficas aceptables.

## Limitaciones y advertencias

- No es una mejora universal: el WER empeora de forma estadísticamente significativa (+0,46 pp; bootstrap: +0,57 pp, P(peor) = 1,000).
- No garantiza ortografía canadiense en todas las locuciones: aproximadamente el 18 % de las oportunidades siguen saliendo en forma no aceptable.
- No cubre francés de Quebec, lenguas indígenas ni code-switching.
- No representa por igual a todas las regiones de Canadá.
- El diccionario ortográfico está congelado en la versión ca-en-spelling-1.0.0 (109 entradas); cualquier cambio requiere reentrenamiento.
- La degradación con ruido es comparable al modelo base y a 5 dB de SNR ambos son indistinguibles en WER.
- La licencia CC-BY-4.0 permite uso comercial con atribución; conviene verificar las condiciones de los datos de Common Voice 17 (CC0-1.0) y del Canadian Hansard, cuya licencia no se detalla en la información disponible.
- Riesgo de alucinación y errores propios de un modelo ASR: no hay datos específicos publicados sobre tasas de inserción en silencios o audio no lingüístico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/parakeet-tdt-0.6b-v3-ca
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset Common Voice 17: https://huggingface.co/datasets/fsicoli/common_voice_17_0
- Language Portal of Canada — Writing Tips Plus: https://our-languages.canada.ca/en/writing-tips-plus/index-eng
