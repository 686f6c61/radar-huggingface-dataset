# j-m-h/cohere-transcribe-2-coreml

## Resumen

Cohere Transcribe 2 Core ML es una conversión a Core ML de los codificadores de los modelos de reconocimiento automático del habla Cohere Transcribe 2 y Cohere Transcribe 2 Nano, desarrollados originalmente por Cohere Labs y convertidos por el usuario j-m-h. El paquete incluye los codificadores compilados para el Apple Neural Engine, junto con las cabeceras de marcas de tiempo de palabra (word timestamp) y de límites de palabra (word boundary), además del decodificador en formato safetensors para su ejecución con MLX. El objetivo es permitir la transcripción local en macOS con aceleración por hardware de Apple, orientada a la aplicación Rigo para transcribir entrevistas.

La relevancia de esta conversión radica en que traslada un modelo ASR de Cohere al ecosistema Apple con cuantización específica para el Neural Engine: el modelo Nano mantiene pesos fp16 mientras que el 2B emplea paletas de 8 bits que reducen a la mitad su memoria (de 4,2 GB a 2,2 GB en un M3) manteniendo una calidad de transcripción prácticamente idéntica. La conversión ajusta operaciones del codificador para fp16 (RMSNorm, GroupNorm enmascarado, escalado de logits CTC) y documenta con detalle la paridad numérica frente a la implementación de referencia en transformers.

El paquete no es un modelo entrenado desde cero, sino una conversión de inferencia: no incluye pesos del decodificador en Core ML (se ejecuta en MLX), no publica datos de entrenamiento propios y hereda la licencia Apache 2.0 del trabajo original de Cohere. Su utilidad principal es el despliegue en producción de ASR local en Macs con Apple Silicon, sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer de Cohere Transcribe 2 (ASR) convertido a Core ML; decodificador en safetensors para MLX |
| Parametros totales | No disponible (el 2B se denomina por su tamano nominal; el repo no publica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana estatica de 35 s de audio por inferencia (3500 frames de log-mel, 438 posiciones de salida) |
| Tipos de cuantizacion | Nano: fp16; 2B: paletas de 8 bits (k-means de 256 valores fp16 por tensor); decodificador en bfloat16 |
| Idiomas soportados | No disponibles en la model card (las pruebas de paridad se hicieron con aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlmodelc` (Core ML compilado) para el codificador; `safetensors` para el decodificador; `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

La conversión parte de los modelos Cohere Transcribe 2 y Cohere Transcribe 2 Nano de Cohere Labs. El codificador se ha reimplementado en Core ML para ejecutarse en el Apple Neural Engine con cómputo fp16 sobre una ventana estática de 35 segundos. El 2B se divide en cuatro trozos de 12 bloques cada uno porque, en fp16, un trozo de 24 bloques (~2 GB) se ejecutaba en la CPU sin error pero varias veces más lento, mientras que los trozos de 12 bloques (~1 GB) sí se ejecutan en el Neural Engine. Las entradas son `features` (1, 3500, 128) y `mel_mask` (1, 3500); las salidas incluyen `encoder_out` (1, 438, 1024), `ctc_logits` (1, 438, 14965) para marcas de tiempo y `boundary_logits` (1, 3500, 2) para límites de palabra.

Los ajustes técnicos para fp16 son notables: la RMSNorm divide por max|x| antes de elevar al cuadrado porque el flujo residual alcanza 860 en Nano y 7052 en el 2B; se sustituye el epsilon de 2,4e-10 (no representable en fp16) por un clamp de la media de y² en 1e-5; la GroupNorm enmascarada de la cabecera de límites escala por max|x| y calcula sus medias en dos pasos; la atención usa un sesgo de padding de -1e4; y los logits CTC del 2B se dividen por 16 (alcanzan 6,45e4, cerca del límite de fp16) y deben multiplicarse por 16 en fp32 antes del log-softmax. No se documentan datos de entrenamiento propios ni procesos de RLHF/DPO en esta conversión, ya que el entrenamiento corresponde al modelo original de Cohere.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre ventanas de 35 segundos de audio.
- Generación de marcas de tiempo a nivel de palabra mediante la cabecera CTC (`ctc_logits`).
- Detección de límites de palabra mediante la cabecera `boundary_logits`.
- Ejecución del codificador en el Apple Neural Engine y del decodificador en MLX, combinando aceleración por hardware y flexibilidad de decodificación.
- Decodificación greedy con el decodificador de transformers sobre cada salida del codificador (según la metodología de paridad descrita).
- Soporte de audio con padding mediante `mel_mask` para ventanas parcialmente rellenas.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de entrevistas en macOS: la aplicación Rigo usa el codificador en el Neural Engine y el decodificador en MLX para transcribir entrevistas localmente, con marcas de tiempo por palabra que facilitan la revisión y el corte de fragmentos.
- Investigación con historia oral: el paquete se ha validado con 3,3 horas de historia oral, entrevistas y pódcasts en alemán, un escenario donde la privacidad del audio y la ejecución local son críticas.
- Subtitulado y alineación temporal: las cabeceras de marcas de tiempo y límites de palabra permiten generar subtítulos sincronizados sin servicios externos.
- Procesamiento por lotes en Macs con Apple Silicon: la ventana fija de 35 s y el uso de memoria acotado (2,2 GB en el 2B paletizado en un M3) permiten ejecutar lotes de audio en equipos de sobremesa y portátiles.
- Aplicaciones de notas de reuniones: integración en apps de productividad para macOS que necesiten transcripción en tiempo casi real sin enviar audio a la nube.
- Evaluación y desarrollo de pipelines ASR: el decodificador en safetensors permite sustituir o ajustar la decodificación (por ejemplo, cambiar la estrategia de búsqueda) manteniendo el codificador acelerado.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse íntegramente en local, es apto para sectores con restricciones de transferencia de datos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER sobre conjuntos públicos), pero sí métricas de paridad y de calidad de transcripción medidas por el autor:

| Metrica | Nano | 2B |
|---|---|---|
| Cosine `encoder_out` min / media | 0,9905 / 0,99744 | 0,9585 / 0,99352 |
| Cosine `ctc_logits` min | 0,99288 | 1,00000 |
| Cosine `boundary_logits` min | 0,99690 | 0,99989 |
| Secuencias de tokens idénticas | 30/32 | 28/32 |
| Ediciones de palabra | 3/2444 | 8/2457 |
| Tiempos de palabra iguales / dentro de 10 ms / max | 99,1 % / 99,8 % / 60 ms | 98,4 % / 99,8 % / 60 ms |
| WER en entrevistas en alemán (0,8 h) | No disponible | 5,12 % (paletizado) frente a 5,15 % (fp16) |
| WER en conjunto mixto (3,3 h) | No disponible | 12,13 % (paletizado) frente a 12,14 % (fp16) |

Como referencia de escala, el Nano en torch bf16 obtiene cosine `encoder_out` de 0,9964 / 0,99955, `ctc_logits` de 0,99975, `boundary_logits` de 0,99990, 30/32 secuencias idénticas, 4/2444 ediciones y 99,5 % / 100 % / 60 ms en tiempos. En el 2B, el paletizado de 8 bits reduce la memoria de 4,2 GB a 2,2 GB y el tiempo de codificación de una ventana de 35 s de 229 ms a 191 ms en un M3. El autor indica que la cuantización lineal de 8 bits desborda los logits de marcas de tiempo, que las paletas de 6 bits fallan la comprobación en una ventana (0,924) y que las de 4 bits añaden 0,2 puntos de WER.

## Requisitos de hardware

- Memoria: el 2B paletizado ocupa unos 2,2 GB de memoria cableada en el Neural Engine (frente a 4,2 GB en fp16); el Nano en fp16 requiere menos, aunque la cifra exacta no está disponible.
- Hardware objetivo: Apple Silicon con Neural Engine; las pruebas de paridad y rendimiento se hicieron en un M3.
- Sistema operativo: macOS 15 o superior (requisito de los ML Programs compilados).
- GPU dedicadas (A100, H100, RTX 4090): no aplica, ya que el paquete está compilado para Core ML y el Neural Engine de Apple.
- Cabe en equipos de consumo: sí, en Macs con Apple Silicon; no está pensado para GPUs NVIDIA.
- Despliegue: Core ML para el codificador y MLX para el decodificador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: codificación de una ventana de 35 s en unos 191 ms con el 2B paletizado y 229 ms en fp16 en un M3; el throughput del decodificador no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2 Core ML (2B) | 2B (nominal) | Ventana de 35 s | Apache 2.0 | Core ML + MLX, macOS 15+ |
| Cohere Transcribe 2 Core ML (Nano) | No disponible | Ventana de 35 s | Apache 2.0 | Core ML + MLX, macOS 15+ |
| Cohere Transcribe 2 (original) | 2B (nominal) | No disponible en la información | Apache 2.0 | transformers |
| Cohere Transcribe 2 Nano (original) | No disponible | No disponible en la información | Apache 2.0 | transformers |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (por ejemplo, Whisper) en la información proporcionada, por lo que la comparación se limita a las variantes del propio modelo y a su implementación de referencia.

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: es una conversión de inferencia; cualquier sesgo o limitación del modelo original de Cohere se hereda.
- El codificador está fijado a una ventana estática de 35 s; audios más largos requieren troceado y gestión manual de solapamientos.
- El 2B paletizado presenta divergencias numéricas en algunas ventanas (cosine mínimo de 0,9585 en `encoder_out`) y diferencias de tokens en 4 de 4344 posiciones al forzar las secuencias del decodificador.
- Los logits CTC del 2B deben multiplicarse por 16 en fp32 antes del log-softmax; omitir este paso produce resultados incorrectos.
- El autor documenta que la cuantización lineal de 8 bits desborda los logits de marcas de tiempo y que las paletas de 6 y 4 bits degradan la calidad; no se recomienda sustituir el esquema de paletas sin validación.
- Solo se documentan pruebas con audio en alemán; el soporte multilingüe real no está especificado en la model card.
- Requiere macOS 15 o superior y Apple Silicon; no es desplegable en Linux, Windows ni GPUs NVIDIA.
- El decodificador debe ejecutarse en MLX con los tensores `transf_decoder._decoder.*`; no se incluye `encoder_bridge`, que reside en el codificador Core ML.
- Licencia Apache 2.0: permite uso comercial, pero se deben mantener los avisos de licencia y atribución correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j-m-h/cohere-transcribe-2-coreml
- Modelo base Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Aplicación Rigo: https://github.com/janishahn/rigo
