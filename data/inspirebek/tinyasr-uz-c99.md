# inspirebek/tinyasr-uz-c99

## Resumen

TinyASR en C99 es un motor de reconocimiento automático del habla (ASR) para uzbeko implementado en C99 puro, sin dependencias en tiempo de ejecución, que ejecuta el modelo Zipformer2 de TinyASR (64M de parámetros, `uz.tzf`). Lo desarrolla el usuario inspirebek como un port experimental del motor de referencia original escrito en Rust, con el objetivo de ofrecer la misma calidad de transcripción en hardware barato (servidores pequeños, call centers, CPUs de móvil) sin GPU ni servicios en la nube.

El proyecto no es un modelo nuevo entrenado desde cero, sino una reimplementación en C99 del motor de inferencia que consume los pesos del modelo TinyASR original. La arquitectura subyacente es un Zipformer2 con decodificador TDT (Token-and-Duration Transducer), frontend log-mel de Kaldi (80 bins, FFT de 512), y detección de actividad de voz Silero VAD v6 portada también a C99. Los pesos se distribuyen por separado en el repositorio `inspirebek/tinyasr-uz-c99-model` en formato `.tzf` (con variante cuantizada `uz_q4g16.tzf` un 7% más ligera).

La relevancia actual reside en su eficiencia: RTF 0.070 en un Snapdragon 665 (237,8 s de audio en 16,7 s), ~7 MB de RAM al cargar el modelo y 39 MB de pesos, con paridad de WER frente al motor Rust de referencia (0.0995 vs 0.1001 en FLEURS uzbeko). Está pensado para despliegues de bajo coste donde cada núcleo de CPU cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 con decodificador TDT (Token-and-Duration Transducer); frontend log-mel Kaldi (80 bins, FFT 512) |
| Parametros totales | 64M (modelo `uz.tzf`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por segmentos VAD; corte en silencios de 3 s) |
| Tipos de cuantizacion | int4, int8 y f32 en kernels Linear; pesos en `uz.tzf` y variante `uz_q4g16.tzf` (7% más ligera) |
| Idiomas soportados | uzbeko (uz), ingles (en) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | `.tzf` (TZF1..TZF7, 794 tensores); Silero VAD v6 con extraccion de pesos ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es un Zipformer2, un transformer convolucional con stacks de bloques Zipformer2 en contexto completo, seguido de un decodificador TDT con conv sin estado y LSTM híbrido, y un joiner que predice duraciones TDT. El frontend es un extractor log-mel de Kaldi con 80 bins y FFT de 512, más un subsampling Conv2d y un front end ConvNeXt. El motor C99 reproduce esta pila capa por capa, validada contra una implementación de referencia en Rust y contra implementaciones independientes en NumPy (diferencias máximas ~1e-4 en frontend y embed, ~2e-6 en la salida final del encoder).

No se dispone de información sobre el dataset de entrenamiento del modelo original (número de tokens, composición, uso de RLHF/DPO), ya que esta ficha describe el port en C99, no el entrenamiento. La innovación técnica del port es la implementación de kernels con SIMD: NEON FMA en aarch64, AVX2+FMA en x86_64 con dispatch en tiempo de ejecución, y rutas escalares en el resto, manteniendo numerica idéntica en todas las rutas. Incluye decodificación greedy y beam search (beam-4), y un VAD Silero v6 portado a C99 cuyas probabilidades coinciden con la referencia Rust hasta 5e-5.

## Capacidades

- Transcripción de voz a texto en uzbeko (y etiquetado para inglés) a partir de WAV de 16 kHz.
- Decodificación TDT con búsqueda greedy y beam search (beam-4).
- Detección de actividad de voz (Silero VAD v6) para troceado en silencios de 3 s y compresión de silencios.
- Marcas de tiempo por palabra (el clip dorado coincide palabra por palabra y timestamp por timestamp, 15/15).
- Ejecución sin dependencias en tiempo de ejecución: binario estático C99 con `make`.
- Aceleración SIMD: NEON FMA (aarch64), AVX2+FMA (x86_64, dispatch en runtime), y rutas escalares.
- Lectura de WAV de 16 kHz integrada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un motor ASR, no un LLM).
- No soporta streaming del estado del encoder (no implementado).
- No soporta beam search RNN-T (el modelo es TDT).
- No incluye head de fin de turno (ausente en `uz.tzf`).

## Casos de uso

- Transcripción por lotes en call centers: el motor procesa una hora de audio en ~119,6 s en un Apple M5 con hilos por defecto, y mantiene RTF 0,070 en un Snapdragon 665, lo que permite transcribir grandes volúmenes de llamadas en servidores de bajo coste sin GPU.
- Despliegue en servidores pequeños y VPS: con ~7 MB de RAM al cargar y 39 MB de pesos, caben muchas instancias paralelas en una máquina modesta, maximizando el número de streams por núcleo.
- Subtitulado y actas de reuniones en uzbeko: el pipeline WAV a texto con marcas de tiempo por palabra permite generar subtítulos sincronizados y transcripciones con timestamps.
- Procesamiento en el borde (edge) y dispositivos móviles: al ser un binario C99 sin dependencias, se puede ejecutar en CPUs ARM de móviles (Snapdragon 665 validado) sin GPU ni conexión a la nube.
- Transcripción offline en entornos con requisitos de privacidad: al no requerir API keys ni servicios en la nube, los datos de audio no salen del dispositivo o servidor local.
- Integración en pipelines de datos en C/C++: al ser C99 puro con `make`, se enlaza fácilmente en aplicaciones existentes sin gestores de paquetes ni runtimes adicionales.
- Investigación y validación de ports: sirve como referencia para comparar implementaciones (oráculo Rust, NumPy) capa por capa, útil para auditar motores ASR.

## Benchmarks y rendimiento

| Metrica | TinyASR original (Rust) | Este port C99 |
|---|---|---|
| WER FLEURS uzbeko (862 clips) | 0.1001 | **0.0995** |
| 1 hora de audio, Apple M5 (hilos por defecto) | 205.9 s | **119.6 s** |
| Clip dorado | referencia | 15/15 palabras + timestamps idénticos |
| CPU de móvil (Snapdragon 665) | — | RTF 0.070, ~7 MB RAM al cargar |
| Clip de 12 s (Mac, greedy / beam-4) | — | 1.7 s / 2.7 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son las métricas propias del proyecto.

## Requisitos de hardware

- VRAM estimada: no aplica (inferencia en CPU; no requiere GPU).
- RAM: ~7 MB al cargar el modelo; pesos de 39 MB (o ~36 MB con `uz_q4g16.tzf`).
- GPU recomendadas: no aplica; el motor es CPU-only.
- Cabe en cualquier CPU consumer: validado en Snapdragon 665 (ARM) y Apple M5; rutas NEON en aarch64 y AVX2 en x86_64.
- Opciones de despliegue: binario C99 estático con `make`; CLI `build/transcribe` para WAV a texto; sin dependencias de vLLM, llama.cpp, Ollama o TGI (no aplican a este motor).
- Latencia y throughput: RTF 0,070 en Snapdragon 665; una hora de audio en ~119,6 s en Apple M5; clip de 12 s en 1,7 s (greedy) o 2,7 s (beam-4) en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS uz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR C99 (este) | 64M | por segmentos VAD | 0.0995 | GPL-3.0-or-later | Hugging Face |
| TinyASR original (Rust) | 64M | por segmentos VAD | 0.1001 | GPL-3.0-or-later | Upstream TinyASR |
| Otros ASR uzbeko | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos ASR comparables para uzbeko en la documentación proporcionada.

## Limitaciones y advertencias

- Es un experimento, no un producto: el autor lo declara explícitamente como tal.
- No implementa streaming del estado del encoder; el procesamiento es por segmentos con VAD.
- No soporta beam search RNN-T (el modelo es TDT).
- No hay SIMD x86 en el decodificador ni en las convoluciones de embed (solo el kernel Linear tiene AVX2).
- No incluye head de fin de turno (ausente en `uz.tzf`).
- Cobertura lingüística limitada a uzbeko e inglés; no hay datos sobre sesgos.
- Riesgo de alucinación y errores de transcripción inherente a ASR (WER ~0.10 en FLEURS uzbeko).
- Licencia GPL-3.0-or-later: restricciones para uso comercial propietario; el código derivado debe distribuirse bajo la misma licencia.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face; madurez y soporte comunitario limitados.
- Los pesos se distribuyen en un repositorio separado (`inspirebek/tinyasr-uz-c99-model`), no en el repositorio principal.

## Enlaces

- Hugging Face del motor: https://huggingface.co/inspirebek/tinyasr-uz-c99
- Pesos del modelo: https://huggingface.co/inspirebek/tinyasr-uz-c99-model
- TinyASR upstream (referencia Rust): no disponible en la información proporcionada
