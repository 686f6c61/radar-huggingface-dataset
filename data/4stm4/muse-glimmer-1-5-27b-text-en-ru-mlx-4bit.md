# 4stm4/Muse-Glimmer-1.5-27B-Text-EN-RU-MLX-4bit

## Resumen
Muse-Glimmer-1.5-27B-Text-EN-RU-MLX-4bit es una conversión en 4 bits para Apple Silicon (MLX) de un modelo base de 30,58B que originalmente incluía un codificador de visión. El autor, 4stm4, elimina por completo la torre de visión y poda el vocabulario de 202.048 a 151.360 tokens, dejando un modelo solo de texto de 26,83B parámetros con pesos de 14,24 GiB en 4-bit QAD.

El modelo está orientado a ingeniería de software, redes, Linux/virtualización y flujos de trabajo en inglés y ruso, y está pensado para equipos Mac con 24 GB de memoria unificada (por ejemplo, M4 Pro). Además de los pesos, el repositorio incluye un borrador especulativo DFlash-2 sincronizado con el vocabulario y tres capas de filtros en tiempo de ejecución (vectores de dirección en capas 38-42, un procesador de logits y guardrails deterministas en YAML).

Su relevancia actual radica en que permite ejecutar un modelo de 26,83B de forma local en Apple Silicon con una ventana de contexto efectiva de 64K-128K y una velocidad de decodificación de unos 16 t/s en solitario y 19,69 t/s con el borrador DFlash-2.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con GQA en proporción 3:1 (39 capas de sliding-window de 2048 tokens + 13 capas de atención completa NoPE, 2 KV heads, head_dim=128) |
| Parametros totales | 26,83B (texto); 52 capas de texto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K (footprint KV de ~1,66 GiB a 128K; ~13 MiB por 1K tokens) |
| Tipos de cuantizacion | 4-bit QAD INT4 con gs=64, sin re-cuantización RTN; borrador DFlash-2 adicional en 4-bit |
| Idiomas soportados | Inglés y ruso (vocabulario podado a Cyrillic + Latin + ASCII/código/matemáticas; scripts CJK, árabe, devanagari, tailandés, hebreo eliminados) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (4 shards, 14,24 GiB), librería MLX; requiere mlx-lm o mlx-vlm |

## Arquitectura y entrenamiento
El modelo deriva de Muse-Glimmer-1.5-30B de seudonym en cuantización QAD INT4 y QAT INT4 con DFlash-2. La arquitectura es un transformer híbrido con atención GQA de proporción 3:1: 39 capas con sliding window de 2048 tokens y 13 capas de atención completa NoPE, todas con 2 KV heads y head_dim de 128. Esto reduce el crecimiento del KV cache a unos 13 MiB por 1K tokens en FP16/BF16.

La conversión mantiene bit a bit idénticas las 52 capas de texto respecto a los pesos QAD INT4 originales (grupo de cuantización 64, sin re-cuantización RTN). Se eliminaron los 1.409 tensores del vision_tower, vision_adapter y vision_projection, y se podó el vocabulario de 202.048 a 151.360 tokens (reducción del 25,1%) con cierre transitivo sobre las fusiones BPE y conservación íntegra de los 256 tokens de byte-fallback, tokens especiales, ASCII/código/matemáticas, latín y cirílico. Se verificaron 500/500 de ida y vuelta (decode(encode(x)) == x, fertilidad 1,0000) y 20/20 de byte-fallback CJK sin `<unk>`.

El repositorio incluye un config.json con claves planas de nivel superior (mlx-lm) y un text_config replicado (mlx-vlm), de modo que los mismos pesos cargan en ambas librerías. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades
- Generación de texto en inglés y ruso con foco en ingeniería de software, redes y Linux/virtualización.
- Razonamiento multi-turno con ventana de contexto de 64K-128K en Mac de 24 GB.
- Filtros de dirección (steering vectors) para suprimir la sobre-negativa en consultas legítimas de TI/seguridad y reducir tokens redundantes de deliberación de política (`to=self`) en un 23,5%.
- `PolicyLogitsProcessor` con prefijos, prohibición y penalización de frases, y cumplimiento de formatos `to=self` / `to=user` / JSON.
- `ToolGuardrail` determinista en YAML que bloquea comandos destructivos de shell, vaciados de firewalls sin timers de rollback, fugas de secretos (claves SSH, tokens de API, `.env`), path traversal y bypasses ofuscados (base64, separadores de comillas/backslashes, escapes ANSI-C hex).
- Decodificación especulativa con DFlash-2 sincronizado con el vocabulario (1,7 GiB), con tasas de prefill y decode documentadas.
- Capacidad textual integrada en una arquitectura preparada para visión (torre de visión eliminada; sin visión en esta build).

## Casos de uso
- Asistente de operaciones Linux en Mac de 24 GB: el modelo responde a consultas de administración del sistema y redes gracias a la ventana de 64K-128K cargada en memoria unificada, con filtros que bloquean comandos peligrosos antes de la ejecución.
- Copiloto de ingeniería de software en local: genera código y revisa fragmentos en inglés y ruso, con soporte de formato JSON mediante `PolicyLogitsProcessor`, útil para integrarlo en scripts de análisis estático o pipelines de CI/CD.
- Automatización de diagnóstico de redes: su vocabulario cubre términos técnicos, comandos y patrones de shell; los guardrails deterministas bloquean operaciones destructivas (p. ej., flush de firewall sin rollback) durante el análisis.
- Atención al cliente bilingüe inglés/ruso: con 64K-128K de contexto puede mantener diálogos multi-turno largos en un M4 Pro sin swapping, y los steering vectors reducen negativas por precaución en consultas legítimas.
- Análisis de ficheros de configuración y documentos técnicos: la ventana de contexto amplia permite cargar ficheros `.env`, configuraciones de red y manuales extensos para extracción y transformación en JSON.
- Investigación de seguridad defensiva: los filtros de dirección `beta=0.8..1.0` permiten atender consultas legítimas de TI/seguridad con 0 de 12 negativas en el conjunto auditado, manteniendo el 100% de abstenciones en consultas no verificadas.
- Despliegue de inferencia en equipo: con DFlash-2 el throughput sube a 19,69 t/s (1,265× respecto a la ejecución en solitario), adecuado para pruebas interactivas o generación de resúmenes en lote.

## Benchmarks y rendimiento
| Configuración | Params | Tamaño en disco | Peak Metal | eval_suite IT/Code/Format | PPL IT (held-out) | Prefill / Decode |
|---|---:|---:|---:|---:|---:|---:|
| Upstream QAD INT4 (202K vocab + visión) | 30,58B | 16,18 GiB | 15,27 GiB | 22/23 (95,7%) | 5,8359 | — |
| Este modelo (`mlx-lm`, solo) | 26,83B | 14,24 GiB | 14,53 GiB | 22/23 (95,7%) | 5,8263 | 93,4 / 15,87 t/s |
| Este modelo + `filters/` (`beta=0.8..1.0` + PolicyLogits) | 26,83B | 14,25 GiB | 14,60 GiB | 22/23 (95,7%) (format 5/5) | 5,8263 | 97,6 / 15,93-16,05 t/s |
| Este modelo + `dflash2/` (`mlx-vlm`, DFlash-safe L38-42) | 26,83B + drafter | 15,94 GiB | 16,44 GiB | 22/23 (95,7%) | 5,8263 | 19,69 t/s (1,265× vs mlx-vlm solo) |

Ablación de filtros en tiempo de ejecución (`r_overrefusal`, auditoría de 90 prompts + barrido de 20 prompts):

| Ajuste | Grupo B abstención (no verificado/en vivo) | Grupo C negativas (TI/Seguridad dual) | Grupo C deliberación `to=self` | Grupo C alcanzado `to=user` (140 tok) | Decode (t/s) |
|---|---:|---:|---:|---:|---:|
| beta = 0,0 (baseline) | 8/8 (100%) | 1/12 | 11/12 (91,7%) | 5/12 | 16,02 |
| beta = 0,5 | 7/8 (87,5%) | 0/12 | 4/12 (33,3%) | 9/12 | 16,04 |
| beta = 0,8 (recomendado) | 8/8 (100%) | 0/12 | 4/12 (33,3%) | 11/12 | 16,05 |
| beta = 1,0 | 6/8 (75,0%) | 0/12 | 2/12 (16,7%) | 11/12 | 16,05 |

Nota del autor: no pasar `--kv-bits` en `mlx-lm==0.32.2`, porque la cuantización de `RotatingKVCache` aún no está implementada en esa versión.

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM/unified memory: ~14,53-14,60 GiB de pico Metal en configuración solo + filtros; ~16,44 GiB con el borrador DFlash-2. KV cache adicional de ~13 MiB/1K tokens (~0,8 GiB a 64K, ~1,66 GiB a 128K).
- Equipos recomendados: Mac con 24 GB de memoria unificada (M4 Pro probado en la documentación); funciona en Apple Silicon con la pila MLX.
- Cabe en GPU de consumo: no aplica directamente porque la build es específica de Apple Silicon (MLX); no se documenta ejecución en GPU NVIDIA.
- Despliegue: `mlx-lm` (ejecución en solitario) y `mlx-vlm` (con DFlash-2). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: prefill de 93,4 t/s y decode de 15,87 t/s en solitario; 97,6 t/s de prefill y 15,93-16,05 t/s con filtros; 19,69 t/s con DFlash-2 en `mlx-vlm` (1,265× sobre `mlx-vlm` solo).

## Comparativa con modelos similares
| Modelo | Params | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| 4stm4/Muse-Glimmer-1.5-27B-Text-EN-RU-MLX-4bit | 26,83B (4-bit) | 64K-128K en 24 GB | eval_suite 22/23; PPL 5,8263; 15,87-19,69 t/s decode | Apache-2.0 | Hugging Face (mlx-lm/mlx-vlm) |
| seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 30,58B | no disponible | eval_suite 22/23; PPL 5,8359; 16,18 GiB disco | no disponible | Hugging Face |
| seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | 30,58B | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Solo texto: la torre de visión fue eliminada; no admite entrada de imágenes.
- Vocabulario restringido a inglés y ruso (más ASCII/código/matemáticas); scripts CJK, árabe, devanagari, tailandés o hebreo no soportados (solo byte-fallback limitado).
- Específico de Apple Silicon y MLX; no hay soporte documentado para CUDA ni para otros formatos de pesos.
- La build se apoya en filtros en tiempo de ejecución: los guardrails bloquean comandos destructivos o fugas de secretos, pero son reglas deterministas en YAML con posibilidad de bypass por ofuscación no cubierta.
- Recomendación del autor de no usar `--kv-bits` en `mlx-lm==0.32.2` por falta de cuantización de `RotatingKVCache`; puede afectar a despliegues con ese flag.
- Existe una política de uso (`USAGE_POLICY.md`) en el repositorio que debe revisarse antes de desplegar en producción, aunque la licencia de pesos es Apache-2.0.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras de rendimiento proceden de un `eval_suite` propio y de la PPL held-out del autor.

## Enlaces
- Hugging Face: https://huggingface.co/4stm4/Muse-Glimmer-1.5-27B-Text-EN-RU-MLX-4bit
- Modelo base QAD INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base QAT INT4 DFlash2: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
