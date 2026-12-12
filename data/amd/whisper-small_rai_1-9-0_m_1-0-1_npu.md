# amd/whisper-small_rai_1.9.0_m_1.0.1_npu

## Resumen

El modelo `amd/whisper-small_rai_1.9.0_m_1.0.1_npu` es una version optimizada y cuantizada de `openai/whisper-small`, publicada por AMD para su ejecucion sobre las unidades de procesamiento neuronal (NPU) integradas en los procesadores AMD Ryzen AI. Se distribuye en formato ONNX y esta disenado especificamente para acelerar la inferencia de reconocimiento automatico del habla (ASR) en hardware de consumo AMD, aprovechando el motor Ryzen AI (identificado en el nombre como `rai_1.9.0`) sobre un modelo de operadores versionado (`m_1.0.1`).

El modelo hereda la arquitectura transformer encoder-decoder de Whisper Small, con aproximadamente 244 millones de parametros, y conserva el pipeline `automatic-speech-recognition` de Hugging Face. Su proposito no es introducir mejoras de calidad respecto al original, sino ofrecer una ruta de despliegue eficiente en NPU para transcripcion de audio en local, con latencia reducida y bajo consumo energetico en equipos con Ryzen AI.

Es relevante ahora porque refleja la tendencia de los fabricantes de silicio a publicar artefactos listos para produccion que aprovechan aceleradores dedicados (NPU) en lugar de depender exclusivamente de GPU o CPU. El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face, lo que limita su uso a usuarios que completen ese paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small), exportado a ONNX |
| Parametros totales | aproximadamente 244 millones (heredados de openai/whisper-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small usa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | cuantizacion para NPU Ryzen AI (detalle exacto no disponible) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Small de OpenAI: un transformer encoder-decoder entrenado para transcripcion y traduccion de voz, que procesa espectrogramas Mel de audio en ventanas de 30 segundos y genera texto de forma autorregresiva. AMD no ha reentrenado el modelo; su aportacion consiste en la conversion a ONNX y la optimizacion para el runtime Ryzen AI, de modo que la inferencia se ejecute sobre la NPU del sistema.

No se dispone de informacion sobre el proceso de cuantizacion exacto, el conjunto de calibracion empleado ni las metricas de degradacion respecto al modelo original. El nombre del repositorio sugiere una version de runtime Ryzen AI (1.9.0) y una version de modelo de operadores (1.0.1), pero los detalles tecnicos de esas versiones no estan documentados en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en el pipeline `automatic-speech-recognition`.
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper Small, sujeta a verificacion en esta version cuantizada).
- Deteccion de idioma y transcripcion multilingue (heredada del modelo base, aunque los idiomas concretos soportados no estan listados).
- Procesamiento de audio en ventanas de 30 segundos, con manejo de audio mas largo mediante segmentacion.
- Ejecucion acelerada en NPU AMD Ryzen AI mediante ONNX Runtime.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido, ya que es un modelo puramente ASR.

## Casos de uso

- Transcripcion local de reuniones: el modelo puede ejecutarse sobre la NPU de un portatil Ryzen AI para transcribir audio sin enviar datos a la nube, lo que resulta adecuado por privacidad y bajo consumo.
- Subtitulado automatico de video en escritorio: integrable en herramientas de edicion que necesiten generar subtitulos en tiempo casi real aprovechando la NPU y liberando la GPU.
- Asistentes de voz en aplicaciones de escritorio: la baja latencia esperada en NPU permite alimentar pipelines de comandos de voz o dictado en aplicaciones nativas.
- Notas de voz a texto en entornos sin conectividad: al ejecutarse en local sobre hardware de consumo, es util en escenarios offline o con requisitos de soberania de datos.
- Procesamiento por lotes de archivos de audio en estaciones de trabajo AMD: la eficiencia energetica de la NPU reduce el coste de transcripciones masivas frente a ejecucion en CPU.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en aplicaciones de videollamada que corran en equipos Ryzen AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere un procesador AMD Ryzen AI con NPU compatible y el runtime Ryzen AI (version 1.9.0 segun el nombre del repositorio).
- VRAM estimada: no aplica en el escenario objetivo, ya que la inferencia se delega a la NPU; en ejecucion sobre GPU/CPU convencional, Whisper Small en fp16 requiere aproximadamente 0,5-1 GB de memoria.
- GPU recomendadas: no disponibles para esta version; el artefacto esta orientado a NPU, no a GPU.
- Cabe en GPU de consumo si se reexporta o se usa el modelo base, pero esta version ONNX concreta esta pensada para NPU.
- Opciones de despliegue: ONNX Runtime con el proveedor de ejecucion de Ryzen AI; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Orientacion |
|---|---|---|---|---|---|
| amd/whisper-small_rai_1.9.0_m_1.0.1_npu | ~244 M | ventanas de 30 s | Apache 2.0 | ONNX | NPU Ryzen AI |
| openai/whisper-small | ~244 M | ventanas de 30 s | Apache 2.0 | safetensors / PyTorch | GPU/CPU generica |
| openai/whisper-base | ~74 M | ventanas de 30 s | Apache 2.0 | safetensors / PyTorch | GPU/CPU generica |
| openai/whisper-medium | ~769 M | ventanas de 30 s | Apache 2.0 | safetensors / PyTorch | GPU/CPU generica |

La diferencia principal frente a las alternativas es el empaquetado para NPU y la optimizacion de runtime de AMD; en calidad de transcripcion se espera un comportamiento equivalente al modelo base, aunque no se han publicado mediciones que lo confirmen.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Dependencia de hardware especifico: requiere una NPU AMD Ryzen AI compatible y el runtime correspondiente, lo que limita su portabilidad.
- Al ser una version cuantizada, puede presentar una ligera degradacion en la precision de transcripcion respecto al modelo original; no se han publicado metricas que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o habla no vista en entrenamiento.
- Sesgos linguisticos y acusticos heredados del modelo base; los idiomas soportados no estan documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos adicionales asociados al acceso gated.
- No apto para tareas distintas de ASR (no es un modelo de proposito general ni soporta tool calling).

## Enlaces

- Hugging Face: https://huggingface.co/amd/whisper-small_rai_1.9.0_m_1.0.1_npu
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- Ryzen AI de AMD: https://www.amd.com/en/products/software/ryzen-ai.html
