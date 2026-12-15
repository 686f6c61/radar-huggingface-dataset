# enver/rootformer-omni-v25-arabic-code-27b

## Resumen

Rootformer-Omni v25.3 (Arabic + Code) es un modelo de 27B parámetros desarrollado por el usuario enver, resultado de una fusión ortogonal de LoRAs sobre el modelo base Qwen/Qwen3.8-27B. Combina dos capacidades diferenciadas: traducción árabe (clásico y estándar moderno) a inglés, y generación y edición de código en repositorios reales con un agente propio denominado KhalilSWE v4.4.0. El modelo se distribuye en BF16 sin pérdida (sin la cuantización de 4 bits presente en versiones anteriores) y también en GGUF Q4_K_M para ejecución en GPUs de 24 GB.

La propuesta técnica se apoya en una fusión ortogonal medida: los 168 matrices LoRA de las dos ramas (96 de árabe en capas 0-47, 40 de código en capas 48-63 y 32 solapadas) presentan un coseno medio de 0,00152 entre subespacios, lo que permite combinar ambas capacidades sin interferencia significativa. El modelo está orientado a desarrolladores y equipos que necesitan un único checkpoint bilingüe árabe-inglés con capacidad agéntica de resolución de incidencias en repositorios de software.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8 / qwen3_5), fusión de LoRAs ortogonales sobre Qwen/Qwen3.8-27B |
| Parámetros totales | 27.781.427.952 (~27,8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (nativo sin pérdida), GGUF Q4_K_M (15,84 GiB + mmproj-BF16.gguf de 888 MiB) |
| Idiomas soportados | árabe (clásico y estándar moderno), inglés, código |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B en BF16 sin pérdida y aplica dos adaptadores LoRA entrenados por separado. La rama árabe (Rootformer Stage 17.12, capas 0-63, rank 48) se orienta a traducción árabe clásico y estándar moderno a inglés; la rama de código (Rootformer-Code v25 / Stage 25.2, capas 48-63, rank 32) se orienta a edición de repositorios reales y evaluación SWE-bench. Ambas se fusionan con pesos calibrados: `w_arabic = 0.35` y `w_code = 1.00`, ajustados a partir de la norma de Frobenius de cada adaptador (16,56× mayor en la rama árabe, originalmente entrenada sobre una base cuantizada a 4 bits) para evitar sobreajuste al migrar a BF16 sin pérdida.

La fusión se valida mediante medición de geometría de subespacios: el coseno medio entre los deltas de pesos de ambas ramas es 0,00152 (máximo 0,00987), lo que indica subespacios prácticamente perpendiculares (99,85%). Esta ortogonalidad es la que permite un único modelo que conserve el rendimiento de ambas tareas sin degradación cruzada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en las fases de ajuste.

## Capacidades

- Generación de texto conversacional en árabe e inglés.
- Traducción automática árabe (clásico y estándar moderno) a inglés, evaluada en FLORES-200, NTREX-128 y un conjunto propio Classical-200.
- Generación y edición de código en repositorios reales, con resolución de incidencias evaluada en SWE-bench Verified.
- Soporte de agentes y razonamiento multi-paso mediante el agente incluido KhalilSWE v4.4.0 (29/29 tests unitarios), con modo Adaptive K=2 que re-muestrea tareas inciertas.
- Capacidad de visión (pipeline image-text-to-text y proyector mmproj-BF16.gguf en la versión GGUF).
- Tool calling y function calling: no se indica explícitamente en la información disponible, aunque el pipeline de agentes sugiere soporte.
- Capacidad bilingüe con atención específica a gramática árabe clásica (tag classical-arabic-grammar).

## Casos de uso

- Traducción árabe-inglés de documentación técnica y literaria: el modelo alcanza BLEU 38,56 / chrF++ 62,85 en FLORES-200 y BLEU 33,80 / chrF++ 59,59 en NTREX-128, lo que lo hace adecuado para pipelines de localización de contenido en ambos idiomas.
- Resolución automática de incidencias en repositorios Python: con KhalilSWE v4.4.0 en modo Adaptive K=2 logra 63/100 en SWE-bench Verified (40/66 Django, 23/34 SymPy), por lo que puede integrarse en un flujo de triaje de issues y generación de parches.
- Asistente de código bilingüe para desarrolladores arabófonos: un único modelo cubre tanto la consulta en árabe como la generación de código en inglés, evitando mantener dos checkpoints separados.
- Traducción de textos árabes clásicos con terminología religiosa o literaria: la rama v17.12 está específicamente entrenada para árabe clásico, con evaluación propia Classical-200.
- Agente de software engineering en entornos con restricciones de memoria: la versión GGUF Q4_K_M (15,84 GiB) cabe en GPUs de 24 GB y en Mac de 32 GB, permitiendo ejecutar el agente KhalilSWE en local.
- Generación de documentación técnica bilingüe a partir de código: el modelo puede combinar la lectura de repositorios con la redacción en árabe e inglés en una sola pasada.
- Evaluación comparativa de agentes de código: el repositorio incluye el código fuente de KhalilSWE v4.4.0 y un showcase interactivo, útil para reproducir los resultados de SWE-bench Verified.

## Benchmarks y rendimiento

### SWE-bench Verified 100 (66 Django + 34 SymPy)

| Sistema y harness | SWE-100 | Unseen-76 | SWE-34 | Expand-66 | Non-Empty | Blocked Turns | McNemar p vs v4.4.0 AK2 |
|---|---|---|---|---|---|---|---|
| Base Qwen3.8-27B + ReAct (K=1) | 10/100 (10,0%) | 6/76 | 4/34 | 6/66 | — | — | p < 1e-14 |
| Standalone Stage 25.2 (LoRA 4-bit) + v3.6 | 49/100 (49,0%) | 35/76 | 18/34 | 31/66 | — | — | p = 0,0026 |
| Base Qwen3.8-27B + KhalilSWE v3.6 (K=1) | 60/100 (60,0%) | 47/76 | 20/34 | 40/66 | — | — | p = 0,629 |
| Omni v25.3 + KhalilSWE v4.1 (K=1, T=16) | 62/100 (62,0%) | 48/76 | 20/34 | 42/66 | 86/100 | 149 | p = 1,000 |
| Omni v25.3 + KhalilSWE v4.4.0 (K=1, T=20) | 59/100 (59,0%) | 44/76 | 20/34 | 39/66 | 88/100 | 98 | p = 0,219 |
| Omni v25.3 + KhalilSWE v4.4.0 (Adaptive K=2, T=20) | 63/100 (63,0%) | 48/76 (63,2%) | 21/34 (61,8%) | 42/66 (63,6%) | 95/100 | 66 (-56%) | Champion |

### Traducción árabe → inglés

| Modelo | Precisión base | FLORES-200 (N=1.012) BLEU / chrF++ | NTREX-128 (N=1.997) BLEU / chrF++ | Classical-200 (raw) BLEU / chrF++ |
|---|---|---|---|---|
| Pure Coding Stage 25.2 (w_ar=0,00) | BF16 sin pérdida | 38,56 / 62,85 | — | 23,57 / 50,90 |
| Standalone v17.12 | base dequantizada 4-bit | 39,56 / 63,45 | 33,80 / 59,59 | — |

Los datos de la tabla Classical-200 para el modelo fusionado aparecen truncados en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 55,6 GB de pesos en disco, por lo que la inferencia en BF16 requiere GPUs de 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU.
- VRAM estimada en GGUF Q4_K_M: 15,84 GiB de pesos más 888 MiB del proyector multimodal, aproximadamente 17 GB en total, apto para GPUs de 24 GB (RTX 4090, RTX 3090) y Mac de 32 GB.
- GPUs recomendadas: H100 o A100 80GB para BF16; RTX 4090 o RTX 3090 para Q4_K_M.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con la cuantización Q4_K_M.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama (`ollama run hf.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF:Q4_K_M`) y LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer-Omni v25.3 | ~27,8B | no disponible | 63/100 (Adaptive K=2) | Apache 2.0 | HF (BF16 y GGUF) |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | 10/100 (ReAct) | no disponible en la información | HF |
| Rootformer-Code v25 (Stage 25.2) | ~27B | no disponible | 49/100 (harness v3.6) | Apache 2.0 | HF (BF16 y GGUF) |
| Rootformer v17.12 (árabe) | ~27B | no disponible | no aplica | Apache 2.0 | HF |

## Limitaciones y advertencias

- El modelo está especializado en árabe-inglés; no se declara soporte para otros idiomas.
- La ganancia de 63/100 sobre 62/100 (v4.1) y 60/100 (base + v3.6) no es estadísticamente significativa según el propio autor (p = 1,000 y p = 0,629); solo la mejora frente a ReAct y Stage 25.2 es significativa.
- El modo Adaptive K=2 re-muestrea el 42% de las tareas inciertas, lo que incrementa el coste de cómputo frente a K=1.
- La rama árabe se entrenó originalmente sobre una base cuantizada a 4 bits; el factor de amortiguación w_arabic = 0,35 es una calibración empírica que puede no ser óptima para otros dominios.
- La versión BF16 requiere hardware de 80 GB o multi-GPU; la versión Q4_K_M introduce cuantización y puede degradar ligeramente el rendimiento en tareas de código.
- No se han publicado datos sobre sesgos, alucinación o comportamiento en contextos largos en la información disponible.
- El agente KhalilSWE v4.4.0 se distribuye como código fuente incluido en el repositorio; su uso en producción requiere revisión propia.
- El modelo se publica bajo Apache 2.0, lo que permite uso comercial, pero las dependencias del agente y del modelo base deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- GGUF Q4_K_M: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b-GGUF
- Código del agente KhalilSWE: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b/tree/main/khalil_swe
- Repositorio GitHub: https://github.com/ihyatafsir/rootformer-code-v25
- Modelo de código puro (Stage 25.2): https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- GGUF del modelo de código: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b-GGUF
- Traductor árabe clásico v17.12: https://huggingface.co/enver/rootformer-v17.12-muhaqqiq-musaddiq
- Showcase interactivo: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
