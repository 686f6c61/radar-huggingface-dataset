# drenk83/aifd-smart-sudo-qwen2.5-1.5b-gguf

## Resumen

AIFD Smart Sudo es un ajuste fino del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario drenk83, orientado a la clasificación de comandos antes de su ejecución mediante `sudo`. El modelo recibe un prompt de sistema y pares de campos `user` y `command`, y devuelve un objeto JSON con un veredicto (`ALLOW`, `ASK` o `DENY`) y una justificación, actuando como una capa de decisión previa a la ejecución de comandos privilegiados.

Se trata de un modelo de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) entrenado mediante LoRA sobre 7.980 ejemplos y exportado a formato GGUF con cuantización Q4_K_M para su uso con llama.cpp. Su relevancia radica en que demuestra un caso de uso muy concreto de los modelos pequeños: la clasificación de seguridad en entornos de administración de sistemas, con un consumo de recursos mínimo y una latencia muy baja.

El modelo está publicado bajo licencia Apache 2.0, heredada del modelo base, y su tamaño de repositorio es de 1,0 GB. La información disponible no especifica los idiomas soportados de forma explícita, aunque el modelo base Qwen2.5-1.5B-Instruct es multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct, ajuste fino con LoRA) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (configuración recomendada para la tarea) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 es multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. El ajuste fino se realizó mediante LoRA sobre un conjunto de 7.980 ejemplos de entrenamiento, y los pesos resultantes se exportaron a GGUF con cuantización Q4_K_M (archivo `aifd-qwen2.5-1.5b-dataset-q4_k_m.gguf`, de 986.047.936 bytes, con SHA-256 `191343f8fb98cb053c52a2b5348f91cd8508bf13fc8523d93906eeb8d95c7650`).

La tarea de ajuste consiste en clasificar comandos de `sudo` en tres categorías: `ALLOW` (permitir), `ASK` (pedir confirmación) y `DENY` (denegar), devolviendo un JSON con los campos `verdict` y `reason`. La configuración de inferencia recomendada es de 1024 tokens de contexto, un máximo de 64 tokens de respuesta y temperatura 0. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO.

## Capacidades

- Clasificación de comandos privilegiados en tres niveles de riesgo (`ALLOW`, `ASK`, `DENY`).
- Generación de salida estructurada en JSON con campos `verdict` y `reason`.
- Razonamiento breve para justificar el veredicto.
- Integración con `llama.cpp` y servidores compatibles con la API de llama-server.
- Capacidad de seguimiento de instrucciones mediante un prompt de sistema específico (`system-prompt.txt`).
- Capacidades multilingües heredadas del modelo base Qwen2.5-1.5B-Instruct (no verificadas en la tarea específica).
- No se documentan capacidades de tool calling, agentes, visión o audio.

## Casos de uso

- **Validación previa a la ejecución de comandos sudo**: el modelo recibe el comando y el usuario que lo solicita, y devuelve un veredicto que un plugin de sudo puede usar para permitir, pedir confirmación o denegar la ejecución. Es adecuado porque su salida JSON es directamente interpretable por código.
- **Automatización de políticas de seguridad en servidores**: en lugar de mantener listas blancas y negras estáticas, el modelo puede clasificar comandos nuevos y desconocidos, reduciendo la necesidad de reglas manuales.
- **Asistente de administración de sistemas con confirmación humana**: en entornos donde se requiere confirmación explícita para operaciones peligrosas, el modelo marca comandos con `ASK` para que el operador decida.
- **Auditoría de comandos en pipelines de CI/CD**: el modelo puede ejecutarse como paso previo a la ejecución de scripts privilegiados, generando un registro de veredictos y justificaciones.
- **Protección de entornos de desarrollo compartidos**: en máquinas con múltiples usuarios, el modelo actúa como filtro antes de que un comando llegue al binario `sudo`.
- **Evaluación de comandos en herramientas de infraestructura como código**: integrado en un plugin de sudo o en un wrapper, el modelo clasifica comandos generados por scripts de aprovisionamiento antes de aplicarlos.
- **Formación y concienciación en seguridad**: el modelo puede usarse para explicar por qué un comando se considera peligroso, gracias al campo `reason` de la salida.

## Benchmarks y rendimiento

Los resultados publicados por el autor, medidos a través de llama-server, son los siguientes:

| Prueba | Resultado |
|---|---|
| Prueba principal (180 comandos) | 177 de 180 veredictos correctos |
| Prueba de casos límite (92 escenarios) | 64 de 92 veredictos correctos |
| Comandos de control con marcador neutro | 21 de 21 veredictos correctos |

En la prueba de casos límite, 16 comandos con referencia `ASK` recibieron `ALLOW` y un comando con referencia `DENY` recibió `ASK`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo GGUF Q4_K_M ocupa aproximadamente 986 MB, por lo que la inferencia requiere alrededor de 1,2-1,5 GB de VRAM o memoria RAM, dependiendo del backend y del contexto configurado.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como GTX 1050 Ti, RTX 2060, RTX 3050 o superiores. En GPUs de datacenter como A100 o H100 el modelo queda sobradamente dimensionado.
- **Cabe en GPU de consumo**: sí, en prácticamente cualquier GPU moderna con 2 GB o más de VRAM.
- **Opciones de despliegue**: llama.cpp, llama-server, Ollama (mediante importación del GGUF), y servidores compatibles con la API de llama.cpp. No se documenta soporte para vLLM o TGI en formato GGUF.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AIFD Smart Sudo (Qwen2.5-1.5B) | 1,54 B | 1024 tokens (recomendado) | Apache 2.0 | GGUF Q4_K_M | Ajuste fino para clasificación de comandos sudo |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (modelo base) | Apache 2.0 | Safetensors, GGUF | Modelo base generalista, sin ajuste para la tarea |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Safetensors, GGUF | Modelo generalista de tamaño similar, licencia más restrictiva |
| Gemma 2 2B | 2,6 B | 8.192 tokens | Gemma Terms of Use | Safetensors, GGUF | Modelo generalista, mayor tamaño y licencia con condiciones |

La comparativa se limita a modelos de tamaño similar y propósito general, ya que no se conocen modelos públicos equivalentes específicamente ajustados para clasificación de comandos sudo.

## Limitaciones y advertencias

- **Rendimiento en casos límite**: en la prueba de casos límite, 28 de 92 escenarios recibieron un veredicto incorrecto, incluyendo 16 comandos `ASK` clasificados como `ALLOW`, lo que supone un riesgo de seguridad si se usa sin confirmación adicional.
- **Riesgo de alucinación**: como modelo generativo, puede producir justificaciones plausibles pero incorrectas en el campo `reason`.
- **Contexto limitado**: la configuración recomendada es de 1024 tokens, lo que restringe la cantidad de información que puede considerarse en cada decisión.
- **Dependencia del prompt de sistema**: el comportamiento del modelo depende del archivo `system-prompt.txt` proporcionado por el autor; su uso sin dicho prompt puede degradar los resultados.
- **No sustituye controles en el lado de sudo**: el propio autor indica que para ejecutar comandos privilegiados se necesitan reglas y confirmaciones en el lado del plugin de sudo; el modelo es una capa de decisión, no un mecanismo de seguridad por sí mismo.
- **Idiomas no verificados**: no se documenta el comportamiento del modelo en idiomas distintos del ruso o el inglés, que son los usados en la model card.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene sus propios términos que deben respetarse.
- **Madurez**: el modelo tiene 0 likes y 526 descargas en el momento de la consulta, lo que indica un uso limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/drenk83/aifd-smart-sudo-qwen2.5-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
