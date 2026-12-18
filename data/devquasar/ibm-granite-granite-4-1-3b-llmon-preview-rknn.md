# DevQuasar/ibm-granite.granite-4.1-3b-llmon-preview-RKNN

## Resumen

Este repositorio contiene una conversión del modelo `ibm-granite/granite-4.1-3b-llmon-preview` (desarrollado por IBM) a formato RKNN3, realizada por el usuario DevQuasar, para ejecutarse sobre aceleradores NPU de Rockchip de la familia RK182x (en concreto RK1828). No es un checkpoint genérico en safetensors ni GGUF: es un paquete compilado que solo funciona con el runtime RKNN3 de Rockchip (`rkllm3-server` / `rknn3_llm_cli`).

El modelo base es un transformer decoder-only denso de 3.000 millones de parámetros, 40 capas, dimensión oculta 2560 y vocabulario de 100.352 tokens. La conversión aplica cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) con grupo de 32 y caché KV en Int4_to_F16, manteniendo una longitud de contexto de 65.536 tokens. El modelo base es una variante "preview" orientada a LLMON (LLM Object Notation), un formato de prompt estructurado propio de Granite que sustituye a la plantilla de chat convencional.

Su relevancia es acotada pero específica: permite desplegar un modelo de lenguaje de 3B en hardware embebido con NPU Rockchip sin GPU dedicada, con API compatible con OpenAI mediante `rkllm3-server`. Es un artefacto de nicho para integradores de sistemas embebidos, no para uso general en servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GraniteForCausalLM), 40 capas, hidden 2560 |
| Parametros totales | 3B (aproximado, segun nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | W4A16 (normal, group32); KV cache Int4_to_F16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | RKNN compilado (`.rknn`, `.weight`, `.embed.bin`, `.tokenizer.gguf`) |
| Vocabulario | 100.352 tokens |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 8 nucleos NPU por tarjeta |
| Runtime probado | RKNN3 runtime 1.2.0 |
| Plantilla de prompt | Granite LLMON (LLM Object Notation) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 40 capas con dimensión oculta de 2560 y un vocabulario de 100.352 tokens, empaquetado como `GraniteForCausalLM`. La conversión a RKNN3 no modifica la arquitectura: compila el grafo para ejecutarse en los 8 núcleos NPU de un RK1828 y cuantiza los pesos a W4A16 con agrupación de 32, además de almacenar la tabla de embeddings en FP16 y la caché KV en Int4_to_F16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card del repositorio de conversión no detalla estos datos. La innovación técnica destacable de esta ficha es la propia conversión: empaquetado para NPU Rockchip con cuantización W4A16 y soporte de contexto de 65.536 tokens en hardware embebido, algo poco habitual en este tipo de aceleradores.

## Capacidades

- Generación de texto conversacional mediante la plantilla LLMON (LLM Object Notation), que estructura las peticiones como objetos en lugar de mensajes de chat convencionales.
- Razonamiento y respuesta a preguntas en un contexto de hasta 65.536 tokens.
- Exposición como API compatible con OpenAI mediante `rkllm3-server` (endpoint `/v1/chat/completions`).
- Ejecución en NPU Rockchip RK1828 con 8 núcleos, sin GPU dedicada.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional en dispositivo embebido: el modelo puede atender diálogos multi-turno con hasta 65.536 tokens de contexto ejecutándose íntegramente en un RK1828, útil en equipos industriales o de borde sin GPU.
- Integración en aplicaciones con API OpenAI: `rkllm3-server` expone `/v1/chat/completions`, de modo que clientes existentes que hablan el protocolo OpenAI pueden apuntar a `127.0.0.1:8100` sin reescribir su capa de integración.
- Procesamiento de documentos largos en el borde: la ventana de 65.536 tokens permite resumir o extraer información de contratos, informes o logs extensos localmente, sin enviar datos a la nube.
- Automatización de consultas estructuradas con LLMON: el formato LLM Object Notation del modelo base encaja en pipelines donde la entrada se construye como objetos serializados y se espera una salida igualmente estructurada.
- Prototipado de asistentes de voz o texto en hardware Rockchip: al ejecutarse sobre NPU de bajo consumo, es adecuado para dispositivos alimentados por batería o con restricciones térmicas.
- Evaluación de despliegue en NPU para integradores: sirve como referencia para medir latencia y throughput reales de un modelo 3B cuantizado W4A16 sobre RK1828 antes de comprometerse con una arquitectura de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU: un módulo Rockchip RK1828 (familia RK182x), con 8 núcleos NPU por tarjeta y 1 tarjeta configurada en la conversión.
- Runtime: RKNN3 runtime 1.2.0, paquete `rknn3-rk182x-m2` (`librknn3_api`, `rkllm3_server`, `rknn3_llm_cli`).
- Toolkit de conversión: RKNN3 Toolkit 1.1.0 (combinación verificada contra el runtime 1.2.0).
- VRAM/RAM: no disponible explícitamente; el tamaño del repositorio es de 2,6 GB, lo que da una cota superior del espacio de almacenamiento necesario para los ficheros del modelo.
- GPU consumer: no aplica; el modelo no está pensado para ejecutarse en GPU (no es un GGUF ni safetensors estándar).
- Opciones de despliegue: `rkllm3-server` (API compatible con OpenAI) o `rknn3_llm_cli` (línea de comandos). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de sesiones: el ejemplo de la model card usa `-c 65536 --n-session 1`, es decir, una sola sesión concurrente con contexto completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/ibm-granite.granite-4.1-3b-llmon-preview-RKNN | 3B (denso) | 65.536 | RKNN3 / NPU Rockchip RK1828 | No disponible | Hugging Face (repo de conversion) |
| ibm-granite/granite-4.1-3b-llmon-preview (base) | 3B (denso) | No disponible en esta ficha | Safetensors / GPU o CPU genérica | No disponible | Hugging Face |
| Modelos 3B en GGUF (p. ej. familias Llama o Qwen 3B) | 3B (denso) | Variable, habitualmente 8K-32K | GGUF / llama.cpp, CPU y GPU | Variable segun familia | Amplia |

La comparativa directa con alternativas en NPU Rockchip no está disponible en la información proporcionada. Frente al modelo base, esta conversión pierde portabilidad (solo corre en RKNN3) y gana capacidad de ejecución en NPU de bajo consumo. Frente a GGUF de tamaño similar, no es intercambiable: requiere hardware y runtime específicos.

## Limitaciones y advertencias

- La cuantización W4A16 es lossy: la propia model card advierte de que las salidas pueden diferir ligeramente del modelo original.
- El modelo solo funciona con el runtime RKNN3 de Rockchip (`rkllm3-server` / `rknn3_llm_cli`); no es un GGUF ni un safetensors genérico y no se puede cargar en vLLM, llama.cpp, Ollama o TGI.
- Requiere hardware específico: un módulo NPU Rockchip RK1828 (familia RK182x). Sin ese hardware el repositorio es inutilizable.
- Todos los ficheros (`*.rknn`, `*.weight`, `*.embed.bin`, `*.tokenizer.gguf`, `config.json`) deben permanecer en el mismo directorio, porque las herramientas derivan los nombres de los ficheros auxiliares a partir del nombre base del `.rknn`.
- La plantilla de prompt es LLMON (LLM Object Notation), no la plantilla de chat convencional de Granite; los clientes deben adaptar el formato de entrada.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base `ibm-granite/granite-4.1-3b-llmon-preview` antes de desplegarlo en producción.
- Los idiomas soportados no están disponibles; no se puede asumir cobertura multilingüe.
- El modelo base es una variante "preview", lo que sugiere que puede cambiar o ser sustituida por una versión estable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta conversión cuantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DevQuasar/ibm-granite.granite-4.1-3b-llmon-preview-RKNN
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-llmon-preview
- Sitio del autor de la conversión: https://devquasar.com
- Repositorio del autor en GitHub: https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
