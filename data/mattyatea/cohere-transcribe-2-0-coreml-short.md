# mattyatea/cohere-transcribe-2.0-coreml-short

## Resumen

Cohere Transcribe 2 (2B) encoder para Apple Neural Engine, en ventanas cortas de 5 s y 10 s, es una conversión a Core ML del encoder del modelo de reconocimiento automático del habla Cohere Transcribe 2 desarrollado por CohereLabs. La conversión la mantiene el usuario mattyatea y se publica en Hugging Face bajo licencia Apache-2.0. El problema que resuelve es permitir la ejecución del encoder en el Apple Neural Engine (ANE) de chips de la serie Apple Silicon, en lugar de depender únicamente de la GPU o la CPU, lo que acelera la transcripción de muchos clips cortos.

El repositorio incluye únicamente el encoder (partido en 12 bloques y ventanas fijas de 5 s o 10 s) y la proyección del decoder, pero no el decoder completo ni las cabezas de timestamps. Para decodificar la salida hay que usar el decoder original, por ejemplo el de `mlx-community/cohere-transcribe-2.0-8bit`. Los pesos se han cuantizado con paletas de 8 bits y activaciones fp16, con un tamaño de 2,0 GB por ventana y 4,0 GB en total en el repositorio.

Es relevante ahora porque demuestra una vía práctica de inferencia híbrida ANE + GPU en Apple Silicon: el ANE codifica los clips cortos mientras la GPU codifica los más largos y decodifica todo, reduciendo el tiempo de reconocimiento de 201 s (MLX 8-bit clip a clip) a 42–62 s en un M3 Pro sobre 905 clips de voz de videojuego en japonés, sin degradar el character error rate (2,60 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de Cohere Transcribe 2 (transformer) convertido a Core ML, en 12 bloques y ventanas fijas |
| Parametros totales | 2B (modelo base Cohere Transcribe 2); el repositorio solo contiene el encoder y la proyección del decoder |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Ventana fija de 5 s o 10 s de audio (frente a hasta 35 s variables en el original) |
| Tipos de cuantizacion | Pesos con paletas de 8 bits, activaciones fp16 |
| Idiomas soportados | No disponible en la model card (evaluado en japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el encoder del modelo Cohere Transcribe 2 (2B) de CohereLabs, un modelo de reconocimiento automático del habla. Esta conversión no entrena el modelo: transforma el encoder original en formato Core ML mediante `coremltools 9.0` y `torch 2.7.0` a partir del commit `48365bd792a8542f8a833ee468c261106a9dc80d`. El encoder se divide en 12 bloques (`0.mlmodelc` a `3.mlmodelc` en cada carpeta de ventana) y se ha adaptado con un RMSNorm seguro en fp16 y paletas de cuantización, siguiendo el trabajo de `janishahn/rigo`.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de esta conversión es la inferencia híbrida: el ANE procesa los clips cortos con ventanas fijas y la GPU del mismo equipo puede encargarse de los más largos y de la decodificación, compartiendo los clips. Las cabezas de timestamps del original se han omitido en esta conversión.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) sobre clips cortos de hasta 5 s o 10 s.
- Ejecución del encoder en el Apple Neural Engine mediante Core ML con `CPU_AND_NE`.
- Entrada de log-mel (forma `(1, 500, 128)` para 5 s y `(1, 1000, 128)` para 10 s) y máscara `mel_mask` de frames válidos.
- Salida de encoder (`(1, 63, 1024)` para 5 s y `(1, 125, 1024)` para 10 s) pensada para ser consumida por el decoder original.
- Compatibilidad con decodificación en GPU mediante builds MLX del mismo modelo base.
- No incluye decodificador propio ni cabezas de timestamps; no hay soporte declarado de tool calling, agentes ni visión.

## Casos de uso

- Transcripción local en macOS de notas de voz y mensajes cortos: el encoder en ANE procesa clips de 5 s o 10 s con 38 ms y 53 ms por clip en un M3 Pro, lo que permite transcribir lotes grandes en portátiles Apple Silicon sin saturar la GPU.
- Procesado de archivos de audio de videojuegos o podcast divididos en segmentos cortos: el autor midió 905 clips de voz de videojuego en japonés (63 minutos) y redujo el tiempo de reconocimiento de 201 s a 42–62 s combinando ANE y GPU.
- Pipelines de transcripción por lotes en servidores Apple: al repartir la carga entre ANE (clips cortos) y GPU (clips largos y decodificación), se aprovechan ambos aceleradores del mismo sistema.
- Aplicaciones de accesibilidad con dictado en tiempo real: la latencia por clip (38–53 ms) en el encoder facilita interfaces de voz interactivas en equipos de escritorio Apple.
- Prototipado e investigación en ASR: permite evaluar en local el encoder de Cohere Transcribe 2 en Core ML con cuantización 8-bit manteniendo un character error rate igual al del modelo MLX 8-bit (2,60 %).
- Integración en herramientas de subtitulado de clips cortos: segmentar audio en ventanas de 5 s o 10 s, codificar en ANE y decodificar con el decoder original de MLX resuelve un flujo completo de subtitulado sin GPU dedicada.

## Benchmarks y rendimiento

| Modelo / configuración | Tiempo de reconocimiento (905 clips, 63 min, M3 Pro) | Character error rate (831 clips con referencia) |
|---|---|---|
| MLX 8-bit, un clip cada vez | 201 s | – |
| MLX 8-bit, en lotes sobre GPU | 73–79 s | 2,60 % |
| Esta conversión (ANE + GPU) | 42–62 s | 2,60 % |

Además, la similitud coseno media de la salida del encoder respecto al modelo MLX 8-bit fue de 0,996 en una muestra de clips. El baseline es el build MLX 8-bit, no el PyTorch original (no medido).

## Requisitos de hardware

- INFERENCIA: requiere Apple Neural Engine (chips Apple Silicon); macOS 15 o posterior.
- Memoria: el repositorio ocupa 4,0 GB; 2,0 GB por ventana (5 s o 10 s).
- Tiempo por clip en un M3 Pro: 38 ms (ventana 5 s) y 53 ms (ventana 10 s).
- Compilación inicial: alrededor de 30 s por ventana en la primera carga.
- Aceleración: se ejecuta con `CPU_AND_NE`; la decodificación precisa del decoder original, que puede ejecutarse en MLX sobre GPU.
- Rendimiento de referencia: 42–62 s para 905 clips cortos combinando ANE y GPU en un M3 Pro.
- No está destinado a GPU NVIDIA ni a despliegue con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Formato | Ejecución | Contenido | Tamaño de pesos | Ventana de audio | Licencia |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2 original | PyTorch safetensors | GPU / CPU | encoder, decoder, cabezas de timestamps | bf16, 4,3 GB | hasta 35 s variables | Apache-2.0 |
| MLX 8-bit de Cohere Transcribe 2 | MLX | GPU (Apple Silicon) | modelo completo | 8 bits | variable | Apache-2.0 |
| Esta conversión Core ML | Core ML (`.mlmodelc`) | Apple Neural Engine | encoder y proyección del decoder | 8 bits, 2,0 GB por ventana | fija de 5 s o 10 s | Apache-2.0 |

No se dispone de comparativas con otros modelos ASR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo se incluye el encoder y la proyección del decoder; no hay decoder completo ni cabezas de timestamps, por lo que la transcripción requiere un decoder externo (por ejemplo, `mlx-community/cohere-transcribe-2.0-8bit`).
- Ventana fija de 5 s o 10 s: no admite clips de hasta 35 s variables como el original sin segmentar previamente.
- El modelo está evaluado únicamente en japonés en la model card; los idiomas soportados no están declarados.
- La cuantización a 8 bits con paletas y fp16 puede introducir pequeñas diferencias frente al modelo original; el error medido fue igual al del build MLX 8-bit, pero no se comparó con el PyTorch original.
- El autor declara que no está afiliado a Cohere; los pesos son de Cohere bajo Apache-2.0 y la conversión se apoya en código Apache-2.0 de `janishahn/rigo`.
- No hay soporte para plataformas no Apple; las cifras de rendimiento provienen de un M3 Pro en uso normal, con variabilidad entre ejecuciones (42–62 s).

## Enlaces

- Hugging Face: https://huggingface.co/mattyatea/cohere-transcribe-2.0-coreml-short
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Decoder MLX 8-bit: https://huggingface.co/mlx-community/cohere-transcribe-2.0-8bit
- Herramientas de conversión Core ML: https://github.com/janishahn/rigo/tree/main/tools/cohere-coreml
