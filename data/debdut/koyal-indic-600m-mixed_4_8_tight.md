# debdut/koyal-indic-600m-mixed_4_8_tight

## Resumen

koyal-indic-600m-mixed_4_8_tight es una conversión y cuantización del modelo de reconocimiento automático de voz (ASR) adalat-ai/koyal-indic-600m-1.0, publicada por el usuario debdut en Hugging Face. Se trata de un modelo FastConformer con cabecera RNNT (Recurrent Neural Network Transducer) orientado a la transcripción de voz en cuatro idiomas de la India: hindi, cannáda, malayo y telugu, cada uno con su escritura nativa (devanagari y escrituras dravídicas).

El modelo está diseñado para funcionar tanto en modo offline como en streaming con caché, e incorpora condicionamiento por prompt de idioma para seleccionar la lengua de transcripción. Su relevancia práctica radica en que ofrece una huella muy reducida (aproximadamente 501 MB en disco y menos de 1 GB de memoria pico) con un rendimiento de velocidad de 83,7x RTFx, lo que lo hace adecuado para despliegues en entornos con recursos limitados o en tiempo real.

Los metadatos del Hub indican 175.302.757 parámetros en los pesos, aunque el nombre del modelo y el autor lo etiquetan como "600m"; esta discrepancia debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer RNNT (24 capas, d_model=1024, 128 mels, causal dw_striding x8, prompt_kernel) |
| Parametros totales | 175.302.757 (según metadatos del Hub); el nombre del modelo indica "600m" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización mixta 4/8 bits (según el nombre "mixed_4_8_tight"); no se detalla el esquema exacto |
| Idiomas soportados | Hindi (devanagari), cannáda (escritura kannada), malayo (escritura malayalam), telugu (escritura telugu) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer, una variante optimizada del Conformer que combina bloques de atención y convoluciones para procesar entradas de audio con mayor eficiencia. La configuración indicada incluye 24 capas, dimensión de modelo de 1024, 128 características mel y un módulo de downsampling convolucional causal (dw_striding x8) que reduce la secuencia temporal en un factor de 8. La cabecera es un RNNT (transducer), un paradigma de ASR que modela conjuntamente la probabilidad de las etiquetas y su alineamiento temporal, lo que permite transcripción en streaming sin necesidad de segmentación previa.

El modelo soporta tanto inferencia offline como streaming con caché (cache-aware streaming), y utiliza condicionamiento por prompt de idioma (prompt_kernel) para seleccionar la lengua objetivo mediante la opción --lang hi|kn|ml|te. No se dispone de información sobre el número de tokens o horas de audio utilizadas en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO, dado que la model card no detalla el proceso de entrenamiento del modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) en hindi, cannáda, malayo y telugu, con soporte de sus escrituras nativas.
- Transcripción offline y streaming con caché (cache-aware streaming).
- Condicionamiento por prompt de idioma para forzar la lengua de transcripción.
- Preservación de ortografía rica, incluyendo puntuación y numerales en las escrituras soportadas.
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción de voz.
- No se indica modo de razonamiento (thinking mode) ni capacidades multimodales adicionales.

## Casos de uso

- Transcripción de audio en tiempo real para aplicaciones de voz en hindi, cannáda, malayo o telugu: el modelo soporta streaming con caché y un RTFx de 83,7x, lo que permite procesar audio en vivo con baja latencia en dispositivos con recursos limitados.
- Subtitulado y generación de actas de reuniones multilingües en la India: con menos de 1 GB de memoria pico, puede desplegarse en servidores modestos para transcribir grabaciones en cualquiera de los cuatro idiomas seleccionando el prompt adecuado.
- Integración en asistentes de voz para atención al cliente: el condicionamiento por idioma (--lang) permite enrutar la transcripción según la lengua del usuario y preservar puntuación y numerales en la salida.
- Procesamiento por lotes de archivos de audio en pipelines de datos: el modelo puede ejecutarse offline con un consumo de disco de 501 MB y un tiempo de carga de 0,17 s, adecuado para transcripciones masivas en entornos de investigación.
- Accesibilidad y documentación de contenido audiovisual en lenguas dravídicas y hindi: la preservación de ortografía rica facilita la generación de transcripciones legibles para subtítulos y archivos.
- Despliegue en dispositivos edge o entornos con GPU consumer: la cuantización mixta 4/8 bits y el bajo consumo de memoria permiten ejecutar el modelo en hardware modesto para aplicaciones de dictado o transcripción local.
- Evaluación comparativa de ASR multilingüe: el modelo incluye métricas WER/CER por idioma y puede utilizarse como referencia en benchmarks de reconocimiento de voz para lenguas índicas.

## Benchmarks y rendimiento

La model card proporciona las siguientes métricas de rendimiento y huella:

| Metrica | Valor |
|---|---|
| Tamano en disco | 501,1 MB |
| Tiempo de carga | 0,17 s |
| Memoria pico | 966,8 MB |
| RTFx | 83,7x |
| WER global | 28,85% |
| CER global | 11,70% |
| WER / CER hindi (hi) | 24,5% / 11,1% |
| WER / CER cannáda (kn) | 27,0% / 9,1% |
| WER / CER malayo (ml) | 31,7% / 6,6% |
| WER / CER telugu (te) | 35,7% / 22,0% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB según la memoria pico reportada (966,8 MB), lo que incluye el modelo cuantizado y los buffers de inferencia.
- GPU recomendadas: no se especifican modelos concretos; por el bajo consumo de memoria, cualquier GPU con al menos 1-2 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, series GTX/RTX con 2 GB o más), aunque no se detallan modelos concretos.
- Opciones de despliegue: la model card menciona un binario KoyalBench (swift/IndicFlexBench/.build/release/KoyalBench) para evaluación; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son marcos habituales para modelos ASR RNNT.
- Latencia y throughput estimados: RTFx de 83,7x (velocidad de procesamiento relativa al tiempo real); no se proporcionan cifras absolutas de latencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo es una conversión cuantizada de adalat-ai/koyal-indic-600m-1.0, que sería la alternativa directa no cuantizada, pero no se han incluido datos de otros modelos ASR índicos para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia no está disponible en los metadatos ni en la model card, por lo que no puede confirmarse si el uso comercial está permitido; es necesario consultar la licencia del modelo original adalat-ai/koyal-indic-600m-1.0 antes de usarlo en producción.
- El WER global es elevado (28,85%) y especialmente alto en telugu (35,7% WER y 22,0% CER), lo que limita su fiabilidad en ese idioma para aplicaciones sensibles a la precisión.
- El modelo solo cubre cuatro idiomas índicos; no soporta otras lenguas ni se indica detección automática de idioma sin el prompt correspondiente.
- Existe una discrepancia entre el nombre del modelo ("600m") y los parámetros de los pesos en el Hub (175.302.757); debe verificarse el tamaño real antes de planificar recursos.
- No se detalla el esquema exacto de cuantización mixta 4/8 bits ni su impacto en la precisión respecto al modelo original.
- No hay información sobre sesgos, datos de entrenamiento ni riesgos de alucinación específicos del modelo; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas más que como contenido inventado.
- La fecha de creación indicada en el Hub (2026-12-18) es posterior a la fecha actual y debe tratarse con cautela.
- No se especifican requisitos de contexto ni longitud máxima de audio procesable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-indic-600m-mixed_4_8_tight
- Modelo original: https://huggingface.co/adalat-ai/koyal-indic-600m-1.0
