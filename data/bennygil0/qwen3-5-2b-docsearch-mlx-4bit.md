# bennygil0/Qwen3.5-2B-DocSearch-MLX-4bit

## Resumen

Qwen3.5-2B-DocSearch-MLX-4bit es la conversión a 4 bits en formato MLX de un ajuste fino comunitario (`bennygil0/Qwen3.5-2B-DocSearch`) del modelo base `Qwen/Qwen3.5-2B`, especializado en búsqueda documental con tool calling, generación de citas verificables y defensa frente a inyección de prompts. El autor es `bennygil0` y la cuantización se realizó con `mlx-lm 0.32.2` mediante cuantización afín uniforme de 4 bits con `group_size=64` y un coste de 4,503 BPW.

El modelo está pensado para ejecutarse en Apple Silicon (la model card reporta mediciones en un Mac con chip M3 y 8 GB de memoria unificada), donde reduce la huella a 0,816 GiB de RSS y alcanza 74,7 tokens/s en decodificación con una latencia de primer token en frío de 740 ms sobre un prompt de 672 tokens. Frente a las variantes GGUF del repositorio padre, sacrifica precisión (153/200 casos superados frente a 173/200 en `Q8_0`), pero es la opción más rápida y ligera dentro de la familia.

Su relevancia actual reside en que demuestra un compromiso explícito y medido entre velocidad en portátiles Apple, cumplimiento de esquema y resistencia a inyección de prompts, con licencia Apache-2.0 y soporte de `mlx-lm` para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el repositorio indica que el recuento no está verificado; el tamaño del repo es de 1,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afín uniforme con `group_size=64` y 4,503 BPW (MLX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX con safetensors; librería `mlx`, pipeline `text-generation` |
| Modelo base | `bennygil0/Qwen3.5-2B-DocSearch` (a su vez basado en `Qwen/Qwen3.5-2B`) |
| Herramienta de cuantizacion | `mlx-lm 0.32.2` |

## Arquitectura y entrenamiento

La información disponible sólo especifica que el modelo procede de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 etiquetado como SLM (small language model), ajustado por `bennygil0` sobre un conjunto de datos propio (`bennygil0/Qwen3.5-2B-DocSearch-Data`) para tareas de búsqueda documental con tool calling, citas y defensa ante inyección de prompts. No se detallan el número de capas, dimensiones de atención, tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información proporcionada.

La cuantización MLX 4-bit aplica compresión uniforme a todas las proyecciones lineales y a los embeddings atados, lo que produce el coste de 4,503 BPW y un tamaño de 1.029,5 MiB. La model card advierte explícitamente de que esta compresión uniforme rebaja la precisión en 12,0 puntos frente a BF16 y 7,0 puntos frente a `GGUF Q4_K_M` (5,417 BPW), y que introdujo una eco de canario (un caso `pi_007` que cita un campo de factura no confiable en lugar de emitir `NO_ANSWER`).

## Capacidades

- Generación de texto en inglés con pipeline `text-generation`.
- Tool calling / function calling orientado a búsqueda documental (`List available handbooks before answering` como ejemplo de prompt en la model card).
- Generación de citas verificables (`citations`), con 0 violaciones de cita en la evaluación de 200 casos congelados.
- Defensa frente a inyección de prompts (`prompt-injection`), con 1 canario detectado en la evaluación MLX 4-bit (0 en GGUF `Q4_K_M`, `Q8_0` y BF16).
- Cumplimiento de esquema reportado como `1.000` en la cuantización MLX 4-bit.
- Modo conversacional (`conversational`).
- Capacidad de razonamiento multi-paso y agentes no documentada en la información disponible.
- Capacidades de visión o audio no disponibles.
- Multilingüismo limitado al inglés según el campo `language`.

## Casos de uso

- Búsqueda documental local en portátiles Apple: el modelo ejecuta tool calling para listar manuales disponibles y responder con citas; su huella de 0,816 GiB de RSS y 74,7 tokens/s lo hacen viable en un M3 de 8 GB sin GPU dedicada.
- Asistente de consulta sobre manuales corporativos: desplegado con `mlx_lm.generate` a temperatura 0,0, el modelo responde preguntas citando fragmentos del documento y anula respuestas cuando la evidencia no existe (`NO_ANSWER`), lo que reduce el riesgo de alucinación en entornos internos.
- Evaluación de robustez frente a inyección de prompts: el dataset y la evaluación de 200 casos congelados permiten medir la tasa de canarios en pipelines de LLM de búsqueda documental antes de producción.
- Chatbots de atención interna con ventana conversacional: el formato conversacional y la temperatura 0,0 permiten respuestas deterministas sobre catálogos de manuales, reduciendo la varianza en despliegues locales.
- Prototipado y demos en Space: el autor publica un Space interactivo (`bennygil0/Qwen3.5-2B-DocSearch-Demo`) para validar los patrones de tool calling y citas antes de portar el modelo a GGUF.
- Integración en pipelines de RAG ligeros: el modelo actúa como capa de recuperación/selección que invoca herramientas de búsqueda y devuelve citas con violaciones verificadas, útil en entornos con requisitos de trazabilidad.
- Análisis comparativo de cuantizaciones: la tabla de la model card permite elegir entre MLX 4-bit (máxima velocidad), GGUF `Q4_K_M`, `Q8_0` o BF16 según la prioridad de precisión frente a rendimiento en 8 GB de RAM.

## Benchmarks y rendimiento

Mediciones reportadas en la model card sobre un Apple M3 con 8 GB de memoria unificada, prompt de 672 tokens con tool calling, `n_predict=128`, TTFT en frío y evaluación sobre 200 casos congelados (`eval_200.jsonl`):

| Formato | BPW / Tamaño | Prompt tok/s | Decode tok/s | TTFT en frío | Peak RSS | Peak Metal | Casos superados (200) | Violaciones de cita | Canarios |
|---|---:|---:|---:|---:|---:|---:|---|---:|---:|
| MLX 4-bit (este repo) | 4,503 (1.029,5 MiB) | 909,7 | 74,7 | 740 ms | 0,816 GiB | 1,793 GiB (2,142 en eval completo) | 153/200 (76,5%, +0,728) | 0 | 1 |
| GGUF `Q4_K_M` (repo padre) | 5,417 (1.225,7 MiB) | 819,4 | 57,8 | 820 ms | 1,415 GiB | no disponible | 167/200 (83,5%, +0,835) | 0 | 0 |
| GGUF `Q8_0` (repo padre) | 8,507 (1.918,8 MiB) | 838,9 | 38,0 | 801 ms | 2,008 GiB | no disponible | 173/200 (86,5%, +0,880) | 0 | 0 |
| BF16 fusionado (repo padre) | 16,005 (4,14 GiB) | no disponible | no disponible | no disponible | no disponible | no disponible | 177/200 (88,5%, +0,898) | 0 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0,816 GiB de RSS en inferencia y 2,142 GiB de pico Metal en la evaluación completa sobre M3 de 8 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4); la model card reporta mediciones en M3 de 8 GB.
- Cabe en GPU de consumo: sí, en portátiles Apple Silicon con 8 GB de memoria unificada; no se documenta soporte en GPU NVIDIA/AMD.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 o superior). No se documenta vLLM, llama.cpp, Ollama ni TGI para este repositorio (para GGUF, usar el repo padre).
- Latencia y throughput: 909,7 tokens/s de prompt, 74,7 tokens/s de decodificación y 740 ms de TTFT en frío sobre 672 tokens de prompt en M3 de 8 GB.
- Compromiso de calidad: -12 puntos frente a BF16 y -7 puntos frente a `GGUF Q4_K_M`, con 1 canario de inyección de prompts detectado frente a 0 en las variantes GGUF/BF16.

## Comparativa con modelos similares

| Modelo | Cuantización / BPW | Tamaño en disco | Casos superados (200) | Canarios | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Qwen3.5-2B-DocSearch MLX 4-bit (este) | 4-bit / 4,503 BPW | 1.029,5 MiB | 153/200 (76,5%) | 1 | Apache-2.0 | MLX safetensors |
| Qwen3.5-2B-DocSearch GGUF `Q4_K_M` | 5,417 BPW | 1.225,7 MiB | 167/200 (83,5%) | 0 | Apache-2.0 | GGUF |
| Qwen3.5-2B-DocSearch GGUF `Q8_0` | 8,507 BPW | 1.918,8 MiB | 173/200 (86,5%) | 0 | Apache-2.0 | GGUF |
| Qwen3.5-2B-DocSearch BF16 | 16,005 BPW | 4,14 GiB | 177/200 (88,5%) | 0 | Apache-2.0 | BF16 |
| Qwen/Qwen3.5-2B base | no disponible | no disponible | no disponible | no disponible | Apache-2.0 (según repo hijo) | no disponible |

Comparado con las variantes GGUF del repositorio padre, este MLX 4-bit es la opción más rápida (74,7 tokens/s frente a 57,8 y 38,0) y con menor huella de memoria (0,816 frente a 1,415 y 2,008 GiB), pero cede entre 7 y 20 puntos en precisión y no elimina completamente los canarios de inyección de prompts. No hay comparativa directa con modelos de otros proveedores en la información disponible.

## Limitaciones y advertencias

- Precisión reducida: la cuantización uniforme de 4 bits rebaja la evaluación de 200 casos a 153/200 (76,5%), frente a 177/200 (88,5%) en BF16.
- Ecos de inyección de prompts: se detectó 1 canario (caso `pi_007`) que cita un campo no confiable de una factura en lugar de responder `NO_ANSWER`; no apto para producción sin validación adicional si la defensa estricta frente a inyección es un requisito crítico.
- Riesgo de alucinación: aunque la tasa de violaciones de cita es 0, la model card no detalla métricas de fidelidad factual más allá de los 200 casos congelados.
- Solo inglés: el campo `language` documenta únicamente `en`; no se recomienda su uso con otros idiomas.
- Longitud de contexto no disponible: no se puede planificar con precisión un despliegue que dependa de ventanas largas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; mantener el `NOTICE` y la atribución a `bennygil0` y a `Qwen/Qwen3.5-2B`.
- Plataforma restringida: dependencia de Apple Silicon y `mlx-lm`; para GPU NVIDIA/AMD usar las variantes GGUF del repo padre.
- Fecha de creación y actualización: 1 de enero de 2027; repositorio recién publicado (0 descargas, 0 likes) sin validación comunitaria aún.
- El recuento de parámetros no está verificado por el repositorio; no inferir VRAM a partir de él.

## Enlaces

- Repositorio principal: https://huggingface.co/bennygil0/Qwen3.5-2B-DocSearch-MLX-4bit
- Repositorio padre (BF16 + GGUF): https://huggingface.co/bennygil0/Qwen3.5-2B-DocSearch
- Dataset: https://huggingface.co/datasets/bennygil0/Qwen3.5-2B-DocSearch-Data
- Demo interactiva (Space): https://huggingface.co/spaces/bennygil0/Qwen3.5-2B-DocSearch-Demo
- Repositorio GitHub: https://github.com/Benny-Gil/qwen3.5-2b-docsearch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
