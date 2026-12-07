# litert-community/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen y empaquetado por la comunidad litert-community para su ejecución local mediante LiteRT-LM, el runtime de Google para inferencia en dispositivo. El modelo resuelve el problema de desplegar un LLM de gran capacidad (35.000 millones de parámetros totales, 3.000 millones activos por token) en hardware de consumo y estaciones de trabajo, manteniendo capacidades de razonamiento, visión y uso de herramientas.

La versión publicada en este repositorio no es un reentrenamiento, sino una conversión del modelo base Qwen/Qwen4-35B-A3B a un único fichero `.litertlm` de 29,4 GB, optimizado para aceleración por GPU (Metal en Apple Silicon, WebGPU en Windows/Linux/web y TensorRT-RTX en GPUs NVIDIA) y con soporte de contexto largo de 256K tokens por defecto, ampliable hasta 1M.

Su relevancia actual radica en que combina una arquitectura MoE eficiente en cómputo con contexto de un millón de tokens, comprensión de imágenes y tool calling paralelo, todo bajo licencia Apache 2.0 y con un servidor compatible con la API de OpenAI, lo que facilita flujos agénticos locales sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 35B |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 256K por defecto, hasta 1M con `--max-num-tokens` |
| Tipos de cuantizacion | No disponible (pesos empaquetados en `.litertlm`; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (runtime LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. Es multimodal (entrada de texto e imagen) y está diseñado para contexto largo y flujos agénticos.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Esta conversión concreta no añade datos de entrenamiento: se limita a empaquetar los pesos originales de Qwen/Qwen4-35B-A3B en el formato `.litertlm` para el runtime LiteRT-LM, que integra aceleración mediante ML Drift (Metal en Apple Silicon, WebGPU en Windows/Linux/web) y NVIDIA TensorRT-RTX en GPUs RTX.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 1M tokens.
- Comprensión de imágenes: lectura de capturas de pantalla, recibos, tablas, gráficos y código, además de interpretación de disposición espacial en fotografías.
- Tool calling y function calling, incluyendo llamadas paralelas a herramientas.
- Orientación a agentes: verificado en tareas de codificación en vivo y agentes de terminal a través de `litert-lm serve`.
- Modo de razonamiento configurable mediante el flag `--thinking` (etiquetas think).
- Servidor compatible con la API de OpenAI, integrable con clientes como Open WebUI y el SDK Google Antigravity.
- Ejecución local multiplataforma: macOS, Windows, Linux, Android, iOS y web.

## Casos de uso

- Agentes de codificación locales: el modelo puede ejecutar tareas de edición y terminal dentro de un pipeline agéntico usando `litert-lm serve` con tool calling paralelo, sin enviar código a servicios externos.
- Análisis de documentos con contexto masivo: procesar contratos, informes o bases de código completas en una sola ventana de hasta 1M tokens, adecuado para auditorías y resúmenes extensos.
- Extracción de datos de imágenes: digitalizar recibos, tablas y formularios mediante la capacidad de visión, útil en automatización de contabilidad y back office.
- Asistente de atención al cliente autoalojado: desplegar un endpoint compatible con OpenAI en infraestructura propia para conversaciones multi-turno con contexto largo y sin fugas de datos.
- Análisis de capturas y UI en pruebas de software: interpretar screenshots y código para generar informes de errores o sugerencias de corrección en pipelines de QA.
- Automatización de escritorio y terminal: agentes que interpretan el estado de la pantalla y ejecutan comandos, aprovechando la comprensión espacial de imágenes y el tool calling.
- Prototipado en portátil: desarrollo y pruebas de aplicaciones LLM en un Mac de 36 GB o una GPU de 24 GB de VRAM, sin necesidad de clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Mac: Apple Silicon con 36 GB o más de memoria unificada; un contexto de 1M tokens funciona en un Mac de 36 GB sin swap según el autor.
- Windows/Linux con GPU: 24 GB o más de VRAM.
- Solo CPU: 32 GB o más de RAM.
- Aceleración: Metal nativo en Apple Silicon, WebGPU en Windows/Linux/web, TensorRT-RTX en GPUs NVIDIA RTX mediante `--backend=npu`.
- Despliegue: CLI `litert-lm` (paquete `litert-lm-nightly`), servidor compatible con OpenAI en `http://localhost:9379/v1`.
- VRAM y latencia/throughput exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/despliegue |
|---|---|---|---|---|
| Qwen4-35B-A3B (LiteRT-LM) | 35B totales / ~3B activos | 256K, hasta 1M | Apache 2.0 | `.litertlm`, LiteRT-LM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Pesos originales (formato no detallado) |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- No se detallan los idiomas soportados; el comportamiento multilingüe no está garantizado fuera de los idiomas del modelo base.
- Riesgo de alucinación inherente a los LLM; no se han publicado evaluaciones de fidelidad para esta conversión.
- Sesgos conocidos del modelo base no documentados en esta ficha.
- El formato `.litertlm` requiere el runtime LiteRT-LM; no es directamente compatible con vLLM, llama.cpp u Ollama.
- El contexto de 1M tokens exige configuración explícita (`--max-num-tokens`) y hardware con memoria suficiente; rendimientos y latencia a esa longitud no están cuantificados.
- Requisitos de hardware relativamente altos para ser "on-device": 24 GB de VRAM o 36 GB de memoria unificada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación LiteRT-LM: https://developers.google.com/edge/litert-lm
- LiteRT: https://developers.google.com/edge/litert
- Guía "Bringing Qwen 4 to Your Laptop": https://huggingface.co/blog/litert-community/qwen4-in-litertlm
- Guía de configuración CLI: https://developers.google.com/edge/litert-lm/cli/configuration
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Blog ML Drift: https://developers.googleblog.com/ml-drift-next-gen-gpu-aiml-inference-at-the-edge/
