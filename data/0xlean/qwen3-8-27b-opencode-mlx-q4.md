# 0xlean/Qwen3.8-27B-OpenCode-MLX-Q4

## Resumen
Qwen3.8-27B-OpenCode-MLX-Q4 es una conversión independiente a formato MLX de 4 bits del modelo Qwen3.8-27B, sobre el que se ha fusionado un LoRA entrenado por harness-hub específicamente para su uso con OpenCode, un entorno de codificación asistida. La publica 0xlean y está pensada para ejecución local en Apple Silicon, no en GPU NVIDIA.

El checkpoint resultante ocupa 16,1 GB en disco y se distribuye en formato MLX safetensors con cuantización afín de 4 bits y grupo de 64. La fusión del LoRA se aplicó a 256 proyecciones de texto, calculando la actualización en float64 sobre CPU antes de almacenar los pesos en BF16 y convertirlos a MLX. El LoRA ya está integrado, de modo que basta con servir el modelo con `mlx_lm.server` y apuntar OpenCode a ese endpoint.

Su relevancia radica en que cubre un nicho concreto: inferencia local de un modelo de 27B con adaptación para herramientas de código en macOS, con memoria unificada. No obstante, la validación del autor es limitada (un piloto sintético de cinco tareas y una prueba de carga), y no se ha exportado MTP ni evaluado visión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B), no se detalla variante concreta |
| Parametros totales | 27B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens en la configuración de cliente recomendada (límite de salida 1024); no se especifica la longitud nativa del base |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4-bit), repo de 16,1 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B (revisión fijada en el repo) y añade un adaptador LoRA de harness-hub entrenado para OpenCode. La construcción consistió en: verificación de checksums de los shards originales, fusión secuencial shard a shard del LoRA en float64 sobre CPU, almacenamiento intermedio en BF16, y conversión única a MLX affine 4-bit con group size 64. Se aplicó el LoRA a 256 proyecciones de texto y el script empareja el prefijo completo del modelo de lenguaje para evitar colisiones con tensores MTP de nombres solapados presentes en el base.

La conversión se realizó con MLX 0.32.4 y mlx-vlm 0.7.11 en un M2 Max con 32 GB de memoria unificada. No hay información sobre datos de entrenamiento (tokens, composición, RLHF/DPO) del modelo base ni del adaptador en la documentación disponible. No se exportó el módulo MTP nativo.

## Capacidades
- Generación de texto en formato conversacional.
- Edición y generación de código orientada a agentes tipo OpenCode, con el LoRA específico ya fusionado.
- Ejecución local en Apple Silicon mediante `mlx_lm.server`, exponible como API compatible OpenAI.
- Modo thinking opcional: la configuración recomendada lo desactiva con `enable_thinking: false`.
- Cuantización de KV cache a 4 bits (`--kv-bits 4`) y prompt cache (512 MB en la configuración del piloto).
- No se ha evaluado visión en esta conversión.
- Tool calling, function calling, agentes multietapa y multilingüismo: no verificados en la documentación proporcionada (dependen del base Qwen3.8-27B, que no se detalla aquí).

## Casos de uso
- Asistencia de código local en macOS: servir el checkpoint con `mlx_lm.server` y conectarlo a OpenCode mediante un proveedor compatible OpenAI, tal como describe la guía del autor. Adecuado por la fusión del LoRA de OpenCode y la cuantización 4-bit.
- Equipos con Mac de memoria unificada (probado en 32 GB): inferencia de un modelo de 27B sin GPU discreta, con 15,435 GB de pico de memoria según el autor.
- Autocompletado y parches sobre ficheros: las pruebas del piloto muestran generación de parches; encaja en tareas de edición acotada.
- Prototipado offline sin coste de API: uso con temperatura 0 y prompt cache para reproducir resultados.
- Integración en LM Studio: colocando el directorio del checkpoint en `<models-directory>/local/qwen3.8-27b-opencode-mlx-q4/`, según la documentación.
- Evaluación comparativa de conversiones MLX: útil para contrastar contra conversiones alternativas publicadas.
- Investigación sobre adaptadores fusionados: el caso del piloto oMLX con resultados reproducibles (4/5 tareas) sirve como base de experimentación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una prueba sintética de cinco tareas en OpenCode: el Q4 fusionado pasó 4/5 y el base Q4 de comparación pasó 5/5. En un segundo piloto oMLX, esta conversión y la de NetProjects pasaron cada una 4/5, coincidiendo en parches en cuatro tareas y fallando ambas en el mismo caso de intervalo vacío. También se reporta `2 + 2 = 4` como prueba de carga básica.

## Requisitos de hardware
- VRAM / memoria unificada: 15,435 GB de pico reportados por MLX para un prompt corto en la configuración del autor; el repo ocupa 16,1 GB en disco.
- GPU recomendadas: Apple Silicon; probado en M2 Max con 32 GB de memoria unificada. No hay datos para GPU NVIDIA en esta conversión.
- ¿Cabe en consumer GPU?: no es el caso de uso; está orientado a Mac. No se indica compatibilidad con GPU consumer discretas.
- Despliegue: `mlx_lm.server` (mlx-lm 0.32.2) y LM Studio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el formato MLX no es compatible con esos toolkits).
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-OpenCode-MLX-Q4 | 27B | 8192 tokens (config. cliente) | MLX 4-bit | Apache 2.0 | LoRA OpenCode fusionado, validación 4/5 en piloto |
| Qwen/Qwen3.8-27B | 27B | no disponible | safetensors | Apache 2.0 | Base sin adaptador ni cuantización |
| harness-hub/Qwen3.8-27B-opencode-adapted | 27B | no disponible | safetensors | no disponible | Base con LoRA sin fusionar |
| Conversión MLX Q4 de NetProjects | 27B | no disponible | MLX Q4 | no disponible | 4/5 en el mismo piloto oMLX |

## Limitaciones y advertencias
- Validación muy limitada: cinco tareas sintéticas y un caso de carga; el base Q4 superó al fusionado (5/5 vs 4/5) en el primer piloto.
- No se exportó MTP; no hay evaluación de visión.
- No se ha comparado tensor por tensor con otras conversiones MLX publicadas.
- Las etiquetas think están soportadas, pero la configuración recomendada las desactiva; sin especificar, el comportamiento puede variar.
- El contexto configurado en el cliente de ejemplo es de 8192 tokens con 1024 de salida; superarlo puede fallar o truncar.
- Cuantización 4-bit: riesgo previsible de degradación frente al BF16 original, aunque no se documenta cuantitativamente.
- Sesgos y alucinaciones: no existe documentación específica en la información disponible, más allá de los inherentes al base.
- Licencia Apache 2.0 en el checkpoint, pero el LoRA de harness-hub no aclara su licencia; conviene revisar NOTICE antes de uso comercial.

## Enlaces
- https://huggingface.co/0xlean/Qwen3.8-27B-OpenCode-MLX-Q4
- https://huggingface.co/Qwen/Qwen3.8-27B
- https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- https://opencode.ai/config.json (schema referenciado en la configuración)
- REPRODUCE.md, EVALUATION.md, SHA256SUMS, NOTICE y LICENSE referenciados dentro del repo de Hugging Face.
