# masterofaudio2077/Lisan_Dialect_Classification

## Resumen

Lisan (لسان) es un modelo de clasificación de dialectos del árabe hablado desarrollado por el usuario masterofaudio2077. Clasifica un fragmento de audio en una de 20 etiquetas: 19 dialectos regionales (argelino, bareiní, egipcio, iraquí, jordano, saudí, kuwaití, libanés, libio, mauritano, marroquí, omaní, palestino, catarí, sudanés, sirio, tunecino, emiratí y yemení) más árabe estándar moderno (MSA). El problema que resuelve es la identificación automática del dialecto en audio, una tarea relevante para análisis de voz, enrutado de pipelines ASR y estudios sociolingüísticos.

Técnicamente es un fine-tuning de las 12 capas superiores del encoder de CohereLabs/cohere-transcribe-arabic-07-2026, con 1.895.677.510 parámetros totales (aproximadamente 1,9 mil millones) y un repositorio de 4,7 GB en formato safetensors. La licencia es Apache 2.0 y el pipeline es audio-classification. El autor ha publicado también una versión posterior, Lisan v2, de 358 millones de parámetros, que obtiene mejores resultados en los tres conjuntos de test ADI (88,9 vs 92,0 macro-F1 en el balanced test), aunque Lisan v1 sigue siendo superior en el conjunto fuera de dominio NADI 2025 (69,7 vs 67,1 macro-F1 en 20 vías).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tuning de las 12 capas superiores del encoder de CohereLabs/cohere-transcribe-arabic-07-2026) |
| Parametros totales | 1.895.677.510 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar (árabe y variedades: arb, arz, acm, apc, arq, ary, aeb, ayl, apd, afb, acx) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Lisan se construye mediante fine-tuning de las 12 capas superiores del encoder de CohereLabs/cohere-transcribe-arabic-07-2026, un modelo base de transcripción de árabe. El checkpoint seleccionado es el 19.500, elegido por macro-F1 en el conjunto de desarrollo. El modelo produce 20 salidas de clasificación correspondientes a las 20 etiquetas de dialecto.

Los datos de entrenamiento provienen de los conjuntos ArabicSpeech/ADI17 y ArabicSpeech/ADI20. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que se trata de una tarea de clasificación supervisada y no de generación. Se mencionan dos referencias en arXiv (2511.10070 y 2603.21900) asociadas al modelo, aunque su contenido no se detalla en la información disponible. El autor indica que el conjunto de test equilibrado contiene 1.000 clips por dialecto procedentes del test oficial y de grabaciones de entrenamiento retenidas.

## Capacidades

- Clasificación de audio en 20 etiquetas: 19 dialectos regionales del árabe más árabe estándar moderno (MSA).
- Identificación de dialecto hablado a nivel de país (argelino, bareiní, egipcio, iraquí, jordano, saudí, kuwaití, libanés, libio, mauritano, marroquí, omaní, palestino, catarí, sudanés, sirio, tunecino, emiratí, yemení).
- Soporte de audio como entrada (pipeline audio-classification).
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No se mencionan capacidades de visión, audio generativo ni modo de razonamiento (thinking).
- Capacidades multilingües limitadas al ámbito del árabe y sus variedades dialectales.

## Casos de uso

- Enrutado de pipelines ASR: clasificar primero el dialecto de un clip de audio para seleccionar el modelo de reconocimiento de voz o el acento específico más adecuado, mejorando la precisión de transcripción en entornos multidiálecto.
- Análisis de contenido audiovisual en árabe: etiquetar automáticamente grandes volúmenes de audio (pódcast, vídeos, llamadas) por dialecto para estudios sociolingüísticos o para segmentar catálogos por región.
- Atención al cliente multirregión: detectar el dialecto del hablante en una llamada entrante para derivar al agente o al flujo automatizado con el perfil lingüístico adecuado.
- Moderación y clasificación de audio generado por usuarios: identificar el dialecto de clips subidos a plataformas para aplicar políticas por región o mejorar recomendaciones.
- Investigación en dialectología árabe: cuantificar la distribución de dialectos en corpus de audio y validar hipótesis sobre variación regional con métricas de macro-F1 y Cavg.
- Evaluación de calidad de datos de entrenamiento: filtrar y balancear datasets de audio árabe etiquetando automáticamente el dialecto de cada clip antes de entrenar modelos ASR o TTS.
- Detección de contenido fuera de dominio: usar el modelo como primera etapa para identificar clips cuyo dialecto no coincide con el esperado en un flujo de producción (por ejemplo, verificación de idioma en centros de contacto).

## Benchmarks y rendimiento

Resultados en los conjuntos de test oficiales y en el test equilibrado (el clasificador mantiene las 20 salidas en todos los benchmarks):

| Test set | Clips | Accuracy | Macro-F1 | Weighted F1 | Cavg |
|---|---:|---:|---:|---:|---:|
| Balanced test | 20.000 | 89,03% | 88,90% | 88,90% | 0,0577 |
| Official ADI17 test | 12.150 | 89,64% | 89,79% | 89,72% | 0,0548 |
| Official ADI20 test | 2.307 | 69,53% | 87,10% | 80,84% | 0,0976 |

Comparativa fuera de dominio en NADI 2025 SLID (25.600 clips, conjunto de adaptación nunca visto en entrenamiento; no son resultados oficiales de leaderboard):

| Modelo | Clips | Accuracy | Macro-F1 | Cavg |
|---|---:|---:|---:|---:|
| Lisan (8-way) | 25.600 | 76,14% | 72,77% | 0,1363 |
| Lisan (20-way) | 25.600 | 63,80% | 69,69% | 0,1873 |
| Elyadata/ADI-whisper-ADI17 | 25.600 | 66,98% | 62,56% | 0,1887 |
| Elyadata/ADI-whisper-ADI20 | 25.600 | 64,54% | 62,42% | 0,2026 |
| mesoj8/whisper-large-v3-arabic-dialect-30s | 25.600 | 56,62% | 54,85% | 0,2479 |
| NAMAA-Space/nadi26-adi20-whisper-small | 25.600 | 57,44% | 54,21% | 0,2432 |
| IbrahimAmin/hubert-arabic-spoken-dialect-classifier | 25.600 | 58,16% | 53,38% | 0,2391 |

F1 por dialecto en el balanced test (extracto; la model card incluye la tabla completa): ALG 89,37%, BAH 95,73%, EGY 89,85%, IRA 93,72%, JOR 85,64%, KSA 90,13%, KUW 84,08%, LEB 91,22%, LIB 83,10%, MAU 95,24%, MOR 95,35%, MSA 93,65%, OMA 85,90%, PAL 92,71%. En el test oficial ADI17 destacan MOR 97,04%, IRA 94,57% y MAU 94,32%; en ADI20, BAH 96,08% y MSA 88,41%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1,9 mil millones de parámetros en fp16, la estimación orientativa es de unos 3,8 GB de pesos más overhead de activaciones y audio; en int8 rondaría 1,9 GB y en int4 unos 1 GB, aunque el autor no publica cifras de cuantización.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en fp16, y en GPUs de datacenter como A100, H100 o L40S.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM en fp16, aunque no hay confirmación del autor.
- Opciones de despliegue: transformers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de clasificación de audio con código personalizado (tag custom_code) no es directamente compatible con servidores de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 NADI 2025 (8-way) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lisan (este modelo) | 1,9 B | no disponible | 72,77% | Apache 2.0 | Hugging Face |
| Lisan v2 | 358 M | no disponible | 67,1% (20-way, vs 69,7 de v1) | no disponible | Hugging Face |
| Elyadata/ADI-whisper-ADI17 | no disponible | no disponible | 62,56% | no disponible | Hugging Face |
| mesoj8/whisper-large-v3-arabic-dialect-30s | no disponible | no disponible | 54,85% | no disponible | Hugging Face |
| IbrahimAmin/hubert-arabic-spoken-dialect-classifier | no disponible | no disponible | 53,38% | no disponible | Hugging Face |

En los tests oficiales ADI17 y ADI20, Lisan ocupa el puesto 4 y el 2 respectivamente, por detrás de modelos que fine-tunean el encoder completo de Whisper-large sobre todos los datos de entrenamiento ADI (misma fuente de canales que los tests). Esos modelos caen unos 30 puntos fuera de dominio, mientras que Lisan cae unos 20.

## Limitaciones y advertencias

- Los códigos de idioma de los metadatos (arb, arz, acm, apc, arq, ary, aeb, ayl, apd, afb, acx) no se corresponden uno a uno con las etiquetas de salida a nivel de país y no implican cobertura de todas las variedades regionales.
- Los resultados en NADI 2025 no son resultados oficiales de leaderboard: las etiquetas oficiales del test NADI no son públicas y el conjunto de adaptación no se comprobó clip a clip contra el entrenamiento de ADI-17.
- El rendimiento en el test oficial ADI20 es notablemente inferior en accuracy (69,53%) que en ADI17 (89,64%), con macro-F1 de 87,10% y weighted F1 de 80,84%; conviene revisar el protocolo de evaluación por dialecto.
- Riesgo de confusión entre dialectos cercanos: los F1 más bajos del balanced test son LIB (83,10%), KUW (84,08%) y JOR (85,64%).
- El modelo está entrenado principalmente con datos de ADI17/ADI20; su generalización fuera de dominio cae aproximadamente 20 puntos de macro-F1.
- No se documentan sesgos específicos ni riesgos de alucinación (es un clasificador, no un generador), pero no hay análisis de sesgo por género, edad o canal de grabación.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se especifican restricciones adicionales.
- Existe una versión posterior (Lisan v2) más pequeña y con mejor rendimiento en los tests ADI; para nuevas integraciones conviene evaluar cuál usar según el dominio objetivo.
- El modelo requiere código personalizado (tag custom_code) y no se documentan opciones de cuantización ni de despliegue en servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/masterofaudio2077/Lisan_Dialect_Classification
- Lisan v2: https://huggingface.co/masterofaudio2077/Lisan_v2_Dialect_Classification
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Dataset ADI17: https://huggingface.co/datasets/ArabicSpeech/ADI17
- Dataset ADI20: https://huggingface.co/datasets/ArabicSpeech/ADI20
- Paper arXiv 2511.10070: https://arxiv.org/abs/2511.10070
- Paper arXiv 2603.21900: https://arxiv.org/abs/2603.21900
