# lexoliu/deepclone-qwen3-tts-coreml

## Resumen

Deepclone Qwen3-TTS Core ML es un conjunto de checkpoints compilados a Core ML del modelo de síntesis de voz Qwen3-TTS en sus variantes Base de 0,6B y 1,7B parámetros, publicados por el desarrollador lexoliu como artefactos para su biblioteca y CLI de clonación de voz llamada deepclone, escrita en Rust. El objetivo no es distribuir un modelo nuevo, sino ofrecer empaquetados listos para ejecutar inferencia nativa en Apple Silicon (macOS 15 o superior) mediante el framework Core ML, de forma que la clonación de voz se pueda integrar en aplicaciones de escritorio sin depender de Python ni de CUDA.

El modelo subyacente es un sistema de text-to-speech autorregresivo con capacidad de clonación de voz por referencia: se le proporciona un WAV de referencia junto con su transcripción exacta y genera audio a 24 kHz en diez idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano). La conversión conserva la licencia Apache-2.0 del checkpoint original de Qwen, mientras que el código propio de deepclone se publica bajo doble licencia MIT o Apache-2.0.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue poco habitual: llevar un TTS de clonación de voz de 0,6B y 1,7B parámetros a inferencia local en hardware de consumo Apple, con decodificación incremental en streaming y verificación criptográfica de los artefactos. El repositorio ocupa 15,6 GB y no incluye grabaciones, perfiles de hablante ni audio generado, solo los grafos y pesos convertidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de TTS con decodificador de waveform (redes autorregresivas y reconstrucción de waveform en FP16; codificación de referencia y condicionamiento de hablante en FP32) |
| Parametros totales | Dos variantes: 0,6B y 1,7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el runtime conserva bloques de códec de 300 frames y 25 frames de contexto izquierdo) |
| Tipos de cuantizacion | No hay pesos cuantizados a enteros; FP16 para redes autorregresivas y waveform, FP32 para codificación de referencia y condicionamiento |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 (pesos y conversiones); código de deepclone MIT OR Apache-2.0 |
| Formato de pesos | Core ML empaquetado en archivos `.tar.zst` con directorios `transformers/` y `audio/`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

Los artefactos derivan de los checkpoints Qwen3-TTS-12Hz-0.6B-Base y Qwen3-TTS-12Hz-1.7B-Base de Qwen, fijados a revisiones inmutables concretas (`5d83992436eae1d760afd27aff78a71d676296fc` y `fd4b254389122332181a7c3db7f27e918eec64e3` respectivamente). La arquitectura subyacente es un modelo autorregresivo que predice códigos acústicos y un decodificador de waveform que reconstruye la señal de audio. La conversión a Core ML mantiene el contrato de decodificación incremental descrito en el PR 36 del repositorio deepclone, con atención deslizante con KV cache, convolución causal y sobremuestreo polifásico con historial.

El grafo de waveform consume un frame acústico por predicción y produce 1.920 muestras por frame a 24 kHz. El plan de cómputo del compilador asigna 1.021 operaciones no constantes del waveform a la Neural Engine (ANE) y 35 a la CPU; esto refleja la colocación del compilador, no la utilización real en tiempo de ejecución. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la model card upstream de Qwen, no incluida aquí.

La validación numérica reportada compara los códigos acústicos reales de ambos tamaños en chino, inglés, japonés y coreano: las ecuaciones incrementales en FP32 difieren del decodificador oficial por bloques en menos de 0,000003 de L2 relativa, y el waveform Core ML en FP16 difiere entre 0,0147 y 0,0272 de L2 relativa. El autor advierte que estas comparaciones no miden calidad perceptual. Los manifiestos de publicación describen los bytes empaquetados, pero no establecen procedencia completa de exportación para los grafos de transformer y condicionamiento sin cambios.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en diez idiomas.
- Clonación de voz por referencia: requiere un WAV de grabación y su transcripción exacta como condicionamiento.
- Entrada de texto incremental en streaming mediante `streaming::Voice`, que acepta un stream de deltas de texto en Rust.
- Salida de PCM incremental a 24 kHz con 1.920 muestras por frame acústico.
- CLI con entrada UTF-8 incremental vía `synthesize --stdin`, finalizando con EOF.
- Verificación de integridad: los manifiestos JSON registran SHA-256 y longitud comprimida del archivo, más tamaño y SHA-256 de cada fichero empaquetado.
- Descarga con fijación de revisión inmutable mediante `deepclone download --model 0.6b` y `--model 1.7b`.
- Carga de exportaciones locales directas mediante `--transformers` y `--audio-models`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Clonación de voz en aplicaciones de escritorio macOS: la biblioteca deepclone permite integrar un TTS con voz personalizada en apps nativas de Apple Silicon, cargando el bundle verificado desde un store propio de la aplicación y evitando dependencias de Python o CUDA.
- Audiolibros y narración automatizada: el modelo acepta texto incremental y emite PCM en streaming, lo que permite reproducir la síntesis a medida que llega el texto y reducir la latencia percibida en pasajes largos.
- Asistentes de voz locales con privacidad: al ejecutarse íntegramente en el dispositivo mediante Core ML, la grabación de referencia y el texto no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.
- Doblaje y localización multilingüe: con soporte para diez idiomas y condicionamiento por referencia, se puede generar una misma locución en distintos idiomas manteniendo el timbre de la voz de referencia, útil en prototipos de localización de vídeo.
- Accesibilidad y lectura de pantalla: integración en lectores de pantalla o herramientas de asistencia que necesiten una voz sintética personalizable con salida de audio de 24 kHz.
- Pruebas de regresión de pipelines de audio: los manifiestos con SHA-256 por fichero y la comparación numérica reportada permiten verificar que una actualización del runtime no altera los códigos acústicos más allá de una tolerancia L2 definida.
- Generación de voces para prototipado de videojuegos o interfaces conversacionales: el tamaño de 0,6B facilita iteraciones rápidas en un M1 o M2 Max, y el de 1,7B se reserva para mayor fidelidad cuando el hardware lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento reportados son métricas de conversión y de decodificador de waveform:

| Metrica | Valor reportado |
|---|---|
| Diferencia L2 relativa FP32 incremental vs. decodificador oficial por bloques | < 0,000003 |
| Diferencia L2 relativa del waveform Core ML FP16 | 0,0147–0,0272 |
| Operaciones de waveform asignadas a ANE | 1.021 |
| Operaciones de waveform asignadas a CPU | 35 |
| Reproducción en M1 (grupos de waveform) | 44 grupos completados |
| Mediana estable de 12 frames | 0,187 s para 0,96 s de audio |
| Frecuencia de muestreo de salida | 24 kHz, 1.920 muestras por frame acústico |

El dato de 0,187 s por 0,96 s de audio mide únicamente el decodificador de waveform, no la síntesis de extremo a extremo. El autor lo califica explícitamente como medida de colocación del compilador y no de utilización en tiempo de ejecución.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon con macOS 15 o superior; probado en M1 y M2 Max. No es una distribución para iOS.
- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 15,6 GB, aunque cada archivo comprimido corresponde a una variante (0,6B o 1,7B) y debe descomprimirse antes de su uso.
- GPU recomendadas: no aplica GPU discreta; la inferencia usa la Neural Engine y la CPU del SoC Apple. El plan del compilador coloca la mayoría de operaciones de waveform en ANE.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; los artefactos están pensados para M1 y M2 Max según las pruebas del autor.
- Opciones de despliegue: biblioteca Rust deepclone con las features `coreml`, `streaming` y `http`; CLI `deepclone` con subcomandos `download` y `synthesize`; carga directa de exportaciones locales con `--transformers` y `--audio-models`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato Core ML.
- Latencia y throughput: mediana de 0,187 s por 0,96 s de audio en el decodificador de waveform en M1; no hay datos de latencia de extremo a extremo ni de throughput de síntesis completa.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, los checkpoints upstream Qwen3-TTS Base de 0,6B y 1,7B son la referencia directa, pero esta publicación no incluye sus métricas. Otras alternativas de TTS con clonación de voz (por ejemplo, familias como XTTS o Bark) no se han evaluado en esta ficha por falta de datos verificables en la información suministrada.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Deepclone Qwen3-TTS Core ML 0.6B | 0,6B | no disponible | Apache-2.0 | Core ML (.tar.zst) |
| Deepclone Qwen3-TTS Core ML 1.7B | 1,7B | no disponible | Apache-2.0 | Core ML (.tar.zst) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La calidad de la voz clonada depende del modelo upstream, de la grabación de referencia, del texto y de los parámetros de muestreo; el autor lo indica expresamente. La similitud de voz, la pronunciación y las terminaciones de frase no están garantizadas por la conversión.
- Las comparaciones numéricas reportadas (diferencias L2) no miden calidad perceptual; un error L2 bajo no implica que el audio suene bien.
- Los artefactos están limitados a Apple Silicon con macOS 15 o superior; no hay soporte para iOS, Linux, Windows ni GPU NVIDIA.
- El repositorio no incluye grabaciones, perfiles de hablante ni audio generado; el usuario debe aportar su propia referencia WAV y transcripción exacta, lo que plantea consideraciones de consentimiento y derechos sobre la voz clonada.
- Los manifiestos de publicación no establecen procedencia completa de exportación para los grafos de transformer y condicionamiento sin cambios, según advierte el propio autor.
- Riesgo de alucinación y errores de pronunciación inherente a los modelos TTS; no se documentan sesgos específicos en la información disponible.
- La licencia Apache-2.0 permite uso comercial de los pesos y conversiones, pero el código de deepclone se distribuye bajo MIT OR Apache-2.0; conviene revisar ambas licencias antes de integrar en producción.
- El tamaño del repositorio (15,6 GB) y la necesidad de descomprimir los archivos `.tar.zst` implican requisitos de almacenamiento adicionales no cuantificados.
- No hay datos publicados de latencia de extremo a extremo, throughput ni consumo de memoria en inferencia completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lexoliu/deepclone-qwen3-tts-coreml
- Repositorio deepclone: https://github.com/lexoliu/deepclone
- PR de conversión con el contrato de decodificación incremental: https://github.com/lexoliu/deepclone/pull/36
- Checkpoint base 0.6B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Checkpoint base 1.7B: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
