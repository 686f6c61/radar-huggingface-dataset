# mradermacher/Qwen3-ASR-0.6B-Lyrics-Viet-v3-GGUF

## Resumen

Qwen3-ASR-0.6B-Lyrics-Viet-v3 es un modelo de reconocimiento automatico del habla (ASR) especializado en la transcripcion de letras de canciones en vietnamita. Se trata de un ajuste fino (fine-tuning) del modelo Qwen3-ASR-0.6B, publicado por el usuario sunbv56 y cuantizado a formato GGUF por mradermacher para facilitar su despliegue en entornos con recursos limitados. El modelo resuelve el problema concreto de transcribir letras cantadas en vietnamita, una tarea especialmente dificil para los sistemas ASR genericos debido a la presencia de musica de fondo, efectos vocales y variaciones prosodicas.

Con aproximadamente 596 millones de parametros, el modelo se posiciona en la gama de ASR ligero, lo que permite su ejecucion en hardware de consumo. Su relevancia actual radica en que combina la arquitectura Qwen3 con un entrenamiento especifico sobre datasets de canciones vietnamitas, ofreciendo una alternativa especializada frente a modelos ASR multilingues de proposito general. La version cuantizada distribuida por mradermacher incluye un abanico de cuantizaciones que van desde Q2_K (0,4 GB) hasta f16 (1,3 GB), ademas de un componente multimodal mmproj para el procesamiento de audio.

La licencia Apache 2.0 facilita su uso comercial, aunque su especializacion en un unico idioma y dominio limita su aplicabilidad fuera de la transcripcion de letras de canciones en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en Qwen3-ASR-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-ASR-0.6B, un transformer encoder-decoder disenado para reconocimiento automatico del habla. El ajuste fino fue realizado por sunbv56 sobre dos datasets especificos de canciones vietnamitas: `sunbv56/song_dataset_training_20s_cleaned` y `sunbv56/song_dataset_v2`. Estos datasets parecen contener segmentos de audio de aproximadamente 20 segundos con sus transcripciones correspondientes, orientados especificamente a letras de canciones.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El proceso de cuantizacion realizado por mradermacher es estatico (no se han generado cuantizaciones ponderadas/imatrix), e incluye un componente mmproj en dos variantes (Q8_0 y f16) que actua como suplemento multimodal para el procesamiento de las entradas de audio. El modelo base conserva los tags de transformers y es compatible con endpoints, lo que sugiere integracion con infraestructuras de inferencia estandar.

## Capacidades

- Reconocimiento automatico del habla (ASR) especializado en vietnamita.
- Transcripcion de letras de canciones con musica de fondo.
- Procesamiento de audio mediante el componente multimodal mmproj.
- Generacion de texto a partir de audio (pipeline conversacional segun los tags).
- Compatibilidad con endpoints de inferencia estandar (tag `endpoints_compatible`).
- Soporte de cuantizaciones multiples para despliegue en diversos entornos.
- Capacidad multilingue limitada: unicamente vietnamita.

## Casos de uso

- Transcripcion de letras de canciones vietnamitas: el modelo esta especificamente entrenado sobre datasets de canciones, por lo que puede generar transcripciones de audio musical con musica de fondo, una tarea donde los ASR genericos suelen fallar.
- Generacion de subtitulos para videoclips musicales: integrado en un pipeline de procesamiento de video, permite obtener subtitulos sincronizados de canciones vietnamitas para plataformas de streaming o redes sociales.
- Catalogacion y busqueda de musica: transcribir letras para indexar bibliotecas musicales y habilitar busquedas por contenido lirico en servicios de musica vietnamitas.
- Karaoke automatizado: generar la letra alineada temporalmente para sistemas de karaoke, aprovechando la especializacion del modelo en voces cantadas.
- Analisis de contenido musical para la industria: extraer letras para analisis de tendencias, deteccion de tematicas o moderacion de contenido en plataformas vietnamitas.
- Investigacion en ASR musical: servir como modelo de referencia para estudiar el rendimiento de sistemas ASR en dominios musicales y en vietnamita, un idioma con recursos limitados.
- Despliegue en dispositivos de borde: gracias a su tamano de 0,6B y las cuantizaciones desde 0,4 GB, puede ejecutarse en dispositivos con recursos limitados para transcripcion local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en cuantizaciones Q2_K a Q4_K_M; 0,6-0,7 GB en Q6_K y Q8_0; 1,3 GB en f16. El componente mmproj anade 0,3-0,5 GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionaran sin problema, aunque el modelo es tan pequeno que el hardware de gama alta no aporta ventajas significativas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en hardware moderno, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Lyrics-Viet-v3 (este) | 596 M | no disponible | vietnamita | apache-2.0 | GGUF, safetensors |
| Whisper small | 244 M | 30 s de audio | multilingue (99 idiomas) | MIT | safetensors, GGUF |
| Whisper medium | 769 M | 30 s de audio | multilingue (99 idiomas) | MIT | safetensors, GGUF |
| Qwen3-ASR-0.6B (base) | 596 M | no disponible | multilingue | apache-2.0 | safetensors |

La comparativa se limita a caracteristicas estructurales, ya que no se dispone de datos de rendimiento comparativos en la informacion proporcionada. Frente a Whisper, este modelo sacrifica cobertura multilingue a cambio de especializacion en letras de canciones vietnamitas. Frente al modelo base Qwen3-ASR-0.6B, anade el ajuste fino sobre el dominio musical y el idioma vietnamita.

## Limitaciones y advertencias

- Especializacion extrema: solo soporta vietnamita y esta entrenado para letras de canciones, por lo que su rendimiento en habla conversacional generica o en otros idiomas sera previsiblemente deficiente.
- Riesgo de alucinacion: como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas, especialmente con audio de baja calidad o musica muy ruidosa.
- Sesgos del dataset: al entrenarse sobre datasets especificos de canciones, puede presentar sesgos hacia los generos, artistas o estilos presentes en dichos datos.
- Contexto no documentado: se desconoce la longitud maxima de audio que puede procesar en una sola pasada, lo que limita la planificacion de pipelines de inferencia.
- Cuantizaciones estaticas: no hay cuantizaciones ponderadas/imatrix disponibles, lo que puede implicar una perdida de calidad mayor en las cuantizaciones bajas (Q2_K, Q3_K) frente a alternativas ponderadas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las licencias de los datasets de entrenamiento originales, no documentadas en la informacion disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento real del modelo, por lo que se recomienda una evaluacion propia antes de usarlo en produccion.
- Modelo cuantizado por terceros: la cuantizacion la realiza mradermacher, no el autor original; la calidad de las cuantizaciones no esta verificada en la informacion disponible.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Qwen3-ASR-0.6B-Lyrics-Viet-v3-GGUF
- Modelo base original: https://huggingface.co/sunbv56/Qwen3-ASR-0.6B-Lyrics-Viet-v3
- Dataset de entrenamiento 1: https://huggingface.co/datasets/sunbv56/song_dataset_training_20s_cleaned
- Dataset de entrenamiento 2: https://huggingface.co/datasets/sunbv56/song_dataset_v2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3-ASR-0.6B-Lyrics-Viet-v3-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
