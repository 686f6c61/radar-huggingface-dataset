# BeichenSi/periodic-weak-spots-wsp

## Resumen

`BeichenSi/periodic-weak-spots-wsp` no es un modelo generativo al uso, sino un repositorio de parches estáticos de pesos en formato `.safetensors` que se aplican sobre el checkpoint `ResCSA C0 (1.75B tokens, seed 42)` publicado por `wsedoc/phase-sensitive-kv`. Lo desarrolla Xuyao Zhang (Gaoping No. 4 Middle School) como artefacto asociado a un preprint de 2026 sobre compresión de caché KV por chunks. El objetivo es mitigar los "puntos débiles periódicos de recuperación" (sensibilidad de fase) descritos por Zhu et al. en arXiv:2609.36322, un fenómeno por el que la precisión de recuperación de un modelo con compresión KV chunked depende de la fase en la que cae el token relevante.

El modelo base sobre el que operan los parches es una arquitectura transformer tipo Qwen3-0.6B (tokenizador incluido) preentrenada desde cero con 552.468.928 parámetros únicos y una ventana de compresión `W=8, S=8, T=16`. Los parches son ediciones de pesos de gradiente cero ("zero-gradient weight editing") que tocan entre 4 y 9 tensores de `self_attn` por parche, con tamaños de 8,50 a 24,75 MiB por fichero. No se redistribuye ningún checkpoint completo ni ficheros `.pt`.

La relevancia es fundamentalmente metodológica: demuestra que una intervención quirúrgica sobre un puñado de tensores puede elevar la precisión de recuperación en el peor caso entre +6,07 y +20,00 puntos porcentuales en cinco suites de listas retenidas, con 0/45 alertas downstream. Es material para investigadores en interpretabilidad mecanicista y compresión de caché KV, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, preentrenado desde cero) con compresión KV chunked ResCSA; `W=8, S=8, T=16` |
| Parametros totales | 552.468.928 únicos (708.051.392 en `state_dict` por embeddings atados); 7.799.232 parámetros de compresión sobre la referencia `FullAttn` de 544,67M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los parches se distribuyen en `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.safetensors` (parches); checkpoint base en `.pt` (pickle) alojado en `wsedoc/phase-sensitive-kv` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con la arquitectura y el tokenizador de Qwen3-0.6B, pero con pesos preentrenados desde cero (no se usan los pesos oficiales de Alibaba). Incorpora un mecanismo de compresión de caché KV por chunks denominado ResCSA, con hiperparámetros `W=8, S=8, T=16`, que añade 7.799.232 parámetros de compresión respecto a una referencia `FullAttn` equivalente. El checkpoint `c0-1p75b/seed-42.pt` corresponde a un presupuesto de preentrenamiento de 1.749.942.272 tokens (etiqueta "1.75B", que designa tokens, no parámetros).

Los parches de este repositorio se generan mediante edición de pesos con gradiente cero: se identifican tensores de `self_attn` cuya modificación corrige la sensibilidad de fase, y se sustituyen sus valores en `bfloat16` sin hooks de forward ni backward. Los cuatro parches publicados son: el primario de 9 tensores (solo covarianzas de FineWeb-Edu), una variante con protocolo de fase 3 congelada (26/26 en `holdout_v3`), un caso de fallo general de `PhaseWSP v1.1.1 (C13)` de 4 tensores (5/10 compuertas), y un control de SFT por gradiente con corpus emparejado (9 tensores, CE sobre `fw_cal`). Todos dejan intactos los 56/56 tensores QK-RMSNorm (`max_abs_diff == 0.0`) y reproducen el `patched_state_dict_sha256` exacto del paper en CPU.

## Capacidades

- Recuperación de información en contexto largo bajo compresión KV chunked, con mejora específica en las fases débiles.
- Recuperación de repeticiones en texto natural: +1,51 pp global, +4,20 pp en la fase límite 7, +1,78 pp frente a SFT con corpus emparejado.
- Aplicación determinista y verificable bit a bit mediante SHA-256 del `state_dict` parcheado.
- Edición estática de pesos sin hooks de runtime ni dependencia de la librería `rescsa` para el cargador de ejemplo.
- No se documentan capacidades de generación de código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar el parche primario de 9 tensores sobre el checkpoint base para estudiar qué circuitos de atención corrigen la sensibilidad de fase, comparando activaciones antes y después con el mismo seed.
- Reproducción de resultados del preprint: usar `apply_patch_example.py` con `--check-base-sha256 --verify-only` para validar que el `state_dict` parcheado coincide bit a bit con el hash publicado antes de lanzar experimentos.
- Evaluación de compresión KV: medir la precisión de recuperación por fase en las cinco suites de listas retenidas y comprobar la mejora de +6,07 a +20,00 pp en el peor caso.
- Ablación controlada: comparar el parche de gradiente cero con el control de SFT de 9 tensores (`sft_same9_fwcal_ce_9tensor.safetensors`) para aislar el efecto de la edición estática frente al ajuste supervisado.
- Análisis de fallos: emplear el parche `c0_c13_4tensor.safetensors` (5/10 compuertas) como caso negativo para estudiar cuándo la edición de pesos no generaliza.
- Auditoría de robustez downstream: replicar el protocolo de 45 alertas para verificar que la mejora en recuperación no degrada otras tareas del modelo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precisión de recuperación en peor fase (5 suites de listas retenidas) | +6,07 a +20,00 pp |
| Recuerdo de repeticiones en texto natural | +1,51 pp |
| Recuerdo en fase límite 7 | +4,20 pp |
| Frente a SFT con corpus emparejado | +1,78 pp |
| Alertas downstream | 0/45 |
| Compuertas `holdout_v3` (variante con protocolo) | 26/26 |
| Compuertas `PhaseWSP v1.1.1 (C13)` (caso de fallo) | 5/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo base ronda los 552M parámetros, por lo que en `bfloat16` cabría en torno a 1,1 GB de pesos, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con 4 GB o más debería alojar el modelo, pero no hay confirmación del autor.
- Cabe en GPU consumer: probablemente sí por tamaño, aunque no se aporta verificación.
- Opciones de despliegue: el cargador de ejemplo `apply_patch_example.py` funciona en CPU sin instalar `rescsa`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BeichenSi/periodic-weak-spots-wsp` (parches) | 552,47M (base) | no disponible | Edición estática de pesos sobre compresión KV chunked | MIT | Parches `.safetensors` en HF; base en `wsedoc/phase-sensitive-kv` |
| `wsedoc/phase-sensitive-kv` (base) | 552,47M | no disponible | Transformer Qwen3-0.6B con ResCSA | no disponible | Checkpoint `.pt` en HF |
| Qwen3-0.6B (oficial) | ~0,6B | 32K (referencia pública) | Transformer estándar | Apache 2.0 (referencia pública) | Pesos oficiales en HF |

No se dispone de datos de rendimiento comparables entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La transferencia a DeepSeek-V4 no se ha probado; los resultados solo cubren el checkpoint `ResCSA C0 (1.75B tokens, seed 42)`.
- Los parches son específicos del checkpoint: no se garantiza su validez sobre otros seeds ni presupuestos de tokens.
- El checkpoint base se distribuye como `.pt` con pickle; hay que verificar el SHA-256 antes de deserializar para evitar ejecución de código arbitrario.
- El parche `c0_c13_4tensor.safetensors` es un caso de fallo (5/10 compuertas) y no debe usarse como corrección general.
- No hay información sobre sesgos, alucinación, cobertura idiomática ni contexto máximo.
- No se documenta comportamiento en producción ni latencia; el artefacto es de investigación.
- La licencia MIT aplica a los parches; la del checkpoint base debe consultarse en su repositorio de origen.

## Enlaces

- Hugging Face (parches): https://huggingface.co/BeichenSi/periodic-weak-spots-wsp
- Checkpoint base: https://huggingface.co/wsedoc/phase-sensitive-kv
- Preprint PDF (Zenodo): https://doi.org/10.5281/zenodo.24652968
- Repositorio de código (GitHub): https://github.com/xuyao-zhang/periodic-weak-spots-wsp
- Página del proyecto: https://xuyao-zhang.github.io/periodic-weak-spots-wsp/
- Paper de referencia (Zhu et al.): https://arxiv.org/abs/2609.36322
- ORCID del autor: https://orcid.org/0009-0005-9421-6199
