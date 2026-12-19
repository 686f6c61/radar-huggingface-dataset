# mmalicki/pl-asr-stabletoken-4m9-raw

## Resumen

Polish StableToken ASR · 4.89M es un modelo acústico experimental de reconocimiento automático del habla (ASR) en polaco, desarrollado por el usuario mmalicki, que opera sobre secuencias de identificadores discretos de Tencent StableToken (25 Hz, 8192 valores) en lugar de sobre audio PCM. El modelo se ha entrenado desde cero para transcripción en streaming con una arquitectura CTC (Connectionist Temporal Classification) de 4,89 millones de parámetros.

Su relevancia radica en que explora una representación tokenizada del audio como entrada para ASR, lo que reduce la longitud de la secuencia (25 Hz frente a 16 kHz de PCM) y facilita el despliegue en streaming. Es un experimento de etiquetas brutas ("raw-label") con referencias normalizadas sin filtrado adicional de calidad.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye el checkpoint `best.pt` publicado, por lo que no es directamente ejecutable sin dicho artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CTC con 8 bloques de convolución corta de doble puerta (double-gated short convolution) y 4 bloques de atención con query agrupada (GQA); atención bidireccional dentro de chunks alineados de 10 IDs y 120 tokens de contexto previo por capa |
| Parametros totales | 4,89 M (4.89M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 120 tokens previos por capa de atención; lookahead máximo dentro de chunk de 360 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, `resume.pt`) |

## Arquitectura y entrenamiento

El modelo es un encoder CTC que procesa secuencias de IDs StableToken (25 Hz, vocabulario de 8192 valores) en lugar de muestras de audio PCM. La arquitectura combina ocho bloques de convolución corta con doble puerta y cuatro bloques de atención con query agrupada (GQA). Cada capa de atención ve 120 tokens precedentes y atiende de forma bidireccional dentro de cada chunk alineado de 10 IDs, con un lookahead máximo dentro del chunk de 360 ms (sin contar la tokenización del audio ni el retardo de emisión CTC).

El entrenamiento está planificado a dos épocas, con snapshots en `checkpoints/` cada 50.000 actualizaciones y en los límites de época. Se emplea una pérdida CTC auxiliar a nivel de carácter tras el bloque tres, que se omite en inferencia. Los datos provienen de múltiples fuentes identificadas por códigos: 13 YODAS3, 17 WorldSpeech, 18 YODAS Granary, 19 LUNA, 20 MC, 21 VoxPopuli, 23 Common Voice 27, 26 PELCRA, 27 BIGOS y 28 Eskulap. La validación interna usa muestras por fuente y no constituye un benchmark. Se excluyen objetivos vacíos y objetivos no factibles para CTC.

## Capacidades

- Reconocimiento automático del habla en polaco sobre secuencias de IDs StableToken (no sobre PCM directamente).
- Decodificación en streaming mediante la clase `Stream`, que procesa los IDs en bloques de 10.
- Emisión CTC a nivel de carácter con decodificación posterior mediante SentencePiece (`pl.model`).
- Atención bidireccional limitada a chunks de 10 IDs con lookahead máximo de 360 ms.
- No se documentan capacidades de tool calling, agentes, visión, audio directo, razonamiento multi-paso ni multilingüismo más allá del polaco.

## Casos de uso

- Transcripción en streaming de audio polaco: el modelo procesa IDs StableToken en bloques de 10 con un lookahead acotado de 360 ms, lo que permite emitir texto parcial mientras llega el audio.
- Integración en pipelines de ASR con representación tokenizada: al consumir IDs StableToken en lugar de PCM, encaja en arquitecturas donde el frontend de audio ya produce tokens discretos a 25 Hz.
- Investigación sobre ASR con entradas discretas: sirve como referencia experimental para comparar representaciones tokenizadas frente a espectrogramas o PCM en tareas CTC.
- Prototipado de transcripción de bajo coste computacional: con 4,89 M de parámetros, el modelo es ligero y puede ejecutarse en CPU para experimentos.
- Evaluación de decodificación CTC con SentencePiece: útil para estudiar el efecto de la pérdida CTC auxiliar a nivel de carácter y la segmentación en palabras.
- Base para experimentos de filtrado de calidad de etiquetas: al ser el experimento "raw-label", permite comparar contra variantes con filtrado adicional de referencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que la validación interna usa muestras por fuente y que no es un benchmark; no se proporcionan cifras de CER ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño de 4,89 M de parámetros; no se proporcionan cifras concretas.
- GPU recomendadas: no disponible; el ejemplo de inferencia de la model card carga el checkpoint en CPU (`map_location="cpu"`).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: PyTorch 2.8 con SentencePiece, usando `model.py` y `stream.py` del repositorio. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El lookahead máximo dentro de chunk es de 360 ms, excluyendo tokenización de audio y retardo de emisión CTC.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Se trata de un experimento de investigación con 0 descargas y sin checkpoint `best.pt` publicado, por lo que no hay una comparativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint `best.pt` no está publicado en el repositorio; el ejemplo de inferencia requiere dicho artefacto, por lo que el modelo no es ejecutable tal cual.
- Es un modelo de investigación y la model card advierte explícitamente de que no es adecuado para decisiones consecuentes sin supervisión.
- Errores documentados: omisiones, repeticiones, límites de palabra incorrectos y nombres mal reconocidos.
- Licencia no disponible, lo que impide confirmar condiciones de uso comercial.
- Solo soporta polaco; no hay capacidades multilingües documentadas.
- El contexto de atención está limitado a 120 tokens previos por capa y a chunks de 10 IDs, con lookahead máximo de 360 ms dentro del chunk.
- El entrenamiento está planificado a dos épocas y el estado de progreso debe consultarse en `status.json`; el modelo puede no estar completamente entrenado.
- La validación interna no es un benchmark, por lo que no hay garantías de rendimiento generalizable.
- El experimento "raw-label" usa referencias normalizadas sin filtrado adicional de calidad, lo que puede introducir ruido en las etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/pl-asr-stabletoken-4m9-raw
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
