# JiaZihan1/SoccerNarrate-7B

## Resumen

SoccerNarrate-7B es un modelo multimodal de vision-lenguaje especializado en la generacion de comentarios deportivos en tiempo real para partidos de futbol. Lo desarrolla el grupo MCG-NJU (Multimedia Computing Group de la Universidad de Nanjing), y se presenta como el checkpoint oficial del articulo "SoccerNarrate: Event-Grounded Streaming Soccer Commentary with Macro-Window Preference Alignment", aceptado en NeurIPS 2026. El modelo parte de Qwen2.5-VL-7B-Instruct y se ajusta mediante SFT sobre el dataset SoccerNarrate-Data, seguido de una etapa de alineacion de preferencias denominada Macro-Window Preference Alignment (MWPA).

El problema que resuelve es concreto: generar narracion anclada a eventos (goles, faltas, saques, cambios) a partir de video de partido completo sin recortar, manteniendo inferencia en streaming a 2 FPS con una latencia inferior a 0,3 segundos por respuesta en una NVIDIA H100. Frente al checkpoint SFT intermedio, la alineacion MWPA practicamente duplica las metricas de recuperacion de eventos (Class Recall de 34,6 a 71,8; Overall F1 de 35,3 a 54,4), lo que lo convierte en una referencia especifica para narracion deportiva automatica.

Es relevante ahora porque aborda un escenario de video long-form en streaming que los VLM generalistas no cubren bien: procesar un partido completo en tiempo real, con anclaje temporal fino y sin ventanas pre-segmentadas. Su licencia MIT y su base Qwen2.5-VL facilitan la reproducibilidad y la integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen2.5-VL), ajuste supervisado + alineacion de preferencias (MWPA) |
| Parametros totales | 7B (repo de 16,6 GB; el campo safetensors reporta 848.896, dato no consistente con el tamano del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | video-text-to-text |
| Libreria | transformers |
| Frecuencia de inferencia | 2 FPS (streaming a nivel de segundo) |
| Latencia reportada | < 0,3 s por respuesta en 1x NVIDIA H100 |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Dataset de entrenamiento | JiaZihan1/SoccerNarrate-Data |
| Fecha de publicacion | 2026-11-23 |

## Arquitectura y entrenamiento

SoccerNarrate-7B hereda la arquitectura de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un encoder visual con un decoder de lenguaje y que procesa video como secuencia de frames con marcas temporales. Sobre esa base, el equipo aplica un ajuste supervisado (SFT) con el dataset SoccerNarrate-Data, orientado a generar comentarios anclados a eventos sobre partidos completos sin recortar, y despues una etapa de alineacion de preferencias llamada Macro-Window Preference Alignment (MWPA). La model card no detalla el volumen de tokens, la composicion exacta del dataset ni el algoritmo de optimizacion de preferencias empleado (DPO u otro), aunque la etiqueta `dpo` aparece entre los tags del repositorio.

La innovacion tecnica principal es el diseno de streaming: el modelo mantiene inferencia a 2 FPS con procesamiento a nivel de segundo, lo que permite consumir un partido en curso frame a frame en lugar de exigir clips pre-segmentados. La alineacion MWPA opera sobre ventanas macro, es decir, sobre segmentos amplios de partido, para corregir la tendencia del modelo SFT a omitir eventos o a generar narracion generica. El resultado medido en SoccerNarrate-Eval (45 partidos completos) es un salto sustancial en recuperacion y precision de clases de evento respecto al checkpoint SFT.

## Capacidades

- Generacion de comentario deportivo en ingles a partir de video de futbol sin recortar.
- Deteccion y narracion de eventos anclados temporalmente (goles, faltas, saques, cambios, etc., segun las clases del benchmark).
- Procesamiento de video en streaming a 2 FPS con latencia inferior a 0,3 s por respuesta en H100.
- Comprension de video long-form (partido completo) sin necesidad de segmentacion previa.
- Salida en formato de subtitulos WebVTT (`.vtt`) mediante el script de inferencia oficial.
- Capacidades heredadas de Qwen2.5-VL-7B-Instruct (comprension imagen-texto, grounding visual), aunque el ajuste esta orientado a la tarea de narracion.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Retransmision deportiva automatizada: el modelo consume el video del partido en directo a 2 FPS y genera comentario sincronizado en ingles, util para ligas menores o categorias sin equipo de narradores.
- Generacion de subtitulos y transcripciones deportivas: la salida `.vtt` permite publicar resumenes accesibles de partidos completos sin intervencion manual.
- Indexacion y busqueda de eventos: al anclar la narracion a marcas temporales, se pueden construir indices de momentos clave (goles, faltas) para plataformas de video bajo demanda.
- Analisis post-partido: procesar grabaciones completas para extraer una cronologia narrada de eventos que alimente informes tecnicos o resumenes editoriales.
- Investigacion en video long-form: sirve como baseline reproducible (licencia MIT, codigo y dataset publicos) para estudiar narracion en streaming y alineacion de preferencias sobre video.
- Prototipos de segunda pantalla: integrar el modelo en aplicaciones que ofrecen comentario alternativo o enriquecido mientras el usuario ve el partido.
- Generacion de clips comentados: combinar la salida temporal con herramientas de corte para producir highlights narrados automaticamente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SoccerNarrate-Eval (45 partidos completos):

| Modelo | Class Recall | Overall Recall | Class Precision | Overall Precision | Class F1 | Overall F1 |
|---|---|---|---|---|---|---|
| SoccerNarrate-7B-SFT | 34,6 | 30,3 | 31,5 | 42,3 | 30,0 | 35,3 |
| SoccerNarrate-7B (final) | 71,8 | 61,3 | 38,5 | 48,8 | 46,9 | 54,4 |

No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros VLM de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 7B en precision completa (bf16) se requiere del orden de 16 GB solo para pesos, mas el encoder visual y el buffer de frames de video.
- GPU recomendadas: NVIDIA H100 (configuracion de referencia con latencia < 0,3 s por respuesta); GPUs con 24 GB o mas (A100, L40S, RTX 4090) son candidatas razonables para el mismo modelo en bf16, aunque la latencia no esta verificada en la model card.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion, para la que no se publican pesos pre-cuantizados.
- Opciones de despliegue: transformers y el repositorio oficial `streaming-vlm` (script `inference.py`); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados. Soporte de vLLM, llama.cpp u Ollama: no disponible.
- Latencia y throughput: < 0,3 s por respuesta a 2 FPS en 1x H100 segun la model card; sin datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoccerNarrate-7B | 7B | no disponible | Narracion de futbol en streaming | MIT | Hugging Face, codigo y dataset publicos |
| SoccerNarrate-7B-SFT | 7B | no disponible | Narracion de futbol en streaming | MIT | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible | VLM generalista imagen/video-texto | no disponible en la informacion | Hugging Face |

No se dispone de otros modelos comparables de narracion deportiva en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para futbol; su rendimiento fuera de ese dominio no esta caracterizado.
- Solo ingles: no se declaran capacidades multilingues, por lo que la narracion en castellano no esta soportada de forma fiable.
- Riesgo de alucinacion: como todo VLM generativo, puede narrar eventos no presentes en el video o desincronizar marcas temporales, especialmente en jugadas ambiguas o con oclusiones.
- Precision de clase moderada: la Class Precision final es 38,5, lo que indica falsos positivos en la deteccion de eventos; conviene validar la salida en produccion.
- Dependencia de infraestructura: el flujo de streaming requiere el repositorio `streaming-vlm` y una GPU con capacidad suficiente; la latencia reportada se mide en H100 y no esta verificada en otras GPUs.
- Inconsistencia en metadatos: el campo safetensors reporta 848.896 parametros frente a un repo de 16,6 GB, lo que sugiere un error de publicacion que conviene verificar antes de desplegar.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-VL tiene su propia licencia que debe revisarse por separado.
- Sin datos publicados sobre sesgos, contexto maximo ni cuantizaciones validadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JiaZihan1/SoccerNarrate-7B
- Checkpoint SFT: https://huggingface.co/JiaZihan1/SoccerNarrate-7B-SFT
- Dataset: https://huggingface.co/datasets/JiaZihan1/SoccerNarrate-Data
- Articulo (arXiv): https://arxiv.org/abs/2611.32153
- Pagina del proyecto: https://mcg-nju.github.io/SoccerNarrate/
- Codigo: https://github.com/MCG-NJU/SoccerNarrate
- Coleccion: https://huggingface.co/collections/MCG-NJU/soccernarrate-6b03e5ec4b39ad06088131d2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
