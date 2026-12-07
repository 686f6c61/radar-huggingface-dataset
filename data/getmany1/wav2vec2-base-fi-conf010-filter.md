# GetmanY1/wav2vec2-base-fi-conf010-filter

## Resumen

wav2vec2-base-fi-conf010-filter es un modelo de representacion del habla (speech SSL) basado en wav2vec 2.0 Base, preentrenado de forma auto-supervisada sobre audio en finlandes por Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad de Aalto, junto con el Instituto Nacional Audiovisual de Finlandia (KAVI/KUVI). No es un modelo de reconocimiento automatico del habla (ASR) listo para usar: es un extractor de representaciones acusticas que debe afinarse con datos transcritos para tareas posteriores.

El checkpoint forma parte de un ablation de filtrado de datos descrito en el articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL" (arXiv:2610.13102). En concreto, este modelo corresponde al punto de operacion con filtrado por confianza ASR y umbral tau = -0.10, que conserva 471.000 horas (el 53% de los datos deduplicados) y obtiene los mejores resultados del ablation. La relevancia es metodologica: demuestra que un filtrado agresivo por confianza del transcriptor ASR mejora la calidad de las representaciones frente a no filtrar o filtrar con umbrales mas laxos.

Arquitectura transformer de 12 capas, 768 dimensiones de modelo y 3072 de feed-forward, con 95 millones de parametros. La model card advierte explicitamente de que para uso general conviene emplear los modelos principales del articulo y que este checkpoint existe para comparacion dentro del ablation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer, 12 capas, 768 / 3072) |
| Parametros totales | 95.044.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la convolucion de extraccion de features, no documentada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint.pt original de fairseq |
| Frecuencia de muestreo | 16 kHz mono |
| Normalizacion de entrada | do_normalize=False |
| Cabecera CTC / tokenizer | no incluye |
| Tamano del repo | 0,8 GB |
| Descargas | 53 |

## Arquitectura y entrenamiento

wav2vec 2.0 Base es un modelo auto-supervisado que combina un extractor convolucional de features con un transformer de 12 capas (768/3072). El preentrenamiento se realiza enmascarando fragmentos de la representacion latente y resolviendo una tarea contrastiva con quantizacion discreta de los objetivos, sin necesidad de transcripciones. El modelo resultante produce representaciones acusticas contextualizadas que se afinan posteriormente con una cabecera CTC o attention para ASR.

Los datos de preentrenamiento proceden del archivo de television y radio de la agencia finlandesa de artes y cultura KUVI (antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Todo el audio paso por deteccion de actividad de voz (VAD) y deduplicacion basada en transcripcion; despues se aplico filtrado por confianza ASR con umbral tau = -0.10, conservando 471.000 horas (53%). El entrenamiento consistio en 125.000 actualizaciones con learning rate 6e-4, procesando aproximadamente 3 minutos de audio por GPU en 512 GPU. El codigo y las configuraciones estan en el repositorio aalto-speech/large-scale-monolingual-speech-foundation-models.

## Capacidades

- Extraccion de representaciones acusticas auto-supervisadas para audio en finlandes a 16 kHz.
- Base para fine-tuning en reconocimiento automatico del habla (ASR) con datos transcritos.
- Base para otras tareas de habla derivadas: identificacion de hablante, clasificacion de emociones o deteccion de palabras clave, previo fine-tuning.
- Produccion de embeddings contextualizados de audio para pipelines de analisis o indexado.
- Soporte multilingue: limitado al finlandes (entrenado solo con datos en fi).
- No incluye tool calling, function calling, capacidades de agente, vision ni audio generativo.
- No incluye tokenizer ni cabecera CTC; no genera transcripciones directamente.

## Casos de uso

- Fine-tuning para ASR en finlandes: partir de este checkpoint y anadir una cabecera CTC o un decodificador sobre un corpus transcrito; el modelo ya ha visto 471.000 horas de audio de broadcast finlandes, lo que reduce la cantidad de datos supervisados necesarios.
- Transcripcion de archivos de radio y television: el preentrenamiento con audio de KUVI lo hace especialmente adecuado para dominios de broadcast con ruido, musica de fondo y habla espontanea.
- Investigacion en filtrado de datos SSL: usar este checkpoint como referencia del punto tau = -0.10 para reproducir o comparar el ablation del articulo.
- Extraccion de embeddings para busqueda y recuperacion de audio: generar representaciones de fragmentos y alimentar un indice vectorial para busqueda semantica en archivos audiovisuales finlandeses.
- Reconocimiento de hablante y diarizacion: afinar las representaciones con etiquetas de hablante para segmentar reuniones o programas con multiples interlocutores.
- Analisis de corpus parlamentario: el modelo ha visto el corpus del Parlamento finlandes, por lo que es una base razonable para transcripcion y analisis de sesiones parlamentarias.
- Evaluacion comparativa de tecnicas de filtrado: servir como linea base en experimentos academicos sobre seleccion de datos para modelos del habla.

## Benchmarks y rendimiento

Resultados del ablation del articulo (WER en validacion, %, tras fine-tuning sobre el conjunto transcrito de 4.600 horas). LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice.

| Filtro de datos | Conservado | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicacion) | 100% | 22,57 | 16,19 | 14,59 | 13,65 |
| Identificacion de idioma | 73% | 20,49 | 15,49 | 12,24 | 12,45 |
| Confianza, tau = -0.30 | 78% | 21,52 | 18,75 | 12,92 | 13,00 |
| Confianza, tau = -0.25 | 76% | 20,50 | 15,14 | 12,70 | 12,59 |
| Confianza, tau = -0.20 | 72% | 20,00 | 15,37 | 12,00 | 12,64 |
| Confianza, tau = -0.15 | 66% | 19,94 | 14,89 | 11,78 | 11,81 |
| Confianza, tau = -0.10 (este modelo) | 53% | 19,92 | 14,34 | 11,70 | 11,67 |

Este checkpoint obtiene el mejor WER en las cuatro metricas del ablation, con una reduccion de 2,65 puntos en LP, 1,85 en FP, 2,89 en CV y 1,98 en FLEURS respecto al modelo sin filtrado.

## Requisitos de hardware

- Inferencia del modelo base (solo extraccion de features): menos de 1 GB de VRAM en fp32 para el modelo de 95M de parametros; cabe con holgura en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para audio corto.
- Fine-tuning completo: requiere GPU con al menos 16-24 GB para lotes moderados de audio de varios segundos; el articulo uso 512 GPU para el preentrenamiento, pero el fine-tuning es mucho mas asequible.
- Despliegue: compatible con la libreria transformers; para produccion con alto throughput, exportacion a ONNX o TorchScript y servicio con un runtime de inferencia generico. No es un modelo generativo, por lo que vLLM o llama.cpp no aplican.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: 0,8 GB el repositorio completo, incluyendo pesos safetensors y checkpoint fairseq.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GetmanY1/wav2vec2-base-fi-conf010-filter | 95M | no disponible | fi | Apache 2.0 | Ablation de filtrado; mejor WER del articulo |
| Modelos principales del articulo (coleccion wav2vec2-fi-471k) | 95M (Base) | no disponible | fi | Apache 2.0 | Recomendados por el autor para uso general |
| wav2vec2-base original (Facebook/Meta) | 95M | no disponible | multilingue (entrenado en ingles principalmente) | Apache 2.0 | Referencia generica; no especializado en finlandes |
| XLS-R (Meta) | 300M-2B | no disponible | 128 idiomas | CC-BY-NC 4.0 | Multilingue; licencia no comercial |

## Limitaciones y advertencias

- No es un modelo ASR listo para usar: carece de tokenizer y de cabecera CTC; requiere fine-tuning supervisado.
- El autor recomienda usar los modelos principales del articulo para uso general; este checkpoint existe para comparacion dentro del ablation.
- Entrenado exclusivamente con audio en finlandes; su rendimiento en otros idiomas no esta documentado y probablemente sea pobre.
- Al ser un modelo auto-supervisado, puede heredar sesgos de los datos de broadcast (registros formales, variedades dialectales sobrerrepresentadas o infrarrepresentadas, desequilibrios de genero y edad en hablantes).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el fine-tuning posterior puede producir transcripciones incorrectas en audio ruidoso o con acentos no vistos.
- La licencia Apache 2.0 permite uso comercial, pero el origen de los datos (archivo audiovisual publico y corpus parlamentario) puede imponer condiciones adicionales segun la jurisdiccion.
- El umbral tau = -0.10 descarta el 47% de los datos deduplicados; el modelo puede tener menor cobertura de dominios acusticos minoritarios presentes en la parte descartada.
- No se documentan requisitos de contexto maximo ni comportamiento con audio de muy larga duracion; la segmentacion es responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf010-filter
- Coleccion de modelos principales del articulo: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Articulo: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
