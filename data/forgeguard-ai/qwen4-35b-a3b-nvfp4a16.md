# forgeguard-ai/Qwen4-35B-A3B-NVFP4A16

## Resumen

Qwen4-35B-A3B-NVFP4A16 es una compilación cuantizada del modelo multimodal Qwen4-35B-A3B publicado por Qwen (Alibaba). La desarrolla el usuario forgeguard-ai y emplea el formato NVFP4A16 de `compressed-tensors`: los pesos de los 256 expertos enrutados de cada una de las 40 capas se almacenan en NVFP4 (E2M1 con escala E4M3 por cada 16 valores y una escala global FP32), mientras que las activaciones y el resto de módulos permanecen en BF16. El objetivo es reducir el peso del checkpoint de 113,65 GB a 46,87 GB sin renunciar prácticamente a calidad, permitiendo servirlo en una única GPU de 96 GB con una ventana de 32.768 tokens.

El modelo base es un transformer híbrido con mezcla de expertos: 35B parámetros con 3B activos, más una tabla de embeddings n-gram de 20B parámetros y una capa MTP de 2B. Combina 30 capas de atención lineal Gated DeltaNet con 10 capas de atención dispersa, e incorpora un codificador visual de 27 bloques, lo que lo sitúa en la categoría image-text-to-text. Esta build mantiene intactos en BF16 la atención, los expertos compartidos, los routers, las hyper-connections, la capa MTP, los embeddings, la LM head y el codificador visual.

La relevancia de esta ficha radica en que demuestra una cuantización selectiva de expertos MoE con pérdida medida y documentada: un drift de +20,49×10⁻³ nats por token frente a BF16, una coincidencia top-1 del 94,5 % y un throughput de 1.004 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell. Es una opción práctica para desplegar un modelo de 35B activos en hardware de una sola tarjeta profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 30 capas Gated DeltaNet (atención lineal) y 10 capas de atención dispersa; 4-stream hyper-connections; capa MTP; codificador visual de 27 bloques |
| Parametros totales | 56.823.261.843 (35B del modelo base + 20B de tabla de embeddings n-gram + 2B de capa MTP) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados por capa, más un experto compartido) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio documentada |
| Tipos de cuantizacion | NVFP4 (E2M1) en pesos de expertos enrutados con activaciones BF16 (W4A16); tabla n-gram en FP8; resto en BF16; KV cache en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors`; librería vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de mezcla de expertos. Cada una de las 40 capas contiene 256 expertos enrutados (se activan los 8 mejores) y un experto compartido; 30 capas usan atención lineal Gated DeltaNet y 10 usan atención dispersa, lo que reduce el coste computacional en contextos largos. Incorpora además 4-stream hyper-connections, una capa MTP (multi-token prediction) de 2B parámetros para decodificación especulativa y una tabla de embeddings n-gram de 20B parámetros que actúa como memoria léxica adicional. El codificador visual consta de 27 bloques.

Esta build concreta no reentrena el modelo: es una cuantización post-entrenamiento. Los expertos enrutados (proyecciones gate, up y down) se almacenan en NVFP4, con una escala E4M3 por cada 16 valores y una escala global FP32 por experto; las proyecciones gate y up comparten escala global porque vLLM las fusiona. La tabla n-gram se copia byte a byte desde Qwen4-35B-A3B-FP8 (en FP8), y `text_config.ple_embedding_dtype` se fija a `float8_e4m3fn` para que la imagen de vLLM cargue esa tabla. El resto de módulos son idénticos byte a byte a la release original. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable y separación del razonamiento mediante etiquetas think.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador visual de 27 bloques.
- Tool calling y function calling, con parser dedicado `qwen4` en vLLM y puntuación de 84,0 en la suite de 200 ítems del autor.
- Capacidad de abstención medida (64,2 en la suite de conocimiento), útil para reducir respuestas inventadas.
- Decodificación especulativa mediante la capa MTP con 3 tokens borrador.
- Gestión de contexto largo: hasta 32.768 tokens en la configuración documentada, con pool KV de 4.410.745 tokens en una tarjeta de 96 GB.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto y un pool KV amplio, el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentación adjunta sin truncar.
- Asistente con acceso a herramientas: el soporte de tool calling con parser nativo en vLLM permite conectar el modelo a APIs externas (calendario, bases de datos, buscadores) en flujos de agente.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, diagramas o formularios escaneados junto con texto en un mismo prompt.
- Generación de código en pipelines de CI/CD: el modo thinking y la decodificación especulativa MTP permiten integrarlo en revisiones automáticas de código con latencia controlada (157,7 tok/s en un solo stream).
- Razonamiento con abstención en entornos regulados: la capacidad de abstenerse ante preguntas fuera de dominio lo hace adecuado para asistentes internos que deben evitar respuestas inventadas.
- Despliegue en una sola GPU profesional: con 46,87 GB de pesos cabe en una RTX PRO 6000 Blackwell de 96 GB, lo que facilita entornos on-premise sin clúster multi-GPU.
- Servicio de alto throughput: 1.004 tok/s a concurrencia 32 en una tarjeta permite atender cargas de inferencia moderadas con una sola máquina.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB), con temperatura 0,6, top_p 0,95, top_k 20, thinking activado, presupuesto de 16.384 tokens y concurrencia 32. La suite de conocimiento tiene 1.170 ítems y la de tool calling 200 ítems. El drift se mide sobre 400 trazas de razonamiento (142.894 tokens de finalización).

| Build | Formato | Tamano | Drift (×10⁻³ nats/token) | Top-1 | Conocimiento | Tool call | Abstención | Tok/s @1 | Tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | BF16 | 113,65 GB | 0 (referencia) | 100 % | 92,1 | 83,1 | 66,7 | 139,0 | 700 |
| NVFP4 W4A4 | NVFP4 expertos, resto BF16 | 46,88 GB | +35,61 | 93,5 % | 92,7 | 81,9 | 65,0 | 148,1 | 1.077 |
| Esta build (NVFP4A16) | NVFP4 W4A16 expertos, resto BF16 | 46,87 GB | +20,49 | 94,5 % | 92,3 | 84,0 | 64,2 | 157,7 | 1.004 |
| Mixed NVFP4/FP8 | FP8 capas 10-29, NVFP4 resto | 53,98 GB | +11,37 | 95,1 % | 92,4 | 82,7 | 63,3 | 157,6 | 961 |

El error estándar del drift sobre trazas es de 1,49 para esta build; las mediciones de tool calling son tres ejecuciones por build con dispersión de hasta 4,0 puntos. El conocimiento se midió con una sola ejecución por build.

## Requisitos de hardware

- VRAM estimada: 46,87 GB de pesos más el pool KV; con KV cache NVFP4 y ventana de 32.768 tokens cabe en una GPU de 96 GB con `--gpu-memory-utilization 0.92`.
- La tabla n-gram de aproximadamente 20,5 GB se mantiene por defecto en memoria de host con la imagen `vllm/vllm-openai:qwen4`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB, la plataforma medida), así como A100/H100 de 80 GB con margen ajustado o H200 de 141 GB.
- No cabe en GPU de consumo de 24 GB ni de 48 GB en esta configuración; requeriría cuantizaciones adicionales no documentadas.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4`; se documenta el parser de razonamiento `qwen4`, el parser de tool calling `qwen4` y la decodificación especulativa MTP con 3 tokens.
- Throughput medido: 157,7 tok/s en un solo stream y 1.004 tok/s a concurrencia 32, con entrada de 8K y salida de 512 tokens, sin prefix cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Drift vs BF16 | Licencia | Tamano |
|---|---|---|---|---|---|
| Esta build (NVFP4A16) | 35B (3B activos) + 20B n-gram | 32.768 | +20,49×10⁻³ nats/token | Apache-2.0 | 46,87 GB |
| Qwen4-35B-A3B NVFP4 (W4A4) | 35B (3B activos) + 20B n-gram | 32.768 | +35,61×10⁻³ nats/token | Apache-2.0 | 46,88 GB |
| Qwen4-35B-A3B mixed NVFP4/FP8 | 35B (3B activos) + 20B n-gram | 32.768 | +11,37×10⁻³ nats/token | Apache-2.0 | 53,98 GB |
| Qwen4-35B-A3B BF16 (release) | 35B (3B activos) + 20B n-gram | 32.768 | 0 (referencia) | Apache-2.0 | 113,65 GB |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización: introduce un drift de +20,49×10⁻³ nats por token y una coincidencia top-1 del 94,5 % frente a BF16, por lo que puede divergir en tareas de alta precisión.
- La puntuación de abstención (64,2) es inferior a la de BF16 (66,7), lo que sugiere un ligero aumento del riesgo de responder en lugar de abstenerse.
- Las mediciones de tool calling tienen dispersión de hasta 4,0 puntos entre ejecuciones; no deben interpretarse como valores exactos.
- El conocimiento se midió con una sola ejecución por build, sin intervalo de confianza.
- No se dispone de información sobre sesgos, cobertura idiomática ni composición del dataset del modelo base.
- El despliegue requiere la imagen específica `vllm/vllm-openai:qwen4` y `--trust-remote-code`; no se documenta compatibilidad con llama.cpp, Ollama u otros motores.
- La tabla n-gram de 20,5 GB en memoria de host incrementa los requisitos de RAM del servidor.
- La licencia Apache-2.0 permite uso comercial, pero el autor indica que es una versión modificada del modelo base; conviene revisar las condiciones de la release original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/forgeguard-ai/Qwen4-35B-A3B-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Build NVFP4 W4A4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Build mixta NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Sitio del autor: https://primitive.com
