# debdut/cohere-transcribe-2.0-gguf-q2_g64

## Resumen

`debdut/cohere-transcribe-2.0-gguf-q2_g64` es una conversión a formato GGUF del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0`, publicada por el usuario `debdut`. El artefacto emplea la arquitectura `cohere_v2` y una cuantización agresiva de tipo `q2_g64`, lo que reduce el peso del fichero a 673,8 MB a partir de un modelo original con aproximadamente 2.126 millones de parámetros. Está pensado para ejecutarse en runtimes compatibles con GGML, como `transcribe.cpp`.

El modelo original es un sistema de transcripción de audio a texto con detección automática de idioma, que cubre 14 idiomas más un modo de autodetección (`unklang`). La conversión mantiene el frontend de extracción de características (log-mel de 16 kHz y 128 bins) y un tokenizador BPE de 16.384 tokens embebido, lo que permite ejecutar la transcripción completa de extremo a extremo dentro del propio runtime sin dependencias externas de preprocesado.

La relevancia de esta ficha radica en que muestra un caso de cuantización extrema (Q2_K) sobre un modelo de ASR de tamaño medio, orientado a despliegues con recursos muy limitados. No obstante, el repositorio no incluye información sobre licencia, benchmarks ni detalles de entrenamiento del modelo base, por lo que la evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (modelo de transcripción de audio a texto, según la model card) |
| Parametros totales | 2.125.937.680 (~2,13 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (667 tensores) y F32 (983 tensores); esquema `q2_g64` |
| Idiomas soportados | 14 + autodetección: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh y `unklang` |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `cohere-transcribe-2.0-q2_g64.gguf`, 673,8 MB) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `cohere_v2` y describe un sistema de transcripción de audio a texto con frontend integrado: extracción de características log-mel a 16 kHz con 128 bins, `n_fft=512`, ventana de 400 muestras, salto de 160 y preénfasis de 0,97. El tokenizador es un BPE de 16.384 tokens embebido en el propio modelo, con tokens especiales para control de salida: `<|verbatim|>`, `<|clean|>`, `<|pnc|>` y `<|unklang|>`, lo que sugiere modos de transcripción literal, limpia, con puntuación y autodetección de idioma.

El fichero GGUF contiene 1650 tensores, de los cuales 983 están en F32 y 667 en Q2_K. Esta distribución indica que las capas más sensibles (posiblemente frontend, embeddings o normalizaciones) se mantienen en precisión completa mientras que el núcleo del transformer se cuantiza a 2 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, ya que la model card de la conversión no los detalla y no se ha proporcionado la del modelo original.

## Capacidades

- Transcripción de audio a texto con detección automática de idioma entre 14 lenguas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) más modo `unklang`.
- Modos de salida controlables mediante tokens especiales: transcripción literal (`verbatim`), limpia (`clean`) y con puntuación y mayúsculas (`pnc`).
- Preprocesado de audio integrado (log-mel 16 kHz, 128 bins), lo que simplifica la integración en pipelines de inferencia.
- Tokenizador BPE propio de 16.384 tokens embebido en el fichero GGUF.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la propia transcripción.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio de 16 kHz en texto con puntuación (`pnc`) y puede gestionar contenido en varios idiomas con autodetección, útil para actas automáticas en entornos corporativos multilingües.
- Subtitulado y accesibilidad: generación de transcripciones limpias (`clean`) para vídeos y podcasts, con la ventaja de que el frontend log-mel va integrado y no requiere librerías externas de procesado de audio.
- Atención al cliente con voz: integración en sistemas de IVR o call centers para transcribir conversaciones en tiempo casi real; el tamaño reducido (673,8 MB) permite desplegarlo en servidores modestos o incluso en dispositivos edge.
- Investigación en ASR multilingüe: evaluación de un modelo de 2,1 mil millones de parámetros cuantizado a 2 bits para estudiar el impacto de la cuantización extrema en la calidad de transcripción por idioma.
- Pipelines de análisis de contenido en local: transcripción de archivos de audio en entornos sin conexión o con requisitos de privacidad, usando runtimes GGML/`transcribe.cpp` que no envían datos a la nube.
- Prototipado rápido con `gguf` en Python: inspección de tensores y verificación de la conversión mediante la librería `gguf` antes de integrar el modelo en producción, tal como propone la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 673,8 MB, por lo que la inferencia cabe holgadamente en menos de 1,5 GB de VRAM sumando buffers de activación y el frontend log-mel.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3050, RTX 4060 o superiores son suficientes. En entornos de servidor, A100, H100 o L4 no aportan ventaja significativa frente a GPUs pequeñas dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU con runtime GGML.
- Opciones de despliegue: `transcribe.cpp` o cualquier runtime GGML compatible con la arquitectura `cohere_v2`; la model card menciona también la inspección vía `gguf` en Python. No se documenta soporte en vLLM, llama.cpp estándar, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa. A continuación se indica únicamente lo que puede deducirse de la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `debdut/cohere-transcribe-2.0-gguf-q2_g64` | ~2,13 mil millones | no disponible | no disponible | GGUF (Q2_K/F32) | Conversión comunitaria, 14 idiomas + auto |
| `CohereLabs/cohere-transcribe-2.0` | no disponible | no disponible | no disponible | no disponible | Modelo original del que deriva la conversión |
| Otras alternativas de ASR | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos para comparar |

## Limitaciones y advertencias

- La cuantización Q2_K es extremadamente agresiva (2 bits por peso en 667 tensores) y puede degradar de forma notable la precisión de transcripción, especialmente en idiomas con menos representación en el entrenamiento o en audio con ruido.
- No se especifica la licencia del modelo ni de la conversión, por lo que no puede asumirse su uso comercial sin verificar la licencia del modelo base `CohereLabs/cohere-transcribe-2.0`.
- No hay benchmarks publicados que permitan estimar la tasa de error por palabra (WER) ni comparar con el modelo original en precisión completa.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creación es posterior a la de la mayoría de modelos de referencia; se trata de una conversión comunitaria sin validación externa conocida.
- El soporte de runtime es limitado: requiere un runtime compatible con `cohere_v2` (como `transcribe.cpp`), lo que reduce las opciones de despliegue frente a formatos más extendidos.
- Riesgo de alucinación en segmentos de audio silenciosos o con música, comportamiento habitual en modelos de ASR; no se documenta ningún mecanismo de mitigación.
- La longitud de contexto no está especificada, por lo que no puede garantizarse el procesamiento de audios largos sin segmentación previa.
- Los sesgos por idioma, acento o género no están documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/debdut/cohere-transcribe-2.0-gguf-q2_g64
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Fichero GGUF: `cohere-transcribe-2.0-q2_g64.gguf` (673,8 MB), disponible en el repositorio anterior.
