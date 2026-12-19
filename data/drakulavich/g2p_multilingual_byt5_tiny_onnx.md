# drakulavich/g2p_multilingual_byT5_tiny_onnx

## Resumen

`g2p_multilingual_byT5_tiny_onnx` es una exportación a ONNX del modelo `charsiu/g2p_multilingual_byT5_tiny_16_layers_100`, un sistema de conversión grafema-fonema (G2P) basado en ByT5-tiny que transforma palabras escritas en transcripciones IPA en 100 idiomas. El modelo original lo desarrolla el equipo de Charsiu (lingjzhu), y esta réplica la mantiene el usuario drakulavich para garantizar descargas fijadas en su proyecto kesha-voice-kit.

Con 20,6 millones de parámetros y un formato de entrada `<código_idioma>: palabra`, el modelo resuelve el problema de obtener transcripciones fonéticas precisas para síntesis de voz (TTS) y reconocimiento de voz (ASR) en pipelines multilingües. Su relevancia radica en el tamaño reducido (106 MB en FP32, 27 MB en INT8) y la latencia de 5,30 ms/palabra en CPU, lo que lo hace apto para despliegues en producción sin GPU.

La exportación ONNX mantiene salidas bit a bit idénticas a PyTorch en FP32 y degrada el PER solo 0,0005 puntos en INT8, con una mejora de velocidad de 1,48x sobre PyTorch CPU cuando se ajustan los hilos de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByT5-tiny (T5ForConditionalGeneration, encoder-decoder) |
| Parametros totales | 20,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8 |
| Idiomas soportados | 100 idiomas (códigos ISO-639-3 con variantes regionales y de escritura) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (3 grafos: encoder, decoder, decoder_with_past) |

## Arquitectura y entrenamiento

El modelo es un T5ForConditionalGeneration de tipo ByT5-tiny con 16 capas y 20,6 millones de parámetros. ByT5 opera directamente sobre bytes UTF-8 en lugar de tokens subword, lo que le permite manejar cualquier escritura y alfabeto sin tokenizador específico. La tarea se formula como secuencia a secuencia: la entrada es `<código_idioma>: palabra` y la salida es su transcripción en IPA.

Los datos de entrenamiento, el número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada. El modelo original pertenece al proyecto CharsiuG2P, que publica un conjunto de test de 100 idiomas con 500 palabras cada uno (50.000 en total). La exportación ONNX conserva tres grafos separados para optimizar la inferencia autoregresiva con caché de pasado.

## Capacidades

- Conversión grafema-fonema a IPA para 100 idiomas, incluyendo variantes regionales (por ejemplo `eng-us`, `eng-uk`, `por-bz`, `por-po`, `fra-qu`) y de escritura (por ejemplo `hbs-cyrl`, `hbs-latn`).
- Entrada en formato `<código_idioma>: palabra` con códigos ISO-639-3.
- Generación de transcripciones fonéticas con decodificación greedy o beam search.
- Ejecución en CPU con ONNX Runtime y el proveedor CPUExecutionProvider.
- Cuantización INT8 con pérdida mínima de precisión (PER +0,0005).
- No soporta tool calling, agentes, visión ni audio; es un modelo especializado exclusivamente en G2P.

## Casos de uso

- Síntesis de voz (TTS) multilingüe: el modelo convierte texto de entrada en transcripciones IPA que alimentan un sintetizador fonético, con 5,30 ms por palabra en CPU, lo que permite generar audio en tiempo real sin GPU.
- Reconocimiento de voz (ASR) con léxico fonético: se usa para construir diccionarios de pronunciación en 100 idiomas que mejoran el decodificador de un sistema ASR, aprovechando el PER de 8,1% en el conjunto de test.
- Pipelines de voz embebidos: con 27 MB en INT8 y ejecución en CPU, cabe en dispositivos con recursos limitados (Raspberry Pi, móviles) para aplicaciones de lectura en voz alta o asistentes locales.
- Normalización de pronunciación en diccionarios: generación automática de entradas IPA para léxicos de idiomas con poca cobertura (por ejemplo amh, ara, bur, khm), donde el modelo rinde peor pero sigue siendo utilizable como punto de partida.
- Investigación lingüística comparada: evaluación de reglas de pronunciación entre variantes (por ejemplo `eng-us` frente a `eng-uk`) con un modelo pequeño y reproducible.
- Integración en kits de voz open source como kesha-voice-kit: descarga fijada por revisión para garantizar reproducibilidad en producción.
- Evaluación de calidad fonética: uso del modelo como referencia para medir el PER de otros sistemas G2P en los 100 idiomas del conjunto de test de CharsiuG2P.

## Benchmarks y rendimiento

Evaluación en 100 idiomas, 500 palabras por idioma (50.000 en total), conjunto de test de CharsiuG2P, decodificación greedy:

| Metrica | PyTorch CPU | ONNX FP32 | ONNX INT8 |
|---|---:|---:|---:|
| PER | 0,0812 | 0,0812 | 0,0817 |
| WER | 0,2529 | 0,2529 | 0,2537 |

Rendimiento en 10 idiomas, 300 palabras, greedy, Intel i9-13900KS, 128 GB DDR5:

| Configuracion | ms/palabra | vs PyTorch CPU |
|---|---:|---:|
| ONNX INT8 + threads=8 | 5,30 | 1,48x más rápido |
| ONNX FP32 + threads=8 | 7,47 | 1,05x más rápido |
| PyTorch CPU (base) | 7,83 | 1,00x |
| ONNX configuración por defecto | 25,09 | 0,31x |

Hallazgos clave del autor: el ajuste de hilos es crítico (la configuración por defecto de ONNX es 3x más lenta que PyTorch); INT8 con threads=8 es la mejor configuración; la GPU no aporta beneficio para este tamaño de modelo; beam search mejora el PER de 0,0812 a 0,0808 con un coste de latencia de 3 a 8x.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo corre en CPU. En FP32 ocupa 106 MB y en INT8 27 MB de memoria.
- GPU recomendadas: ninguna; el autor indica que la GPU no aporta beneficio para este tamaño.
- Cabe en cualquier CPU consumer; el benchmark se hizo en un Intel i9-13900KS con 128 GB DDR5.
- Opciones de despliegue: ONNX Runtime con CPUExecutionProvider y `ORTModelForSeq2SeqLM` de Optimum; también es posible usar el modelo PyTorch original con Transformers.
- Latencia: 5,30 ms/palabra en INT8 con threads=8; 7,47 ms/palabra en FP32 con threads=8.
- Throughput: no disponible de forma explícita; se deduce de la latencia por palabra.
- Configuración recomendada: `intra_op_num_threads` igual a aproximadamente núcleos/4 e `inter_op_num_threads=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PER (100 idiomas) | Licencia | Formato |
|---|---|---|---|---|---|
| g2p_multilingual_byT5_tiny_onnx | 20,6 M | no disponible | 0,0812 (FP32) / 0,0817 (INT8) | CC BY 4.0 | ONNX |
| charsiu/g2p_multilingual_byT5_tiny_16_layers_100 | 20,6 M | no disponible | 0,0812 | no disponible | PyTorch |
| klebster/g2p_multilingual_byT5_tiny_onnx | 20,6 M | no disponible | 0,0812 (FP32) | CC BY 4.0 | ONNX |

El modelo es una réplica byte a byte de la revisión `0e2cf759874353bcc0cd153d4b6886a27f61e4a7` de `klebster/g2p_multilingual_byT5_tiny_onnx`, que a su vez es la exportación ONNX del modelo original de Charsiu. No se dispone de comparativas con otros modelos G2P en la información proporcionada.

## Limitaciones y advertencias

- El PER varía mucho por idioma: valores bajos en epo (0,0002), fin (0,0011) o aze (0,0008), pero muy altos en ara (0,6710), egy (0,3752) o amh (0,3347), lo que limita su uso en esos idiomas sin revisión humana.
- Riesgo de alucinación en palabras fuera de distribución o con ortografía inusual; el modelo no tiene mecanismo de abstención.
- No se especifica la longitud máxima de contexto; las palabras muy largas o compuestas pueden truncarse o degradar la salida.
- La licencia CC BY 4.0 permite uso comercial con atribución obligatoria a los autores originales.
- El modelo está pensado exclusivamente para G2P; no debe usarse para generación de texto libre ni otras tareas de lenguaje.
- La réplica existe para garantizar descargas fijadas; si se necesita la versión más reciente o soporte del autor original, conviene consultar el repositorio de Charsiu.
- La decodificación greedy es la recomendada; beam search apenas mejora el PER (0,0004) con un coste de latencia de 3 a 8x.
- El ajuste de hilos es imprescindible: con la configuración por defecto de ONNX el rendimiento cae a 0,31x respecto a PyTorch CPU.

## Enlaces

- Hugging Face: https://huggingface.co/drakulavich/g2p_multilingual_byT5_tiny_onnx
- Modelo original: https://huggingface.co/charsiu/g2p_multilingual_byT5_tiny_16_layers_100
- Réplica upstream: https://huggingface.co/klebster/g2p_multilingual_byT5_tiny_onnx/tree/0e2cf759874353bcc0cd153d4b6886a27f61e4a7
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue de referencia: https://github.com/drakulavich/kesha-voice-kit/issues/1740
- CharsiuG2P (códigos de idioma y conjunto de test): https://github.com/lingjzhu/CharsiuG2P/tree/main/dicts
- Conjunto de test: https://github.com/lingjzhu/CharsiuG2P/tree/main/data/test
- Paper de referencia (arXiv:2204.03067): https://arxiv.org/abs/2204.03067
- Licencia CC BY 4.0: http://creativecommons.org/licenses/by/4.0/
