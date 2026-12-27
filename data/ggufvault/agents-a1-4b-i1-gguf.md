# ggufvault/Agents-A1-4B-i1-GGUF

## Resumen
Agents-A1-4B-i1-GGUF es un paquete de cuantizaciones GGUF en formato IQ4_XS del modelo multimodal Agents-A1-4B, originalmente publicado por InternScience y cuantizado por ggufvault mediante llama.cpp con protección de tensores de salida y embedding en Q8_0. El modelo base tiene 4.205.751.296 parámetros según los metadatos del Hub (la model card indica 4,54B), usa la arquitectura Qwen3_5ForConditionalGeneration y está orientado a uso agentico con soporte de visión y de llamada a herramientas.

Su relevancia práctica reside en que permite ejecutar localmente un modelo multimodal de más de 4.000 millones de parámetros con cuantización Q4, pensado para entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La ficha incluye una plantilla de chat ChatML compatible con plantillas Jinja y con etiquetas think, además de una plantilla específica para invocación de herramientas.

El repositorio ocupa 2,7 GB y se distribuye bajo licencia Apache 2.0. No se han publicado datos de benchmarks en la información disponible.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-lenguaje) |
| Parametros totales | 4.205.751.296 según metadatos del Hub (4,54B indicado en la model card) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (calibración iMatrix, perfil tensor-protected kaggle_27b_q8); las variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M se ofrecen en ggufvault/Agents-A1-4B-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 2,7 GB) |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un modelo de lenguaje multimodal de tipo vision-lenguaje con pipeline image-text-to-text. La plantilla de chat incrustada en el tokenizador incluye marcadores de visión para imágenes y vídeo (etiqueta vision_start, image_pad, vision_end) y soporta mensajes multimodales con contenido estructurado.

La cuantización se ha realizado con llama.cpp usando una corrección no lineal IQ* con calibración iMatrix sobre un corpus híbrido denominado bartowski_v6 o GGUFVault v6 (chat, herramientas, código y razonamiento). El conjunto de calibración combina portion de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La model card indica una plantilla ChatML con soporte de razonamiento (etiquetas think) de 8.913 caracteres y lista de parada con los tokens de control de ChatML.

## Capacidades
- Generación de lenguaje natural conversacional con plantilla ChatML.
- Razonamiento en cadena y modo de pensamiento mediante etiquetas think en la plantilla.
- Invocación de herramientas y funciones mediante bloques de llamada a herramienta con nombre y argumentos en JSON, según la plantilla de tools del repositorio.
- Flujos agenticos y de varios pasos, indicado por la etiqueta agentic.
- Procesamiento de entrada multimodal de imagen y vídeo según la plantilla de chat y las etiquetas vlm y vision.
- Orientado a usos de tipo conversacional, text-generation e image-text-to-text.
- Indexado y ejecución en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de plantillas Jinja (flag --jinja) y de consultas compatibles con endpoints.

## Casos de uso
- Asistente conversacional local: puede desplegarse en un equipo de escritorio para mantener conversaciones multi-turno sobre cadenas de herramientas, con la plantilla ChatML ya incrustada en el tokenizador.
- Automatización de atención al cliente con llamada a funciones: la plantilla de tools del repositorio permite que el modelo emita llamadas JSON a APIs internas, delegando la ejecución a un orquestador externo.
- Análisis de capturas y documentos visuales: al admitir entrada de imagen en la plantilla, se pueden enviar pantallazos para extraer texto o resumir contenido.
- Asistente de programación en el IDE: su perfil de calibración incluye código Python y sendas de razonamiento, apto para autocompletado y explicación de fragmentos.
- Agentes de automatización sobre ficheros locales: mediante Ollama o llama.cpp se puede integrar en scripts de escritorio para tareas repetitivas de resumen o clasificación de documentos.
- Prototipado de evaluación de modelos multimodal en investigación: por su licencia Apache 2.0 y bajo requisito de memoria en Q4, es adecuado para validar hipótesis en máquinas de desarrollo.
- Despliegue en interfaz de chat web local: compatible con Open WebUI, sirve como backend para consultas con adjuntos de imagen y razonamiento visible.
- Prototipado de agentes con razonamiento explícito: la plantilla incluye marcadores de pensamiento que pueden ocultarse al usuario final en interfaces de producto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio enlaza las figuras del modelo base (informe técnico y logos), pero no presenta tablas con métricas numéricas.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 2,7 GB de ficheros en IQ4_XS; se necesita añadir la caché KV y los búferes de visión, por lo que se recomienda reservar entre 4 y 6 GB en Q4, y más en contextos largos.
- GPU recomendadas: GPU con al menos 6-8 GB de VRAM, como RTX 3060, RTX 4060 hacia arriba; para mayor velocidad RTX 4070, 4080 o 4090; en servidores A100, H100 o L40S.
- Cabe en GPUs consumer: sí, en la mayoría de tarjetas actuales por encima de 8 GB; ejecución completamente en CPU también es viable con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI según la propia model card; el repositorio también indica compatibilidad con endpoints tipo OpenAI mediante servidores de inferencia.
- Latencia y throughput: no disponibles; dependen del hardware y del número de tokens de contexto usados.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agents-A1-4B-i1-GGUF (IQ4_XS) | 4,205B (4,54B en model card) | No disponible | Apache 2.0 | Hugging Face (ggufvault) | Multimodal VLM, plantilla ChatML con herramientas |
| Agents-A1-4B-GGUF (K-quants) | Mismos parámetros | No disponible | Apache 2.0 | Hugging Face (ggufvault) | Variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo base |
| InternScience/Agents-A1-4B | 4.205.751.296 | No disponible | Apache 2.0 | Hugging Face (InternScience) | Pesos originales sin cuantizar del modelo base |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado con corpus web cabe esperar sesgos culturales e idiomáticos, pero no se documentan.
- Riesgo de alucinación: no se han publicado evaluaciones ni tasas de error; como cualquier modelo de 4B, puede emitir contenido inventado en preguntas abiertas.
- Limitaciones de contexto o idioma: la longitud de contexto y el listado de idiomas no están documentados en el repositorio, por lo que se debe asumir la del modelo base sin garantía.
- Cuantización IQ4_XS: la cuantización en 4 bits introduce degradación frente a los pesos originales; para aplicaciones sensibles conviene usar variantes superiores (Q5_K_M o Q6_K).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se especifican restricciones adicionales.
- Compatibilidad multimodal: la plantilla admite imagen y vídeo en los marcadores, pero la cuantización GGUF en formato text-generation puede no soportar de forma directa entradas de imagen en todos los motores; conviene verificar el motor de despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: menor evidencia de uso real, por lo que conviene validar su funcionamiento antes de llevar a producción.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Agents-A1-4B-i1-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1-4B
- Variantes K-quants: https://huggingface.co/ggufvault/Agents-A1-4B-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Figuras del modelo base: https://huggingface.co/InternScience/Agents-A1-4B/resolve/main/figures/24px.svg y https://huggingface.co/InternScience/Agents-A1-4B/resolve/main/figures/hf-logo.svg
- llama.cpp (referenciado): https://github.com/ggml-org/llama.cpp
- Dataset de calibración (mencionado): https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
