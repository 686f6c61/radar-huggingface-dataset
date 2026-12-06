# JRamirez-UAB/Qwopus3.8-27B-Coder-Flash-EXL3-3.50bpw-24GB

## Resumen

Qwopus3.8-27B-Coder-Flash-EXL3-3.50bpw-24GB es una cuantización EXL3 de la comunidad, publicada por el usuario JRamirez-UAB, del modelo Jackrong/Qwopus3.8-27B-Coder-Flash, un modelo denso de 27B orientado a programación y agentes construido sobre Qwen3.8-27B. La cuantización se realizó con exllamav3 1.6.5 y aplica 3,50 bits por peso en las capas lineales, un `lm_head` de 6 bits, una torre de visión de 6 bits y una cabeza MTP de 4 bits. No es una versión oficial de Jackrong ni de Qwen.

El objetivo declarado del autor es servir el contexto completo de 262.144 tokens en una única GPU de consumo de 24 GB (RTX 3090, Ampere) con caché KV en int4, manteniendo una calidad cercana a BF16 (divergencia KL de 0,010-0,015). Está pensado para un caso de uso muy concreto: un agente local de administración de sistemas Linux en castellano, integrado con opencode y con soporte de tool calling.

Es relevante ahora porque demuestra que un modelo de 27B con ventana de 262k y capacidades multimodales puede desplegarse en hardware de consumo mediante cuantización agresiva y plugins específicos de vLLM, a costa de depender de una pila de software no estándar y de un único entorno validado por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5/Qwen3.8) con torre de visión y cabeza MTP; pesos cuantizados en EXL3 |
| Parámetros totales | 7.494.374.784 según safetensors del repo de cuantización; el modelo base se denomina 27B (no disponible el recuento exacto del base) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (contexto completo servido con caché KV int4; pool KV de 377.712 tokens) |
| Tipos de cuantización | EXL3 3,50 bpw en capas lineales, `lm_head` 6 bits, torre de visión 6 bits, cabeza MTP 4 bits, caché KV int4 |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors EXL3 (`model-00001-of-00002.safetensors`, `model-00002-of-00002.safetensors`, 14,99 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8, con pipeline `image-text-to-text`, lo que implica una torre de visión para entrada de imágenes y vídeo (el repo incluye `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`). Incluye además una cabeza MTP (multi-token prediction) usada para decodificación especulativa. La cuantización EXL3 se generó con exllamav3 1.6.5 y los datos de calibración incorporan trazas reales de agente y administración de sistemas en castellano, además de trazas públicas de turboderp para permitir comparación reproducible.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card advierte de un rasgo del fine-tune base: con temperatura 0 (decodificación greedy) el modelo entra en bucles dentro de su razonamiento en respuestas largas y no llega a escribir la respuesta (repetición 0,87 en esta build y 0,93-0,98 en BF16 original). Por ello se recomienda el muestreo por defecto de `generation_config.json`: temperatura 1,0, top_p 0,95, top_k 20.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think en la model card del base).
- Generación de código y resolución de tareas de programación.
- Tool calling y function calling, validado con peticiones reales de opencode.
- Ejecución de tareas de agente multi-paso con ejecución real de comandos (administración de sistemas Linux).
- Capacidades multimodales: entrada de imagen y vídeo mediante torre de visión.
- Decodificación especulativa mediante cabeza MTP (hasta 3 tokens especulativos).
- Contexto largo: recuperación verificada de 8 hechos en un mismo prompt a 64k, 128k, 245k y 258k tokens (8/8 en cada caso).
- Capacidades multilingües limitadas a español e inglés.

## Casos de uso

- Agente local de administración de sistemas Linux: el modelo puede ejecutar tareas de sysadmin mediante tool calling en opencode, con contexto de 262k tokens para mantener el historial completo de la sesión y el estado del sistema en una sola GPU de 24 GB.
- Asistente de programación en producción: soporta generación de código y tool calling, y puede integrarse en pipelines de CI/CD o en editores con agentes que invocan herramientas, siempre con muestreo a temperatura 1,0.
- Análisis de documentación técnica extensa: con 262k tokens de contexto y recuperación verificada a 258k, permite cargar manuales, logs o repositorios completos en una sola sesión.
- Diagnóstico de incidencias con imágenes: la torre de visión permite adjuntar capturas de pantalla, diagramas de red o fotos de hardware para tareas de soporte técnico.
- Automatización de operaciones multi-paso: la cabeza MTP y el soporte de agentes permiten cadenas de razonamiento y ejecución de comandos con latencia reducida (76 tok/s en una petición, ~223 tok/s con 8 peticiones cortas).
- Asistencia en castellano para equipos de TI: el modelo está calibrado y evaluado con trazas reales en español, lo que lo hace adecuado para atención interna y documentación técnica en ese idioma.
- Despliegue en estaciones de trabajo con una sola RTX 3090: permite servir el contexto completo en hardware de consumo, útil para entornos con presupuesto limitado o requisitos de privacidad local.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Divergencia KL frente a BF16 (traza opencode) | 0,0127 |
| Divergencia KL frente a BF16 (traza sysadmin propia) | 0,0148 |
| Divergencia KL frente a BF16 (traza pública de turboderp) | 0,0104 |
| Tareas de agente (10 tareas × 3 ejecuciones, dos máquinas) | 10/10, 10/10, 10/10 |
| Tool calls (batería) | 30/30 |
| Tool calls (petición real de opencode) | 59/60 y 60/60 |
| Tareas de programación (12 × 3) | 36/36 |
| Bucles a temperatura 0,6 / 0,8 / 1,0 | 12/30, 6/30, 0/30 |
| Visión (torre activa) | 15/15 |
| Tokens aceptados por borrador MTP | 2,09 en respuestas cortas; 2,74 cerca de 258k |
| Throughput | 76 tok/s (1 petición); ~223 tok/s (8 peticiones cortas) |
| Needle (8 hechos) a 64k / 128k / 245k / 258k | 8/8 en cada caso |
| Prefill / decode a ~15k tokens | 1.115 / 43,0 tok/s |
| Prefill / decode a ~64k tokens | 972 / 37,5 tok/s |
| Prefill / decode a ~128k tokens | 815 / 32,3 tok/s |
| Prefill / decode a ~260k tokens | 616 / 25,4 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 14,99 GB de pesos; con caché KV int4 y contexto completo de 262k se sirve en 24 GB, con un pool KV de 377.712 tokens.
- GPU recomendada: RTX 3090 (24 GB, Ampere) es el único entorno validado. No cabe en GPUs de 16 GB.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB. No se han validado otras tarjetas.
- Despliegue: exclusivamente vLLM 0.31.0 junto con exllamav3 1.6.5 y el plugin `vllm-quantpack` 0.1.4. Un `pip install vllm` estándar, Transformers o SGLang no pueden cargar estos pesos.
- Configuración probada: `--max-model-len 262144`, caché KV int4, modo solo texto (`--language-model-only`) o con visión y MTP activos.
- Latencia y throughput: 76 tok/s con una petición y ~223 tok/s con 8 peticiones cortas; prefill de 1.115 tok/s a 15k tokens y 616 tok/s a 260k tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (EXL3 3,50 bpw) | 27B (7,49B en safetensors del repo) | 262.144 | EXL3 3,50 bpw, KV int4 | Apache-2.0 | Hugging Face, requiere pila vLLM + exllamav3 + plugin |
| Qwopus3.8-27B-Coder-Flash-EXL3-2.25bpw-24GB | 27B | 236k por sesión, 2 sesiones concurrentes | EXL3 2,25 bpw | Apache-2.0 | Hugging Face; KL ~7 veces mayor, 25/30 tareas de agente, bucles incluso a temperatura 1,0 |
| Qwopus3.8-27B-Coder-Flash (BF16) | 27B | 262.144 | BF16 | Apache-2.0 | Hugging Face; no cabe en 24 GB, bucles a temperatura 0 (0,93-0,98) |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias

- No usar temperatura 0 (decodificación greedy): provoca bucles dentro del razonamiento en respuestas largas y el modelo no llega a responder. Es un rasgo del fine-tune base, no de la cuantización.
- La cuantización EXL3 requiere una pila de software específica (vLLM 0.31.0, exllamav3 1.6.5, vllm-quantpack 0.1.4); no es cargable con herramientas estándar.
- Solo se ha validado un entorno: RTX 3090 con la configuración indicada. Otros hardware o versiones de software pueden comportarse de forma distinta.
- Los resultados de calidad se han medido en un dominio concreto (agente de sysadmin en español); el rendimiento en otros dominios o idiomas puede diferir.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de factualidad.
- Idiomas soportados limitados a español e inglés.
- El modelo base se denomina 27B pero el repo de cuantización declara 7.494.374.784 parámetros en safetensors; esta discrepancia debe tenerse en cuenta al planificar el despliegue.
- Es una cuantización no oficial de la comunidad; no cuenta con el respaldo de Jackrong ni de Qwen.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse cualquier restricción adicional del mismo.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/JRamirez-UAB/Qwopus3.8-27B-Coder-Flash-EXL3-3.50bpw-24GB
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash
- Cuantización alternativa 2,25 bpw: https://huggingface.co/JRamirez-UAB/Qwopus3.8-27B-Coder-Flash-EXL3-2.25bpw-24GB
- exllamav3: https://github.com/turboderp-org/exllamav3
- Paper de referencia citado en los tags: arxiv:2406.11235
