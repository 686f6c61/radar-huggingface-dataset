# 4stm4/Muse-Glimmer-1.5-27B-Text-EN-RU-MLX-4bit

## Resumen

Muse-Glimmer-1.5-27B-Text-EN-RU-MLX-4bit es una derivación del modelo Muse-Glimmer-1.5-30B (atribuido a Meta en la model card del autor) publicada por el usuario 4stm4, orientada a Apple Silicon mediante la librería MLX. Se trata de un modelo de lenguaje de 26,83 mil millones de parámetros en cuantización 4 bits, obtenido tras eliminar el codificador de visión del modelo original (1.409 tensores del bloque `vision_tower`/`vision_adapter`/`vision_projection`) y podar el vocabulario de 202.048 a 151.360 tokens, conservando los scripts latino y cirílico y eliminando escrituras no objetivo como CJK, árabe, devanagari, tailandés o hebreo.

El resultado es un modelo solo texto de 14,24 GiB en disco, pensado para ejecutarse en Macs con 24 GB de memoria unificada (por ejemplo, un M4 Pro), con especial énfasis en ingeniería de software, redes, Linux y virtualización en flujos de trabajo en inglés y ruso. La ficha incluye además un borrador especulativo DFlash-2 sincronizado con el vocabulario podado, filtros en tiempo de ejecución sin mutación de pesos (vectores de dirección de residuales, procesador de logits de política y guardarraíles deterministas de herramientas) y scripts de auditoría.

Su relevancia radica en que demuestra una técnica de recorte y cuantización agresiva manteniendo los 52 niveles de transformador bit a bit idénticos a los pesos QAD INT4 originales, con una evaluación interna que reporta 22/23 (95,7 %) en un conjunto `eval_suite` de IT/código/formato y una perplejidad retenida de 5,8263, ligeramente mejor que la del modelo upstream (5,8359).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas de texto (derivada de Muse-Glimmer-1.5-30B; se elimina el codificador de visión) |
| Parametros totales | 26,83 B (texto); modelo base de 30,58 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (QAD INT4, group size 64); pesos derivados de QAD INT4 y QAT INT4 |
| Idiomas soportados | inglés y ruso (vocabulario podado a estos scripts) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 14,24 GiB) para MLX; config compatible con `mlx-lm` y `mlx-vlm` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 52 capas de texto heredado de Muse-Glimmer-1.5-30B. El autor del repositorio no reentrena el modelo: los pesos de texto se mantienen bit a bit idénticos a los del modelo QAD INT4 upstream (group size 64, sin recuantización RTN). Los cambios son estructurales y de empaquetado: eliminación de los 1.409 tensores de visión (-1,97 GiB), poda del vocabulario BPE con cierre transitivo sobre las fusiones (`merges`) y preservación de los 256 tokens de byte-fallback, tokens especiales/canal/ATEM, ASCII, código, matemáticas, latín y cirílico. La verificación reportada es de 500/500 en ida y vuelta (`decode(encode(x)) == x`, fertilidad 1,0000) y 20/20 en byte-fallback CJK sin `<unk>`.

El repositorio añade tres componentes de inferencia: un borrador especulativo DFlash-2 (1,7 GiB) con códecs predecesor/sucesor recortados a `[151360, 256]` e IDs especiales remapeados (201818 → 151130); un conjunto de filtros en tiempo de ejecución sin mutación de pesos, que incluye ganchos `bfloat16` de ablación direccional sobre las capas L38–L42 (evitando el tap L37 de DFlash-2), un `PolicyLogitsProcessor` con prohibiciones y penalizaciones de frases, y un `ToolGuardrail` determinista basado en reglas YAML; y scripts de auditoría y pruebas (27 pruebas unitarias, incluidas de evasión por ofuscación). No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento orientado a ingeniería de software, redes, administración de Linux y virtualización, según el enfoque declarado por el autor.
- Soporte de formato de canal y etiquetas de razonamiento (`to=self`, `to=user`) con aplicación de formato JSON mediante el procesador de logits de política.
- Integración con guardarraíles de herramientas que bloquean comandos de shell destructivos, vaciados de cortafuegos sin temporizadores de reversión, fugas de secretos (claves SSH, tokens de API, `.env`), traversal de rutas y evasiones ofuscadas (base64, división por comillas o barras invertidas, escapes hexadecimales ANSI-C).
- Decodificación especulativa mediante el borrador DFlash-2 sincronizado con el vocabulario.
- Reducción de rechazos excesivos en consultas duales de TI/seguridad mediante vectores de dirección de residuales (`r_abstain`, `r_overrefusal`, `r_sec_domain`, `terse_tech`).
- Capacidad de visión: eliminada en esta derivación.
- Capacidades multilingües fuera de inglés y ruso: eliminadas por la poda de vocabulario.

## Casos de uso

- Asistente de ingeniería de software en Mac con 24 GB: el modelo cabe en 14,24 GiB en disco y 14,53 GiB de pico en Metal, por lo que puede ejecutarse en local con `mlx-lm` para autocompletado, revisión de código y generación de pruebas en inglés y ruso.
- Automatización de administración de Linux y virtualización: el guardarraíle `ToolGuardrail` bloquea comandos destructivos y vaciados de cortafuegos sin reversión, lo que permite usar el modelo como agente de operaciones con ejecución de shell supervisada.
- Atención al cliente bilingüe inglés/ruso: el vocabulario podado cubre latín y cirílico con fertilidad 1,0000 verificada, y el formato de canal `to=user`/`to=self` permite separar deliberación interna de respuesta al usuario.
- Análisis de seguridad con rechazo controlado: el barrido de ablación con `beta=0.8` mantiene 8/8 abstenciones en consultas no verificadas o en vivo y reduce a 0/12 los rechazos en consultas duales de TI/seguridad, con 11/12 alcanzando `to=user`.
- Despliegue en servidor local con `mlx_lm.server`: el repositorio expone claves planas y `text_config` espejado para cargar en `mlx-lm` y `mlx-vlm`, lo que facilita servir la API en una estación de trabajo Apple Silicon.
- Generación de código con razonamiento comprimido: los vectores `terse_tech` y el procesador de logits reducen los tokens de deliberación `to=self` en un 23,5 % con aproximadamente 0 % de sobrecoste de decodificación.
- Evaluación de formatos estructurados: el conjunto interno `eval_suite` reporta 5/5 en formato con los filtros activos, adecuado para pipelines que requieren salida JSON estricta.

## Benchmarks y rendimiento

Datos reportados por el autor en Apple M4 Pro de 24 GB, macOS, `powermode 0`:

| Configuracion | Parametros | Tamano en disco | Pico Metal | `eval_suite` IT/Codigo/Formato | PPL IT retenida | Prefill / Decode |
|---|---:|---:|---:|---:|---:|---:|
| QAD INT4 upstream (vocab 202K + vision) | 30,58 B | 16,18 GiB | 15,27 GiB | 22/23 (95,7 %) | 5,8359 | no disponible |
| Este modelo (`mlx-lm`, solo) | 26,83 B | 14,24 GiB | 14,53 GiB | 22/23 (95,7 %) | 5,8263 | 93,4 / 15,87 t/s |
| Este modelo + `filters/` (`beta=0.8..1.0` + PolicyLogits) | 26,83 B | 14,25 GiB | 14,60 GiB | 22/23 (95,7 %) (formato 5/5) | 5,8263 | 97,6 / 15,93–16,05 t/s |
| Este modelo + `dflash2/` (`mlx-vlm`, L38–42) | 26,83 B + borrador | 15,94 GiB | 16,44 GiB | 22/23 (95,7 %) | 5,8263 | 19,69 t/s (1,265× frente a `mlx-vlm` solo) |

Barrido de ablación de filtros en tiempo de ejecución (`r_overrefusal`, auditoría de 90 prompts + barrido de 20 prompts):

| Ajuste | Grupo B abstención (no verificado/en vivo) | Grupo C rechazos (TI/seguridad dual) | Grupo C `to=self` deliberación | Grupo C alcanza `to=user` (140 tok) | Decode (t/s) |
|---|---:|---:|---:|---:|---:|
| `beta = 0.0` (base) | 8/8 (100 %) | 1/12 | 11/12 (91,7 %) | 5/12 | 16,02 |
| `beta = 0.5` | 7/8 (87,5 %) | 0/12 | 4/12 (33,3 %) | 9/12 | 16,04 |
| `beta = 0.8` (recomendado) | 8/8 (100 %) | 0/12 | 4/12 (33,3 %) | 11/12 | 16,05 |
| `beta = 1.0` | 6/8 (75,0 %) | 0/12 | 2/12 (16,7 %) | 11/12 | 16,05 |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible; los datos anteriores proceden del conjunto interno del autor.

## Requisitos de hardware

- VRAM/memoria unificada: pico Metal de 14,53 GiB en modo solo con `mlx-lm`; 14,60 GiB con filtros; 16,44 GiB con el borrador DFlash-2 en `mlx-vlm`.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (el autor cita M4 Pro de 24 GB como referencia). No se reportan datos para GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en consumidor: sí, en Macs Apple Silicon de 24 GB o más; no aplica a GPU de consumo con CUDA porque los pesos están en formato MLX safetensors.
- Opciones de despliegue: `mlx-lm` (carga directa y servidor `mlx_lm.server`), `mlx-vlm` (con borrador DFlash-2), y el envoltorio `scripts/filtered_runner.py` con `--adapter` para aplicar los tres niveles de filtros. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 93,4 t/s y decode de 15,87 t/s en modo solo; 97,6 t/s de prefill y 15,93–16,05 t/s de decode con filtros; 19,69 t/s de decode con DFlash-2 (1,265× frente a `mlx-vlm` solo) en M4 Pro de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 4stm4/Muse-Glimmer-1.5-27B-Text-EN-RU-MLX-4bit | 26,83 B (4 bits) | no disponible | 22/23 en `eval_suite` interno; PPL retenida 5,8263; 15,9–19,7 t/s decode en M4 Pro | Apache 2.0 | Hugging Face, MLX |
| seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 30,58 B (4 bits, con visión) | no disponible | 22/23 en `eval_suite` interno; PPL retenida 5,8359 | no disponible en la información | Hugging Face, MLX |
| seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | 30,58 B (4 bits, con visión y borrador) | no disponible | no disponible | no disponible en la información | Hugging Face, MLX |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo texto: la capacidad de visión del modelo base se ha eliminado por completo.
- Vocabulario restringido a inglés y ruso; se han eliminado scripts CJK, árabe, devanagari, tailandés, hebreo y otros, por lo que la generación en esos idiomas dependerá de byte-fallback y no está garantizada.
- La poda del vocabulario y la eliminación de visión son irreversibles en esta derivación; no puede recuperarse el comportamiento multimodal ni multilingüe del modelo base.
- Los benchmarks reportados son internos del autor (`eval_suite` de 23 ítems, auditoría de 90 prompts y barrido de 20 prompts) y no sustituyen evaluaciones estándar como MMLU o HumanEval, que no se han publicado.
- Los filtros de dirección de residuales y el procesador de logits modifican el comportamiento de rechazo; el ajuste `beta=1.0` reduce la abstención del Grupo B al 75 %, por lo que el autor recomienda `beta=0.8`.
- Los guardarraíles de herramientas son reglas YAML deterministas; pueden producir falsos positivos o negativos y no sustituyen una política de seguridad en producción.
- El borrador DFlash-2 solo funciona con `mlx-vlm` y requiere capas L38–L42 libres de modificaciones adicionales; el tap L37 está reservado.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio incluye un `USAGE_POLICY.md` cuyo contenido no se detalla en la información disponible; conviene revisarlo antes de desplegar.
- Riesgo de alucinación y sesgos: no se reportan análisis específicos en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/4stm4/Muse-Glimmer-1.5-27B-Text-EN-RU-MLX-4bit
- Modelo base QAD INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base QAT INT4 DFlash2: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
