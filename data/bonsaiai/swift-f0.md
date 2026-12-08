# bonsaiai/swift-f0

## Resumen

Swift-f0 es un modelo de estimación de pitch (detección de frecuencia fundamental, F0) diseñado para analizar la altura tonal de una única voz o instrumento en intervalos de 16 ms, cubriendo un rango de 47 a 2094 Hz e incluyendo una puntuación de confianza de sonoridad. Con tan solo 14.000 parámetros, es un modelo de una ligereza extrema pensado para ejecutarse en hardware de borde, no en servidores de GPU.

La versión publicada por bonsaiai (`bonsaiai/swift-f0`) no es un modelo original, sino una conversión del modelo `aaatmy/swift-f0-onnx` para su ejecución en NPUs, concretamente en el Apple Neural Engine (Core AI) y en CPU (Core ML). El repositorio contiene únicamente los artefactos necesarios para que la herramienta bonsaiai ejecute el modelo sin necesidad de conversión previa: exportaciones Core AI y paquetes Core ML.

El modelo es relevante para desarrolladores que necesiten análisis de pitch en tiempo real en dispositivos Apple (Macs con chip M1 a M5) o en CPU, con un consumo de memoria de aproximadamente 0,06 GB. No es un modelo de lenguaje ni un transformer generativo: es una red neuronal pequeña y especializada en una tarea de procesamiento de audio concreta. Su licencia MIT permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal especializada en estimación de pitch (no disponible el detalle exacto de capas) |
| Parametros totales | 14.000 (14K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio, ventana de análisis de 16 ms) |
| Tipos de cuantizacion | FP16 (exportación `swiftf0-r3-fp16-t1896`); el modelo base es una versión cuantizada de `aaatmy/swift-f0-onnx` |
| Idiomas soportados | No aplica (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | Core AI (`.coreai`), Core ML (`.mlpackage`), con archivos `.onnxpart` auxiliares |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de que se trata de una red neuronal de 14.000 parámetros especializada en estimación de pitch. El modelo base `aaatmy/swift-f0-onnx` es una conversión a ONNX del modelo SwiftF0 0.3.0, desarrollado originalmente en el repositorio `lars76/swift-f0`. La versión de bonsaiai es una cuantización adicional de ese modelo ONNX, exportada a formatos Core AI y Core ML para ejecución en NPUs de Apple.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens (no aplica en audio), ni sobre si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación técnica destacable es la conversión y cuantización para ejecución eficiente en el Apple Neural Engine, con carpetas específicas por chip (`coreai-h13g` para M1, `coreai-h14g` para M2, etc.) y compilación anticipada para cada Neural Engine.

## Capacidades

- Estimación de pitch (frecuencia fundamental, F0) de una única voz o instrumento cada 16 ms.
- Cobertura de un rango de frecuencia de 47 a 2094 Hz.
- Proporciona una puntuación de confianza de sonoridad (voicing confidence) junto con cada estimación.
- Ejecución en Apple Neural Engine (Macs con Core AI, macOS 27 o posterior) y en CPU mediante Core ML en cualquier sistema operativo que soporte bonsaiai.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, ya que no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio generativo; su única función es el análisis de audio para detección de pitch.

## Casos de uso

- Afinación de instrumentos en tiempo real: el modelo puede estimar la frecuencia fundamental de una nota cada 16 ms, lo que permite construir un afinador software que detecte desviaciones de afinación con latencia mínima en un Mac con Neural Engine.
- Análisis de voz para aplicaciones de música: integración en herramientas de corrección de tono (autotune) que necesiten detección de pitch precisa y ligera, ejecutándose localmente sin enviar audio a la nube.
- Seguimiento de pitch en educación musical: aplicaciones didácticas que muestren al usuario la altura tonal de su canto o instrumento en tiempo real, aprovechando el bajo consumo de memoria (0,06 GB) y la ejecución en NPU.
- Procesamiento de audio en dispositivos de borde: despliegue en Macs sin GPU dedicada, ya que el modelo se ejecuta en CPU (Core ML) o en el Neural Engine integrado, sin necesidad de hardware especializado.
- Investigación en análisis de señales de audio: uso como componente ligero para extracción de características F0 en pipelines de investigación sobre prosodia, música o habla, donde se requiera un modelo de 14K parámetros fácil de ejecutar.
- Prototipado rápido de aplicaciones de audio en macOS: la integración mediante el comando `bonsaiai-audio pitch -m swift-f0` permite incorporar detección de pitch en herramientas de línea de comandos o scripts sin gestionar conversiones de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica (no es un modelo de GPU; consume aproximadamente 0,06 GB de memoria en ejecución).
- GPU recomendadas: no aplica; el modelo está diseñado para NPU (Apple Neural Engine) y CPU.
- Cabe en cualquier Mac con chip M1 a M5 (y variantes c/s/d) mediante Core AI, y en cualquier sistema operativo que ejecute bonsaiai mediante Core ML en CPU.
- Memoria mínima de la máquina: 8 GB según la tabla del autor.
- Opciones de despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-audio pitch -m swift-f0`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; la ventana de análisis es de 16 ms, lo que sugiere una resolución temporal adecuada para aplicaciones en tiempo real, pero no se proporcionan cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/swift-f0 | 14K | Estimación de pitch | 16 ms | MIT | Hugging Face (bonsaiai) |
| aaatmy/swift-f0-onnx | No disponible | Estimación de pitch | No disponible | No disponible | Hugging Face (ONNX) |
| lars76/swift-f0 (original) | 14K | Estimación de pitch | 16 ms | MIT | GitHub |

No se dispone de información sobre otros modelos comparables de estimación de pitch en la información proporcionada. La comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo solo estima el pitch de una única voz o instrumento; no maneja polifonía ni múltiples fuentes simultáneas.
- El rango de frecuencia está limitado a 47–2094 Hz; fuera de ese rango no se ofrecen estimaciones fiables.
- No es un modelo de transformers, llama.cpp ni ONNX estándar: los archivos solo funcionan con la herramienta bonsaiai, y el `config.json` no es un config de transformers.
- La versión de bonsaiai es una cuantización del modelo ONNX, por lo que puede presentar una ligera pérdida de precisión respecto al modelo original.
- La ejecución en Apple Neural Engine requiere macOS 27 o posterior y un Mac con Core AI; en otros sistemas solo se ejecuta en CPU mediante Core ML.
- No se han publicado datos sobre sesgos, riesgo de alucinación (no aplica a este tipo de modelo) ni evaluaciones de robustez en condiciones de ruido.
- La licencia MIT permite uso comercial, pero el autor no proporciona garantías ni soporte; el mantenimiento depende de la herramienta bonsaiai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/swift-f0
- Modelo base ONNX: https://huggingface.co/aaatmy/swift-f0-onnx
- Repositorio original (GitHub): https://github.com/lars76/swift-f0
- Licencia original: https://github.com/lars76/swift-f0/blob/main/LICENSE
- Herramienta bonsaiai (GitHub): https://github.com/shibukawa/bonsaiai
