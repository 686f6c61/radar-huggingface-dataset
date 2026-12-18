# debdut/bhatiyali-gguf-fp16

## Resumen

Bhatiyali 120M (GGUF FP16) es un modelo de reconocimiento automático del habla (ASR) para bengalí y sus dialectos regionales, empaquetado en formato GGUF para su uso con `transcribe-cpp`. El modelo procede del repositorio upstream `kazalbrur/bangla-asr-conformer-120m-dialects` y ha sido convertido y publicado por el usuario `debdut`. Cuenta con 121.519.745 parámetros y un tamaño de repositorio de 0,2 GB.

La relevancia de esta ficha radica en que se trata de un modelo especializado, ligero y ejecutable en local, orientado a la transcripción de audio en bengalí, un idioma con menor cobertura en el ecosistema ASR open source. Su arquitectura Conformer-CTC de 120M parámetros lo sitúa en la categoría de modelos compactos aptos para CPU y GPUs de gama baja, con un RTFx de 6,4 según los datos publicados por el autor.

No se dispone de información sobre licencia, idiomas más allá del bengalí ni pipeline declarado en los metadatos del Hub. Los datos de rendimiento proceden exclusivamente de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer-CTC |
| Parámetros totales | 121.519.745 (~120M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 (GGUF) |
| Idiomas soportados | Bengalí / bengalí (`bn`, dialectos regionales) |
| Licencia | no disponible |
| Formato de pesos | GGUF (F16) |
| Tamaño en disco | 249,2 MB |
| Tiempo de carga | 0,21 s |
| RTFx | 6,4 |
| WER global | 15,79 % |
| CER global | 5,90 % |
| Runtime | `transcribe-cpp` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer-CTC, es decir, un bloque Conformer (combinación de atención multi-cabeza y convoluciones) con una cabeza de Connectionist Temporal Classification para transcripción de secuencias de audio a texto sin necesidad de alineamiento previo. El tamaño de 120M parámetros corresponde a la variante compacta del modelo upstream `kazalbrur/bangla-asr-conformer-120m-dialects`, orientada a dialectos regionales del bengalí.

No se dispone de información sobre el número de tokens o de horas de audio empleadas en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO, que por otra parte no son habituales en modelos ASR-CTC. Tampoco se documentan innovaciones técnicas adicionales en la model card más allá del empaquetado en GGUF para `transcribe-cpp`.

## Capacidades

- Reconocimiento automático del habla (ASR) en bengalí y dialectos regionales.
- Transcripción de audio a texto mediante decodificación CTC.
- Ejecución local mediante `transcribe-cpp` sobre ficheros GGUF.
- Soporte de dialectos regionales del bengalí según la model card.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del bengalí.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en bengalí en entornos sin conexión: el modelo puede ejecutarse localmente con `transcribe-cpp` sobre ficheros WAV, lo que permite transcribir grabaciones sin enviar datos a servicios externos.
- Subtitulado automático de contenido en bengalí: con un RTFx de 6,4, el modelo procesa audio más rápido que tiempo real en el hardware de referencia del autor, lo que lo hace adecuado para generar subtítulos de vídeos o pódcasts.
- Digitalización de archivos orales y entrevistas: su tamaño de 249,2 MB en F16 permite desplegarlo en máquinas modestas para transcribir grabaciones históricas o de campo en dialectos regionales.
- Asistentes de voz para atención al ciudadano en bengalí: el modelo puede actuar como primer eslabón de un pipeline de voz a texto en aplicaciones de servicio público o call centers orientados a hablantes de bengalí.
- Investigación lingüística y dialectología: al soportar dialectos regionales, el modelo puede emplearse para transcribir corpus orales y analizar variación dialectal del bengalí.
- Integración en pipelines de procesamiento por lotes: mediante la CLI de `transcribe-cpp` (`/tmp/bench_gguf models/bhatiyali-gguf-fp16/bhatiyali-fp16.gguf bn sample.wav`), puede automatizarse la transcripción masiva de ficheros de audio.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos con `transcribe-cpp`):

| Métrica | Valor |
|---|---|
| Tamaño en disco | 249,2 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 0,21 s |
| RTFx | 6,4 |
| WER global | 15,79 % |
| CER global | 5,90 % |
| WER / CER por idioma (`bn`) | 15,79 % / 5,90 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del fichero GGUF F16 es de 249,2 MB, por lo que la huella de memoria es reducida.
- Memoria pico: no disponible.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo es apto para GPUs consumer y ejecución en CPU.
- Cabe en GPU consumer: sí, por el tamaño del fichero (249,2 MB en F16), aunque no se especifican modelos concretos.
- Opciones de despliegue: `transcribe-cpp` (runtime declarado en los tags y en la model card). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: tiempo de carga de 0,21 s y RTFx de 6,4 según el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo upstream `kazalbrur/bangla-asr-conformer-120m-dialects` es la referencia directa, pero no se incluyen datos comparativos de rendimiento entre ambos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhatiyali 120M (GGUF FP16) | 121.519.745 | no disponible | WER 15,79 % / CER 5,90 % / RTFx 6,4 | no disponible | Hugging Face (GGUF) |
| Upstream `kazalbrur/bangla-asr-conformer-120m-dialects` | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; al ser un modelo CTC, la salida está restringida al vocabulario del modelo, pero no se aportan detalles.
- Limitaciones de idioma: el modelo está orientado exclusivamente al bengalí y sus dialectos regionales; no se documenta soporte de otros idiomas.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial sin consultar el repositorio upstream.
- Caveat para producción: el modelo depende del runtime `transcribe-cpp`; no se documentan alternativas de despliegue ni métricas de memoria pico.
- Los datos de rendimiento (WER, CER, RTFx) proceden únicamente de la model card del autor y no se han verificado de forma independiente.
- No se dispone de información sobre el pipeline declarado en el Hub ni sobre la longitud de contexto o de audio soportada.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/bhatiyali-gguf-fp16
- Upstream: `kazalbrur/bangla-asr-conformer-120m-dialects` (referenciado en la model card; no se proporciona URL directa en la información disponible)
