# debdut/koyal-ml-120m-q8

## Resumen

koyal-ml-120m-q8 es una versión convertida y cuantizada a Q8 del modelo de reconocimiento automático del habla (ASR) adalat-ai/koyal-ml-120m-1.0, publicado por el usuario debdut en Hugging Face. Se trata de un modelo especializado en malabar (script malabar), pensado para transcripción offline de audio mono a 16 kHz con decodificación TDT greedy y ortografía enriquecida (puntuación y numerales).

El modelo emplea una arquitectura híbrida Conformer con cabeceras TDT-CTC de 17 capas y dimensión de modelo 512, con 80 filtros mel y un factor de stride de 4. Los metadatos del Hub indican 48.008.638 parámetros en los pesos, aunque el nombre comercial del modelo hace referencia a 120M; el repositorio ocupa aproximadamente 0,1 GB y el autor reporta un tamaño en disco de 146,4 MB.

Su relevancia radica en que ofrece una alternativa ligera y rápida (RTFx de 140,6x, carga en 0,10 s y pico de memoria de 729 MB) para transcripción de malabar en entornos con recursos limitados, un idioma con relativamente poca cobertura en el ecosistema ASR open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, stride x4, duraciones 0-4) |
| Parametros totales | 48.008.638 (según metadatos del Hub); el nombre indica 120M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (según el nombre del modelo) |
| Idiomas soportados | Malabar (script malabar) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema ASR híbrido Conformer con decodificación conjunta TDT-CTC. La arquitectura consta de 17 capas con dimensión de modelo de 512, entrada de 80 bandas mel, stride de 4 en el encoder y un rango de duraciones de 0 a 4 en la cabecera TDT. Está diseñado para audio offline mono a 16 kHz y preserva puntuación y numerales en la transcripción (ortografía enriquecida).

No se dispone de información sobre el número de tokens o horas de audio empleados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo original fue desarrollado por adalat-ai; esta versión ha sido convertida y cuantizada a Q8 por debdut. No se documentan innovaciones técnicas adicionales más allá de la propia arquitectura híbrida TDT-CTC.

## Capacidades

- Reconocimiento automático del habla en malabar (script malabar).
- Transcripción offline de audio mono a 16 kHz.
- Decodificación TDT greedy.
- Ortografía enriquecida: preserva puntuación y numerales en la salida.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio más allá del ASR).
- No se documenta capacidad multilingüe: el modelo está orientado únicamente al malabar.

## Casos de uso

- Transcripción de reuniones y entrevistas en malabar: el modelo procesa audio mono a 16 kHz de forma offline y genera texto con puntuación, adecuado para actas y subtítulos en entornos sin conexión.
- Subtitulado de vídeo y audio en malabar: con un RTFx de 140,6x, puede transcribir horas de audio en minutos, lo que lo hace viable para pipelines de generación de subtítulos.
- Digitalización de archivos orales y patrimonio cultural en malabar: su bajo consumo de memoria (729 MB de pico) permite ejecutarlo en máquinas modestas para procesar grabaciones históricas.
- Asistentes de voz y dictado en malabar: la carga rápida (0,10 s) y el tamaño reducido (146,4 MB en disco) facilitan su integración en aplicaciones de escritorio o móviles con recursos limitados.
- Atención al cliente y centros de contacto en malabar: la preservación de numerales y puntuación resulta útil para transcribir números de pedido, importes y referencias en conversaciones grabadas.
- Investigación en ASR para idiomas de bajos recursos: sirve como punto de partida cuantizado y ligero para experimentos de ajuste fino o evaluación en malabar.
- Procesamiento por lotes en servidores sin GPU dedicada: el pico de memoria de 729 MB permite ejecutar múltiples instancias en CPU o en GPUs de gama baja.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 16,67% |
| CER global | 2,58% |
| RTFx | 140,6x |
| Tamano en disco | 146,4 MB |
| Tiempo de carga | 0,10 s |
| Memoria pico | 729,0 MB |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta un pico de memoria de 729,0 MB, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe en RTX 4090, RTX 3090, RTX 3060 y GPUs de gama de entrada.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: el autor documenta el uso de la herramienta KoyalBench (Swift) y la descarga mediante `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 140,6x y tiempo de carga de 0,10 s según el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo está especializado en malabar, un idioma con escasa cobertura en el ecosistema ASR open source, y no se han encontrado alternativas documentadas en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es necesario consultar el repositorio original adalat-ai/koyal-ml-120m-1.0.
- Idioma único: solo soporta malabar; no es adecuado para otros idiomas.
- Entrada restringida: audio offline mono a 16 kHz; no se documenta soporte de audio en streaming ni de múltiples canales.
- Riesgo de alucinación y errores de transcripción: el WER global es del 16,67%, lo que implica una tasa de error considerable en condiciones reales; el CER es del 2,58%.
- Sin información sobre sesgos: no se documentan sesgos conocidos ni la composición del dataset de entrenamiento.
- Sin información sobre el proceso de cuantización: no se detallan las técnicas empleadas ni la pérdida de precisión respecto al modelo original.
- Documentación escasa: la model card es breve y no incluye detalles de entrenamiento, evaluación por subconjuntos ni limitaciones específicas.
- El nombre del modelo (120m) no coincide con los parámetros reportados en los metadatos del Hub (48.008.638), lo que puede generar confusión sobre el tamaño real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-ml-120m-q8
- Modelo original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
