# bonsaiai/magenta-realtime-2-small

## Resumen

Magenta RealTime 2 small es un modelo de generación de audio musical en tiempo real desarrollado originalmente por Google DeepMind, publicado en Hugging Face como `google/magenta-realtime-2`. Esta ficha concreta, `bonsaiai/magenta-realtime-2-small`, es una conversión del modelo base realizada por bonsaiai para ejecutarse sobre unidades de procesamiento neuronal (NPU) en hardware de consumo, no un modelo nuevo. Genera audio musical estéreo a 48 kHz a partir de una descripción textual de estilo, procesando 25 fotogramas por segundo, lo que lo hace apto para síntesis musical continua y de baja latencia.

La relevancia de esta versión radica en su empaquetado para aceleradores específicos: AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores) mediante exportaciones IRON, Apple Neural Engine mediante Core AI, y CPU mediante paquetes Core ML. Esto permite ejecutar un modelo de audio generativo en portátiles y equipos de sobremesa sin GPU dedicada, algo poco habitual en esta categoría.

El modelo tiene 230 millones de parámetros y se distribuye bajo licencia CC-BY 4.0. No es compatible con transformers, llama.cpp ni ONNX Runtime: requiere la herramienta bonsaiai, que selecciona automáticamente la carpeta adecuada según el hardware detectado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Google DeepMind; conversión para NPU) |
| Parámetros totales | 230M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, lut8 (según exportación), exportación IRON para AMD NPU |
| Idiomas soportados | no disponible (condicionamiento por texto de estilo musical) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | Core AI, Core ML (.mlpackage), IRON (AMD XDNA2), no safetensors/GGUF |
| Frecuencia de muestreo de salida | 48 kHz estéreo |
| Tasa de generación | 25 fotogramas por segundo |
| Tamaño del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos internos en la información proporcionada. La model card indica que el modelo base es `google/magenta-realtime-2` (commit `010aa0dcb0dfd27b24f0ad07b4dad63e8f9521cc`) y que esta versión es una conversión cuantizada del mismo. La estructura de carpetas revela una descomposición en varios componentes: un codificador de texto MusicCoCa (`mrt2-musiccoca-text`), un codificador musical (`mrt2-musiccoca-music`), un decodificador SpectroStream (`mrt2-spectrostream-decoder`), un codificador SpectroStream (`mrt2-spectrostream-encoder`), además de módulos denominados `small-decoder`, `small-depth`, `small-encoder` y `small-temporal`. Esta descomposición sugiere un pipeline con condicionamiento textual, representación latente musical y decodificación de audio, pero no se detalla el mecanismo exacto ni los datos de entrenamiento.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de audio musical estéreo a 48 kHz condicionada por una descripción textual de estilo (MusicCoCa).
- Generación en tiempo real con una tasa de 25 fotogramas por segundo, adecuada para síntesis continua.
- Ejecución sobre NPU de AMD Ryzen AI (XDNA2) y Apple Neural Engine, además de CPU mediante Core ML.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de visión.
- No se documenta un modo de razonamiento (thinking mode).

## Casos de uso

- Composición musical asistida en portátiles: un músico puede generar bocetos de audio estéreo a 48 kHz describiendo el estilo en texto, ejecutando el modelo en la NPU del propio equipo sin depender de la nube.
- Prototipado de bandas sonoras para vídeo: la generación a 25 fotogramas por segundo permite producir fragmentos musicales de forma iterativa y ajustar el estilo mediante nuevas descripciones, integrándose en herramientas de edición.
- Instalaciones artísticas interactivas: al ejecutarse sobre Apple Neural Engine o Ryzen AI, el modelo puede alimentar una instalación que reaccione a estímulos externos traduciéndolos en descripciones de estilo y generando música continua.
- Aplicaciones de bienestar y meditación: generación de paisajes sonoros adaptativos en dispositivos de consumo, aprovechando la baja demanda de memoria (1,2 GB en Apple, 2,7 GB en AMD) para integrarse en apps de escritorio.
- Investigación en generación musical: el repositorio expone los componentes por separado (codificador de texto, codificador musical, decodificador SpectroStream), lo que facilita experimentar con cada etapa del pipeline en hardware de consumo.
- Demostraciones y docencia: el modelo cabe en máquinas de 8 GB y se despliega con un único comando (`bonsaiai-audio generate -m magenta-realtime-2-small`), lo que lo hace útil para talleres sobre modelos generativos de audio sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,7 GB en ejecución sobre AMD Ryzen AI NPU; 1,2 GB en Apple Neural Engine; el modelo base ocupa 230M parámetros.
- Memoria mínima de máquina: 8 GB en ambos casos (AMD XDNA2 y Apple Neural Engine).
- GPU dedicadas: no se documentan; el modelo está orientado a NPU y CPU, no a CUDA.
- Cabe en hardware de consumo: sí, en equipos con AMD Ryzen AI (Strix Point o posteriores) y en cualquier Mac con Core AI (macOS 27 o posterior), incluidos M1 a M5 y sus variantes c/s/d.
- Despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-audio generate -m magenta-realtime-2-small`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Descarga: 2,91 GB en AMD XDNA2; 1,1 GB en Apple Neural Engine.
- Latencia y throughput: no disponibles más allá de la tasa de 25 fotogramas por segundo del modelo base.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo solo funciona con la herramienta bonsaiai; no es un modelo transformers, llama.cpp ni ONNX, y su `config.json` no es un config de transformers.
- La licencia CC-BY 4.0 exige atribuir a Magenta RealTime 2 de Google DeepMind el crédito allí donde se use la música generada.
- La conversión está cuantizada (fp16 y lut8), lo que puede introducir pérdidas de calidad respecto al modelo original.
- El soporte en Windows para AMD XDNA2 se realiza a través de XRT y no ha sido verificado según la model card.
- En Mac sin carpeta específica para su chip, Core AI compila el modelo la primera vez, lo que añade latencia inicial.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base en la información disponible.
- No se especifican restricciones adicionales de uso comercial más allá de las condiciones de CC-BY 4.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/magenta-realtime-2-small
- Modelo base: https://huggingface.co/google/magenta-realtime-2
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
