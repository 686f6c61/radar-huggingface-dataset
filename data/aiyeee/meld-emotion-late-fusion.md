# Aiyeee/meld-emotion-late-fusion

## Resumen

`Aiyeee/meld-emotion-late-fusion` es un modelo de reconocimiento de emociones multimodal (texto y voz) entrenado sobre el corpus MELD, un conjunto de diálogos en inglés extraídos de la serie *Friends*. Desarrollado por el usuario Aiyeee, combina dos ramas congeladas o parcialmente ajustadas: un codificador de texto RoBERTa-base afinado y un codificador de audio wav2vec2-base congelado, cuyas representaciones se concatenan mediante una fusión tardía ("late fusion") y se pasan por un perceptrón multicapa que clasifica en siete emociones: ira, asco, miedo, alegría, neutral, tristeza y sorpresa.

El modelo resuelve la tarea de clasificación emocional de enunciados conversacionales, un problema clásico en procesamiento de habla y lenguaje. Su relevancia radica en que cuantifica de forma explícita la ganancia real de añadir la modalidad de voz frente a usar solo texto: en el conjunto de test de MELD, la fusión texto+voz obtiene un F1 ponderado de 63,9 ± 0,9 frente a 62,6 ± 0,7 del modelo solo texto, una mejora de 1,3 puntos con intervalo de confianza del 95 % de [+0,5, +2,0]. La rama de audio aislada alcanza 45,5 ± 0,3.

El repositorio pesa 1,0 GB e incluye tres checkpoints en formato PyTorch (`.pt`) junto con ficheros JSON de configuración y temperaturas de calibración. No es un modelo generativo ni un modelo de lenguaje: es un clasificador discriminativo de 7 clases, con licencia GPL-3.0 y soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusión tardía de dos codificadores transformer: RoBERTa-base (texto) y wav2vec2-base (audio), seguida de MLP 1536 → 256 → 7 |
| Parametros totales | No disponible de forma explícita; el repo ocupa 1,0 GB e incluye tres checkpoints (RoBERTa-base ~125 M y wav2vec2-base ~95 M como componentes base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por la ventana de RoBERTa-base, 512 tokens, para la rama de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en PyTorch `.pt` sin versiones cuantizadas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) más ficheros `.json` de configuración y temperaturas |

## Arquitectura y entrenamiento

El modelo implementa una fusión tardía en la clase `LateFusionClassifier` (definida en `src/fusion_day10.py` del repositorio de GitHub). La rama de texto toma el vector `<s>` de RoBERTa-base afinado, normalizado con LayerNorm. La rama de audio utiliza wav2vec2-base congelado: promedia temporalmente las 13 capas ocultas, aplica una suma ponderada por softmax aprendida y normaliza con LayerNorm. Ambas representaciones se concatenan y se pasan por un MLP de 1536 → 256 → 7 neuronas que produce las siete clases emocionales.

El entrenamiento se realizó sobre MELD (diálogos en inglés de *Friends*), con tres variantes de checkpoint: `fusion_best.pt` (época 5, texto+voz, F1 ponderado en dev 0,6008), `fusion_day13_text.pt` (época 4, solo texto, 0,6039) y `fusion_day13_audio_e20.pt` (época 13, solo voz, 0,4357). Cada fichero `.json` asociado almacena la configuración exacta y los `model_kwargs` usados para construir el modelo. Se aplica escalado de temperatura (T ajustada en dev) cuyos valores se guardan en `demo_temperatures.json`. No se documenta el uso de RLHF, DPO ni datos adicionales fuera de MELD.

## Capacidades

- Clasificación de emociones en siete clases: anger, disgust, fear, joy, neutral, sadness y surprise.
- Procesamiento multimodal de texto y voz con fusión tardía, con checkpoints independientes para texto solo, voz solo y combinado.
- Procesamiento de enunciados conversacionales en inglés procedentes de diálogos (dominio MELD).
- Calibración de probabilidades mediante escalado de temperatura ajustado en el conjunto de desarrollo.
- No dispone de generación de texto, razonamiento multi-paso, tool calling ni capacidades de agente.
- No soporta visión, audio generativo ni otros idiomas distintos del inglés.

## Casos de uso

- Análisis de sentimiento en transcripciones de atención al cliente: el modelo clasifica cada turno de una conversación en una de las siete emociones, permitiendo detectar escaladas de ira o frustración en tiempo real a partir de texto y audio combinados.
- Moderación de contenido en plataformas de voz: la rama de audio permite señalar tono agresivo o angustiado en grabaciones, complementando la señal textual para revisión humana posterior.
- Investigación en reconocimiento de emociones: sirve como línea base reproducible sobre MELD con métricas publicadas (F1 ponderado 63,9 en test con fusión), útil para comparar nuevas arquitecturas.
- Evaluación de calidad en centros de llamadas: agregando las etiquetas emocionales por agente y franja horaria se obtienen indicadores de satisfacción sin necesidad de anotación manual.
- Detección de riesgo en líneas de ayuda: el modelo puede marcar enunciados con etiqueta de tristeza o miedo para priorizar la intervención de operadores humanos, siempre con supervisión.
- Análisis de contenido audiovisual: aplicado a subtítulos y pistas de audio de series o podcasts en inglés para estudiar la distribución emocional por escena o personaje.
- Sistemas de accesibilidad y asistencia: integrado en un pipeline que transcribe y etiqueta emocionalmente intervenciones de usuarios para resumir el estado afectivo de una conversación.

## Benchmarks y rendimiento

| Conjunto | Modalidad | F1 ponderado | Notas |
|---|---|---|---|
| MELD dev | texto + voz (`fusion_best.pt`, época 5) | 0,6008 | semilla 42 |
| MELD dev | texto (`fusion_day13_text.pt`, época 4) | 0,6039 | semilla 42 |
| MELD dev | voz (`fusion_day13_audio_e20.pt`, época 13) | 0,4357 | semilla 42 |
| MELD test (2610 enunciados, 3 semillas) | texto + voz | 63,9 ± 0,9 | misma arquitectura |
| MELD test (2610 enunciados, 3 semillas) | texto solo | 62,6 ± 0,7 | misma arquitectura |
| MELD test (2610 enunciados, 3 semillas) | voz solo | 45,5 ± 0,3 | misma arquitectura |
| MELD test (semilla 42) | texto + voz con transcripciones Whisper-small | 52,3 | frente a 63,4 con texto gold |

La diferencia entre texto+voz y texto solo en test es de +1,3 puntos, con intervalo de confianza del 95 % de [+0,5, +2,0] obtenido por bootstrap emparejado sobre la media de 3 semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los componentes (RoBERTa-base ~125 M y wav2vec2-base ~95 M) y el repo de 1,0 GB, la inferencia en CPU es viable para lotes pequeños.
- GPU recomendadas: no se especifican; cualquier GPU con al menos 4-8 GB de VRAM debería acomodar el modelo en precisión completa.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, aunque el autor no publica mediciones.
- Opciones de despliegue: el autor proporciona un Space de demostración (`Aiyeee/multimodal-emotion-demo`) y código PyTorch en GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica, al no ser un modelo generativo de pesos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la información disponible. Como referencias del mismo dominio y tarea cabría considerar clasificadores sobre MELD basados en RoBERTa o wav2vec 2.0, pero no se dispone de cifras verificables para establecer una comparativa numérica fiable.

| Modelo | Parámetros | Contexto | Rendimiento MELD test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiyeee/meld-emotion-late-fusion | no disponible | no disponible | F1 ponderado 63,9 ± 0,9 (texto+voz) | GPL-3.0 | Hugging Face + GitHub |
| Alternativas sobre MELD | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La fusión tardía está dominada por el texto: las mismas palabras pronunciadas con otro tono suelen recibir la misma etiqueta, según el propio autor.
- La rama de voz solo vio audio de *Friends* y tiende a predecir "neutral" con hablantes y micrófonos nuevos.
- MELD no incluye etiqueta de sarcasmo, por lo que el modelo no puede representar esa emoción.
- Con transcripciones automáticas de Whisper-small en lugar de texto gold, el F1 ponderado en test cae de 63,4 a 52,3 (semilla 42), una degradación de más de 11 puntos.
- El modelo solo cubre inglés y el dominio conversacional de MELD; su generalización a otros idiomas o registros no está validada.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser problemáticas para integración en productos propietarios; conviene revisar el cumplimiento antes de uso comercial.
- Riesgo de sesgo derivado del corpus de origen (diálogos de una serie estadounidense de los años 90-2000) y de la distribución de clases de MELD.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento ni diálogo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Aiyeee/meld-emotion-late-fusion
- Space de demostración: https://huggingface.co/spaces/Aiyeee/multimodal-emotion-demo
- Código en GitHub: https://github.com/Justin-Chen2333/multimodal_emotion
- Dataset MELD: https://huggingface.co/datasets/declare-lab/MELD
- Modelo base de texto: https://huggingface.co/FacebookAI/roberta-base
- Modelo base de audio: https://huggingface.co/facebook/wav2vec2-base
