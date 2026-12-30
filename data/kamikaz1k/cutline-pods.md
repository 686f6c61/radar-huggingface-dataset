# kamikaz1k/cutline-pods

## Resumen

Cutline Pods es un paquete de dos detectores de blasfemias en ingles pensados para ejecutarse en el propio dispositivo (on-device) dentro de Cutline Pods, un reproductor de pódcasts para iPhone. Cada detector consume un flujo de voz en tiempo real y marca fragmentos de audio para aplicar silenciados (bleep o mute) sobre la grabación original. Lo publica el autor kamikaz1k en Hugging Face y deriva de NVIDIA Nemotron 3.5 ASR Streaming 0.6B, adaptado a partir de la conversión MLX de mlx-community.

El valor diferencial del paquete es la comparación explícita de dos compromisos entre latencia y precisión: una variante Nemotron de 399 MB con pesos en 4 bits, clasificador acústico, una segunda comprobación 240 ms después y verificación sobre transcripción en streaming; y una variante "Tuned 20 ms" de 1,18 GB con encoder en FP16, las 24 capas de voz ajustadas y cuatro fases de entrada escalonadas. La documentación incluye un estudio de temporización sobre 938 palabras marcadas bajo plazos de tiempo real simulados, con resultados diferenciados para 100, 250 y 500 ms de lookahead.

Es relevante porque ilustra una práctica creciente: adaptar modelos de reconocimiento de voz a tareas de clasificación de eventos con restricciones duras de latencia en móvil, usando Metal y un runtime propio, sin servicio en la nube. La publicación es una release de solo inferencia (archivos binarios y documentación), no un modelo entrenado desde cero, y el repositorio ocupa 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Nemotron 3.5 ASR Streaming 0.6B (encoder de voz con 24 capas de voz en la variante ajustada); runtime Metal propio de Cutline |
| Parametros totales | No disponible (modelo base de 0,6 B; la variante Nemotron usa pesos de 4 bits y ocupa 399 MB, la variante Tuned 20 ms ocupa 1,18 GB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio en streaming; lookahead configurable de 100, 250 y 500 ms) |
| Tipos de cuantizacion | 4 bits (variante Nemotron) y FP16 (encoder de la variante Tuned 20 ms) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Open Model License (campo `license: other`) |
| Formato de pesos | Binarios propios de Cutline (`NemoStream.bin`, `NemoRapid.bin`) con mapa de tensores JSON asociado |
| Pipeline en Hugging Face | `audio-classification` |
| Inferencia en Hugging Face | Desactivada (`inference: false`) |
| Tamano del repositorio | 1,6 GB |
| Modelo base | `mlx-community/nemotron-3.5-asr-streaming-0.6b` (a su vez de `nvidia/nemotron-3.5-asr-streaming-0.6b`) |
| Fecha de creacion / actualizacion | 2026-12-30 / 2026-12-30 |

## Arquitectura y entrenamiento

Los detectores parten de NVIDIA Nemotron 3.5 ASR Streaming 0.6B, un modelo de reconocimiento de voz en streaming de 0,6 mil millones de parámetros, y de la conversión MLX publicada por mlx-community. Sobre esa base, Cutline construye dos cabezas de clasificación de palabras malsonantes: la variante Nemotron combina un clasificador acústico con pesos en 4 bits, una segunda comprobación 240 ms después de la decisión inicial y una verificación sobre la transcripción generada en streaming. La variante Tuned 20 ms emplea un encoder en FP16 con las 24 capas de voz ajustadas y cuatro fases de entrada escalonadas que permiten clasificar antes, con una cadencia de decisión de 20 ms.

El ajuste de la variante de 20 ms se realizó con 30.768 extractos de entrenamiento del conjunto NaturalVoices VC 870 h (JHU-SmileLab), que contienen 8.268 ocurrencias objetivo con marcas temporales. La documentación indica que el protocolo del experimento está descrito en `docs/CADENCE20_PROTOCOL.md` y que las créditos de grabación están en el repositorio de NaturalVoices. No se detalla en la información disponible si hubo fases de RLHF, DPO u otras técnicas de alineación, ni la composición completa del dataset más allá de las cifras citadas. La inferencia se ejecuta íntegramente con un runtime Metal personalizado de Cutline: cada binario necesita su mapa de tensores JSON y sus reglas de decisión correspondientes.

## Capacidades

- Detección de palabras malsonantes en inglés sobre flujo de voz continuo, con salida de marcas temporales para silenciar o aplicar bleep.
- Clasificación acústica de eventos de habla, no solo transcripción: los detectores emiten decisiones por fragmento con cadencia de 20 ms en la variante ajustada.
- Verificación en dos etapas: chequeo acústico inicial más comprobación diferida a 240 ms y validación sobre transcripción en streaming (variante Nemotron).
- Operación en tiempo real con lookahead configurable: 100, 250 y 500 ms evaluados en el estudio de temporización.
- Ejecución completamente local en iPhone mediante Metal, sin envío de audio a servidores.
- Soporte de cinco clases de palabras inglesas en la evaluación publicada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de vídeo; la única modalidad de entrada es audio.

## Casos de uso

- Silenciado automático de pódcasts pregrabados: el reproductor procesa el episodio antes de la reproducción y aplica cortes o bleeps sobre la grabación original, con la ventaja de que hay presupuesto de latencia amplio y se puede usar la variante Nemotron a 500 ms de lookahead.
- Filtrado en directo durante la reproducción en streaming: la variante Tuned 20 ms a 250 ms de lookahead logra 602 de 938 aciertos a tiempo, lo que permite editar la señal mientras suena sin una espera perceptible para el oyente.
- Control parental en un reproductor móvil: el procesamiento local en el iPhone evita que el audio salga del dispositivo, algo relevante para contenido escuchado por menores.
- Herramienta de accesibilidad y control de contenido para emisoras o agregadores: permite aplicar políticas de lenguaje sensible a catálogos de audio sin subir los archivos a un servicio externo.
- Investigación en clasificación de eventos de voz con restricciones de latencia: el protocolo y el estudio de temporización sirven como referencia reproducible para comparar compromisos entre lookahead y tasa de detección.
- Evaluación de técnicas de ajuste fino parcial: la variante Tuned 20 ms documenta un ajuste de las 24 capas de voz sobre 30.768 extractos, útil como caso práctico para quien adapte modelos ASR a tareas de clasificación.
- Prototipado de editores de audio con marcas temporales: los mapas JSON de tensores y reglas de decisión permiten integrar las marcas en un pipeline de edición posterior (corte, fundido, bleep).

## Benchmarks y rendimiento

El estudio de temporización evalúa 938 palabras marcadas bajo plazos de tiempo real simulados. Un acierto requiere coincidir con la clase de palabra y cubrir el resto de la palabra tras el primer fonema; ocho palabras sin frontera exigían cobertura completa. El cálculo incluye el tiempo de procesamiento y una rejilla de edición de 10 ms.

| Lookahead | Nemotron a tiempo | Tuned 20 ms a tiempo |
|---|---:|---:|
| 100 ms | 10 / 938 | 156 / 938 |
| 250 ms | 412 / 938 | 602 / 938 |
| 500 ms | 741 / 938 | 700 / 938 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Los datos anteriores son mediciones de investigación sobre un conjunto de evaluación reutilizado y no garantizan el rendimiento en un programa, acento o dispositivo nuevos.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon y iPhone con Metal; la documentación describe la instalación mediante Xcode, firma y despliegue en iPhone.
- Variante Nemotron: 399 MB en disco con pesos de 4 bits (`NemoStream.bin` y `NemoStream.json`).
- Variante Tuned 20 ms: 1,18 GB en disco con encoder en FP16 (`NemoRapid.bin` y `NemoRapid.json`).
- Descarga total del paquete: aproximadamente 1,58 GB, verificado con tamaños y hashes SHA-256 por `podcasts/Scripts/prepare-models.sh --restore`.
- No se documenta el requisito de memoria unificada ni el modelo concreto de iPhone o Mac recomendado; no disponible.
- No se contemplan opciones de despliegue estándar como vLLM, llama.cpp, Ollama o TGI: el paquete solo funciona con el runtime Metal propio de Cutline y requiere el mapa JSON y las reglas de decisión emparejados con cada binario.
- Latencia y throughput: el estudio de temporización mide el cumplimiento de plazos por lookahead (100, 250 y 500 ms) con una rejilla de edición de 10 ms, pero no publica valores de latencia por fotograma ni de throughput (palabras o segundos de audio por segundo de proceso); no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cutline Pods (Nemotron 399 MB) | Clasificador de palabras malsonantes en streaming | No disponible (base 0,6 B) | Lookahead 100-500 ms | NVIDIA Open Model License | Hugging Face, solo inferencia local con runtime Metal propio |
| Cutline Pods (Tuned 20 ms, 1,18 GB) | Clasificador de palabras malsonantes en streaming | No disponible (base 0,6 B) | Cadencia de decisión 20 ms; lookahead 100-500 ms | NVIDIA Open Model License | Hugging Face, solo inferencia local con runtime Metal propio |
| nvidia/nemotron-3.5-asr-streaming-0.6b | ASR en streaming | 0,6 B | No disponible en la información proporcionada | NVIDIA Open Model License | Hugging Face |
| mlx-community/nemotron-3.5-asr-streaming-0.6b | Conversión MLX del anterior | 0,6 B | No disponible en la información proporcionada | Heredada del modelo base | Hugging Face |

No se dispone de otros detectores de blasfemias en streaming comparables en la información suministrada; no disponible.

## Limitaciones y advertencias

- Evaluación limitada a cinco clases de palabras inglesas; no hay evidencia de generalización a otros idiomas, dialectos o acentos.
- Solo se admite inglés (`en`); el uso en otro idioma no está soportado.
- Los resultados del estudio de temporización proceden de un conjunto de evaluación reutilizado y no garantizan rendimiento en un programa, acento o dispositivo nuevos.
- Riesgo explícito de falsos positivos y negativos: los detectores pueden cortar voz limpia, dejar una apertura audible o no detectar la palabra. A 100 ms de lookahead incluso el mejor detector falla la mayoría de los objetivos (156 de 938).
- No debe usarse como única salvaguarda para audiencias sensibles; la propia documentación lo advierte.
- Licencia NVIDIA Open Model License: hay que conservar la licencia, el archivo de atribución y cambios (`Notice.txt`) y los checksums (`manifest.json`) al redistribuir. Las condiciones concretas de uso comercial deben revisarse en el texto de la licencia.
- Acoplamiento fuerte al runtime propietario de Cutline: los binarios no son compatibles con motores de inferencia estándar y requieren el mapa de tensores JSON y las reglas de decisión emparejados.
- La release contiene únicamente archivos de inferencia y documentación; no se publican pesos en safetensors ni el código de entrenamiento completo.
- No se documentan sesgos específicos más allá de los propios de un modelo entrenado predominantemente con voz inglesa de NaturalVoices.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kamikaz1k/cutline-pods
- Modelo base en NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversión MLX del modelo base: https://huggingface.co/mlx-community/nemotron-3.5-asr-streaming-0.6b/tree/e550040c0478027ed679b2b6b0d055502c103663
- Repositorio de Cutline: https://github.com/kamikaz1k/cutline
- Instrucciones del reproductor de pódcasts: https://github.com/kamikaz1k/cutline/blob/main/podcasts/README.md
- Resultados del reproductor y cortes falsos: https://github.com/kamikaz1k/cutline/blob/main/podcasts/Tuned.md
- Protocolo del experimento de 20 ms: https://github.com/kamikaz1k/cutline/blob/main/docs/CADENCE20_PROTOCOL.md
- Demo del estudio de temporización: https://huggingface.co/spaces/kamikaz1k/cutline
- Dataset NaturalVoices VC 870 h: https://huggingface.co/datasets/JHU-SmileLab/NaturalVoices_VC_870h
- Créditos de grabación de NaturalVoices: https://github.com/Lab-MSP/NaturalVoices/blob/main/audio_license.csv
- Licencia NVIDIA Open Model License: https://huggingface.co/kamikaz1k/cutline-pods/blob/main/NVIDIA-License.txt
