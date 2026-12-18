# madhushripatil032003/indic-whisper-ggml

## Resumen

Indic Whisper GGML (`q8_0`) es un repositorio de conversiones a formato GGML del modelo Whisper de OpenAI, preparadas para su uso con `whisper.cpp`. Lo publica el usuario de Hugging Face `madhushripatil032003` y no entrena ni ajusta ningún peso: su aportación es convertir cinco checkpoints de terceros especializados en hindi y kannada a GGML F16 mediante `convert-h5-to-ggml.py` y cuantizarlos después a `q8_0` con `whisper-quantize`.

El paquete reúne cinco variantes de reconocimiento automático del habla (ASR): dos modelos `small` de Vaani (hindi y kannada), un `tiny` de Vaani en hindi, un `base` de Vasista en kannada y un `small` de Zindagi Technologies en hindi. Todos derivan de la arquitectura Whisper (encoder-decoder transformer con espectrograma log-Mel) y están orientados a lenguas índicas con recursos comparativamente escasos, donde los Whisper originales tienen un rendimiento inferior al de inglés.

Su relevancia práctica es de despliegue: los binarios `q8_0` permiten ejecutar ASR en hindi y kannada en CPU, sin GPU y con dependencias mínimas, lo que facilita integrar transcripción en aplicaciones locales o entornos con hardware limitado. El tamaño de cada binario oscila entre 41,52 MiB (tiny) y 252,21 MiB (small).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con entrada log-Mel) |
| Parametros totales | No disponible de forma explícita; derivados del tamaño de checkpoint (tiny, base y small, en el rango de ~39M a ~244M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; Whisper procesa ventanas de audio de 30 segundos |
| Tipos de cuantizacion | `q8_0` (GGML), conversión intermedia F16 |
| Idiomas soportados | Hindi (`hi`), Kannada (`kn`) |
| Licencia | Apache-2.0 (cada binario hereda la licencia de su modelo upstream); arquitectura Whisper bajo MIT |
| Formato de pesos | GGML (`ggml-*.bin`), para `whisper.cpp` |

## Arquitectura y entrenamiento

Los modelos subyacentes son ajustes de la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para ASR que consume espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. Las variantes incluidas cubren tres escalas: `tiny`, `base` y `small`, lo que implica distintos compromisos entre precisión y coste computacional.

El autor del repositorio no ha realizado entrenamiento ni ajuste fino: los pesos proceden de cinco modelos publicados por terceros, entre ellos ARTPARK-IISc (familia Vaani), vasista22 y Zindagi Technologies. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del corpus ni métodos de alineación o refuerzo. La única transformación aplicada es la conversión de formato (Hugging Face a GGML F16) y la cuantización posterior a `q8_0`, que reduce el peso de los archivos manteniendo una precisión numérica de 8 bits por peso.

Un detalle técnico relevante documentado por el autor es que muchos ajustes de Whisper para lenguas índicas se entrenaron sin tokens de marca de tiempo. Por ello recomienda usar la opción `-nt` (`--no-timestamps`) en `whisper.cpp` para evitar bucles y alucinaciones.

## Capacidades

- Reconocimiento automático del habla (ASR) para hindi y kannada.
- Transcripción de audio en formato WAV a 16 kHz.
- Conversión de voz a texto sin marcas de tiempo (recomendado `-nt`).
- Ejecución local en CPU mediante `whisper.cpp`, sin necesidad de GPU.
- Modelos cuantizados a `q8_0` para reducir el uso de memoria y disco.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción local de audio en hindi en entornos sin GPU: el binario `ggml-zindagi-small-hindi-q8_0.bin` (252 MiB) puede ejecutarse en CPU con `whisper.cpp`, adecuado para estaciones de trabajo o servidores modestos.
- Subtitulado y transcripción de grabaciones en kannada: `ggml-vaani-small-kannada-q8_0.bin` ofrece la variante `small` para mayor precisión que las alternativas `base` o `tiny`.
- Aplicaciones móviles o embebidas: el modelo `ggml-vaani-tiny-hindi-q8_0.bin` (41,52 MiB) es lo bastante pequeño para integrarse en dispositivos con recursos limitados.
- Procesamiento por lotes de llamadas o entrevistas: se pueden transcribir archivos de audio en hindi o kannada de forma offline con `whisper-cli`, sin enviar datos a servicios en la nube.
- Prototipado de sistemas de voz a texto para investigación en lenguas índicas: la disponibilidad de cinco variantes permite comparar escalas (`tiny`, `base`, `small`) y ajustes distintos con el mismo pipeline.
- Integración en pipelines de accesibilidad: generación de transcripciones para contenido audiovisual en hindi y kannada, con la opción `-nt` para evitar marcas de tiempo no aprendidas por los ajustes.
- Evaluación comparativa de checkpoints: el repositorio facilita probar cinco modelos distintos bajo el mismo formato GGML y la misma herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; en GPU, los modelos `q8_0` ocupan aproximadamente el tamaño del archivo (41,52 MiB para `tiny`, 77,98 MiB para `base`, 252,21 MiB para `small`), más el overhead de activaciones y buffers de audio.
- GPU recomendadas: no se especifican; al ser modelos pequeños, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es más que suficiente. También funcionan en A100 o H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier tarjeta con al menos 1 GB de VRAM.
- Opciones de despliegue: `whisper.cpp` (principal, con `whisper-cli` o `main` en versiones antiguas); no se documentan otros backends como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. Dependerán de la escala del modelo, la CPU/GPU y la duración del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Indic Whisper GGML (este repo) | tiny/base/small (cinco variantes) | Ventanas de 30 s de audio | Hindi, Kannada | Apache-2.0 (upstream), MIT (arquitectura) | GGML `q8_0` |
| OpenAI Whisper (original) | tiny a large | Ventanas de 30 s de audio | Multilingüe (incluye hindi) | MIT | PyTorch, GGML |
| ARTPARK-IISc whisper-small-vaani-hindi | small (~244M) | Ventanas de 30 s de audio | Hindi | Apache-2.0 | PyTorch/safetensors |
| vasista22/whisper-kannada-base | base (~74M) | Ventanas de 30 s de audio | Kannada | Apache-2.0 | PyTorch/safetensors |

La ventaja de este repositorio frente a los checkpoints originales es el formato GGML cuantizado listo para `whisper.cpp`, que simplifica el despliegue en CPU. Frente a OpenAI Whisper original, los ajustes incluidos están especializados en hindi y kannada, aunque no se aportan métricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- No se han publicado benchmarks ni métricas de error (WER/CER) en la información disponible; el rendimiento real es desconocido.
- Los modelos son ajustes de terceros; posibles sesgos, errores de transcripción y alucinaciones dependen de los datos de entrenamiento de cada checkpoint upstream, no documentados aquí.
- Muchos ajustes índicos se entrenaron sin tokens de marca de tiempo, por lo que pueden producir bucles o alucinaciones si no se usa `-nt`.
- La cobertura lingüística se limita a hindi y kannada; no se garantiza un buen comportamiento en otras lenguas índicas o en code-switching.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia y atribución de cada modelo upstream antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El autor no ha realizado entrenamiento ni evaluación; la calidad depende íntegramente de los checkpoints originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/madhushripatil032003/indic-whisper-ggml
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- ARTPARK-IISc/whisper-small-vaani-hindi: https://huggingface.co/ARTPARK-IISc/whisper-small-vaani-hindi
- ARTPARK-IISc/whisper-small-vaani-kannada: https://huggingface.co/ARTPARK-IISc/whisper-small-vaani-kannada
- ARTPARK-IISc/whisper-tiny-vaani-hindi: https://huggingface.co/ARTPARK-IISc/whisper-tiny-vaani-hindi
- vasista22/whisper-kannada-base: https://huggingface.co/vasista22/whisper-kannada-base
- zindagi-technologies/whisper-small-hindi: https://huggingface.co/zindagi-technologies/whisper-small-hindi
