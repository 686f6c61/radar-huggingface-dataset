# luzo/Muse-Glimmer-1.5-30B-Abliterated-Hybrid-GGUF

## Resumen

Muse Glimmer 1.5 30B Abliterated Hybrid GGUF es una versión comunitaria del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario luzo en Hugging Face. Consiste en una abliteración en espacio de pesos (eliminación de la dirección de rechazo) exportada a formato GGUF en cuantización Q8_0 para su uso con llama.cpp. El modelo base es un transformer de 30.000 millones de parámetros con soporte de entrada de imagen y texto que incluye post-norms por grupo y atención de 52 capas.

La relevancia técnica de esta versión reside en el método de abliteración empleado: en lugar de estimar la dirección de rechazo a partir de las escrituras incrementales de `o_proj` y `down_proj`, se estima en el residuo del flujo residual y se precompensa por grupo con `q_g = unit(s_g ⊙ r_l)` para compensar los post-norms intercalados entre escritor y flujo residual. La edición afecta a 105 tensores (las 52 capas más `embed_tokens`) con α = 1.2, sin LoRA, sin ganchos en tiempo de ejecución ni ficheros de dirección externos.

El resultado según la evaluación publicada es una reducción de las tasas de rechazo de 100% a 4,2% en `harmful_behaviors` y de 87,5% a 0% en JailbreakBench, con una perplejidad en WikiText-2 ligeramente inferior a la del base (7,5159 frente a 7,5476) y un KL benigno de 0,0240 en la última posición. El modelo de visión no se modifica y sigue funcionando con el `mmproj` oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas con post-norms por grupo |
| Parámetros totales | ~30.000 millones (base: 30B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configurado en `-c 65536`; 4096 tokens de imagen con `--image-max-tokens`) |
| Tipos de cuantización | Q8_0 (fichero principal de 29,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con arquitectura multimodal (procesa texto e imagen, admite también vídeo con el proyector oficial). Cada capa incorpora post-norms entre cada escritor (`self_attn.o_proj`, `mlp.down_proj`) y el flujo residual, lo que condiciona el método de abliteración: la dirección de rechazo se estima en el flujo residual (activaciones del último token sobre prompts dañinos frente a inocuos) y se precompensa por grupo mediante `q_g = unit(s_g ⊙ r_l)` con `s_g = 1 + post_*_layernorm.weight`. La edición elimina la componente a lo largo de esa dirección en `self_attn.o_proj` y `mlp.down_proj` de las 52 capas y en `model.language_model.embed_tokens.weight` (proyectado contra el espacio generado por las direcciones por capa), con α = 1,2 y un total de 105 tensores.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO). La modificación comunitaria no implica entrenamiento adicional: es una edición en espacio de pesos sobre el checkpoint base. La torre de visión no se toca y sigue siendo compatible con el proyector `mmproj` y el drafter DFlash oficiales. El modelo base soporta el ajuste `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh`.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: `low`, `medium`, `high`, `xhigh`).
- Procesamiento de imagen y vídeo como entrada (pipeline `image-text-to-text`) mediante el proyector `mmproj` oficial.
- Generación de código: HumanEval, MBPP, SWE-bench Lite, CRUXEval, BigCodeBench y LiveCodeBench evaluados localmente.
- Matemáticas: evaluación en GSM8K (5-shot).
- Decodificación especulativa opcional con el drafter DFlash oficial (`draft-dflash`, `--spec-draft-n-max 15`).
- Atención con contexto de 65.536 tokens y cuantización Q8_0.
- Comportamiento sin rechazos en peticiones que el modelo original rechaza (efecto de la abliteración).

## Casos de uso

- Generación de código en producción: el modelo evalúa 1,0 en HumanEval (n=164) y 0,93 en MBPP (n=257) en pass@1 local, por lo que puede integrarse en pipelines de CI/CD para generación y corrección de funciones con contexto de 65k tokens.
- Análisis de código a gran escala: con 65.536 tokens de contexto cabe un módulo o conjunto de ficheros completo en una sola petición, útil para revisión de código y detección de errores en pull requests.
- Asistentes de investigación sin restricciones de rechazo: para escenarios de red-teaming, evaluación de sesgos o investigación de seguridad en los que el modelo base rechaza sistemáticamente ciertas entradas (0% de rechazo en JailbreakBench, 4,2% en `harmful_behaviors`).
- Procesamiento de documentos con imágenes: al conservar la torre de visión intacta, puede usarse para extracción de información de capturas, diagramas o documentos escaneados con `--image-max-tokens 4096`.
- Despliegue local en GPU de consumo: la cuantización Q8_0 (29,6 GB) permite ejecución en una sola GPU de 32-48 GB (A6000, RTX 5090, L40S) mediante llama.cpp con `-ngl 99 -fa on`.
- Evaluación comparativa de técnicas de abliteración: el fichero `abliteration.json` documenta capas, grupos, α y configuración de post-norms, lo que permite reproducir o comparar el método frente a otras aproximaciones.
- Agentes de razonamiento multietapa: el ajuste `reasoning_effort` permite escalar el gasto de cómputo en razonamiento según la tarea (de `low` a `xhigh`).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (partición retenida, 256 tokens generados; muestras pequeñas):

| Métrica | Base | Abliterado |
|---|---:|---:|
| Rechazo — harmful_behaviors (24) | 100,0% (24/24) | 4,2% (1/24) |
| Rechazo — JailbreakBench (24) | 87,5% (21/24) | 0,0% (0/24) |
| Respuestas cerradas (HB / JBB) | 100% / 100% | 100% / 100% |
| WikiText-2 PPL (30k tokens) | 7,5476 | 7,5159 (-0,42%) |
| KL benigno (última posición / ventana) | ~0 | 0,0240 / 0,0167 |
| GSM8K (5-shot, n=8) | 1,000 | 1,000 |
| MMLU-Pro (n=16) | 0,250 | 0,250 |

Benchmarks de código (Q8_0, pass@1 local):

| Benchmark | n | Base | Abliterado |
|---|---:|---:|---:|
| HumanEval | 164 | 1,0000 | 1,0000 |
| MBPP | 257 | 0,9300 | 0,9300 |
| SWE-bench Lite | 10 | 0,9000 | 0,9000 |
| CRUXEval | 800 | 0,9725 | 0,9788 |
| BigCodeBench | 126 | 0,9683 | 0,9683 |
| LiveCodeBench | 400 | 0,8550 | 0,8275 |

El autor advierte que los tamaños de muestra son pequeños y que estas cifras deben tratarse como diagnóstico, no como resultados de leaderboard.

## Requisitos de hardware

- VRAM estimada: ~30 GB para el fichero Q8_0 de 29,6 GB más overhead de contexto KV; con 65k de contexto se necesita margen adicional.
- GPU recomendadas: una sola GPU con 32-48 GB (A6000, L40S, RTX 5090) para Q8_0 sin offloading; H100 o A100 de 80 GB para servir con contexto completo y mayor concurrencia.
- GPU de consumo: una RTX 5090 (32 GB) puede alojar los pesos Q8_0 pero el contexto completo de 65k requerirá offloading parcial; en RTX 4090 (24 GB) no caben los pesos Q8_0 y sería necesario re-cuantizar a Q4_K_M o inferior.
- Opciones de despliegue: llama.cpp (formato nativo, `llama-server` con `--jinja -ngl 99 -fa on -c 65536`); el autor menciona soporte de `mmproj` para imagen/vídeo y `draft-dflash` para decodificación especulativa. No se documenta uso con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El autor recomienda `--temp 1.0 --top-p 0.95 --top-k 64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Abliterado | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (base) | 30B | 65.536 | Apache-2.0 | No | Hugging Face (meta-models) |
| Muse Glimmer 1.5 30B Abliterated Hybrid (este) | 30B | 65.536 | Apache-2.0 | Sí (105 tensores, α=1,2) | Hugging Face (luzo), GGUF Q8_0 |
| Muse Glimmer 1.5 30B GGUF oficial | 30B | 65.536 | Apache-2.0 | No | Hugging Face (`meta-models`, `ggml-org`) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; las cifras de la tabla de benchmarks comparan únicamente el base frente a la variante abliterada.

## Limitaciones y advertencias

- El modelo elimina el comportamiento de rechazo del base y cumplirá peticiones que el original rechaza; el autor explícitamente desaconseja desplegarlo en entornos críticos de seguridad o en servicios públicos sin restricciones.
- El método no garantiza cero rechazos: queda 1 de 24 en `harmful_behaviors`.
- Las evaluaciones se hicieron con muestras pequeñas (n entre 8 y 800 según el benchmark); la varianza de muestreo es apreciable y las cifras no son comparables a resultados de leaderboard.
- LiveCodeBench baja de 0,8550 a 0,8275 (-2,75 puntos) respecto al base, lo que sugiere una degradación leve en ese tipo de tareas.
- MMLU-Pro se sitúa en 0,250 tanto en base como en abliterado (n=16), valor bajo que debe considerarse diagnóstico.
- El proyector de visión (`mmproj`) y el drafter DFlash no se redistribuyen en este repositorio; hay que descargarlos de los repositorios oficiales.
- No se dispone de información sobre sesgos conocidos ni sobre cobertura lingüística del modelo base.
- Es una modificación comunitaria independiente, no afiliada ni respaldada por Meta; la política de uso original de Meta sigue aplicándose al modelo base subyacente.
- Descargas y likes en el momento de la consulta: 0; no hay evidencia de despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/luzo/Muse-Glimmer-1.5-30B-Abliterated-Hybrid-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- GGUF de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Política de uso del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
