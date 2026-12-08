# bonsaiai/supertonic-3

## Resumen

Supertonic 3 es un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por Supertone. Esta ficha concreta, publicada por bonsaiai, no es el modelo original en formato convencional, sino una conversión cuantizada y empaquetada para ejecutarse sobre unidades de procesamiento neuronal (NPU): el NPU AMD Ryzen AI (arquitectura XDNA2, Strix Point y posteriores) y, como alternativa, la CPU mediante paquetes Core ML. El problema que resuelve es permitir la inferencia TTS local en hardware de consumo con aceleración NPU, sin depender de ONNX Runtime ni de una GPU dedicada.

El modelo genera audio WAV a 44,1 kHz a partir de texto en 31 idiomas y ofrece 10 voces, sin necesidad de fonemizador (el texto se procesa directamente). La conversión emplea fp16 en Apple y bf16 en AMD, y el repositorio ocupa 0,8 GB en total, de los cuales la máquina descarga aproximadamente 0,73 GB para el NPU AMD.

Es relevante porque demuestra un patrón de despliegue de TTS en el borde (edge) sobre NPU integradas, un nicho poco cubierto por los formatos habituales (GGUF, ONNX, safetensors). Conviene subrayar que estos ficheros solo funcionan con la herramienta bonsaiai y no son compatibles con transformers, llama.cpp ni ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; conversión con export IRON para NPU AMD y paquetes Core ML para CPU) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa texto de entrada; sin ventana de contexto declarada) |
| Tipos de cuantización | fp16 (Apple), bf16 (AMD); conversión cuantizada respecto al modelo base |
| Idiomas soportados | 31 idiomas (lista no detallada en la información disponible) |
| Licencia | openrail-m (BigScience Open RAIL-M); uso comercial permitido con restricciones de uso |
| Formato de pesos | export IRON para AMD XDNA2 (`amd-xdna2/*`) y paquetes Core ML (`.mlpackage`) con ficheros `.onnxpart`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo original Supertonic 3 en la información proporcionada. La model card de esta conversión describe un pipeline TTS compuesto por módulos separados, deducibles de los nombres de los paquetes Core ML: un codificador (encoder), un estimador de duración (duration/estimator) y un vocoder. Los paquetes están parametrizados por longitud de token (t64, t128, t256) y por longitud latente (l32, l64, l128), lo que sugiere variantes optimizadas para distintas longitudes de entrada.

El modelo original se distribuye en el repositorio Supertone/supertonic-3 (commit 3cadd1ee6394adea1bd021217a0e650ede09a323). Esta conversión no aporta información sobre el dataset de entrenamiento, el número de tokens ni si hubo ajuste por RLHF o DPO. La innovación técnica destacable es la ausencia de fonemizador: el modelo sintetiza directamente desde los caracteres del texto, y la conversión elimina la dependencia de ONNX Runtime para ejecutarse sobre NPU.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, generando audio WAV a 44,1 kHz.
- Soporte de 31 idiomas de entrada.
- 10 voces disponibles.
- Síntesis sin fonemizador: procesa el texto directamente desde sus caracteres.
- Ejecución en NPU AMD Ryzen AI (XDNA2) y en CPU mediante Core ML.
- No incluye tool calling, function calling, razonamiento multi-paso ni capacidades de agente (no es un modelo de lenguaje).
- No dispone de modo de visión, audio de entrada ni modo thinking.

## Casos de uso

- Lectura por voz de artículos o documentos en local: el modelo convierte texto a audio a 44,1 kHz en el propio dispositivo, sin enviar contenido a servicios en la nube, lo que resulta adecuado para privacidad y para portátiles con NPU Ryzen AI.
- Asistentes de voz embebidos en aplicaciones de escritorio: con 10 voces y 31 idiomas, permite ofrecer respuestas habladas en herramientas de productividad que corren sobre CPU o NPU sin GPU dedicada.
- Accesibilidad: generación de narración para personas con discapacidad visual en equipos de consumo, aprovechando la inferencia local y el bajo consumo de la NPU.
- Sistemas de megafonía o avisos automatizados en entornos con hardware AMD Ryzen AI, donde el despliegue en NPU reduce la latencia frente a la CPU.
- Prototipado de interfaces conversacionales en investigación: permite experimentar con TTS multilingüe en portátiles sin infraestructura cloud, descargando solo los 0,73 GB que la máquina necesita.
- Generación de audio para contenido educativo o audiolibros en 31 idiomas, con la ventaja de que el modelo no requiere fonemizador y simplifica el pipeline de integración.
- Evaluación de despliegue TTS en el borde para productos que exigen funcionamiento offline, usando los paquetes Core ML como alternativa cuando no hay NPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria en ejecución: aproximadamente 0,8 GB según la model card; descarga de 0,73 GB para el NPU AMD.
- Máquina mínima recomendada por bonsaiai: 8 GB de memoria para el perfil AMD XDNA2.
- NPU compatible: AMD Ryzen AI con arquitectura XDNA2 (Strix Point y posteriores), en Linux (verificado); Windows a través de XRT (no verificado todavía).
- CPU: cualquier sistema operativo que soporte bonsaiai, mediante los paquetes Core ML ejecutados por el propio ejecutor de bonsaiai.
- GPU dedicadas: no se mencionan; el modelo está orientado a NPU y CPU, no a GPU.
- Despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-audio tts -m supertonic-3`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (TTS en NPU) con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los ficheros solo funcionan con bonsaiai; no son un modelo de transformers, llama.cpp ni ONNX, y `config.json` no es una configuración de transformers.
- La lista completa de los 31 idiomas no se detalla en la información disponible.
- No se especifican sesgos conocidos ni tasas de error del modelo original.
- Riesgo de alucinación no aplicable en el sentido de texto generado, pero sí posible en la pronunciación o entonación de textos ambiguos; no hay datos al respecto.
- Licencia openrail-m: el uso comercial está permitido, pero las restricciones de uso del Anexo A (prohibición de usos ilícitos, daño a menores, desinformación, acoso, etc.) vinculan cualquier uso y se transmiten a los derivados.
- La conversión está derivada de los pesos originales (cuantizada) y queda sujeta a la misma licencia.
- El soporte en Windows mediante XRT no está verificado.
- Al ser una conversión cuantizada, la calidad de audio puede diferir de la del modelo original; no se aportan métricas de fidelidad.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/bonsaiai/supertonic-3
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Licencia del modelo base: https://huggingface.co/Supertone/supertonic-3/blob/main/LICENSE
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
