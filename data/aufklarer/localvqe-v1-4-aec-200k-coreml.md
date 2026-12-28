# aufklarer/LocalVQE-v1.4-AEC-200K-CoreML

## Resumen

LocalVQE-v1.4-AEC-200K-CoreML es una exportación a Core ML en FP16 de la máscara neuronal residual de cancelación de eco acústico (AEC) del modelo LocalVQE v1.4-AEC, desarrollado por el usuario aufklarer a partir del proyecto LocalAI-io/LocalVQE. Se trata de un componente con estado (stateful) pensado para cancelación de eco en streaming sobre hardware de Apple (macOS 15 / iOS 18 en adelante), no de un modelo de extremo a extremo: la máscara neuronal se ejecuta dentro de un pipeline híbrido donde el host realiza la estimación de retardo, el filtrado adaptativo de eco, el controlador de red, la FFT y el solapamiento-suma (overlap-add).

La red tiene 200.199 parámetros en FP16 y opera sobre espectros de 256 bins (FFT de 512 muestras, hop de 256, 16 ms por trama) a 16 kHz mono. La versión v1.4-AEC es un híbrido "solo eco": no incluye la supresión de ruido conjunta de la versión anterior v1.3. Su relevancia actual radica en que permite ejecutar AEC de calidad en tiempo real de forma local en Apple Silicon, con un factor de tiempo real de 0,0258 y 38,7x de audio por tiempo de reloj en un M5 Pro, superando al backend GGML F32 en CPU (21,7x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Máscara neuronal de dominio frecuencial con estado (Core ML ML Program stateful); parte de un híbrido con filtro adaptativo Kalman en dominio frecuencial por bloques particionados y controlador v2xp en el host |
| Parametros totales | 200.199 (máscara neuronal) + 2.742 (controlador adaptativo en F32 en el host) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesamiento por tramas de 16 ms con estado de streaming de 225.408 bytes en FP16 |
| Tipos de cuantizacion | FP16 (máscara Core ML); F32 en el controlador adaptativo del host |
| Idiomas soportados | mul (multilingüe; el modelo procesa audio, no texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (`LocalVQEAECResidualMask.mlmodelc`, 710.616 bytes) + `LocalVQEAECFrontend.npz` (20.826 bytes) con pesos del controlador y constantes DSP |

## Arquitectura y entrenamiento

El sistema completo es un híbrido de dos etapas. En el host se ejecuta un frontend adaptativo que sigue el diseño de LocalVQE v1.4: adquisición de retardo mediante GCC-PHAT, un filtro de Kalman en dominio frecuencial por bloques particionados y un controlador v2xp con 2.742 parámetros en F32. Este frontend produce dos espectros de entrada para la máscara neuronal: la señal residual del micrófono `e` y el eco estimado `yhat`, ambos con forma `(1, 2, 1, 256)` (parte real e imaginaria de los bins 1 a 256 de una FFT de 512 muestras, hop de 256, 16 kHz mono).

La máscara neuronal, de 200.199 parámetros en FP16, se exporta como programa Core ML con estado, almacenando los siete tensores de streaming en un único buffer de estado de 225.408 bytes. Esta consolidación corrige un fallo de carga en macOS 27.2.1 sin cambiar pesos ni formatos de entrada/salida. El modelo se convirtió desde la release F32 `localvqe-v1.4-aec-200K` (run `v1.4.r005`, SHA-256 de origen `b6e43138588a83bfe903ab5e143b4020b91c1e1629f5a575ac5855ff0003c731`). No se dispone de información sobre el dataset de entrenamiento, el número de tokens o el proceso de optimización (RLHF/DPO no aplica a un modelo de audio).

## Capacidades

- Cancelación de eco acústico (AEC) en streaming con estado persistente entre tramas de 16 ms.
- Procesamiento de audio a 16 kHz mono con FFT de 512 muestras y hop de 256.
- Operación como máscara residual aprendida sobre un filtro adaptativo Kalman en dominio frecuencial.
- Ejecución local en Apple Silicon mediante Core ML (ComputeUnit.ALL), con latencia media de 0,177 ms por trama en la máscara neuronal.
- Integración con un frontend DSP en el host (GCC-PHAT, filtro Kalman particionado, controlador v2xp) mediante los pesos y constantes publicados en `LocalVQEAECFrontend.npz`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni generación de texto: es exclusivamente un modelo de audio-a-audio para AEC.

## Casos de uso

- Videollamadas y conferencias en macOS/iOS: el modelo elimina el eco de reproducción en el bucle micrófono-altavoz con 16 ms de trama y un factor de tiempo real de 0,0258, adecuado para llamadas en tiempo real en dispositivos Apple.
- Asistentes de voz en dispositivos Apple: al ejecutarse en local con Core ML y un estado de 225 KB, permite AEC en el dispositivo sin enviar audio a la nube, reduciendo latencia y preservando privacidad.
- Auriculares y altavoces inteligentes con reproducción simultánea: el híbrido con filtro adaptativo Kalman más máscara aprendida restaura 0,194 MOS de calidad de voz cercana frente al filtro adaptativo solo, según la medición con AECMOS v4.
- Pipelines de captura de audio en apps nativas Swift: el modelo se integra como etapa de máscara dentro de un frontend DSP propio, con el contrato de entrada `mic_spectrum`/`reference_spectrum` y salida `enhanced_spectrum`.
- Evaluación e investigación en AEC: al publicarse pesos, constantes DSP y checksums, sirve como referencia reproducible para comparar implementaciones nativas frente al backend GGML F32 (21,7x de audio por tiempo de reloj).
- Sistemas de voz embebidos con requisitos de memoria estrictos: el bundle compilado ocupa 710.616 bytes y el estado 225.408 bytes, lo que facilita su inclusión en apps iOS 18+ con presupuesto de memoria reducido.

## Benchmarks y rendimiento

Rendimiento medido en un Apple M5 Pro (cada trama representa 16 ms de audio; menor latencia y factor de tiempo real es mejor; mayor audio/tiempo de reloj es mejor):

| Etapa | Latencia media | p99 | Factor de tiempo real | Audio / tiempo de reloj |
|---|---:|---:|---:|---:|
| Máscara neuronal Core ML | 0,177 ms | 0,209 ms | 0,0111 | 90,4x |
| Filtro adaptativo del host | 0,236 ms | 0,398 ms | 0,0148 | 67,8x |
| Híbrido completo (suma estimada) | 0,413 ms | 0,607 ms | 0,0258 | 38,7x |
| GGML F32 completo en CPU (upstream) | 0,737 ms | 1,268 ms | 0,0461 | 21,7x |

La cifra del híbrido completo suma de forma conservadora las etapas del host y de Core ML medidas por separado; no es una medición integrada en Swift. La máscara Core ML presentó un error espectral relativo del 1,356 % frente a la referencia PyTorch reconstruida en el ejemplo público de double-talk de diez segundos, con 37,68 dB de SI-SDR respecto a la forma de onda PyTorch.

Calidad de eco con Microsoft AECMOS v4 (escala 1-5, mayor es mejor):

| Salida | Echo MOS | Other-degradation MOS |
|---|---:|---:|
| Passthrough de micrófono | 3,4555 | 3,7498 |
| Solo filtro adaptativo | 4,1239 | 3,5080 |
| Híbrido completo, máscara PyTorch | 4,0473 | 3,7020 |
| Híbrido completo, máscara Core ML | 4,0471 | 3,6997 |

El filtro adaptativo solo elimina algo más de eco pero daña más la voz cercana; la máscara aprendida recupera 0,194 MOS de calidad de voz a cambio de 0,077 MOS de eco. La diferencia entre la máscara PyTorch y la Core ML es de 0,0002 y 0,0022 MOS.

## Requisitos de hardware

- VRAM/memoria: el bundle compilado ocupa 710.616 bytes y el estado de streaming 225.408 bytes en FP16; el controlador del host añade 2.742 parámetros en F32. El consumo total de memoria de la pipeline nativa Swift no se ha medido.
- GPU recomendadas: hardware Apple Silicon; las mediciones se realizaron en un Apple M5 Pro. No se publican datos para A100, H100 ni RTX 4090, y Core ML no está pensado para esas plataformas.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon (Mac y dispositivos iOS 18+); no aplica a GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML (`coremltools`, `CompiledMLModel` con `ComputeUnit.ALL`) en macOS 15 / iOS 18 o superior; el modelo upstream LocalVQE dispone de backend GGML F32 en CPU.
- Latencia y throughput: 0,177 ms de media por trama de 16 ms en la máscara neuronal (90,4x de audio por tiempo de reloj); 0,413 ms y 38,7x para el híbrido completo estimado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia interna es el propio backend GGML F32 de LocalVQE v1.4 ejecutado en CPU, con 0,737 ms de latencia media y 21,7x de audio por tiempo de reloj frente a los 0,413 ms y 38,7x del híbrido con Core ML.

## Limitaciones y advertencias

- Solo elimina eco de reproducción; no es un supresor de ruido general.
- Es un componente de un híbrido: requiere el filtro adaptativo del host (GCC-PHAT, Kalman particionado, controlador v2xp, FFT y overlap-add). Pasar espectros de micrófono y reproducción directamente a la máscara Core ML no implementa el sistema publicado.
- La calidad se midió en un único ejemplo público de double-talk; debe evaluarse en un corpus AEC mayor y con el hardware de captura previsto antes de desplegar.
- La pipeline nativa completa en Swift y su uso de memoria no se han medido; la cifra del híbrido completo es una suma conservadora de etapas medidas por separado.
- La versión v1.4-AEC no incluye la supresión de ruido conjunta de LocalVQE v1.3.
- Si se usa una caché offline, hay que refrescar el modelo antes de desconectarse, porque la consolidación del estado corrige un fallo de carga en macOS 27.2.1.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No se han documentado sesgos específicos ni tasas de alucinación (no aplica a un modelo de audio); el riesgo principal es el deterioro de la voz cercana en escenarios de double-talk no representados en la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/LocalVQE-v1.4-AEC-200K-CoreML
- Modelo base en Hugging Face: https://huggingface.co/LocalAI-io/LocalVQE
- Repositorio y documentación de LocalVQE: https://github.com/localai-org/LocalVQE
- Microsoft AECMOS: https://github.com/microsoft/AEC-Challeng (enlace truncado en la información proporcionada)
