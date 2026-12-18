# debdut/koyal-te-120m-mixed_4_8_tight

## Resumen

koyal-te-120m-mixed_4_8_tight es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) adalat-ai/koyal-te-120m-1.0, publicada por el usuario debdut en Hugging Face. Se trata de un modelo especializado en transcripción de voz en telugu (escritura telugu), construido sobre una arquitectura híbrida Conformer con decodificación TDT-CTC y 17 capas con dimensión de modelo de 512.

El modelo está pensado para ASR offline sobre audio mono de 16 kHz, con decodificación greedy TDT y preservación de ortografía enriquecida (puntuación y numerales). Su interés práctico radica en su reducida huella: el repositorio ocupa unos 0,1 GB (105,1 MB en disco), con un tiempo de carga de 0,08 s y un pico de memoria de 457,9 MB, lo que permite ejecutarlo en entornos con recursos muy limitados.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay información publicada sobre licencia, idiomas adicionales ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512, 80 mels, striding x4, duraciones 0-4) |
| Parametros totales | 37.686.718 (según metadatos del Hub); el nombre del modelo indica 120M, dato no confirmado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | cuantizado (esquema concreto no disponible); sufijo "mixed_4_8_tight" sugiere mezcla de precisión 4/8 bits, no confirmado |
| Idiomas soportados | telugu (escritura telugu) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer híbrida con cabecera TDT-CTC: 17 capas, dimensión de modelo de 512, extractor de características de 80 bancos de mel, factor de striding x4 y predicción de duraciones en el rango 0-4. La decodificación es TDT greedy sobre audio offline mono a 16 kHz.

No se dispone de información sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste (RLHF, DPO u otras). El modelo original es adalat-ai/koyal-te-120m-1.0; esta versión ha sido convertida y cuantizada por debdut, y la model card indica que se preservan las capacidades de decodificación TDT greedy y la ortografía enriquecida (puntuación y numerales).

## Capacidades

- Reconocimiento automático del habla (ASR) en telugu, en modo offline.
- Entrada de audio mono a 16 kHz.
- Decodificación TDT greedy con predicción de duraciones.
- Salida con ortografía enriquecida: puntuación y numerales.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo más allá del telugu.

## Casos de uso

- Transcripción de llamadas de atención al cliente en telugu: el modelo procesa audio mono de 16 kHz y genera transcripciones con puntuación, lo que facilita el análisis posterior de conversaciones.
- Subtitulado y transcripción de contenido audiovisual en telugu: con un RTFx de 109,3x, puede transcribir horas de audio en tiempos muy reducidos sobre hardware modesto.
- Archivado y búsqueda de grabaciones: la huella de 105,1 MB y el pico de memoria de 457,9 MB permiten desplegarlo en servidores pequeños para indexar audio histórico.
- Aplicaciones en el borde (edge) o dispositivos con poca memoria: el tiempo de carga de 0,08 s y el bajo consumo de memoria lo hacen apto para entornos embebidos.
- Evaluación comparativa de ASR en telugu: puede utilizarse como línea base en benchmarks propios (el autor cita IndicFlexBench/KoyalBench con el parámetro --lang te).
- Procesamiento por lotes de audio en pipelines de datos: la decodificación TDT greedy y la velocidad de inferencia permiten integrarlo en procesos masivos de transcripción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER global | 10,43% |
| CER global | 2,39% |
| RTFx | 109,3x |
| Tamano en disco | 105,1 MB |
| Tiempo de carga | 0,08 s |
| Pico de memoria | 457,9 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el pico de memoria reportado es de 457,9 MB, por lo que cabe con holgura en GPUs consumer de gama baja.
- GPU recomendadas: no se especifican; por su tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: la model card muestra un flujo con `hf download` y el binario KoyalBench (Swift) para evaluación; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 109,3x según la model card; no se detallan condiciones de medición.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas (mismo tamaño o misma tarea) en la información proporcionada. El único modelo relacionado citado es su origen, adalat-ai/koyal-te-120m-1.0, del que esta versión es una conversión cuantizada.

## Limitaciones y advertencias

- Solo soporta telugu; no hay soporte documentado para otros idiomas.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial.
- Al ser una versión cuantizada (posible mezcla 4/8 bits), puede haber degradación respecto al modelo original; no se aportan métricas comparativas.
- El pipeline no está declarado en el Hub, lo que puede complicar la integración automática con librerías estándar.
- No se documentan sesgos, tasas de alucinación ni comportamiento en dominios acústicos adversos.
- La discrepancia entre el nombre (120M) y los parámetros reportados por el Hub (37,7M) debe verificarse antes de usarlo en producción.
- No se especifican requisitos de formato de audio más allá de mono a 16 kHz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-te-120m-mixed_4_8_tight
- Modelo original: https://huggingface.co/adalat-ai/koyal-te-120m-1.0
