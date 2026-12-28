# mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA-merged

## Resumen

Qwen3-ASR-0.6B-SG-Finance-LoRA-merged es un modelo de reconocimiento automático del habla (ASR) de 0,6 mil millones de parámetros, publicado por el usuario mundasuto, que parte del modelo base Qwen/Qwen3-ASR-0.6B-hf y le aplica un ajuste fino mediante LoRA (39 MB) fusionado en los pesos finales. El objetivo es específico: transcribir con precisión conversaciones en inglés de Singapur y Singlish dentro de contextos financieros, cubriendo términos como SORA, CPF, SGX, CICT, MPACT, S-REIT, DPU o MAS Notice 626, sin degradar la transcripción de acentos internacionales (británico, indio, australiano, estadounidense y europeo).

El autor indica que el ajuste congela el codificador de audio del modelo base (model.audio_tower) y entrena únicamente las capas que conectan representaciones acústicas con tokens de texto, de modo que se preserva la capacidad de reconocer acentos no singapurenses mientras se especializa el vocabulario financiero local. Según la model card, el modelo resultante supera a Whisper-Large-v3-Turbo (0,8B), a mjwong/whisper-large-v3-turbo-singlish y al Qwen3-ASR-0.6B original en tres conjuntos de pruebas de acento y dominio que suman 620 clips.

Es relevante por su huella reducida: se ejecuta en local con menos de 2,4 GB de VRAM, a 21,1 veces tiempo real según el autor, y con licencia Apache-2.0, lo que facilita su integración en entornos bancarios y de gestión de patrimonios donde no se permite subir audio a la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático del habla basado en Qwen3-ASR (arquitectura exacta no disponible en detalle), con adaptador LoRA fusionado sobre el modelo base |
| Parámetros totales | 0,6 B (según el nombre del modelo y la model card; recuento sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la documentación; los pesos se publican en BF16 (según la insignia de la model card) |
| Idiomas soportados | Inglés (en), orientado a inglés de Singapur y Singlish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers; etiqueta qwen3_asr) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del ASR Qwen3-ASR-0.6B de Qwen, cuyos detalles internos (número de capas, atención, tamaño del codificador de audio) no se especifican en la información disponible. Sobre esa base se aplicó un ajuste fino con LoRA de aproximadamente 39 MB, entrenado en una única GPU NVIDIA RTX 3090 según la model card. Durante el ajuste se congeló el codificador de audio del modelo base (model.audio_tower), y los adaptadores LoRA se centraron en las capas que traducen representaciones acústicas a tokens de texto. Los adaptadores se fusionaron posteriormente en el modelo base para publicar un único checkpoint autónomo en BF16.

El autor no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona tres conjuntos de evaluación: llamadas bancarias de Singapur, notas de voz financieras de Singapur e inglés de expatriados internacionales, con 620 clips en total, pero no se indica la composición exacta de los datos de ajuste. La idea técnica destacada es aislar el vocabulario financiero sin tocar las capas de percepción acústica, que son las responsables de generalizar entre acentos.

## Capacidades

- Transcripción de voz a texto en inglés, con énfasis en inglés de Singapur y Singlish.
- Reconocimiento de terminología financiera local de Singapur: SORA, CICT, MPACT, SGX, S-REIT, DPU, MAS Notice 626, FAA-N16, CPF, SRS y T-bill.
- Manejo de acentos internacionales no singapurenses: británico, indio, australiano, estadounidense y europeo.
- Reconocimiento de expresiones marcadas de Singlish como lah, leh, lor o kiasu (según ejemplos de la model card).
- Compatibilidad con la librería transformers y con el pipeline automatic-speech-recognition.
- Ejecución local sin subida de audio a la nube, lo que permite flujos de privacidad sobre datos financieros.
- No se mencionan capacidades de visión, audio generativo, tool calling, agentes ni razonamiento multi-paso; no disponibles.

## Casos de uso

- Transcripción de llamadas de banca de inversión en Singapur: el modelo está ajustado sobre llamadas bancarias, con un 15,36 % de error reportado en la categoría de llamadas bancarias de Singapur, lo que lo hace útil para registrar conversaciones sobre rentas de REITs, SORA o divisas en SGD.
- Notas de voz financieras de gestores de patrimonios: la model card reporta un 7,94 % de error en notas de voz financieras de Singapur, por lo que encaja en flujos de captura de reuniones donde se habla de DPU, CICT, MPACT o SRS con rapidez y mezclas de jerga local.
- Atención al cliente en centros de contacto con equipos mixtos: al congelar las capas acústicas se conserva la transcripción de acentos británico, indio, australiano, estadounidense y europeo, adecuada para plantillas expatriadas en Singapur.
- Cumplimiento y auditoría con privacidad local: al ejecutarse en local con menos de 2,4 GB de VRAM, permite transcribir grabaciones reguladas sin enviarlas a servicios en la nube, un requisito habitual en banca y gestión de activos.
- Búsqueda y archivo de grabaciones con terminología financiera: la tasa de acierto del 92,47 % en términos financieros (344 de 372) facilita la indexación de audio de reuniones o llamadas y su posterior búsqueda por conceptos como CPF o MAS Notice 626.
- Pipelines de transcripción acelerada: a 21,1 veces tiempo real, un minuto de audio se procesa en menos de tres segundos según el autor, lo que permite transcribir lotes de notas de voz o llamadas en horas en lugar de días.
- Análisis de calidad de llamadas con acento singapurense y terminología local: la model card destaca casos concretos como MPACT DPU, SORA swap y S-REIT, donde el modelo evita errores típicos como "mpec dp" o "c i c t" fragmentado.

## Benchmarks y rendimiento

La model card reporta resultados en tres categorías de pruebas de acento y dominio, con 620 clips en total, comparando con OpenAI Whisper-Large-v3-Turbo (0,8B), mjwong/whisper-large-v3-turbo-singlish y Qwen3-ASR-0.6B original. Los datos concretos:

| Prueba | Resultado del modelo | Comparativa indicada en la model card |
|---|---|---|
| Llamadas bancarias de Singapur | 15,36 % de error | El autor indica que supera a Whisper-Large-v3-Turbo, mjwong/whisper-large-v3-turbo-singlish y Qwen3-ASR-0.6B en las tres pruebas; no se desglosan los errores de cada rival |
| Notas de voz financieras de Singapur | 7,94 % de error | El autor indica que es el primero de las tres pruebas |
| Inglés de expatriados internacionales | 11,03 % de error | El autor indica que está primero en esta categoría |
| Términos financieros de Singapur | 92,47 % reconocidos (344 de 372) | — |

Además, la model card incluye ejemplos cualitativos por clip (categories 1, con clips de audio escuchables) que muestran transcripciones correctas donde otros modelos fallan (p. ej., "MPACT DPU" frente a "mpeg dpu", o "SORA swap" frente a "sodaswap"). No hay MMLU, HumanEval ni GSM8K porque no es un modelo de texto general; el resto de benchmarks numéricos por modelo no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2,4 GB en BF16 según la model card; con cuantización a 8 bits o 4 bits sería inferior, pero no se publican valores concretos.
- GPU recomendadas: el autor indica que se entrenó en una NVIDIA RTX 3090; la model card afirma que se ejecuta en una única GPU de consumo.
- Cabe en GPU de consumo: sí, según la model card, en tarjetas con al menos 2,4 GB de VRAM disponibles en BF16.
- Opciones de despliegue: compatible con transformers y el pipeline automatic-speech-recognition; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El tag endpoints_compatible sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: 21,1 veces tiempo real en versión fusionada, con menos de 3 segundos para transcribir 1 minuto de audio según el autor. No se detalla la GPU utilizada para la medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-SG-Finance-LoRA-merged (este modelo) | 0,6 B | Inglés (Singapur, Singlish) | Apache-2.0 | No disponible | Ajustado para términos financieros de Singapur; congela codificador de audio; fusionado en BF16 |
| Qwen/Qwen3-ASR-0.6B-hf (modelo base) | 0,6 B | No disponible en la información | No disponible en la información | No disponible | Modelo base sin ajuste financiero; el autor lo usa como punto de partida |
| OpenAI Whisper-Large-v3-Turbo | 0,8 B | Multilingüe (no se detalla en la información) | No disponible en la información | No disponible | Usado como comparación en la model card; falla en términos como SORA, CICT o MPACT |
| mjwong/whisper-large-v3-turbo-singlish | No disponible | Inglés (Singlish) | No disponible en la información | No disponible | Alternativa pública para Singlish; la model card indica que fragmenta tickers como CICT en "c i c t" y empeora con acentos de expatriados |

No hay más detalles comparativos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero al estar entrenado con datos de Singapur y terminología financiera, puede tener un sesgo hacia ese dominio y vocabulario.
- Riesgo de alucinación: en ASR, el riesgo se traduce en inserciones o normalizaciones incorrectas de términos; la model card no cuantifica tasas de alucinación. Con terminología fuera del dominio financiero de Singapur, la precisión puede degradarse.
- Limitaciones de idioma y contexto: el modelo está orientado a inglés y variantes de Singapur; no se especifica la longitud máxima de audio soportada ni el contexto de texto.
- Licencia: Apache-2.0 permite uso comercial con atribución y sin restricciones de copyleft; no se mencionan limitaciones adicionales, pero conviene verificar los avisos de licencia del modelo base Qwen3-ASR-0.6B-hf, que no se indican en la información disponible.
- Caveats para producción: el modelo es un ajuste LoRA fusionado por un tercero (mundasuto) y el alcance del recuento de parámetros no está verificado; la afirmación de rendimiento procede del propio autor (benchmarks propios de 620 clips) y puede no ser comparable con mediciones externas. El tag "endpoints_compatible" sugiere despliegue en endpoints, pero no hay documentación detallada de API. No se mencionan pruebas con audio de dominio no financiero ni con idiomas distintos del inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mundasuto/Qwen3-ASR-0.6B-SG-Finance-LoRA-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Repositorio de benchmarks en GitHub: https://github.com/scholarstree/sg-finance-asr-bench
- Proyecto hermano SGWealthBench: https://github.com/scholarstree/sg-wealth-bench
- Blog del autor: https://iampt.xyz/blog/sg-finance-asr-bench
- Colección de modelos de habla financiera de Singapur: https://huggingface.co/collections/mundasuto/singapore-financial-speech-asr-6b31d91afcb7fc2addec7e7c
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
