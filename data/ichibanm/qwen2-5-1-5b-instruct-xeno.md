# ichibanm/Qwen2.5-1.5B-Instruct-XENO

## Resumen

Qwen2.5-1.5B-Instruct-XENO es una redistribución del modelo Qwen2.5-1.5B-Instruct de Qwen, publicado por el usuario ichibanm, en la que los pesos BF16 originales se almacenan mediante el códec de compresión sin pérdida XENO en un contenedor propietario de formato XNT1. No se trata de una cuantización: cada tensor BF16 se reconstruye bit a bit de forma idéntica al original, y su SHA-256 se registra en la cabecera del contenedor para verificarlo en la carga.

El interés de esta ficha es doble. Por un lado, documenta una técnica de compresión sin pérdida aplicada a pesos de un LLM, que reduce el tamaño del shard de 3,09 GB a 2,05 GB (ratio del 66,54 %) manteniendo exactitud numérica. Por otro, permite evaluar el modelo subyacente, Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros con contexto de 32.768 tokens, licencia Apache 2.0 y orientación a instrucciones, código y tool calling.

La relevancia práctica es acotada pero clara: el modelo base es un candidato habitual para despliegues en GPU de consumo y entornos con VRAM limitada, y esta variante añade una capa de ahorro de almacenamiento y ancho de banda de descarga sin alterar la salida numérica del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (según el modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | BF16 nativo; el contenedor XNT1 aplica compresión sin pérdida (no es cuantización). No se distribuyen variantes GGUF ni cuantizadas en este repo |
| Idiomas soportados | No disponible en la model card de esta variante; el modelo base Qwen2.5 soporta múltiples idiomas (inglés, chino y otros), sin listado oficial en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor XNT1 (`model.safetensors.xnt`), decodificable a safetensors BF16 mediante `bahira/xeno` |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only denso de 1.500 millones de parámetros, con atención causal estándar y ventana de contexto de 32.768 tokens. Esta variante no modifica la arquitectura ni los pesos; únicamente cambia su representación en disco.

La innovación técnica de esta ficha reside en el contenedor XNT1 y el códec XENO. El formato se define como `b"XNT1" | u32 header_len (LE) | JSON header | concatenated blobs`. Cada entrada JSON del header especifica `name`, `dtype`, `shape`, `method` (`bf16` para tensores comprimidos con XENO, `raw` para almacenados tal cual), longitudes, `offset` en bytes y el `sha256` de los bytes originales del tensor. La compresión es sin pérdida: la carga con `iter_xnt_tensors(..., verify=True)` comprueba el hash de cada tensor reconstruido. El ratio medido en este repositorio es del 66,54 % (3,09 GB originales frente a 2,05 GB comprimidos). No se dispone de información sobre el algoritmo interno de XENO ni sobre el proceso de entrenamiento del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto e instrucciones en el modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento de complejidad media y resolución de problemas matemáticos básicos, limitado por el tamaño de 1.5B parámetros.
- Generación de código y explicación de fragmentos de código.
- Soporte de tool calling / function calling, heredado del modelo base Instruct.
- Capacidad de seguir instrucciones multi-turno y mantener contexto conversacional dentro de la ventana de 32.768 tokens.
- Capacidades multilingües del modelo base (no se detalla la lista de idiomas en esta variante).
- Reconstrucción bit-exacta de los pesos BF16 mediante verificación SHA-256 por tensor en la carga.

## Casos de uso

- Despliegue en GPU de consumo: el modelo base de 1.5B en BF16 ocupa aproximadamente 3 GB de VRAM, por lo que cabe en tarjetas de 8 GB (RTX 3060, RTX 4060) y en GPU integradas con suficiente memoria compartida, útil para prototipado local y entornos de desarrollo sin acceso a clúster.
- Almacenamiento y distribución de pesos en infraestructura propia: el contenedor XNT1 reduce el tamaño del shard al 66,54 %, lo que abarata el almacenamiento y la transferencia en registros internos o pipelines de CI que cachean modelos.
- Verificación de integridad de artefactos: el hash SHA-256 por tensor permite auditar que los pesos desplegados coinciden bit a bit con el modelo base, algo relevante en entornos regulados o en cadenas de suministro de modelos.
- Asistentes conversacionales ligeros: con 32.768 tokens de contexto, el modelo puede gestionar conversaciones multi-turno con historial extenso en aplicaciones de atención al cliente o asistentes internos donde no se requiere razonamiento avanzado.
- Generación de código asistida en editores y pipelines: el soporte de tool calling permite integrarlo como componente de agentes sencillos que invocan funciones o APIs en flujos de automatización.
- Clasificación y extracción de información estructurada: tareas de resumen, etiquetado y extracción de campos sobre documentos dentro de la ventana de contexto, con coste de inferencia bajo.
- Base para fine-tuning: al ser un checkpoint BF16 bit-exacto con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado o LoRA en dominios específicos sin perder fidelidad respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye métricas de MMLU, HumanEval, GSM8K ni similares; al ser una compresión sin pérdida del modelo base, el rendimiento esperado es idéntico al de Qwen2.5-1.5B-Instruct, pero no se aportan cifras verificables en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3 GB para los pesos, más overhead de activaciones y KV cache (del orden de 1-2 GB adicionales según longitud de contexto y batch).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para BF16 (RTX 3060 8 GB, RTX 4060, RTX 4070, A10, L4). En A100/H100 el modelo queda sobredimensionado para la GPU y el cuello de botella será el throughput, no la memoria.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores en BF16; en 4-6 GB requeriría cuantización adicional (no incluida en este repo).
- Opciones de despliegue: transformers tras decodificar el contenedor XNT1 a safetensors; vLLM y TGI son compatibles con el modelo base una vez convertido; llama.cpp y Ollama requieren conversión a GGUF, que no se distribuye en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia cualitativa, un modelo de 1.5B en BF16 sobre una RTX 4090 suele superar ampliamente el centenar de tokens por segundo en generación, pero no se aportan mediciones verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-XENO (esta ficha) | 1.5B | 32.768 | Apache 2.0 | XNT1 comprimido sin pérdida (2,05 GB); requiere `bahira/xeno` |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32.768 | Apache 2.0 | safetensors BF16 (3,09 GB); carga directa con transformers |
| Llama 3.2 1B Instruct | 1.2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF; ampliamente soportado |
| Gemma 2 2B IT | 2.6B | 8.192 | Gemma Terms of Use | safetensors, GGUF; requiere aceptación de términos |

La diferencia clave frente al modelo base es exclusivamente el formato de almacenamiento: misma arquitectura, mismos pesos y misma licencia, con un 33,46 % menos de tamaño en disco a cambio de depender de una herramienta externa para la carga. Frente a Llama 3.2 1B y Gemma 2 2B, el modelo base Qwen2.5-1.5B-Instruct compite en la misma franja de tamaño, con contexto mayor que Gemma 2 2B pero menor que Llama 3.2 1B; no se dispone de comparativas de rendimiento verificadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta variante; el modelo base Qwen2.5 puede heredar sesgos de sus datos de entrenamiento, no detallados aquí.
- Riesgo de alucinación: presente como en cualquier LLM de 1.5B parámetros; la capacidad reducida de razonamiento aumenta la probabilidad de respuestas incorrectas en tareas complejas.
- Limitaciones de contexto e idioma: la ventana es de 32.768 tokens según el modelo base; la lista de idiomas soportados no está disponible en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; deben conservarse los avisos de copyright de Qwen y del códec XENO.
- Dependencia de herramienta externa: la carga requiere el repositorio `bahira/xeno` (`xnt.py`), que no forma parte de transformers; sin él, el contenedor XNT1 no es legible por las librerías estándar.
- Formato no estándar: no se distribuyen safetensors ni GGUF listos para usar; los pipelines que esperan safetensors requieren una conversión previa.
- Verificación de integridad: la comprobación SHA-256 por tensor debe activarse explícitamente (`verify=True`) para garantizar la reconstrucción bit-exacta.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; el proyecto XENO es de un autor individual y su mantenimiento a largo plazo no está garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ichibanm/Qwen2.5-1.5B-Instruct-XENO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Códec XENO (repositorio): https://github.com/bahira/xeno
- Apoyo al autor del códec: https://ko-fi.com/bahira
