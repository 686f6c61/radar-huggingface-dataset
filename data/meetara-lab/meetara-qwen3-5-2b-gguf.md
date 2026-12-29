# meetara-lab/meetara-qwen3.5-2b-gguf

## Resumen

meeTARA Qwen3.5-2B Base (GGUF, Q4_K_M) es una versión cuantizada en formato GGUF del modelo Qwen/Qwen3.5-2B, publicada por el usuario meetara-lab en Hugging Face. Está pensada para su uso con llama.cpp y runtimes compatibles, y se presenta como el modelo base del asistente empático "meeTARA" orientado a inferencia local y offline.

El modelo conserva la arquitectura Qwen 3.5 de 2B parámetros del modelo original y añade una capa de "inteligencia" integrada en la plantilla de chat (una descripción de 20 capas de detección de dominio, emoción e intención, según la model card del autor). Incluye además un proyector multimodal separado (mmproj) para entrada de imagen junto con texto.

Es relevante para desarrolladores que necesitan desplegar un asistente conversacional de 2B parámetros en hardware de consumo, con soporte para Ollama, llama.cpp y APIs compatibles con OpenAI, y sin necesidad de backend adicional.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, modelo base) |
| Parametros totales | 1.881.825.088 (aprox. 1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra exacta (la model card indica "long context"; el ejemplo de llama-cpp-python usa n_ctx=4096) |
| Tipos de cuantizacion | Q4_K_M (texto); mmproj incluido para visión |
| Idiomas soportados | no disponibles en la ficha del repo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto: `meetara-qwen3.5-2b-Q4_K_M.gguf`; proyector multimodal: `meetara-vl-qwen3.5-2b.gguf`) |

## Arquitectura y entrenamiento

El modelo es una cuantización Q4_K_M de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 1,88B parámetros. No se documenta en el repositorio información sobre el proceso de conversión, la revisión exacta del modelo origen ni checksums. La model card indica que la arquitectura subyacente es Qwen 3.5 y que soporta contexto largo y entrada multimodal imagen+texto mediante el proyector VL incluido.

El autor describe "20 capas de inteligencia integradas en la plantilla de chat" que detectarían dominio, emoción, intención y contexto. No hay documentación técnica sobre cómo se implementa esta lógica dentro de la plantilla, ni sobre datos de entrenamiento, RLHF/DPO o innovaciones de atención. Toda esa información queda remitida a la model card del modelo base Qwen/Qwen3.5-2B.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento general y código (heredados del modelo base Qwen3.5-2B, según la model card).
- Entrada multimodal imagen+texto mediante el proyector `meetara-vl-qwen3.5-2b.gguf` y `llama-mtmd-cli` o `llama-server` con `--mmproj`.
- Detección integrada de dominio, emoción e intención ("20-layer detection system"), según el autor.
- Respuestas estructuradas orientadas a conversación empática.
- Compatibilidad con runtimes GGUF: llama.cpp, Ollama, llama-cpp-python y servidor compatible con OpenAI.
- Soporte de plantilla de chat Jinja embebida en llama-server (`--jinja`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponibles explícitamente en la información proporcionada.

## Casos de uso

- Asistente conversacional local offline: desplegado con Ollama o llama.cpp en equipos sin conexión para gestionar conversaciones multi-turno con apoyo emocional.
- Atención al cliente de bajo coste en dispositivos: el tamaño de 2B en Q4_K_M (1,18 GiB) permite ejecutarlo en portátiles y mini-PC para respuestas estructuradas y triaje de consultas.
- Análisis de capturas de pantalla o fotos: combinando el GGUF de texto con el mmproj para describir imágenes o responder preguntas sobre ellas en local.
- Prototipado de agentes embebidos: uso de la plantilla de chat integrada y la API OpenAI-compatible de llama-server para integrar el modelo en aplicaciones existentes.
- Educación y práctica de idiomas: conversación empática con detección de emoción integrada para practicar diálogo.
- Privacidad en datos sensibles: procesar conversaciones en áreas como salud o soporte psicológico sin enviar datos a servicios en la nube, siempre con supervisión profesional (ver limitaciones).
- Evaluación de cuantización: servir como referencia para medir el impacto de Q4_K_M frente al modelo original Qwen3.5-2B en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Texto Q4_K_M: archivo de 1,18 GiB; el requisito de RAM/VRAM no está medido en la model card y depende del runtime, longitud de contexto y offload a GPU.
- Proyector multimodal: archivo de 0,63 GiB, se carga junto con el GGUF de texto para visión.
- Cabe en GPU de consumo (por ejemplo, tarjetas con 4-6 GB de VRAM) con contexto moderado; la model card no ofrece una lista de GPUs recomendadas.
- Opciones de despliegue: Ollama (`ollama run hf.co/meetara-lab/meetara-qwen3.5-2b-gguf:Q4_K_M`), `llama-server` (con `--jinja` para plantillas Jinja), `llama-mtmd-cli` para multimodal y `llama-cpp-python` en Python.
- Visión requiere una build reciente de llama.cpp (mediados de 2025 o posterior) con `llama-mtmd-cli`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| meetara-qwen3.5-2b-gguf | 1,88B | no disponible (contexto largo según model card) | Apache 2.0 | GGUF Q4_K_M | Cuantización con proyector VL y plantilla de chat propia |
| Qwen/Qwen3.5-2B (origen) | 2B (clase) | no disponible en esta ficha | no disponible en esta ficha (consultar model card) | safetensors (original) | Modelo base oficial; referencia para benchmarkear la cuantización |
| Otros modelos GGUF Q4_K_M de ~2B (p. ej., familias Qwen/Llama) | ~2B | variable | variable | GGUF | No disponible una comparativa directa en la información proporcionada |

## Limitaciones y advertencias

- La cuantización Q4_K_M puede degradar la calidad de las respuestas frente al modelo original; conviene validar calidad y seguridad antes de desplegar.
- La model card advierte de que las respuestas pueden ser inexactas y que no deben sustituir consejo profesional cualificado, especialmente en contextos sensibles (salud mental).
- No se documentan revisiones de origen, comandos de conversión ni checksums: no es reproducible tal cual sin verificación adicional.
- El sistema de "20 capas de inteligencia" depende de la plantilla de chat; en runtimes que no procesen correctamente la plantilla Jinja puede no comportarse como se describe.
- Visión limitada a builds recientes de llama.cpp con `llama-mtmd-cli`.
- La ficha del repositorio no detalla idiomas soportados ni datos de entrenamiento; no se puede asumir un rendimiento multilingüe concreto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base debe examinarse por si tuviera términos adicionales.
- Sesgos y tasas de alucinación no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-qwen3.5-2b-gguf
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
