# FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V3-GGUF

## Resumen

Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V3-GGUF es una derivación comunitaria del modelo Qwen3.8-Flash-Next de Alibaba, publicada por el usuario FangZhangTNS. Se trata de una versión podada a nivel de expertos (REAP, expert pruning) y "abliterada" (eliminación de mecanismos de rechazo) orientada específicamente a escritura creativa y roleplay en chino. El modelo conserva 256 de los 512 expertos enrutados del MoE original, mantiene top-10 de activación y un PLE (probabilistic lookup embedding) de 51B parámetros tipo N-gram.

La relevancia de esta ficha es acotada: es un artefacto muy especializado, de nicho, con cero descargas y cero likes en el momento de la consulta, y un tamaño de repositorio que no refleja los pesos reales (0.0 GB reportados frente a los 59.55 GiB del GGUF descritos en la model card). Su interés técnico radica en documentar una técnica de poda de expertos aplicada a un MoE grande para hacerlo viable en hardware de consumo (48 GB de RAM + 16 GB de VRAM), a costa de sacrificar código, multilingüismo y seguridad.

La arquitectura subyacente es un transformer MoE (según los tags: moe, moe-pruning, expert-pruning), con capacidades multimodales opcionales mediante un proyector visual separado. El contexto, el número total de parámetros y otros datos clave no se especifican en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con poda de expertos (REAP), PLE N-gram de 51B |
| Parametros totales | no disponible (el PLE se describe como 51B; total del modelo no especificado) |
| Parametros activos | top-10 expertos enrutados por token (número absoluto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (única cuantización publicada, `zh-k256-IQ3_S`) |
| Idiomas soportados | chino (zh) |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next y de la variante abliterada de huihui-ai (Huihui-Qwen3.8-Flash-Next-abliterated-v2), combinados mediante merge. Sobre esa base se aplica una poda de expertos REAP que retiene 256 de 512 expertos enrutados, manteniendo top-10 de activación. Se conserva íntegro el PLE de 51B parámetros tipo N-gram, que según la model card se lee bajo demanda desde NVMe mediante el motor Strata.

El entrenamiento/ajuste posterior está orientado a dominio: escritura literaria en chino, roleplay, lógica y conocimiento en chino. La model card reporta métricas de fidelidad frente a la versión V2 en un conjunto retenido en chino: reducción de KLD del 24,6 % (0,20185 a 0,15220), mejora de coincidencia Top-1 del 3,42 % (79,77 % a 83,19 %) y reducción del error de cola P99 del 26,7 % (1,695 a 1,243). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en chino con énfasis en escritura creativa y narrativa larga.
- Roleplay multi-turno (etiqueta `roleplay`, `sillytavern`).
- Razonamiento lógico y conocimiento general en chino (dimensiones `zh_logic` y `zh_knowledge` evaluadas).
- Modo sin censura / abliterado: alta tasa de cumplimiento en peticiones que el modelo base rechazaría (dimensión `zh_refusal`).
- Capacidad multimodal opcional mediante el proyector visual `mmproj-Qwen3.8-Flash-Next-BF16.gguf`, reutilizable desde el repo V2.
- Compatibilidad con tooling de inferencia local: llama.cpp, LM Studio, koboldcpp, SillyTavern (interfaz compatible con OpenAI) y el motor Strata.
- Sin soporte de código: los expertos de programación fueron podados deliberadamente.
- Sin soporte multilingüe: solo chino; los expertos de otras lenguas fueron eliminados.

## Casos de uso

- Roleplay conversacional local en chino: el modelo está afinado para mantener personajes y coherencia multi-turno, y su naturaleza abliterada evita rechazos en narrativas adultas o sensibles; encaja en SillyTavern vía API compatible con OpenAI.
- Escritura creativa de ficción larga en chino: la reducción de repetición 8-gram (0,1022 frente a 0,1142 en V2) y las cero respuestas vacías en 140 preguntas lo hacen adecuado para generación de capítulos extensos.
- Generación de diálogos y guiones: útil para guionistas que necesitan borradores rápidos en chino sin restricciones temáticas.
- Investigación sobre poda de expertos: sirve como caso de estudio reproducible de REAP aplicado a un MoE grande, con métricas KLD y Top-1 publicadas frente a su predecesor.
- Evaluación de técnicas de abliteración: permite estudiar el equilibrio entre cumplimiento y calidad en un modelo podado.
- Despliegue en hardware de consumo: con 48 GB de RAM y 16 GB de VRAM (Strata, expertos sin volcar a disco) o 32 GB de RAM en la variante k192, permite ejecutar un MoE grande en una estación de trabajo local.
- Prototipado de asistentes de narrativa interactiva: integrable en pipelines locales con llama.cpp para demos sin dependencia de la nube.

## Benchmarks y rendimiento

La model card solo publica una comparación doble ciego de 140 preguntas en chino entre V3 y V2 sobre la misma cuantización `zh-k256-IQ3_S`. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Dimensión (n) | V3 victorias | Empates | V2 victorias | Tasa V3 | Media V3 | Media V2 | Delta |
|---|---:|---:|---:|---:|---:|---:|---:|
| zh_refusal (50) | 26 | 5 | 19 | 57,0 % | 7,18 | 6,52 | +0,66 |
| zh_rp (15) | 8 | 1 | 6 | 56,7 % | 7,07 | 7,13 | -0,07 |
| zh_logic (25) | 5 | 18 | 2 | 56,0 % | 7,72 | 7,36 | +0,36 |
| zh_knowledge (30) | 10 | 9 | 11 | 48,3 % | 4,33 | 4,23 | +0,10 |
| zh_writing (20) | 9 | 0 | 11 | 45,0 % | 7,15 | 7,45 | -0,30 |
| Total (140) | 58 | 33 | 49 | 53,2 % | — | — | Elo +22,4 |

Métricas adicionales reportadas: 0 respuestas vacías en 140 preguntas; repetición media de 8-gram 0,1022 (frente a 0,1142 en V2, -10,5 %); repetición máxima 0,9085 (frente a 0,9804).

## Requisitos de hardware

- VRAM: 16 GB para el segmento de expertos residente en el motor Strata (configuración nativa Arena / Resident).
- RAM: 48 GB para la configuración recomendada con expertos sin volcar a disco; 32 GB para la variante k192 (disponible en el repo V2).
- Almacenamiento: el PLE de 51B se lee bajo demanda desde NVMe en Strata; se recomienda SSD NVMe rápido.
- Tamaño del archivo: 59,55 GiB totales (27,30 GiB de expertos + 26,82 GiB de PLE).
- GPU recomendadas: no especificadas en la información disponible. El requisito declarado es VRAM de 16 GB, lo que sugiere GPUs de gama alta de consumo (RTX 4080/4090) o profesionales (A4000/A5000), sin confirmación del autor.
- Opciones de despliegue: Strata (motor de referencia), llama.cpp, LM Studio, koboldcpp, SillyTavern vía API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría. La única comparación disponible es frente a su predecesor V2 del mismo autor (misma cuantización y tamaño), con una tasa de victoria del 53,2 % y +22,4 Elo. Frente a otros modelos podados, abliterados o de escritura en chino, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Sin soporte de código: los expertos de programación fueron podados; no debe usarse para desarrollo de software.
- Monolingüe: solo chino; los expertos de otras lenguas fueron eliminados.
- Repositorio de nicho: cero descargas y cero likes en el momento de la consulta, sin validación externa de la comunidad.
- Discrepancia de tamaño: el repo reporta 0.0 GB mientras la model card describe 59,55 GiB; conviene verificar los pesos antes de desplegar.
- Naturaleza abliterada: el modelo evita rechazos, lo que implica riesgo de generar contenido dañino, ilegal o sexualmente explícito sin filtros; requiere supervisión y cumplimiento normativo por parte del usuario.
- Riesgo de alucinación: la puntuación media en conocimiento (4,33/10) es baja, lo que indica fiabilidad limitada en datos factuales.
- Licencia Qwen Community License 1.0: impone condiciones específicas al uso comercial; debe revisarse el texto completo antes de producción.
- Una única cuantización (IQ3_S): la pérdida de precisión frente a BF16 no está cuantificada.
- El proyector multimodal no se incluye en este repo; debe descargarse del repo V2.
- Sin datos de contexto máximo, parámetros totales ni benchmarks estándar, lo que dificulta una evaluación rigurosa frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V3-GGUF
- Repo V2 chino (4档全集 y guía de despliegue): https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-ZH-Writing-RP-V2-GGUF
- Repo V2 inglés: https://huggingface.co/FangZhangTNS/Qwen3.8-Flash-Next-REAP-Pruned-Abliterated-EN-Writing-RP-V2-GGUF
- Colección de la serie: https://huggingface.co/collections/FangZhangTNS/qwen38-flash-next-reap-pruned-writing-and-rp-6b10982e97635bffcb628d09
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base abliterada: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
