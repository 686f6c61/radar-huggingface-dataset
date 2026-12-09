# MurakumoKyo/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF-BF16

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored es un modelo multimodal (image-text-to-text) de 27.320.697.856 parámetros en arquitectura densa, desarrollado por el usuario master-is-six a partir de Qwen/Qwen3.8-27B y distribuido en formato GGUF BF16 por MurakumoKyo. Se trata de una variante "abliterated" (eliminación de rechazos mediante manipulación de direcciones de activación) sometida a un post-entrenamiento multi-etapa (SFT y RL) que busca conservar capacidades de razonamiento, código y tool calling estricto en JSON, además de preservar intacta la torre de visión nativa (1199/1199 claves).

El modelo resuelve el problema de los asistentes locales que rechazan peticiones legítimas en dominios sensibles (seguridad, sistemas, escritura creativa), ofreciendo cero rechazos declarados (0/12) sin sacrificar demasiado rendimiento en benchmarks estándar. Está pensado para despliegue en GPU de consumo (12-32 GB) y para flujos de trabajo agénticos tipo Claude Code, OpenCode o Cline.

La relevancia actual radica en su combinación de licencia Apache-2.0, soporte bilingüe inglés-chino, capacidades multimodales y un ecosistema de seis formatos (GGUF, MLX 4/6-bit, W4A16, FP8, BF16) que cubre desde Mac Apple Silicon hasta servidores H100. No obstante, conviene señalar que las cifras de rendimiento son declaradas por el autor y no están verificadas de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con torre de visión; incluye tensores MTP (770 tensores totales) y módulos SSM (`ssm_beta_alpha`) y atención con compuerta (`attn_qkv_gate`) |
| Parámetros totales | 27.320.697.856 (27,3 B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (este repo), GGUF IQ3_M a Q8_0 (incl. Q6_K), MLX 4-bit y 6-bit, W4A16-INT4 (g=32), Block-128 FP8 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27,3 B parámetros con capacidades multimodales (pipeline image-text-to-text). La conversión a GGUF documentada incluye una fusión de tensores: `ssm_alpha` y `ssm_beta` se combinan en `ssm_beta_alpha`, y `attn_gate` con `attn_qkv` en `attn_qkv_gate`, resultando en 770 tensores contando los módulos MTP (multi-token prediction). La presencia de componentes SSM junto a atención con compuerta sugiere una arquitectura híbrida, aunque la model card no detalla la proporción ni el diseño exacto de estas capas.

El post-entrenamiento combina una "abliteración de baja distorsión" (eliminación de la dirección de rechazo con mínima pérdida de capacidades) con un pipeline multi-etapa de SFT y RL orientado a tool calling JSON estricto, prosa anti-slop y roleplay. El autor declara preservar el 100% de las claves de la torre de visión (1199/1199). No se especifican el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo de razonamiento desactivable (los benchmarks se reportan con `--reasoning off`).
- Generación de código: Pass@1 de 93,29 en HumanEval Base y 89,02 en HumanEval+ según el autor.
- Matemáticas y razonamiento lógico: GSM8K 94,31, MATH-500 58,2, ARC-Challenge 96,5.
- Tool calling / function calling en JSON estricto, orientado a entornos como Claude Code, OpenCode y Cline (declarado 10/10 en pruebas del autor).
- Capacidades multimodales de imagen a texto con torre de visión intacta.
- Soporte de agentes y razonamiento multi-paso (tags: tool-calling, agents implícito en el flujo de código).
- Escritura creativa bilingüe y roleplay sin rechazos (zero-refusal declarado, 0/12).
- Modo "uncensored": ausencia declarada de rechazos en dominios de seguridad, sistemas y creatividad.
- Etiquetas think para modo de razonamiento (mencionadas en la model card como `--reasoning off`/on).

## Casos de uso

- Asistencia de código agéntica en local: integración en Claude Code, OpenCode o Cline mediante tool calling JSON estricto, aprovechando el Pass@1 de 93,29 en HumanEval Base para generación y refactorización en pipelines de CI/CD.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con contexto amplio y respuestas sin rechazos ante consultas legítimas de soporte técnico.
- Análisis de imágenes y documentos: uso del pipeline image-text-to-text para extraer información de capturas, diagramas o documentación técnica escaneada.
- Escritura creativa y roleplay: generación de narrativa y personajes sin filtros de rechazo, adecuada para prototipado de videojuegos o ficción interactiva.
- Automatización de tareas de sistemas y seguridad: el modelo no rechaza peticiones de análisis de configuraciones, scripts de administración o revisión de logs, lo que lo hace útil en entornos DevOps.
- Despliegue en hardware de consumo: con GGUF IQ3_M (12,1 GiB) o Q6_K en GPU de 12-32 GB, o MLX 4-bit (14,95 GiB) en Mac Apple Silicon, para asistentes personales offline.
- Evaluación de modelos sin censura: investigación sobre alineación y abliteración, comparando el comportamiento con y sin la dirección de rechazo eliminada.

## Benchmarks y rendimiento

Datos declarados por el autor (Q8_0 de referencia, modo razonamiento desactivado, decodificación greedy, no verificados de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| MATH-500 (N=500) | accuracy | 58,2 |
| ARC-Challenge (N=1.172) | accuracy | 96,5 |
| GSM8K (N=1.319) | accuracy | 94,31 |
| HumanEval+ (N=164) | pass@1 | 89,02 |
| HumanEval Base | pass@1 | 93,29 |
| MBPP+ (N=378) | pass@1 | 75,13 |
| MBPP Base | pass@1 | 86,51 |

La model card menciona además comparativas frente a Qwen/Qwen3.8-27B original (mejora declarada de +0,6 pp en HumanEval Base, +20% en tool-call JSON y 0/12 en rechazos), pero la tabla completa de la comparativa head-to-head no está incluida en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 ~54,8 GiB; FP8 Block-128 ~28,8 GiB; W4A16-INT4 ~19,18 GiB; GGUF IQ3_M ~12,1 GiB hasta Q8_0 ~27,1 GiB; MLX 4-bit ~14,95 GiB y 6-bit ~21,21 GiB.
- GPU recomendadas: H100 o A100 para FP8/BF16 en producción; RTX 5090, RTX 4090, RTX 3090 o L4 (24 GB) para W4A16 o FP8; GPU de 12-16 GB para GGUF IQ3_M/IQ4.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con W4A16 o FP8, y en GPU de 12 GB con GGUF IQ3_M.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (GGUF); vLLM y SGLang (W4A16, FP8); MLX en Apple Silicon; transformers para BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored | 27,3 B denso | no disponible | Apache-2.0 | HF (6 formatos) | Multimodal, sin rechazos, tool calling JSON |
| Qwen/Qwen3.8-27B (base) | 27 B denso | no disponible | no disponible en la información | HF | Modelo original con alineación estándar |
| Alternativas abliterated de 27 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificados |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks son declaradas por el autor y no están verificadas de forma independiente; pueden no reproducirse en otros entornos.
- La abliteración puede degradar sutilmente el razonamiento o la coherencia en dominios sensibles; el autor declara "baja distorsión", pero no hay auditoría externa.
- Riesgo de alucinación inherente a modelos de 27 B, especialmente en matemáticas (MATH-500 58,2 es moderado).
- Soporte limitado a inglés y chino; el rendimiento en castellano no está documentado.
- La ausencia de rechazos (zero-refusal) implica riesgo de generar contenido dañino, ilegal o inseguro; requiere moderación externa en producción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- Longitud de contexto no documentada; no asumir ventanas largas sin verificación.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; es un artefacto reciente y poco validado por la comunidad.
- La conversión GGUF fusiona tensores (ssm_beta_alpha, attn_qkv_gate); verificar compatibilidad con versiones de llama.cpp que soporten dicha fusión.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/MurakumoKyo/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF-BF16
- Modelo base del autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- GGUF del autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- W4A16-INT4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- FP8 Block-128: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección de modelos sin censura del autor: https://huggingface.co/collections/master-is-six/gguf-ss-6b15a8d88661322c185ab9df
- Hub del autor: https://huggingface.co/master-is-six
