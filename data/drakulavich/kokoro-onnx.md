# drakulavich/kokoro-onnx

## Resumen

`kokoro-onnx` es un espejo (mirror) del fichero `kokoro-v1.0.onnx`, la exportación a ONNX del modelo de síntesis de voz Kokoro-82M desarrollado por hexgrad. Lo publica el usuario drakulavich dentro del repositorio `kesha-voice-kit` con el único propósito de garantizar la disponibilidad del artefacto: si el asset original de la release `model-files-v1.0` del proyecto `thewh1teagle/kokoro-onnx` se reemplaza o elimina, las instalaciones del kit no se rompen.

No se trata, por tanto, de un modelo nuevo ni de un reentrenamiento: es una copia byte a byte del ONNX original, con su SHA-256 documentado en `SHA256SUMS`. El modelo subyacente, Kokoro-82M, es un modelo de texto a voz (TTS) de 82 millones de parámetros, con licencia Apache-2.0, pensado para síntesis de voz ligera y desplegable en CPU o GPU modesta mediante el runtime ONNX.

Su relevancia es de infraestructura más que de investigación: permite reproducibilidad y despliegues deterministas de TTS en entornos donde no se quiere depender de la disponibilidad de una release de GitHub. El tamaño del repositorio es de 0,3 GB, coherente con un único fichero de pesos ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; arquitectura interna de Kokoro-82M no detallada en la informacion proporcionada) |
| Parametros totales | 82 millones (segun el nombre del modelo base, Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exportacion ONNX (el fichero `kokoro-v1.0.onnx`); no se detallan variantes cuantizadas en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`kokoro-v1.0.onnx`) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo. Se sabe que el modelo base es Kokoro-82M de hexgrad, con 82 millones de parametros, y que ha sido exportado a formato ONNX por el proyecto `thewh1teagle/kokoro-onnx` (cuyo codigo se distribuye bajo licencia MIT). El artefacto publicado aquí es una copia exacta del fichero `kokoro-v1.0.onnx` de la release `model-files-v1.0`, verificable mediante SHA-256.

No hay datos en la informacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de la exportacion ONNX mas alla de la propia conversion de formato para inferencia con el runtime ONNX.

## Capacidades

- Sintesis de texto a voz (pipeline `text-to-speech`).
- Inferencia mediante runtime ONNX, lo que facilita el despliegue en entornos sin PyTorch.
- Ejecucion ligera: con 82 millones de parametros, el modelo esta disenado para correr en CPU o en GPU de gama baja.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling, agentes, vision, audio de entrada o modo de razonamiento: no aplica (es un modelo TTS).

## Casos de uso

- Sintesis de voz en aplicaciones de escritorio: el fichero ONNX puede cargarse directamente con el runtime ONNX en herramientas locales, evitando dependencias de PyTorch y reduciendo el tamano del instalador.
- Integracion en el kit `kesha-voice-kit`: el proposito declarado del repositorio es servir como fuente estable del artefacto para que las instalaciones del kit no se rompan si la release original desaparece.
- Pipelines de CI/CD con builds reproducibles: al fijar el fichero y su SHA-256 en `SHA256SUMS`, se puede verificar la integridad del modelo en cada compilacion.
- Generacion de audiolibros o narracion por lotes: el bajo coste computacional de un modelo de 82M permite procesar grandes volumenes de texto en CPU.
- Asistentes de voz en dispositivos con recursos limitados: la huella de 0,3 GB del repositorio y la ejecucion ONNX lo hacen apto para sistemas embebidos o mini-PC.
- Prototipado de interfaces conversacionales: permite incorporar TTS en demos y pruebas de concepto sin infraestructura GPU dedicada.
- Archivado y espejo de artefactos de modelos: util para organizaciones que necesitan una copia interna controlada de los pesos con trazabilidad de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 82 millones de parametros y un fichero ONNX de aproximadamente 0,3 GB, la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer moderna es suficiente y probablemente innecesaria.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: runtime ONNX (libreria `onnx`), y el proyecto `thewh1teagle/kokoro-onnx` que empaqueta el modelo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kokoro-onnx (este repo) | 82M (modelo base Kokoro-82M) | no disponible | Apache-2.0 | ONNX | Espejo del ONNX de Kokoro-82M |
| hexgrad/Kokoro-82M | 82M | no disponible | Apache-2.0 | no disponible en la informacion | Modelo original de hexgrad |
| thewh1teagle/kokoro-onnx | 82M | no disponible | Codigo MIT; pesos Apache-2.0 | ONNX | Proyecto que exporta y empaqueta el modelo |

Los tres elementos comparados son, en la practica, el mismo modelo en distintos puntos de la cadena de distribucion; no se dispone de datos de benchmarks ni de contexto para comparar con alternativas TTS de otros autores.

## Limitaciones y advertencias

- Es un espejo, no un modelo mantenido: no recibira actualizaciones ni correcciones salvo que el autor lo reemplace manualmente.
- La informacion sobre idiomas soportados no esta disponible; no se debe asumir cobertura multilingue sin consultar la documentacion de Kokoro-82M.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede evaluar la calidad de la sintesis frente a alternativas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del proyecto `thewh1teagle/kokoro-onnx` (MIT) y del modelo base Kokoro-82M antes de redistribuir.
- Al ser una copia byte a byte, cualquier problema de calidad o sesgo del modelo original se hereda integramente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no es un canal de distribucion principal.
- No se documenta el proceso de exportacion a ONNX ni la version exacta del runtime ONNX requerida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drakulavich/kokoro-onnx
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Proyecto kokoro-onnx (exportacion ONNX): https://github.com/thewh1teagle/kokoro-onnx
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue de referencia sobre el asset de la release: https://github.com/drakulavich/kesha-voice-kit/issues/1747
