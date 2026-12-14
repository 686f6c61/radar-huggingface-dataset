# gabrione/pocket-tts-phonemes-multilang

## Resumen

Pocket TTS phonemes multilang es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario gabrione como ajuste fino de kyutai/pocket-tts. Su particularidad es que no recibe texto ortográfico sino fonemas IPA con marcas de acentuación, lo que permite que un único conjunto de pesos cubra catorce idiomas sin necesidad de intercambiar cabezas o modelos por lengua. La arquitectura subyacente es la de Pocket TTS: un FlowLM de 24 capas combinado con el códec neuronal Mimi a 24 kHz, con capacidad de clonación de voz a partir de unos pocos segundos de audio.

El modelo resuelve el problema de la proliferación de checkpoints por idioma en pipelines TTS multilingües: al fonemizar la entrada con espeak-ng 1.51 y alimentar IPA con estrés, el mismo modelo atiende italiano, español, francés, alemán, inglés, neerlandés, portugués, polaco, checo, ruso, turco, estonio, hindi y coreano. Con 336 millones de parámetros y un repositorio de 2,7 GB, es un modelo compacto orientado a despliegue en entornos con recursos limitados.

Es relevante ahora porque forma parte del perfil hybrid-multi de mynah-s2s, un stack de voz conversacional open source, y porque su revisión `main` (checkpoint eu14-s9-15000, paso 15.000) incluye evaluación con FLEURS y un frontend G2P independiente bajo licencia MIT. La licencia del checkpoint es CC-BY-4.0, lo que facilita su uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FlowLM de 24 capas + códec Mimi (24 kHz) |
| Parámetros totales | 336.068.290 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | it, es, fr, de, en, nl, pt, pl, cs, ru, tr, et, hi, ko (14) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (formato de inferencia pocket-tts: `flow_lm.*`, `mimi.*`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Pocket TTS de Kyutai, que combina un FlowLM de 24 capas con el códec neuronal Mimi a 24 kHz. La entrada no es texto sino secuencias de palabras en IPA separadas por espacios, sin puntuación, con marcas de estrés `ˈ` y `ˌ` tal como las genera espeak-ng, y con africadas unidas por barra (`t͡ʃ d͡ʒ t͡s d͡z`). El ajuste fino se realizó sobre el checkpoint base kyutai/pocket-tts para catorce idiomas, entrenando con palabras fonemizadas individualmente, de modo que una tabla de palabras convertida con la misma herramienta reproduce exactamente el IPA de entrenamiento.

El pipeline de fonemización es parte constitutiva del modelo: espeak-ng 1.51 a través de phonemizer 3.6.0 con `with_stress=True`. Los números deben escribirse como palabras antes del G2P, ya que el modelo no incluye normalizador numérico interno. El repositorio incluye tablas léxicas `lexicon/<lang>.tsv` (palabra → IPA) construidas a partir de las transcripciones de entrenamiento, FLEURS, las respuestas del agente de mynah-s2s, las 300.000 palabras más frecuentes de wordfreq (no disponible para estonio; menos para turco, hindi y coreano), los números 0 a 10.000 y las letras A-Z. El repositorio alberga además un frontend G2P v2 independiente bajo licencia MIT en `frontend/g2p-v2/`, sin pesos de checkpoint.

## Capacidades

- Síntesis de voz multilingüe en catorce idiomas con un único conjunto de pesos.
- Entrada basada en fonemas IPA con marcas de estrés, lo que desacopla la pronunciación de la ortografía.
- Clonación de voz a partir de unos pocos segundos de audio de referencia.
- Salida de audio a 24 kHz mediante el códec Mimi.
- Manejo de palabras desconocidas mediante descomposición por partes (palabras con guion) o deletreo de letras y lectura de números en códigos.
- Integración como talker de fonemas en el perfil hybrid-multi de mynah-s2s.
- Normalización de números, fechas, horas, precios y unidades a palabras en todos los idiomas, realizada por el motor anfitrión antes del G2P.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz multilingües: un solo modelo atiende a usuarios en catorce idiomas sin cambiar de checkpoint, simplificando el despliegue y la gestión de versiones en producción.
- Clonación de voz para locuciones personalizadas: con unos segundos de audio de referencia se genera voz sintética consistente para audiolibros, podcasts o avisos, manteniendo el timbre del hablante.
- Sistemas de voz conversacional (mynah-s2s): se integra como talker de fonemas en el perfil hybrid-multi, donde el motor anfitrión normaliza números y fechas y el modelo sintetiza la respuesta del agente.
- Accesibilidad y lectura en voz alta: conversión de contenido textual a audio en varios idiomas para lectores de pantalla o interfaces de accesibilidad, con pronunciación controlada vía IPA.
- Doblaje y localización de contenidos: generación de pistas de voz en distintos idiomas a partir de un mismo guion fonemizado, útil en producción de vídeo y e-learning.
- Pruebas de pronunciación y lingüística computacional: al aceptar IPA con estrés, permite experimentar con variantes fonéticas y evaluar la fidelidad de la síntesis frente a grabaciones reales mediante métricas WER.
- Atención al cliente automatizada: respuestas de voz multi-turno en varios idiomas con clonación de la voz de marca, siempre que el motor anfitrión gestione el contexto conversacional.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint `main` de 14 idiomas (eu14-s9-15000, paso 15.000), evaluado con 30 frases de test de FLEURS por idioma transcritas con Omni ASR CTC 3B v2. La métrica "gap" es el WER del audio sintético menos el WER de las grabaciones reales de las mismas frases. La tabla de la model card queda truncada en la información disponible; solo se reproducen los valores completos.

| Idioma | WER grabaciones reales | Gap, voz fija |
|---|---|---|
| it | 0,029 | 0,035 |
| es | 0,031 | 0,020 |
| fr | 0,107 | 0,002 |
| de | 0,051 | no disponible |
| en | 0,090 | no disponible |
| nl | 0,081 | no disponible |
| pt | 0,052 | no disponible |
| pl | 0,092 | no disponible |
| cs | 0,085 | no disponible |
| ru | 0,098 | no disponible |
| tr | 0,129 | no disponible |
| et | 0,125 | no disponible |
| hi | 0,173 | no disponible |
| ko | 0,209 | no disponible |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos TTS (MOS, SIM, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 336 millones de parámetros, los pesos en fp32 ocupan aproximadamente 1,3 GB y en fp16 unos 0,7 GB, a lo que se suma el códec Mimi y el estado de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo debería caber en GPU de consumo con suficiente memoria libre.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la documentación.
- Opciones de despliegue: la librería `pocket-tts` y el motor mynah-s2s (`hybrid/tts/phonemes/`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Entrada | Licencia | Contexto |
|---|---|---|---|---|---|
| gabrione/pocket-tts-phonemes-multilang | 336 M | 14 | IPA con estrés | CC-BY-4.0 | no disponible |
| kyutai/pocket-tts (base) | no disponible | no disponible | texto | no disponible | no disponible |
| gabrione/pocket-tts-deltas | no disponible | por idioma | texto/fonemas | no disponible | no disponible |
| gabrione/pocket-tts-upb | no disponible | 23 (Mixed23) | fonemas | no disponible | no disponible |

La comparación con alternativas de otros desarrolladores (por ejemplo, modelos TTS multilingües de mayor tamaño) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La entrada debe ser IPA con marcas de estrés generado por espeak-ng 1.51; usar otro G2P o texto ortográfico directo degrada la salida.
- No incluye normalizador de números: hay que convertir cifras, fechas, horas, precios y unidades a palabras antes del G2P.
- espeak-ng elige una única lectura para homógrafos, lo que puede producir pronunciaciones incorrectas en contextos ambiguos.
- Las tablas léxicas son más reducidas para estonio, turco, hindi y coreano (35.000 a 80.000 palabras frente a unas 310.000 en los idiomas grandes), lo que aumenta la probabilidad de palabras no cubiertas.
- La cobertura de wordfreq no está disponible para estonio.
- Los resultados de evaluación solo describen el checkpoint `main` de 14 idiomas; no aplican a la revisión histórica Mixed23, al frontend G2P v2 ni al modelo UPB.
- La tabla de evaluación publicada está truncada en la información disponible, por lo que faltan los gaps de la mayoría de idiomas.
- Riesgo de alucinación acústica y de artefactos en palabras fuera del léxico o en secuencias fonéticas poco frecuentes.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar las condiciones de los componentes derivados (el frontend G2P v2 es MIT, pero el checkpoint base puede tener sus propios términos).
- No se documentan sesgos demográficos ni de acento; la clonación de voz exige consentimiento del hablante de referencia por implicaciones éticas y legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabrione/pocket-tts-phonemes-multilang
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Manifiesto del checkpoint: https://huggingface.co/gabrione/pocket-tts-phonemes-multilang/blob/main/manifest.json
- Revisión histórica Mixed23: https://huggingface.co/gabrione/pocket-tts-phonemes-multilang/tree/v3-mixed23-n-14250
- Frontend G2P v2: https://huggingface.co/gabrione/pocket-tts-phonemes-multilang/tree/main/frontend/g2p-v2
- Modelo UPB (research preview): https://huggingface.co/gabrione/pocket-tts-upb
- Deltas por idioma: https://huggingface.co/gabrione/pocket-tts-deltas
- Repositorio mynah-s2s: https://github.com/mynah-org/mynah-s2s
- STIT (Speech Training Integrity Toolkit): https://github.com/mynah-org/mynah-stit
- wordfreq: https://github.com/rspeer/wordfreq
