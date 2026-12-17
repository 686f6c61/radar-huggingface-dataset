# arbo-team/arbo-asr-id

## Resumen

ARBO ASR ID es un modelo de reconocimiento automático del habla (ASR) especializado en indonesio, desarrollado por arbo-team como una adaptación en profundidad del modelo base Cactus-Compute/whistle. Con 55,15 millones de parámetros totales, está diseñado para inferencia en CPU y dispositivos edge, con un archivo de pesos cuantizado W4A8 de solo 29,35 MB en formato `.cact`. El modelo resuelve la transcripción de voz offline en indonesio para escenarios con recursos limitados, como mini PC de bajo consumo o terminales de punto de venta.

La relevancia actual del modelo radica en su enfoque en eficiencia extrema: mediante entrenamiento con cuantización consciente (QAT) W4A8 y una arquitectura optimizada para CPU, logra una latencia media de ~39 ms de TTFT y una velocidad de decodificación de 478–490 tokens por segundo en CPU de escritorio, funcionando correctamente en procesadores de 4 núcleos como el Intel Celeron J4105. El repositorio incluye múltiples checkpoints (v1 a v7) con diferentes compromisos entre robustez a ruido, rendimiento conversacional y precisión en dominios específicos como cajeros o anuncios promocionales.

La versión recomendada actual es `whistle-id-v7-soup50.cact`, que combina pesos de v6 y v7 mediante un soup 50/50 en fp32, ofreciendo el mejor equilibrio entre precisión en audio limpio (26,38 % WER) y robustez ante ruido y reverberación (51,53 % WER). El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Whistle de Cactus-Compute; ASR extremo a extremo) |
| Parametros totales | 55,15 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (cuantizacion consciente durante entrenamiento, QAT) |
| Idiomas soportados | Indonesio (id); incluye ancla de ingles en entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (archivo compilado para runtime C++ de Cactus Compute) |

## Arquitectura y entrenamiento

ARBO ASR ID es una adaptación del modelo base Cactus-Compute/whistle, un modelo ASR de 55,15 millones de parámetros entrenado de extremo a extremo. El entrenamiento se realizó con cuantización consciente (QAT) en formato W4A8, lo que permite que el modelo opere con pesos de 4 bits y activaciones de 8 bits sin pérdida significativa de precisión, reduciendo el tamaño del archivo a 29,35 MB. La arquitectura subyacente de Whistle no se detalla en la información disponible, pero el pipeline es de reconocimiento automático del habla (speech-to-text) y se ejecuta mediante el runtime C++ de Cactus Compute.

El proceso de entrenamiento evolucionó a través de múltiples versiones (v1 a v7) con datasets progresivamente más grandes y diversos. La versión v4-distill utilizó 258,5k clips (365 horas por época) incluyendo YODAS2 id000 pseudo-etiquetado con whisper-large-v3-turbo, Common Voice 22, LEMAS, Shunya, TITML-IDN y FLEURS, con aumentación de datos telefónica, mu-law y ruido. La versión v6 se reanudó desde v5-gs2 con 105,5k clips de GigaSpeech 2 (shards 0..7), Clean ID, LibriSpeech EN, relleno de silencio en clips cortos y negativos de silencio puro, con perturbación de velocidad (0,9x–1,2x) y aumentación SNR 5–22 dB. La versión v7-soup50 es un soup 50/50 en fp32 de v6-soup50 y v7, con fine-tuning adicional en reverberación, ruido y indonesio espontáneo. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Transcripción de voz a texto en indonesio (bahasa Indonesia) de forma offline.
- Inferencia en CPU y dispositivos edge sin necesidad de GPU.
- Ejecución en procesadores de bajo consumo (4 núcleos, Intel Celeron J4105).
- Soporte de sesgo de palabras clave en tiempo de ejecución mediante lista de 39 términos indonesio-inglés (UMKM) con algoritmo Aho-Corasick.
- Post-procesador ITN (inverse text normalization) para convertir números hablados, moneda (por ejemplo, "lima belas ribu lima ratus rupiah" a "Rp 15.500"), unidades (500gr, 250ml, 20cm), porcentajes (20 %) y acrónimos (COD, WA, PO, DP).
- Robustez ante ruido y reverberación en la versión v7-soup50.
- Capacidad de reconocimiento de inglés como ancla en el entrenamiento (no es un idioma principal).
- No se menciona soporte de tool calling, agentes, visión, audio de entrada más allá de la transcripción ni modo de razonamiento.

## Casos de uso

- Transcripción offline en terminales de punto de venta (cajeros): el modelo `whistle-id-optB-200h.cact` está recomendado para pipelines de ITN de precios, produciendo números en palabras habladas que se convierten limpiamente a formato numérico; logra 18,27 % WER en el conjunto Cashier y 7,09 % CER en anuncios promocionales, lo que permite dictar precios y artículos sin conexión.
- Atención al cliente en dispositivos edge: con 29,35 MB de huella y ~39 ms de TTFT, el modelo puede ejecutarse en mini PC de bajo consumo para transcribir consultas de clientes en indonesio y alimentar un sistema de respuesta automatizada, sin depender de la nube.
- Grabación y transcripción de reuniones o notas de voz en indonesio: la versión v7-soup50 ofrece robustez ante ruido y reverberación (51,53 % WER en condiciones adversas), adecuada para entornos de oficina o campo donde no hay GPU disponible.
- Procesamiento de anuncios promocionales y publicidad radial: el modelo v1-polish logra 21,47 % WER en Promo VO, y el post-procesador ITN convierte cifras y unidades, lo que permite transcribir y normalizar contenido publicitario para análisis o subtitulado.
- Dictado de números y precios en comercios minoristas (UMKM): con la lista de palabras clave UMKM y el post-procesador ITN, el modelo puede sesgar el reconocimiento hacia términos comerciales indonesio-inglés y normalizar moneda, unidades y acrónimos en tiempo real.
- Transcripción de audio telefónico o de baja calidad: el entrenamiento con aumentación mu-law y ruido en v4-distill permite manejar grabaciones telefónicas con 21,98 % WER en Common Voice 27 dev y 21,51 % WER en FLEURS, útil para centros de llamadas o encuestas telefónicas.
- Integración en pipelines de CI/CD para pruebas de regresión de ASR: el runtime C++ compilado y el formato `.cact` permiten ejecutar evaluaciones automáticas en CPU sin GPU, facilitando la validación de versiones del modelo en entornos de integración continua.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados) son los siguientes:

| Modelo / version | Dataset | WER (%) | CER (%) |
|---|---|---|---|
| arbo-asr-id v1-polish | FLEURS Indonesian (dev, 350 clips) | 26,09 | 8,96 |
| arbo-asr-id v1-polish | Common Voice 27 Indonesian (dev-350) | 29,92 | 9,47 |
| v7-soup50 (clean sweep) | No especificado (clean) | 26,38 | No disponible |
| v7-soup50 (noisy/reverb) | No especificado (noisy/reverb) | 51,53 | No disponible |
| v7-soup50 (composite) | No especificado (composite) | 38,95 | No disponible |
| v6-soup50 | Common Voice 27 Dev (350) | 22,46 | 7,46 |
| v6-soup50 | FLEURS Val (350) | 21,91 | 8,19 |
| v6-soup50 | EN Val 200 | 6,92 | 3,05 |
| v6 | Common Voice 27 Dev (350) | 22,85 | 7,71 |
| v6 | FLEURS Val (350) | 22,64 | 8,66 |
| v6 | EN Val 200 | 6,56 | 2,88 |
| v5-gs2 | Common Voice 27 Dev (350) | 22,20 | 7,43 |
| v5-gs2 | FLEURS Val (350) | 22,01 | 8,27 |
| v5-gs2 | EN Val 200 | 6,89 | 3,06 |
| v4-distill | Common Voice 27 Dev (350) | 21,98 | 7,43 |
| v4-distill | FLEURS Val (350) | 21,51 | 7,46 |
| v4-distill | EN Val 200 | 8,39 | 3,77 |
| v3-scale | Common Voice 27 Dev (350) | 22,90 | 7,70 |
| v3-scale | FLEURS Val (350) | 22,20 | 7,52 |
| v3-scale | EN Val 200 | 8,42 | 3,78 |
| v2-accent | Common Voice 27 Dev (350) | 28,35 | 9,14 |
| v2-accent | FLEURS Val (350) | 24,99 | 8,61 |
| v1-polish | UMKM TTS (50) + Keywords + ITN | 27,27 | 14,35 |
| v1-polish | Promo VO | 21,47 (WER) | No disponible |
| optB-200h | Common Voice 27 Dev (350) | 30,44 | 9,35 |
| optB-200h | FLEURS Val (350) | 27,67 | 10,42 |
| optB-200h | UMKM TTS (50) + Keywords + ITN | 23,34 | 9,99 |
| optB-200h | Cashier | 18,27 (WER) | No disponible |
| optB-200h | Promo VO CER | No disponible | 7,09 |
| v6-soup50 | Jetson Common Voice test | 19,50 | No disponible |
| v6-soup50 | GigaSpeech 2 dev | 17,62 | No disponible |
| v6 | Jetson GigaSpeech 2 dev | 16,33 | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo está diseñado para ejecutarse en CPU. El archivo `.cact` ocupa 29,35 MB en disco y en memoria.
- GPU recomendadas: no se requiere GPU; el modelo está optimizado para CPU. No se mencionan GPU específicas.
- Cabe en consumer GPU: no aplica (inferencia en CPU). El modelo puede ejecutarse en cualquier CPU moderna, incluyendo Intel Celeron J4105 de 4 núcleos.
- Opciones de despliegue: runtime Cactus Compute (`pip install cactus-compute`), con la clase `Whistle` para transcripción. El modelo se ejecuta mediante el runtime C++ compilado que acompaña al archivo `.cact`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~39 ms de TTFT promedio en CPU de escritorio; 478–490 tokens por segundo en decodificación. Funciona correctamente en mini PC de bajo consumo con 4 núcleos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, se pueden señalar alternativas genéricas de ASR en indonesio, aunque sin datos de rendimiento comparables en la información disponible:

| Modelo | Parametros | Contexto | WER (FLEURS id) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbo-asr-id v7-soup50 | 55,15 M | No disponible | 26,38 (clean) / 51,53 (noisy) | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo | No disponible | No disponible | No disponible | MIT (según OpenAI) | Hugging Face / OpenAI |
| Modelos ASR indonesios de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada. El modelo se posiciona como una alternativa ultra-ligera (29,35 MB) frente a modelos ASR más grandes que requieren GPU o más recursos, pero no se ofrecen datos comparativos directos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al estar entrenado principalmente con datasets indonesios (LEMAS, Common Voice, FLEURS, GigaSpeech 2), puede tener un rendimiento inferior en acentos regionales no representados o en variedades dialectales del indonesio.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones incorrectas o inventar texto en segmentos de audio ruidosos o ininteligibles; la versión v7-soup50 muestra un WER del 51,53 % en condiciones de ruido y reverberación, lo que indica una degradación significativa en entornos adversos.
- Limitaciones de contexto o idioma: el modelo está especializado en indonesio; aunque incluye un ancla de inglés en el entrenamiento (con WER de 6,56–8,42 % en EN Val 200), no está diseñado para otros idiomas. No se especifica la longitud máxima de audio procesable.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de copyright y la licencia. No se mencionan restricciones adicionales.
- Caveats para producción: los resultados de benchmarks declarados por el autor no están verificados (`verified: false` en el model-index). El modelo depende del runtime Cactus Compute y del formato `.cact`, lo que limita su portabilidad a otros ecosistemas (no es compatible directamente con GGUF, safetensors ni frameworks estándar como PyTorch o ONNX). La precisión en dominios específicos (cajeros, anuncios) varía entre versiones, por lo que es necesario seleccionar el checkpoint adecuado según el caso de uso. El post-procesador ITN es un script externo (`scripts/postprocess_id.py`) y no está integrado en el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/arbo-team/arbo-asr-id
- Repositorio GitHub (código fuente, scripts de entrenamiento, post-procesador ITN y demo web LAN): https://github.com/ARBO-TEAM/arbo-asr-id
- Modelo base Cactus-Compute/whistle: https://huggingface.co/Cactus-Compute/whistle
- Dataset LEMAS: https://huggingface.co/datasets/LEMAS-Project/LEMAS-Dataset-train
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Runtime Cactus Compute: `pip install cactus-compute` (no se proporciona URL directa en la información disponible)
