# meetara-lab/meetara-qwen3-1.7b-gguf

## Resumen

meeTARA Qwen3-1.7B es una cuantización GGUF en Q4_K_M del modelo Qwen/Qwen3-1.7B, publicada por meetara-lab el 22 de noviembre de 2025 y pensada para ejecutarse en local con llama.cpp, Ollama y runtimes compatibles. Se distribuye como el núcleo de un asistente conversacional empático dentro del proyecto meeTARA, orientado a inferencia offline y a la detección de dominio, emoción e intención mediante plantillas de chat incrustadas.

El modelo hereda la arquitectura Qwen3 de 1.7 mil millones de parámetros (2.031.739.904 parámetros reportados por los metadatos del Hub) y ahonda en un enfoque poco común: la model card describe un sistema de 20 capas de detección implementadas en la plantilla de chat Jinja embebida en el GGUF, que clasifica dominios, detecta emociones compuestas, calibra el tono y adapta la longitud de la respuesta sin necesidad de código backend.

Su relevancia actual radica en que permite desplegar un asistente estructurado en hardware modesto (el archivo Q4_K_M ocupa 1,19 GiB), bajo licencia Apache 2.0 y con soporte de plantilla Jinja en `llama-server`. El repositorio completo ocupa 5.1 GB y registra 334 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (base model Qwen/Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de código usa `n_ctx=4096` |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | No disponible (la model card menciona detección de idioma no inglés en la capa 18) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`meetara-qwen3-1.7b-Q4_K_M.gguf`, 1,19 GiB) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Qwen/Qwen3-1.7B original. No se documentan volúmenes de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO en la información proporcionada; la model card remite al modelo base para conocer sus términos y limitaciones. Tampoco se detallan la revisión exacta del código fuente, los comandos de conversión ni las sumas de verificación del proceso de cuantización.

La innovación técnica destacada es el sistema de 20 capas de detección "incrustado" en la plantilla de chat del GGUF. Este proceso automatiza: detección de solicitudes dañinas (capa 1), desambiguación contextual con n-gramas y clústeres semánticos (capas 2-4), extracción de entidades, señales de intención y emociones compuestas (capas 5-7), detección de tono y tipo de pregunta (capas 8-9), control de longitud y puntuación ponderada de dominio con penalizaciones negativas (capas 10-12 y 20), memoria conversacional y desplazamiento de dominio (capa 13), avisos de seguridad automáticos para temas sanitarios, legales o de crisis (capa 14), estructuración contextual de respuestas y calibración de persona (capas 15-17), detección de idioma (capa 18) y puntuación de confianza multi-señal (capa 19). Según la documentación, el modelo avisa de que el formato de salida contiene entre 2 y 5 secciones cuando resulta útil y respuestas directas en caso contrario.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja incrustada.
- Detección automática de dominio mediante palabras clave ponderadas, n-gramas y clústeres semánticos.
- Reconocimiento de emociones compuestas y adaptación de tono (casual, formal, técnico).
- Detección de intención: aprender, corregir, decidir, crear, validar.
- Calibración de nivel de expertise (principiante, intermedio, experto).
- Control adaptativo de longitud y estructura de respuesta (2-5 secciones contextuales).
- Detección de indicios de idiomas distintos del inglés para responder en el idioma del usuario.
- Avisos de seguridad automáticos en temas sanitarios, legales y de crisis.
- Gestión de memoria conversacional con seguimiento de cambios de dominio.
- Compatibilidad con llama.cpp, Ollama y runtimes con soporte GGUF.
- Tool calling, function calling, visión, audio y modo de razonamiento ("thinking mode"): no documentado en la información proporcionada.

## Casos de uso

- **Asistente empático en local**: desplegado con `olama run` o `llama-server` en equipos de usuario final; las 20 capas de la plantilla clasifican la emoción del interlocutor y adaptan el tono sin necesidad de backend externo, útil en entornos sin conectividad.
- **Triage de consultas de soporte**: la detección de intención (validar, corregir, decidir) y de dominio permite enrutar consultas hacia distintas bases de conocimiento o colas humanas con una primera respuesta estructurada.
- **Chatbots con advertencias regulatorias**: para asistencia en salud, asesoramiento legal o situaciones de crisis, la capa 14 inserta avisos de seguridad de forma automática, reduciendo la lógica de guardarraíl que debe programarse en la aplicación.
- **Generación de respuestas estructuradas por correo o mensajería**: la capa 16 compone de 2 a 5 secciones adaptadas a la pregunta; es aplicable a resúmenes de solicitudes o plantillas en un servicio de atención multicanal.
- **Integración en pipelines de CI/CD para validación de prompts**: se puede invocar desde `llama-cpp-python` para comprobar que plantillas conversacionales producen respuestas en el formato esperado antes de desplegarlas.
- **Prototipado de asistentes multilingües**: la capa 18 detecta indicios de idioma no inglés; permite prototipar interfaces que respondan en el idioma del usuario en dispositivos edge con menos de 2 GB de RAM para el archivo de pesos.
- **Evaluación comparativa de cuantizaciones**: por su tamaño (1,19 GiB) es una referencia práctica para medir pérdidas de calidad y latencia de Q4_K_M frente al Qwen3-1.7B original en tareas de clasificación y respuesta estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo Q4_K_M ocupa 1,19 GiB y la model card no mide el requisito de memoria; el consumo final depende del runtime, la longitud de contexto y el offload a GPU.
- **GPU recomendadas**: no documentadas en la información proporcionada.
- **Compatibilidad con GPU de consumo**: el tamaño de 1,19 GiB permite, en principio, ejecutarlo en GPU de consumo, pero no se detallan modelos concretos ni mediciones de VRAM.
- **Opciones de despliegue**:
  - Ollama: `ollama run hf.co/meetara-lab/meetara-qwen3-1.7b-gguf:Q4_K_M`
  - llama.cpp: `llama-server -hf meetara-lab/meetara-qwen3-1.7b-gguf:Q4_K_M --jinja --port 8080`
  - llama-cpp-python: carga del archivo `meetara-qwen3-1.7b-Q4_K_M.gguf` con `Llama(...)`
  - Requisito: versiones recientes de los runtimes que soporten la arquitectura Qwen3 y la plantilla de chat Jinja embebida.
- **Latencia y throughput**: no disponibles; el autor recomienda medir en el propio hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meetara-lab/meetara-qwen3-1.7b-gguf | 2.031.739.904 | No disponible (ejemplo con 4096) | Q4_K_M | Apache 2.0 | Hugging Face, llama.cpp, Ollama |
| Qwen/Qwen3-1.7B (modelo base) | 1.7B | No disponible | Pesos originales (no GGUF) | Apache 2.0 | Hugging Face |
| Otros modelos GGUF de 1,7B / 2B | No disponible | No disponible | GGUF | Variable | Hugging Face |

No hay datos publicados de benchmarks ni de un modelo GGUF de referencia comparable en la información disponible; la comparativa solo puede establecerse por parámetros, formato y licencia.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede degradar la calidad de salida; la model card recomienda validarla en el uso final.
- El modelo base es Qwen3-1.7B: al ser un modelo de 1,7B parámetros, el riesgo de alucinación es significativo y sus respuestas no deben sustituir asesoramiento profesional cualificado.
- La detección de dominios, emociones e intenciones se basa en palabras clave, n-gramas y clústeres embebidos en la plantilla de chat, no en un entrenamiento específico; puede fallar ante formulaciones ambiguas, irónicas o fuera de los patrones.
- No se documentan sesgos del modelo base ni del proceso de cuantización en la información disponible.
- Los metadatos del Hub no listan idiomas soportados; la única referencia a multilenguaje es la capa de detección de idioma de la plantilla.
- No se especifica la revisión exacta del modelo fuente ni las sumas de verificación del build; conviene vérificarlos antes de reproducir la cuantización.
- La plantilla de chat Jinja requiere runtimes actualizados; versiones antiguas de llama.cpp, Ollama o llama-cpp-python pueden no procesarla.
- No se confirman capacidades de tool calling, function calling ni agentes multi-paso en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3-1.7B.
- Las respuestas pueden ser inexactas; para producción se recomienda validar calidad, seguridad y compatibilidad con el runtime.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-qwen3-1.7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Etiqueta de ejecución con Ollama: hf.co/meetara-lab/meetara-qwen3-1.7b-gguf:Q4_K_M
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la búsqueda web proporcionada.
