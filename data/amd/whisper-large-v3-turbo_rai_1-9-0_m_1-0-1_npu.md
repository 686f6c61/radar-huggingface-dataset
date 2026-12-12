# amd/whisper-large-v3-turbo_rai_1.9.0_m_1.0.1_npu

## Resumen

Este repositorio contiene una versión optimizada de `openai/whisper-large-v3-turbo` para su ejecución sobre las NPU (unidades de procesamiento neuronal) de los procesadores AMD Ryzen AI, publicada por AMD. El modelo base es el Whisper large-v3-turbo de OpenAI, un sistema de reconocimiento automático del habla (ASR) de tipo encoder-decoder transformer, y esta variante lo empaqueta en formato ONNX con cuantización y adaptaciones específicas para el stack Ryzen AI (versión RAI 1.9.0, revisión de modelo 1.0.1). El objetivo es permitir la transcripción de audio en local sobre hardware de PC con NPU integrada, sin depender de GPU dedicada ni de servicios en la nube.

La relevancia de esta ficha radica en que ejemplifica la tendencia de portar modelos de IA generativa a aceleradores de bajo consumo integrados en portátiles y mini-PC. El repositorio ocupa 3,9 GB, lo que es coherente con los pesos del modelo turbo (aproximadamente 809 millones de parámetros en el modelo original) más los artefactos de despliegue. Al estar basado en `whisper-large-v3-turbo`, hereda las capacidades multilingües y de transcripción del modelo de OpenAI, aunque la información disponible no detalla los idiomas efectivamente soportados en esta compilación concreta.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es MIT, lo que facilita su uso comercial, aunque conviene verificar las condiciones del modelo base de OpenAI y del stack Ryzen AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large-v3-turbo), exportado a ONNX para NPU Ryzen AI |
| Parametros totales | no disponible en la informacion (el modelo base whisper-large-v3-turbo tiene ~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | cuantizacion para NPU Ryzen AI (el tag indica `base_model:quantized`); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (con artefactos de despliegue Ryzen AI) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, un transformer encoder-decoder diseñado para reconocimiento automático del habla. La variante "turbo" reduce el número de capas del decoder respecto a large-v3, lo que disminuye la latencia de decodificación a costa de una ligera pérdida de precisión. Esta publicación de AMD no reentrena el modelo: parte de `openai/whisper-large-v3-turbo`, lo convierte a ONNX y lo adapta para ejecutarse sobre la NPU de Ryzen AI mediante el runtime RAI (versión 1.9.0) y la revisión de modelo 1.0.1.

No se dispone de información sobre los datos de entrenamiento originales en esta ficha (OpenAI no los detalla en la model card de referencia), ni sobre procesos de RLHF o DPO, que no aplican a un modelo ASR supervisado. La innovación técnica de esta publicación es el empaquetado para NPU: exportación ONNX, cuantización y compatibilidad con el stack de inferencia de AMD Ryzen AI, orientado a ejecución local de baja latencia y bajo consumo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) sobre ventanas de audio de 30 segundos, con la pipeline `automatic-speech-recognition`.
- Capacidades multilingües heredadas del modelo base Whisper large-v3-turbo (los idiomas concretos no están listados en la información disponible).
- Detección de idioma y traducción de voz a texto, según las capacidades del modelo base (no confirmadas explícitamente en esta compilación).
- Ejecución acelerada en NPU AMD Ryzen AI mediante ONNX Runtime y el stack RAI.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones: el modelo puede procesar audio de reuniones en el propio PC con NPU Ryzen AI, sin enviar datos a la nube, lo que resulta adecuado por privacidad y por el bajo consumo del acelerador.
- Subtitulado de vídeo en tiempo casi real: al ejecutarse sobre NPU, libera la CPU y la GPU para otras tareas de edición, y la variante turbo reduce la latencia de decodificación.
- Dictado por voz en aplicaciones de escritorio: integración mediante ONNX Runtime en herramientas de productividad que requieran entrada de voz local.
- Transcripción de llamadas de atención al cliente: procesamiento por lotes en equipos de sobremesa con Ryzen AI, manteniendo los datos en la infraestructura propia.
- Accesibilidad: generación de subtítulos automáticos para contenido multimedia en aplicaciones de escritorio o kioscos con hardware AMD.
- Investigación en ASR sobre aceleradores: banco de pruebas para comparar latencia y precisión de Whisper en NPU frente a CPU y GPU en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: procesadores AMD Ryzen AI con NPU integrada (la información no especifica los modelos concretos compatibles).
- VRAM: no aplica; el modelo se ejecuta sobre NPU y memoria del sistema. El repositorio ocupa 3,9 GB, por lo que se requiere espacio en disco equivalente y memoria RAM suficiente para cargar los artefactos.
- GPU dedicada: no necesaria para el objetivo de esta publicación.
- Despliegue: ONNX Runtime con el stack Ryzen AI (RAI 1.9.0); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amd/whisper-large-v3-turbo_rai_1.9.0_m_1.0.1_npu | no disponible (~809 M en el base) | ventanas de 30 s | ONNX (NPU Ryzen AI) | MIT | gated en Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | ventanas de 30 s | safetensors / PyTorch | MIT | público en Hugging Face |
| openai/whisper-large-v3 | ~1,55 mil millones | ventanas de 30 s | safetensors / PyTorch | MIT | público en Hugging Face |
| whisper-large-v3-turbo en otros runtimes (p. ej. CTranslate2, GGML) | ~809 M | ventanas de 30 s | CT2 / GGML | MIT | público |

La diferencia principal de esta publicación frente al modelo original es el empaquetado para NPU Ryzen AI; en precisión y capacidades debería ser equivalente al base turbo, aunque no hay datos de benchmarks en la información disponible para confirmarlo.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización en pipelines de CI/CD.
- Sin datos de benchmarks ni de idiomas soportados en esta compilación; no se puede garantizar el rendimiento en idiomas distintos de los del modelo base sin validación previa.
- Riesgo de alucinación inherente a los modelos ASR: Whisper puede generar texto plausible en segmentos con ruido, silencio o audio de baja calidad.
- Sesgos heredados del corpus de entrenamiento del modelo base de OpenAI (acentos, variedades dialectales y dominios poco representados).
- Dependencia del stack Ryzen AI (RAI 1.9.0) y de hardware AMD con NPU; no es portable a otros aceleradores sin reconversión.
- Aunque la licencia declarada es MIT, conviene revisar las condiciones del modelo base y del runtime de AMD antes de un uso comercial en producción.
- La cuantización para NPU puede introducir una degradación de precisión respecto al modelo en punto flotante; no se documenta su magnitud.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amd/whisper-large-v3-turbo_rai_1.9.0_m_1.0.1_npu
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
- Documentación de AMD Ryzen AI: https://www.amd.com/en/products/software/ryzen-ai.html
