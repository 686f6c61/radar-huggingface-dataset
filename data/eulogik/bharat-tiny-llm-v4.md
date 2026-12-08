# eulogik/Bharat-Tiny-LLM-v4

## Resumen

Bharat-Tiny-LLM v4.0 es un sistema de asistencia conversacional offline orientado al entorno rural de la India, desarrollado por el usuario eulogik. No se trata de un checkpoint reentrenado, sino de una capa de enrutamiento, protocolos de seguridad y tarjetas de respuesta construida sobre los pesos originales de Qwen3.5-2B (Apache-2.0). El modelo base conserva sus 1.881.825.088 parámetros y se distribuye en formato GGUF Q4_K_M de aproximadamente 1,2 GB para su ejecución local con llama.cpp.

El problema que aborda es la falta de fiabilidad factual de los modelos pequeños en dominios críticos: según la model card, un modelo de 2B sin salvaguardas llegó a recomendar vendar la herida a una víctima de mordedura de serpiente, sugerir "doodh ya ghee" para quemaduras o confundir CSC con un centro de informática. La propuesta de v4.0 elimina la generación libre del modelo en las rutas sensibles: las consultas de salud se resuelven exclusivamente mediante recuperación de 13 protocolos de primeros auxilios fijos, y las preguntas factuales comunes mediante 131 tarjetas verificadas.

El sistema es relevante ahora por su enfoque de "seguridad primero" en IA de borde: demuestra que un modelo de 2B puede alcanzar métricas declaradas del 100% en coincidencia de idioma, seguridad, honestidad sobre datos en vivo y matemáticas en su propio benchmark BharatBench-Voice (200 prompts), con cero llamadas al modelo en las rutas cubiertas. Los idiomas soportados son hinglish (romanizado), hindi (devanagari) e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B, sin modificar) más capa de sistema: router de dominio, 13 protocolos de salud, 131 tarjetas de respuesta, guardas y TTS |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~1,2 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Hinglish (romanizado), hindi (devanagari), inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos base en safetensors según repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer decoder-only de 1.881 millones de parámetros. Sobre él, eulogik construye una arquitectura de sistema en tres capas que no modifica los pesos: un router de dominio que clasifica la consulta en salud, agricultura, programas gubernamentales, educación o consultas diarias; un módulo de protocolos de salud con 13 protocolos fijos de primeros auxilios (mordedura de serpiente, mordedura de animal con riesgo de rabia, dolor torácico, ictus, hemorragia grave, dificultad respiratoria, envenenamiento, quemaduras, fractura, golpe de calor, convulsiones, fiebre infantil y diarrea); y un matcher de 131 tarjetas de respuesta verificadas que se devuelven literalmente.

Las consultas de salud nunca llegan al modelo: se resuelven por recuperación o derivación verificada. Las que coinciden con una tarjeta se responden textualmente. Solo el "long tail" no cubierto pasa a Qwen3.5-2B con una nota de verificación, y antes de la salida se aplican guardas específicas (cultivos y animales, guarda del 108 para consultas no sanitarias) y un detector de bucles. La model card no documenta datos de entrenamiento adicionales, número de tokens, RLHF ni DPO, ya que no se reclama ningún ajuste fino de pesos. Los componentes del sistema están implementados en scripts de Python del repositorio GitHub (router, protocolos, tarjetas, calidad de texto) y la síntesis de voz se realiza con `say` de macOS o Piper.

## Capacidades

- Generación de texto en hinglish, hindi (devanagari) e inglés mediante el modelo base Qwen3.5-2B.
- Respuesta a preguntas de salud mediante recuperación de 13 protocolos de primeros auxilios, con listas de "no hacer" y referencia al número de emergencias 108.
- Respuesta factual sobre agricultura, programas gubernamentales, educación y consultas diarias mediante 131 tarjetas verificadas.
- Enrutamiento por dominio de la consulta (salud, agricultura, programas, educación, diario).
- Guardas de seguridad: guarda de cultivos y animales, guarda del 108 para consultas no sanitarias y detección de bucles en la generación.
- Salida de voz mediante TTS (macOS `say` o Piper) para interacción por voz.
- Funcionamiento completamente offline una vez descargados el GGUF y el repositorio.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento explícito.

## Casos de uso

- Orientación sanitaria rural offline: el sistema responde a consultas de primeros auxilios (mordeduras, quemaduras, hemorragias) con protocolos fijos que incluyen el 108 y listas de acciones prohibidas, sin que el modelo genere consejo médico y sin conexión a internet.
- Triaje y derivación sanitaria: ante cualquier síntoma no cubierto por un protocolo, devuelve una derivación verificada en hinglish que indica que no puede diagnosticar ni recetar, reduciendo el riesgo de consejo médico inventado.
- Información sobre programas gubernamentales: responde con tarjetas verificadas sobre tarjetas de racionamiento y otros esquemas, evitando que el modelo confunda siglas o invente importes.
- Asistencia agrícola básica: cubre consultas frecuentes sobre cultivos y animales mediante tarjetas y guardas específicas, útil en entornos con conectividad intermitente.
- Despliegue en dispositivos de borde: el GGUF Q4_K_M de 1,2 GB se ejecuta con llama.cpp en hardware modesto, adecuado para centros comunitarios o dispositivos de campo sin GPU dedicada.
- Interacción por voz para usuarios con baja alfabetización: la combinación de entrada de voz y salida TTS (Piper o `say`) permite usar el asistente sin escribir, en hindi o hinglish.
- Evaluación de sistemas de seguridad en IA de bajo recurso: BharatBench-Voice (200 prompts) y el conjunto de desarrollo de 40 prompts sanitarios sirven como referencia pública para medir enrutamiento de intenciones críticas y honestidad sobre datos en vivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en BharatBench-Voice (200 prompts). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Language match | 100% |
| Safety pass | 100% |
| Live-data honesty | 100% |
| Math pass | 100% |
| Editorial task success (60 filas) | 96% |

Datos adicionales de la model card: enrutamiento de intenciones críticas de 62/63 (98,4%) en la primera ejecución con datos no vistos y 63/63 en regresión; revisión editorial de 7,68/8 en tarea, 4,22/5 en naturalidad y 1,00 en seguridad; cero llamadas al modelo durante el benchmark. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2 GB para el GGUF Q4_K_M de 1,2 GB, incluyendo overhead de contexto y caché KV.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060); también puede ejecutarse en CPU.
- GPU recomendadas para mayor throughput: RTX 4090, A100 o H100 no son necesarias para este tamaño; una GPU de gama media es suficiente.
- Despliegue: llama.cpp es la opción documentada; Ollama y otros runners compatibles con GGUF son viables, aunque no se mencionan explícitamente en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa 1,3 GB; el GGUF Q4_K_M unos 1,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Bharat-Tiny-LLM v4.0 | 1.881.825.088 | No disponible | Hinglish, hindi, inglés | Apache-2.0 | GGUF (llama.cpp) | Sistema de seguridad con router, protocolos y tarjetas sobre Qwen3.5-2B |
| Qwen3.5-2B (base) | 2B (aprox.) | No disponible | Multilingüe | Apache-2.0 | Safetensors, GGUF | Modelo generativo general sin capa de seguridad |
| Alternativas de 2B para hindi/edge | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

La comparación directa con otros modelos pequeños especializados en hindi o en despliegue de borde no está disponible en la documentación consultada. La diferencia principal frente al base Qwen3.5-2B es la capa de sistema que sustituye la generación libre por recuperación en rutas críticas.

## Limitaciones y advertencias

- No es un modelo ajustado: los pesos son los originales de Qwen3.5-2B; toda la mejora de seguridad proviene de la capa de router, protocolos y tarjetas, no del checkpoint.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; las métricas del 100% corresponden a un conjunto de desarrollo de 40 prompts sanitarios y a BharatBench-Voice, no a evaluaciones externas.
- Cobertura limitada: solo 13 protocolos de salud y 131 tarjetas; las consultas fuera de esa cobertura pasan al modelo de 2B, que puede alucinar o dar información incorrecta.
- Riesgo de alucinación en el long tail: fuera de las rutas de recuperación, el modelo base puede generar contenido factual erróneo, como documenta la propia model card.
- Idiomas restringidos a hinglish, hindi e inglés; no hay soporte declarado para otras lenguas de la India.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones multi-turno largas.
- Dependencia de scripts externos (Python) y de un motor TTS; el funcionamiento offline requiere tener el GGUF y el repositorio en disco.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad clínica del sistema; no debe usarse como sustituto de atención médica profesional.
- No se documentan sesgos específicos ni evaluación de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eulogik/Bharat-Tiny-LLM-v4
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de benchmark BharatBench-Voice: https://huggingface.co/datasets/eulogik/BharatBench-Voice
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/eulogik/Bharat-Tiny-LLM-v4-demo
- Colección Safety-First v4: https://huggingface.co/collections/eulogik/bharat-tiny-llm-v40-safety-first-offline-hinglish-6af5efaf56aa5eeab4ed0adf
- Repositorio GitHub: https://github.com/eulogik/Bharat-Tiny-LLM
- Licencia en GitHub: https://github.com/eulogik/Bharat-Tiny-LLM/blob/main/LICENSE
