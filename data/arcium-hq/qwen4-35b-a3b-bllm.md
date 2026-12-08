# arcium-hq/qwen4-35b-a3b-bllm

## Resumen

`arcium-hq/qwen4-35b-a3b-bllm` es un artefacto de pesos publicado por Arcium para su motor de computación confidencial en GPU Blackthorn. No se trata de un modelo entrenado desde cero, sino de una conversión al formato propietario BLW2 del checkpoint `Jaython/Qwen4-35B-A3B-FP8-Uncensored`, que a su vez deriva de `Qwen/Qwen4-35B-A3B-FP8`. El objetivo declarado es permitir que cualquiera pueda recomputar de forma independiente el digest de pesos que la atestación de Blackthorn fija (`23b64da8ce48386344545a00c58496b312f9e3bc6f9e838623511d084ffeb201`).

El modelo subyacente es un Qwen4 de 35B parámetros totales con 3B activos en arquitectura MoE, atención híbrida Gated DeltaNet más atención dispersa, tabla PLE de n-gramas y una cabeza MTP de una capa para decodificación especulativa. Sobre esa base se aplicó una "abliteración" (eliminación de rechazos) mediante Heretic Trial #100 con una divergencia KL de 0,0572, que afecta a 52 proyecciones de salida residual en BF16 entre las capas L10 y L39, manteniendo los expertos enrutados FP8, la tabla PLE y la cabeza MTP idénticos al original.

La relevancia del repositorio es acotada y muy específica: sirve como ancla de reproducibilidad criptográfica para despliegues de Blackthorn, no como modelo de propósito general listo para usar con librerías habituales. El peso útil para terceros es el checkpoint upstream en safetensors; este repositorio aporta el binario BLW2, el script de exportación y el verificador de digest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Gated DeltaNet + atención dispersa), con tabla PLE de n-gramas y cabeza MTP de 1 capa |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (block-FP8 128×128 en expertos enrutados y tabla PLE; BF16 en atención, atención lineal, experto compartido, hyper-connections, embeddings, `lm_head` y cabeza MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | BLW2 (formato propio de Blackthorn); el checkpoint upstream está en safetensors FP8 |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas de atención lineal Gated DeltaNet con capas de atención dispersa, un esquema híbrido pensado para reducir el coste de atención en contextos largos. El componente MoE reparte 35B parámetros totales con solo 3B activos por token, lo que abarata la inferencia respecto a un denso equivalente. Además incorpora una tabla PLE (n-gram lookup) y una cabeza MTP de una capa, que permite decodificación especulativa con un borrador ligero integrado en el propio modelo.

El proceso de "abliteración" se aplicó sobre el checkpoint FP8 de Qwen4-35B-A3B: se sustituyeron 52 proyecciones de salida residual en BF16 entre las capas L10 y L39 usando Heretic Trial #100 con KL=0,0572, mientras que los expertos enrutados FP8, la tabla PLE y la cabeza MTP permanecen byte a byte idénticos al original. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de decodificación especulativa mediante la cabeza MTP de una capa integrada.
- Comportamiento "uncensored": la abliteración elimina los rechazos por alineación, lo que cambia el perfil de respuesta frente al modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Atestación de pesos en computación confidencial: el caso principal del repositorio. Un operador de Blackthorn puede recomputar el digest `23b64da8...ffeb201` con `weights_digest.py` y verificar que los pesos cargados en la GPU coinciden con lo que fija la atestación remota, sin depender de la confianza en el proveedor.
- Auditoría de cadena de custodia: investigadores pueden reconstruir el binario BLW2 desde el checkpoint público con `export_weights.py --fp8 --mtp with` y comprobar que el SHA-256 (`c108816a...0e63de`) y el digest coinciden, cerrando la cadena entre el safetensors upstream y el artefacto desplegado.
- Despliegue en entornos con requisitos de confidencialidad: el motor Blackthorn carga este fichero directamente en GPU para servir el modelo dentro de un enclave, lo que encaja en escenarios donde el operador de infraestructura no debe ver los pesos ni las cargas útiles.
- Investigación sobre abliteración: al conservar la estructura exacta del checkpoint FP8 y documentar la intervención (52 proyecciones, L10–L39, KL=0,0572), permite estudiar el efecto de la eliminación de rechazos sin contaminación por cambios en expertos o cabezas.
- Base para fine-tuning posterior: el checkpoint upstream en safetensors (`Jaython/Qwen4-35B-A3B-FP8-Uncensored`) puede cargarse en frameworks convencionales para ajuste, usando este repositorio solo como referencia de integridad.
- Verificación de integridad en pipelines de CI: el script `weights_digest.py` (solo stdlib de Python 3) se puede integrar en un paso de CI que valide cualquier BLW2 antes de promoverlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El fichero BLW2 ocupa 59.273.740.132 bytes (~59,3 GB), lo que da una cota inferior del espacio de pesos en memoria o VRAM para cargarlo completo.
- Los 35B parámetros en FP8 requieren del orden de 35 GB solo para pesos; con overhead de activaciones, KV cache y buffers, se necesita una GPU de 80 GB (A100, H100) o varias GPUs con paralelismo.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en su formato nativo FP8; se requeriría cuantización adicional a 4 bits, no disponible en este repositorio.
- Motor de inferencia: exclusivamente el motor de computación confidencial de Blackthorn, que lee BLW2 directamente. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI sobre este artefacto.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| `arcium-hq/qwen4-35b-a3b-bllm` | 35B / 3B | no disponible | Apache 2.0 | BLW2, solo motor Blackthorn |
| `Jaython/Qwen4-35B-A3B-FP8-Uncensored` (upstream) | 35B / 3B | no disponible | Apache 2.0 (heredada) | Safetensors FP8, cargable en frameworks convencionales |
| `Qwen/Qwen4-35B-A3B-FP8` (base original) | 35B / 3B | no disponible | Apache 2.0 | Safetensors FP8, alineado |

La diferencia práctica frente a los dos checkpoints upstream no está en capacidades ni rendimiento, sino en el formato y el propósito: este repositorio es un artefacto de despliegue verificado criptográficamente, no un modelo para uso general con librerías estándar.

## Limitaciones y advertencias

- Formato propietario: BLW2 solo lo lee el motor de Blackthorn; no es utilizable con las herramientas habituales del ecosistema (transformers, vLLM, llama.cpp).
- Abliteración: la eliminación de rechazos altera el comportamiento de seguridad del modelo; puede generar contenido que el modelo original rechazaría. Requiere filtrado y moderación externos en producción.
- Sesgos: no hay documentación sobre sesgos del modelo base ni del proceso de abliteración en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo base es un LLM de 35B y conserva el riesgo habitual.
- Idiomas y contexto: no disponibles; no se puede planificar un despliegue multilingüe o de contexto largo sin esa información.
- Licencia Apache 2.0 permite uso comercial, pero el uso práctico está limitado por la dependencia del motor Blackthorn y por las obligaciones de atribución del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de terceros muy limitado, sin validación comunitaria independiente.
- La fecha de creación (2026-12-08) es posterior a la de la mayoría de checkpoints públicos de referencia; conviene verificar la procedencia del modelo base Qwen4 antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arcium-hq/qwen4-35b-a3b-bllm
- Checkpoint upstream abliterado: https://huggingface.co/Jaython/Qwen4-35B-A3B-FP8-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Documentación de Arcium Blackthorn: https://docs.arcium.com/blackthorn
