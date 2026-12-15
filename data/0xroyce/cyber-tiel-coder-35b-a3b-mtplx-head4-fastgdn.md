# 0xroyce/Cyber-Tiel-Coder-35B-A3B-MTPLX-Head4-FastGDN

## Resumen

Cyber-Tiel-Coder-35B-A3B-MTPLX-Head4-FastGDN es un reempaquetado optimizado para Apple Silicon del modelo Cyber-Tiel-Coder-35B-A3B (Qwen3.5 MoE) de peculiar-ragdoll, mantenido por 0xroyce. El modelo original es un transformer MoE de 35,95B parámetros totales con 3B activos, 256 expertos con top_k=8, 30 capas Gated DeltaNet O(1) y 10 capas de atención completa, orientado a tareas de programación y ciberseguridad, pensado para sesiones de agentes de código tipo Claude Code de 15K–24K tokens.

La aportación de 0xroyce es un repack MTPLX con MTP nativo (42 tensores MTP) que corrige un bug de doble desplazamiento en las normas del tronco de mlx-lm/mtplx, eleva la aceptación de decodificación especulativa MTP1 del 6,25% al 97,5% y reduce el uso de memoria y latencia mediante cuantización 4-bit MSE en `lm_head`, `embed_tokens` y proyecciones GDN/seleccionadas. El resultado son tasas de generación de 103–118 tok/s en un Mac con 36 GB de memoria unificada (M3 Max), lo que lo convierte en una opción práctica para ejecutar un modelo de 35B en local con hardware de consumo de Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5Moe (transformer MoE híbrido: 30 capas Gated DeltaNet O(1) + 10 capas de atención completa) |
| Parámetros totales | 35,95B |
| Parámetros activos | 3B (256 expertos, top_k=8) |
| Longitud de contexto | No especificada en la ficha; el README recomienda `CTX_SIZE=8192` y menciona sesiones de 15K–24K tokens |
| Tipos de cuantización | 4-bit MSE (oQ4e), con cuantización selectiva 4-bit en `lm_head`, `embed_tokens` y proyecciones GDN/atención (FastGDN) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) + sidecar `mtp.safetensors` |
| Librería | mlx |
| Tamaño del repo | 26,9 GB (descarga recomendada: 20,1 GB) |
| Memoria en carga | 18,7 GiB (tronco 18,25 GiB) |
| Decodificación especulativa | MTP nativo (42 tensores), aceptación MTP1 del 97,5% |

## Arquitectura y entrenamiento

El modelo base es un Qwen3_5Moe de 35,95B parámetros con 3B activos, compuesto por 30 capas Gated DeltaNet de complejidad O(1) y 10 capas de atención completa, con 256 expertos y top_k=8. Esta combinación híbrida reduce el coste de atención en contextos largos manteniendo capacidad de razonamiento. El modelo incorpora 42 tensores MTP nativos para decodificación especulativa.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO. El repack de 0xroyce introduce tres cambios técnicos: (1) mover los 42 tensores `language_model.mtp.*` a un sidecar `mtp.safetensors` para corregir el bug de doble `+1.0` en las normas del tronco que corrompía las salidas y hundía la aceptación MTP al 6,25%; (2) cuantización 4-bit MSE de `lm_head` y `embed_tokens` (`K=2048`, `qmv_fast`), reduciendo 510 MB de RAM y acelerando `lm_head` 1,73× (2,19 ms → 1,27 ms); (3) cuantización selectiva 4-bit MSE (`FastGDN`) solo en las 110 proyecciones grandes GDN y de atención completa (`K=2048/4096`). También incluye un kernel Metal personalizado Whole-MoE v7.

## Capacidades

- Generación de texto y conversación multi-turno.
- Programación y edición de código, incluida reutilización de líneas sin cambios en ediciones de una línea.
- Ciberseguridad (etiqueta `cybersecurity` en el modelo base).
- Razonamiento matemático (el README muestra un ejemplo sobre la hipótesis de Riemann).
- Modo de razonamiento con etiquetas think, ocultable en la interfaz.
- Decodificación especulativa MTP nativa para respuestas rápidas.
- Integración con flujos de agentes de código tipo Claude Code.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede responder preguntas sobre código y editar archivos directamente en el equipo con 18,7 GiB de memoria, sin depender de la nube, gracias a su cuantización 4-bit y al repack MLX.
- Sesiones de agentes de código tipo Claude Code: está ajustado para sesiones de 15K–24K tokens, por lo que puede mantener contexto de repositorio y múltiples archivos en una conversación de agente.
- Explicación de código y preguntas técnicas: el README demuestra preguntas de matemáticas y explicaciones de archivos con respuestas en 2,73 s frente a 7,97 s con decodificación especulativa activada.
- Edición incremental de archivos: con la reutilización de líneas, una edición de una línea se devuelve en 2,59 s frente a 3,98 s, adecuado para iteraciones rápidas sobre un mismo archivo.
- Análisis de seguridad y revisión de código: el modelo base está etiquetado como `cybersecurity`, por lo que puede usarse para revisar fragmentos de código en busca de patrones inseguros en un entorno local aislado.
- Seguimiento de conversaciones largas sobre un mismo archivo: colocar el archivo antes de la pregunta permite al modelo evitar releerlo, ahorrando más de 21 segundos en tres preguntas de seguimiento según las mediciones del autor.
- Prototipado de herramientas de chat local: el repositorio incluye un servidor (`serve-cyber-tiel.sh`) y un cliente de ejemplo, útil para integrar el modelo en una interfaz web local o en scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El README incluye mediciones de latencia propias en un M3 Max de 36 GB:

| Escenario | Antes | Después |
|---|---|---|
| Respuesta matemática completa (Cyber-Tiel) | 7,97 s | 2,73 s |
| Respuesta matemática completa (Inkling) | 5,88 s | 3,86 s |
| Tres preguntas de seguimiento sobre archivo (Cyber-Tiel) | 22,29 s | 0,74 s |
| Tres preguntas de seguimiento sobre archivo (Inkling) | 57,56 s | 2,82 s |
| Edición de una línea | 3,98 s | 2,59 s |
| Aceptación MTP1 | 6,25% | 97,5% |
| Latencia de `lm_head` | 2,19 ms | 1,27 ms |
| Throughput | — | 103–118 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,7 GiB en carga (tronco 18,25 GiB); el README recomienda un Mac con 36 GB de memoria o más.
- GPU recomendadas: Apple Silicon M3 o superior; las mediciones se hicieron en un M3 Max de 36 GB.
- Almacenamiento: unos 25 GB libres para el modelo y herramientas; la descarga es de 20,1 GB.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 36 GB de memoria unificada. No se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: MLX con el servidor incluido (`serve-cyber-tiel.sh`), `mtplx` y `mlx-lm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 103–118 tok/s en M3 Max de 36 GB; respuestas de ejemplo entre 0,74 s y 2,73 s según el escenario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-35B-A3B-MTPLX-Head4-FastGDN | 35,95B totales / 3B activos | No especificado (recomendado 8192) | 103–118 tok/s en M3 Max; MTP1 97,5% | MIT | Hugging Face (MLX) |
| peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-MLX-oQ4e-MTP | 35,95B totales / 3B activos | No disponible | Aceptación MTP1 6,25% (bug de normas) | MIT | Hugging Face (MLX) |
| Inkling (referenciado en el README) | No disponible | No disponible | Respuestas más lentas en las mismas pruebas | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para Apple Silicon con MLX; no es directamente ejecutable en GPU NVIDIA ni en CPU convencional sin conversión.
- El README advierte de que las respuestas rápidas con decodificación especulativa pueden omitir detalles, por lo que conviene verificar respuestas importantes.
- Los tiempos de latencia publicados se midieron en un M3 Max de 36 GB y pueden variar según el hardware.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación.
- La longitud de contexto real no está especificada; el README recomienda `CTX_SIZE=8192` y menciona sesiones de hasta 24K tokens, pero no se confirma el máximo.
- El modelo base está orientado a ciberseguridad y programación; su comportamiento fuera de esos dominios no está documentado.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base de peculiar-ragdoll.
- El repositorio tiene 178 descargas y 0 likes, por lo que la validación comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/0xroyce/Cyber-Tiel-Coder-35B-A3B-MTPLX-Head4-FastGDN
- Modelo base: https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-MLX-oQ4e-MTP
- Repositorio de optimización y benchmarks: https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation
- Perfil del autor: https://github.com/0xroyce
- Ejemplo de resultados (hipótesis de Riemann): https://github.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation/blob/main/results/26_riemann_hypothesis.md
- Gráfica de tiempos de respuesta: https://raw.githubusercontent.com/0xroyce/Inkling-2-Mini-Cyber-Optimisation/main/docs/answer-times.png
