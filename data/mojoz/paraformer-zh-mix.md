# mojoz/paraformer-zh-mix

## Resumen

`mojoz/paraformer-zh-mix` es una versión cuantizada en precisión mixta del modelo de reconocimiento automático del habla (ASR) `funasr/paraformer-zh`, un transformer no autorregresivo de 220 millones de parámetros orientado a chino mandarín y desarrollado dentro del ecosistema FunASR. El autor, mojoz, aplica una cuantización post-entrenamiento (PTQ) guiada por error que asigna a cada tensor una de cuatro precisiones (int8, int6, int4 y ternaria b1.58) según su sensibilidad, reduciendo el peso original de 839,7 MiB a un paquete de 145,7 MiB (17,4 % del tamaño, compresión de 5,76×) con un ancho de bits medio de 5,54 bits por peso.

El interés práctico está en que demuestra que un modelo ASR pequeño puede comprimirse casi seis veces manteniendo transcripciones idénticas al baseline fp32 en las pruebas realizadas, lo que facilita su despliegue en CPU, dispositivos de borde o entornos con VRAM limitada. La ficha se centra en el paquete cuantizado; el modelo base es un Paraformer no autorregresivo con decodificación en una sola pasada, sin mecanismo de atención autoregresiva en la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer (transformer no autorregresivo con predictor CIF y módulo fsmn) |
| Parametros totales | 220M (modelo base `funasr/paraformer-zh`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por utterance; no se especifica ventana) |
| Tipos de cuantizacion | int8, int6, int4 (simétrica, grupo g=64) y ternaria b1.58 (int4 base + residual ternario); norm/bias en fp32 |
| Idiomas soportados | zh (mandarín), en |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, dequantizado listo para FunASR) y `quant_mix.npz` (paquete bit-packed sin pickle) |

## Arquitectura y entrenamiento

El modelo base es un Paraformer, un transformer no autorregresivo para ASR que emplea un predictor CIF (Continuous Integrate-and-Fire) para estimar la longitud de la secuencia de salida y un módulo fsmn (feedforward sequential memory network) en el encoder. Al no requerir decodificación autoregresiva, la inferencia es de una sola pasada, lo que reduce latencia frente a modelos encoder-decoder clásicos. El modelo original fue entrenado por el equipo de FunASR sobre datos de habla en chino (y soporte de inglés), aunque la model card no detalla el número de horas ni la composición del dataset.

La contribución de esta versión es puramente de compresión: cuantización post-entrenamiento guiada por error. Se mide la sensibilidad de cada tensor con un proxy de error a 4 bits y se asignan cuotas por número de parámetros: 14,95 % a int8 (capas Linear sensibles más embedding, convoluciones CIF/fsmn y proyección de salida, forzadas a 8 bits), 19,89 % a int6, 54,91 % a int4 (bloques FFN robustos) y 10,01 % a ternaria. La cuantización ternaria no es ingenua: se aplica int4 al tensor y se codifica el residual como b1.58 (valores {-α, 0, +α}), lo que baja el error relativo L2 de ~51 % a 4,38 % a un coste de ~6,2 bits por peso. Los 604 tensores de LayerNorm y bias (0,53M parámetros) se conservan en fp32 porque, según el autor, la interacción entre el redondeo de norm/bias y la cuantización provoca un colapso de precisión. El error relativo L2 global de pesos es del 7,55 %.

## Capacidades

- Reconocimiento automático del habla en chino mandarín (y soporte limitado de inglés según la model card).
- Decodificación no autorregresiva en una sola pasada, con menor latencia que modelos encoder-decoder.
- Inferencia sobre audio con ruido moderado, cambios de velocidad y variaciones de volumen: las pruebas del autor muestran transcripciones idénticas al baseline en esos escenarios.
- Integración con el ecosistema FunASR (`AutoModel` y CLI `funasr`).
- Carga directa del `model.pt` dequantizado sin necesidad de ejecutar el loader.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en chino: el modelo procesa utterances de forma no autorregresiva, lo que permite transcribir audio en tiempo casi real con una huella de memoria de ~146 MiB en el paquete cuantizado.
- Despliegue en dispositivos de borde o CPU: la compresión de 5,76× y el ancho medio de 5,54 bits permiten ejecutar ASR en Raspberry Pi, mini-PC o contenedores sin GPU, donde un fp32 de 840 MiB sería inviable.
- Subtitulado y generación de actas: combinado con un pipeline de segmentación (VAD), el modelo puede transcribir flujos largos por fragmentos y alimentar un sistema de resumen posterior.
- Atención al cliente con voz en chino: integrado en un sistema de telefonía o IVR, transcribe la consulta del usuario para alimentar un chatbot o un sistema de tickets.
- Investigación en cuantización de ASR: el repositorio incluye `quantize_mix.py`, `load_mix.py` y scripts de evaluación, lo que lo convierte en una referencia reproducible para estudiar PTQ de precisión mixta en modelos pequeños.
- Evaluación comparativa de precisión: los scripts `eval_asr.py` y `eval_asr_multi.py` permiten medir CER frente al baseline fp32 en conjuntos propios, útil para validar si la compresión es aceptable en un dominio concreto.
- Transcripción de audio con condiciones degradadas: las pruebas con ruido a SNR≈20 dB, velocidad 0,95× y volumen 0,5× muestran robustez, adecuado para grabaciones de campo o móviles.

## Benchmarks y rendimiento

La model card no publica resultados sobre conjuntos estándar como AISHELL-1; solo reporta una validación cualitativa y cuantitativa sobre cuatro clips.

| Metrica | Valor |
|---|---|
| Peso original fp32 `model.pt` | 839,7 MiB |
| Paquete cuantizado `quant_mix.npz` | 145,7 MiB (17,4 %, 5,76×) |
| Ancho de bits medio | 5,54 bits/peso |
| Error relativo L2 de pesos | 7,55 % |
| Error L2 por bucket (int8/int6/int4/ternaria) | 0,73 % / 3,03 % / 11,66 % / 4,38 % |
| CER en 4 clips de validación | 0,0000 (transcripción idéntica al baseline fp32) |

Los cuatro clips evaluados son `asr_example.wav` (ejemplo oficial), `noisy20.wav` (ruido blanco a SNR≈20 dB), `speed095.wav` (0,95×) y `quiet.wav` (volumen 0,5×). El autor advierte explícitamente de que esta validación no cubre un test set grande y recomienda ejecutar `eval_asr_multi.py` sobre AISHELL-1 u otro conjunto completo para obtener WER/CER fiables.

## Requisitos de hardware

- VRAM estimada para inferencia: el `model.pt` dequantizado ocupa 421 MiB (capas cuantizadas en fp16, norm/bias en fp32); el paquete `quant_mix.npz` ocupa 145,7 MiB. Con activaciones y buffers de FunASR, el consumo total ronda 1-2 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; el modelo es pequeño y no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 lo ejecutan con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también en CPU.
- Opciones de despliegue: FunASR (`AutoModel` o CLI `funasr`), con carga directa del `model.pt` del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles. Al ser no autorregresivo, la latencia por utterance es baja, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mojoz/paraformer-zh-mix` | 220M (cuantizado a 5,54 bits medios) | no disponible | CER 0,0000 en 4 clips; sin test set grande | Apache 2.0 | Hugging Face |
| `funasr/paraformer-zh` (base) | 220M fp32 | no disponible | Baseline de referencia del cuantizado | Apache 2.0 | Hugging Face |
| Whisper small (OpenAI) | 244M | 30 s de audio | Multilingüe, benchmarks públicos en WER | MIT | Hugging Face / openai-whisper |
| Whisper base (OpenAI) | 74M | 30 s de audio | Multilingüe, menor precisión en chino | MIT | Hugging Face / openai-whisper |

La comparativa con Whisper es orientativa: Whisper es encoder-decoder autorregresivo y multilingüe amplio, mientras que Paraformer es no autorregresivo y está optimizado para chino. No se dispone de una comparación directa de CER entre ambos en la información proporcionada.

## Limitaciones y advertencias

- La validación de precisión se limita a cuatro clips; no hay CER/WER sobre AISHELL-1 ni otros test sets grandes, por lo que el impacto real de la cuantización en producción no está cuantificado.
- El bucket ternario depende de una combinación int4 + residual b1.58; una ternarización ingenua destruye el modelo (~51 % de error), por lo que no es seguro re-cuantizar a 3 bits sin seguir el esquema del autor.
- Los LayerNorm y bias deben permanecer en fp32; si se cuantizan, el autor reporta un colapso de precisión por error acoplado.
- El modelo está orientado a chino mandarín; el soporte de inglés se declara en los tags pero no se detalla su calidad.
- No se documentan sesgos, pero al ser un ASR entrenado sobre datos de habla en chino, puede presentar sesgos de acento, dialecto y dominio.
- Requiere FunASR 1.4.x y una versión de PyTorch compatible; el autor advierte de que torch ≥2.16 eliminó `torch.jit.script`, necesario para registrar el modelo, y proporciona un shim en los scripts de evaluación.
- La carga desde directorio exige que el peso se llame exactamente `model.pt`; con `configuration.json` presente, FunASR no concatena `init_param` automáticamente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar la licencia del modelo base `funasr/paraformer-zh`, que es la misma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mojoz/paraformer-zh-mix
- Modelo base: https://huggingface.co/funasr/paraformer-zh
- Repositorio FunASR: https://github.com/modelscope/FunASR
- Documentación FunASR: https://funasr.github.io/
