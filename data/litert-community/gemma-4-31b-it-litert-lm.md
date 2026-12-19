# litert-community/gemma-4-31B-it-litert-lm

## Resumen

Gemma 4 31B IT es un modelo de lenguaje de 31.000 millones de parámetros desarrollado por Google, perteneciente a la familia Gemma y construido con la misma tecnología de investigación que los modelos Gemini. Esta ficha corresponde a la distribución `litert-community/gemma-4-31B-it-litert-lm`, una versión cuantizada del modelo base `google/gemma-4-31B-it` empaquetada en formato `.litertlm` para su despliegue en web y escritorio mediante el framework LiteRT-LM.

El modelo está pensado para ejecución local en dispositivos de usuario final (portátiles, sobremesa y navegador), lo que permite acceso privado a IA generativa sin conexión a internet. La versión GPU (`gemma-4-31B-it-gpu.litertlm`, 20,1 GB en disco) soporta texto, visión y decodificación especulativa mediante Multi-Token Prediction (MTP), con aceleración por ML Drift sobre Apple Metal, WebGPU/Direct3D 12, WebGPU/Vulkan y WebGPU.

Su relevancia actual radica en que ofrece un modelo de tamaño medio (31B) con contexto escalable hasta 256K tokens, cuantización QAT con pesos int4 por bloques y activaciones en coma flotante, y una pila de orquestación (LiteRT-LM) que incluye gestión de KV-cache, plantillas de prompt y function calling.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 31.000 millones (según denominación del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (escalable; ejemplo de ejecución con 64K) |
| Tipos de cuantización | QAT con pesos int4 por bloques y activaciones float; KV cache opcional INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, composición del dataset de entrenamiento ni si se aplicó RLHF o DPO). Lo que sí se documenta es el proceso de cuantización: se trata de un modelo cuantizado con Quantization-Aware Training (QAT), con pesos int4 por bloques y activaciones en coma flotante, optimizado específicamente para ejecución en GPU.

La innovación técnica destacable en esta distribución es la decodificación especulativa mediante Multi-Token Prediction (MTP), que según la model card puede aumentar la velocidad de decodificación entre 3 y 4 veces en salidas altamente estructuradas (por ejemplo, programación). El modo de especulación es configurable (`off`, `adaptive` u `on`), siendo `adaptive` el que especula solo cuando resulta mediblemente más rápido que la decodificación plana. Además, el runtime LiteRT-LM añade gestión de KV-cache, plantillas de prompt y function calling sobre LiteRT, con aceleración XNNPack para CPU y ML Drift para GPU.

## Capacidades

- Generación de texto en formato conversacional (variante IT, instruction-tuned).
- Capacidades de visión en la versión GPU (`--vision-backend=gpu`), con soporte completo desde LiteRT-LM v0.19.1+.
- Decodificación especulativa con Multi-Token Prediction (MTP), con aceleración de 3-4x en salidas estructuradas.
- Soporte de function calling, según se indica en la descripción de la capa de orquestación LiteRT-LM.
- Gestión de contexto largo, escalable hasta 256K tokens.
- Ejecución local y privada sin necesidad de conexión a internet.
- Soporte de KV cache INT8 opcional para reducir memoria y acelerar la decodificación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de escritorio privados: el modelo se ejecuta íntegramente en el dispositivo del usuario mediante LiteRT-LM, de modo que las conversaciones no salen del equipo y funcionan sin conexión, lo que es adecuado para entornos con requisitos de privacidad.
- Generación de código en local: gracias a la decodificación especulativa MTP, que acelera 3-4x la salida en texto altamente estructurado, el modelo es adecuado para completar y generar código en un IDE de escritorio.
- Aplicaciones web con IA en el navegador: la versión GPU soporta WebGPU, lo que permite desplegar el modelo en aplicaciones web sin backend, usando el navegador como runtime de inferencia.
- Análisis de documentos con contexto largo: con hasta 256K tokens de contexto, el modelo puede procesar documentos extensos, contratos o bases de código completas en una sola pasada.
- Flujos con function calling y agentes: la capa LiteRT-LM incluye plantillas de prompt y function calling, lo que facilita integrar el modelo en pipelines que invocan herramientas externas.
- Aplicaciones multimodales en escritorio: la versión GPU con backend de visión permite tareas de descripción de imágenes, OCR asistido o preguntas sobre capturas de pantalla en local.
- Prototipado y demostraciones en el navegador: la demo web oficial de LiteRT-LM permite probar el modelo directamente en el navegador, útil para validar casos de uso antes de integrarlo en una aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye benchmarks de rendimiento de inferencia en LiteRT-LM (prefill en tokens/segundo, tiempo de inicialización, memoria GPU pico) medidos sobre `gemma-4-31B-it-gpu.litertlm` con prompts de documentación real (~contexto - 1024 tokens de prefill, 256 tokens de decodificación, MTP desactivado), comparando KV cache FP16 e INT8 en macOS (Apple Metal, MacBook Pro con Apple M5 Max, GPU de 40 núcleos, 48 GB de memoria unificada), pero los valores numéricos de esas tablas no están recogidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GPU ocupa 20,1 GB en disco; el requisito de memoria GPU no se detalla numéricamente, pero la model card indica que el modelo es memory-aware y puede optimizarse según la memoria GPU disponible reportada.
- GPU recomendadas: Apple Metal (macOS), WebGPU/Direct3D 12 (Windows), WebGPU/Vulkan (Linux) y WebGPU (navegador). El benchmark de referencia se ejecutó en un MacBook Pro con Apple M5 Max (GPU de 40 núcleos, 48 GB de memoria unificada).
- ¿Cabe en GPU de consumo? La versión GPU está pensada para escritorio, pero no se especifica en la información disponible qué GPUs de consumo concretas lo soportan.
- Opciones de despliegue: LiteRT-LM CLI (v0.21.0+ para soporte completo; v0.17.1+ para texto sin optimizar; v0.19.1+ para visión), instalable con `uv tool install --upgrade litert-lm` o `pip install -U litert-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas en la información disponible; la model card indica únicamente que la decodificación especulativa puede multiplicar por 3-4x la velocidad de decodificación en salidas estructuradas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Gemma 4 31B IT (LiteRT-LM) | 31B | hasta 256K | Apache 2.0 | `.litertlm`, ejecución local en web/escritorio |
| Gemma 4 31B IT (modelo base) | 31B | no disponible | Apache 2.0 | `google/gemma-4-31B-it` en Hugging Face |
| Alternativas de ~30B de otros proveedores | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar esta distribución con su propio modelo base `google/gemma-4-31B-it`. No se dispone de datos de modelos comparables de otros proveedores en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta explícitamente; como modelo generativo de lenguaje, aplica la advertencia estándar de verificar salidas.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto máximo documentado es de 256K tokens, con ejemplos de ejecución a 64K.
- Restricciones de licencia: Apache 2.0, lo que permite uso comercial con las obligaciones de atribución de la licencia.
- Requisitos de versión: la ejecución completa de la versión GPU exige LiteRT-LM v0.21.0 o superior (v0.17.1+ para texto sin optimizar, v0.19.1+ para visión).
- La versión GPU es GPU-only y está acelerada por ML Drift; no se documenta ejecución en CPU para ese archivo.
- El tamaño del repositorio es de 135,0 GB, muy superior al archivo GPU de 20,1 GB, por lo que conviene descargar solo el archivo necesario.
- La decodificación especulativa está desactivada por defecto (`--speculative-decoding` = `off`); debe activarse explícitamente.
- No se han publicado benchmarks de precisión en la información disponible, por lo que no es posible evaluar su rendimiento frente a otros modelos con datos objetivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/gemma-4-31B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Archivo GPU: https://huggingface.co/litert-community/gemma-4-31B-it-litert-lm/blob/main/gemma-4-31B-it-gpu.litertlm
- Documentación de LiteRT-LM CLI: https://ai.google.dev/edge/litert-lm/cli
- Demo web de LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html
