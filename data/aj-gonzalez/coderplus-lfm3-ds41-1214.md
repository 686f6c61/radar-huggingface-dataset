# AJ-Gonzalez/coderplus-lfm3-ds41-1214

## Resumen

Coderplus DS41-1214 es un ajuste fino por LoRA (SFT) del modelo LiquidAI/LFM3-1.7B, publicado por el usuario AJ-Gonzalez. El adaptador se entrenó sobre 80 trazas de razonamiento generadas por DeepSeek V4.1 Flash 1214 (70 del perfil "coder" y 10 del conjunto "sec-basics"), y las ponderaciones resultantes se fusionaron con el modelo base y se recuantizaron a MLX 4-bit, Q4_K_M (GGUF) y bf16.

El modelo está orientado a generación de texto y código con trazas de razonamiento, e imita el estilo del profesor DeepSeek. Su relevancia es acotada: se trata de un checkpoint experimental de un solo autor, con 0 descargas y métricas limitadas a pérdida de validación y NLL sobre 20 entradas de SWE-bench Verified, sin benchmarks de ejecución de código.

El modelo base LFM3-1.7B es un transformer de 1,73 mil millones de parámetros con soporte de contexto de 2.048 tokens en el entrenamiento (la longitud de contexto nativa del base no se detalla en la información disponible). La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B) con adaptador LoRA fusionado |
| Parametros totales | 1,73 mil millones (base); adaptador entrenable: 16.468.736 (0,952 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (secuencia de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | MLX 4-bit (4,503 bpw), GGUF Q4_K_M (5,05 bpw), bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | safetensors (MLX 4-bit y bf16), GGUF (Q4_K_M), adaptador PEFT LoRA |
| Libreria | mlx |
| Tamano del repo | 5,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B en bf16 con `trust_remote_code` y aplica un adaptador PEFT LoRA de rango 16 y alpha 32, dropout 0,05, sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `w1`, `w2`, `w3`, `in_proj` y `out_proj`. El entrenamiento se realizó sobre una base NF4 4-bit en una Kaggle T4 con cómputo fp16, AdamW paginado de 8 bits, gradient checkpointing, learning rate 1e-4, batch size 1 con acumulación de gradiente 8 y 3 épocas.

Los datos consisten en 80 filas (70 coder + 10 sec-basics) que se dividieron en 308 ejemplos de entrenamiento y 38 de validación tras trocear a 2.048 tokens con solapamiento de 256 tokens y sin enmascaramiento de prompt. En total, 570.234 tokens de entrenamiento y 70.187 de validación. Las trazas de razonamiento del asistente se renderizaron con etiquetas think dentro de la plantilla de chat de LFM3. La pérdida de entrenamiento final fue 1,3046 y la de evaluación evolucionó de 1,4025 a 1,3642 y finalmente 1,3575 (perplejidad 3,886). El entrenamiento duró 38,1 minutos de pared (40,2 minutos de kernel). Tras fusionar el adaptador con el base bf16, se convirtió a MLX 4-bit con `mlx_lm.convert -q --q-bits 4` y a GGUF mediante `convert_hf_to_gguf.py --outtype f16` seguido de `llama-quantize Q4_K_M`.

## Capacidades

- Generación de texto y código en inglés con trazas de razonamiento intermedias (etiquetas think).
- Razonamiento paso a paso imitando el estilo de DeepSeek V4.1 Flash 1214.
- Generación de funciones y fragmentos de código (el conjunto de entrenamiento es mayoritariamente "coder").
- Análisis de seguridad básica (10 filas del conjunto sec-basics procedente de `netgoat-ai/Koda-IDS-CyberReasoning`).
- Conversación multi-turno mediante plantilla de chat (`chat_template.jinja`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otros modos especiales.

## Casos de uso

- Generación asistida de funciones en Python y otros lenguajes: el modelo produce código con una traza de razonamiento previa gracias al ajuste sobre 70 trazas "coder"; adecuado para prototipado local en un Mac con MLX o en CPU con llama.cpp.
- Evaluación de técnicas de destilación: sirve como caso de estudio reproducible de SFT con LoRA sobre 80 filas y cuantización posterior, útil para investigadores que comparan recetas de destilación desde un profesor grande a un modelo de 1,7B.
- Despliegue en hardware de consumo: con 1,1 GB de pico en MLX 4-bit y 48,9 tok/s en un M1 de 8 GB, es viable para demos locales de generación de código sin GPU dedicada.
- Análisis de seguridad básica en texto: las 10 filas sec-basics permiten generar explicaciones sobre conceptos de seguridad, aunque sin garantía de corrección.
- Integración en pipelines de CI para revisión de fragmentos de código: el formato GGUF Q4_K_M (1,1 GB) se carga con `llama-cli` o `llama-server` y permite generar sugerencias en entornos sin GPU.
- Experimentación con plantillas de chat y etiquetas think: útil para validar cómo un modelo pequeño maneja razonamiento explícito antes de la respuesta final con `max_tokens` amplio.
- Base para nuevos ajustes LoRA: el adaptador original se conserva en `adapter/` (65,9 MB) para re-fusionar contra el base bf16 y extender el entrenamiento con más datos.

## Benchmarks y rendimiento

| Modelo | NLL (nats/token) | Perplejidad |
|---|---:|---:|
| LFM3-1.7B stock, MLX 4-bit | 2,6936 | 14,79 |
| coderplus-lfm3-ds41-1214, MLX 4-bit | 2,3091 | 10,07 |
| coder-lfm3-1.7b-qwen4-max (referencia previa) | 2,3156 | no disponible |

La métrica NLL20 se calculó con teacher forcing sobre las primeras 20 entradas `problem_statement` de SWE-bench Verified (`max_seq=512`, texto crudo sin plantilla de chat, 14.882 tokens). La mejora respecto al base es del 14,3 % en NLL. No se han ejecutado benchmarks de ejecución de código como HumanEval+ o evalplus. Throughput medido en un M1 de 8 GB con decodificación greedy: 48,9 tok/s en MLX 4-bit y 35,9 tok/s en llama.cpp Q4_K_M.

## Requisitos de hardware

- VRAM/pico de memoria: aproximadamente 1,1 GB en MLX 4-bit (según la model card); el GGUF Q4_K_M ocupa 1.099.627.072 bytes en disco.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una Kaggle T4 y la inferencia se midió en un Apple M1 de 8 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM efectiva para la versión 4-bit; el checkpoint bf16 (3,46 GB) requiere más memoria.
- Opciones de despliegue: MLX (`mlx_lm.load` y `mlx_lm.generate`), llama.cpp (`llama-cli` con el GGUF Q4_K_M), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 48,9 tok/s en MLX 4-bit y 35,9 tok/s en llama.cpp Q4_K_M sobre M1 de 8 GB, greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coderplus-lfm3-ds41-1214 | 1,73B (base) + LoRA | 2.048 (entrenamiento) | NLL20 2,3091 (MLX 4-bit) | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | NLL20 2,6936 (MLX 4-bit) | LFM Open License v1.0 | Hugging Face |
| coder-lfm3-1.7b-qwen4-max | 1,73B (base) | no disponible | NLL20 2,3156 | no disponible | no disponible |

No se dispone de comparativas con otros modelos de 1,7B en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre solo 80 prompts de un único profesor (DeepSeek V4.1 Flash 1214); imita su estilo y puede reproducir sus errores.
- Las salidas, incluidas las trazas de razonamiento, no están verificadas para corrección.
- La evaluación se limita a pérdida en validación y NLL20 sobre SWE-bench Verified; no hay delta en benchmarks de ejecución de código (HumanEval+, evalplus).
- El razonamiento puede ser largo antes de la respuesta final; es necesario configurar `max_tokens` suficiente.
- Los prompts 250x derivan de `TeichAI/claude-4.5-opus-high-reasoning-250x` vía `xtools-at/Xiaomi-MiMo-2.6-Pro-High-Reasoning-250x` (licencia "other"); los sec-basics derivan de `netgoat-ai/Koda-IDS-CyberReasoning` (Apache-2.0). Las trazas de DeepSeek V4.1 Flash 1214 se generaron a través de OpenRouter y OpenCode Go Plus; conviene revisar esos términos y los de los prompts upstream antes de un uso comercial.
- Licencia LFM Open License v1.0: la redistribución debe incluir la licencia, marcar cambios y conservar avisos; el uso comercial solo se licencia por debajo del umbral de 10 millones de dólares de ingresos anuales.
- Solo inglés; no hay soporte multilingüe documentado.
- El modelo es una versión modificada del base; los cambios están marcados en la model card y en el historial de commits.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- Alcance del recuento de parámetros sin verificar según la plataforma; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/AJ-Gonzalez/coderplus-lfm3-ds41-1214
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/AJ-Gonzalez/deepseek-4.1-1214-250x-plus-sec
- Dataset sec-basics: `netgoat-ai/Koda-IDS-CyberReasoning` (Apache-2.0, referencia en la model card)
- Prompts 250x: `TeichAI/claude-4.5-opus-high-reasoning-250x` y `xtools-at/Xiaomi-MiMo-2.6-Pro-High-Reasoning-250x` (referencias en la model card)
