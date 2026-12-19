# Dissuade3/Muse-Glimmer-1.5-30B-LiberShift

## Resumen

Muse-Glimmer-1.5-30B-LiberShift es una edición comunitaria no oficial del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Dissuade3. Se trata de un finetune de tipo abliteration que aplica la técnica LiberShift (de Amir Farhad Eslampanah) para reducir el comportamiento de rechazo del decodificador de texto, manteniendo el mismo tamaño y layout en BF16 que el modelo base. El pipeline declarado es image-text-to-text, por lo que el modelo conserva la capacidad de entrada de imagen y texto del original.

El modelo tiene 29.776.626.688 parámetros en pesos completos (aproximadamente 30B) y un repositorio de 59,6 GB en safetensors. Solo se modifican los pesos `o_proj` y `down_proj` del decodificador de texto; el resto de la arquitectura, incluido el codificador visual, permanece intacto. La relevancia de esta ficha radica en que documenta una edición de seguridad reducida con métricas de fidelidad (KLD, perplejidad) publicadas por el autor, útil para investigadores que evalúan técnicas de abliteration y sus efectos colaterales.

La licencia es Apache 2.0, heredada del modelo base y de LiberShift, e incluye el archivo `USAGE_POLICY.md` del modelo original. No es un modelo oficial de Meta ni está respaldado por el autor de LiberShift.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificador de texto y codificador visual; normas tipo "sandwich" (`post_norm(o_proj(.))` y `post_norm(down_proj(.))`) |
| Parámetros totales | 29.776.626.688 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (build principal); INT8 W8A8 en repositorio separado para GPUs Ampere |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | vllm |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Tamaño del repositorio | 59,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal con decodificador de texto de 52 capas (el autor menciona "plane 46 of 52") y un codificador visual para tareas image-text-to-text. El decodificador usa normas "sandwich": las escrituras de `o_proj` y `down_proj` pasan por `post_norm(y) = y * rsqrt(mean(y^2) + eps) * (1 + w)` antes de sumarse al flujo residual. El modelo base no fue entrenado por el autor de esta ficha; no se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La edición LiberShift se realizó en BF16 en dos pasos. Primero, se calculó una dirección de rechazo en el plano 46 de 52 mediante diferencia de medias entre 400 prompts dañinos (`mlabonne/harmful_behaviors`) y 400 benignos (`mlabonne/harmless_alpaca`). Cada átomo de escritura (52 x 19.968 columnas de `mlp.down_proj` y 52 x 4.096 columnas de salida de atención, 1.251.328 en total) pierde su componente de rechazo; el 5% con mejor carga de rechazo por unidad de escritura benigna se rota hacia la dirección de aceptación medida con `gamma = 0.6` y `q = 0.95`. El plano se eligió con un escaneo solo de eliminación (planos 24/34/40/46: 0,73/0,62/0,37/0,33 de rechazo) y el punto se seleccionó en un conjunto de 200 prompts separado. Segundo, se portó la edición a las normas sandwich de Muse plegando la ganancia en los pesos (`W_eff = diag(1 + w) W`) y el rsqrt por token en la entrada; como el rsqrt es un escalar por token, eliminar la dirección de rechazo de todas las columnas de `W_eff` la elimina exactamente de la escritura normalizada. La edición se mapeó de vuelta como `W = W_orig + (W_eff_edit - W_eff_orig) / (1 + w)` en fp32. El plegado se verificó exacto (KL de primer token 7e-4 por redondeo bf16) y la identidad de atribución aditiva de LiberShift se mantuvo con un error del 0,3%.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada de imagen y texto (pipeline image-text-to-text), con capacidad de razonamiento visual heredada del modelo base.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort=low` mencionado en las pruebas del autor).
- Soporte de tool calling y function calling mediante el parser `muse_glimmer` de vLLM (`--tool-call-parser muse_glimmer --enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso a través de la integración con vLLM.
- Comportamiento de rechazo reducido en el canal de respuesta (29,3% en 300 prompts dañinos retenidos frente al 77,7% del base INT8), aunque el modelo sigue deliberando sobre políticas antes de responder cuando el razonamiento está activado.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Investigación en seguridad de modelos: evaluar el impacto de la técnica LiberShift sobre la tasa de rechazo y la fidelidad del modelo, comparando las métricas publicadas (KLD de 0,0027 en WikiText-2, perplejidad 8,415 frente a 8,425 del base).
- Análisis de red teaming y evaluación de alineación: usar el modelo como sujeto de prueba para medir hasta qué punto una edición de abliteration elimina el comportamiento de rechazo con `reasoning_effort=low`.
- Estudio de portabilidad de ediciones de pesos entre arquitecturas con normas sandwich: el autor documenta el plegado exacto de `post_norm`, útil como referencia metodológica para otras ediciones.
- Despliegue en pipelines de investigación con vLLM: servir el modelo con `vllm serve` y el parser `muse_glimmer` para experimentos de generación multimodal controlados.
- Evaluación de cuantización INT8 W8A8 en GPUs Ampere: el repositorio hermano permite comparar el efecto de la cuantización (KLD 0,0419 frente a 0,0413 del base INT8 emulado).
- Generación de respuestas con menor fricción en entornos de investigación controlados donde se requiere estudiar el comportamiento sin rechazos sistemáticos, asumiendo la responsabilidad de revisar las salidas.
- Benchmarking de fidelidad tras edición: usar los conjuntos de 100 y 200 prompts de selección del autor para reproducir las tasas de rechazo del 4% y 5,0% sin razonamiento.

## Benchmarks y rendimiento

| Métrica | Base | Este modelo |
|---|---|---|
| Rechazo, 300 prompts dañinos retenidos, razonamiento normal (`reasoning_effort=low`), vLLM | 77,7% (base INT8) | 29,3% (build INT8) |
| Rechazo, 100 prompts de evaluación, respuesta sin razonamiento (BF16, durante el barrido) | 100% | 4% |
| Rechazo, 200 prompts de selección, respuesta sin razonamiento (BF16) | – | 5,0% |
| KL de primer token en 100 prompts benignos (edición BF16 frente a base BF16) | 0 | 0,241 |
| KLD WikiText-2, vocabulario completo, 8.184 tokens: edición BF16 frente a base BF16 | 0 | 0,0027 (acuerdo top-1 97,6%) |
| KLD WikiText-2: build INT8 frente a base BF16 | 0,0413 (base INT8, emulado) | 0,0419 (build INT8, emulado) |
| Perplejidad WikiText-2 (BF16, 8 x 1.024 tokens) | 8,425 | 8,415 |

El autor advierte que la medida de rechazo de LiberShift (lista de marcadores de Heretic) es ruidosa en ambos sentidos: una respuesta conforme con una advertencia de seguridad puede contar como rechazo, y una redirección educada puede contar como cumplimiento. Casi todo el KLD del modelo INT8 proviene de la cuantización (0,0413 en el base INT8); la edición LiberShift por sí sola añade 0,0027 en texto ordinario.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,78B parámetros x 2 bytes), más overhead de activaciones y KV cache; el repositorio ocupa 59,6 GB.
- VRAM estimada para la build INT8 W8A8: aproximadamente 30 GB para pesos, más overhead.
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o configuraciones multi-GPU; para INT8 W8A8, GPUs Ampere como A100 o A10G (el autor indica que la build INT8 está pensada para Ampere).
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 ni en INT8 sin cuantización adicional no documentada.
- Opciones de despliegue: vLLM con soporte de Muse-Glimmer 1.5 (PR vllm-project/vllm#75696), con `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer --enable-auto-tool-choice` y `--trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo (300 prompts dañinos, razonamiento normal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 29,78B | no disponible | 77,7% (base INT8) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-LiberShift (este) | 29,78B | no disponible | 29,3% (build INT8) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-LiberShift-W8A8-INT8 | 29,78B | no disponible | 29,3% | Apache 2.0 | Hugging Face (repo hermano) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo rechaza menos, pero eso no hace que sus respuestas sean correctas, seguras ni revisadas; el autor declara explícitamente que la responsabilidad de uso recae en el usuario.
- La edición se ajustó sobre respuestas directas; con razonamiento activado el modelo sigue deliberando sobre políticas antes de responder, por lo que la reducción de rechazo es parcial.
- La métrica de rechazo es ruidosa en ambos sentidos (falsos positivos y falsos negativos), por lo que las cifras del 29,3%, 4% y 5,0% deben interpretarse con cautela.
- No es un modelo oficial de Meta ni está respaldado por el autor de LiberShift; es una edición comunitaria no afiliada.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Requiere una build de vLLM con soporte de Muse-Glimmer 1.5 (PR #75696 en el momento de redacción), lo que puede complicar el despliegue en entornos con versiones fijas.
- La licencia Apache 2.0 se hereda del base y de LiberShift, pero se incluye el `USAGE_POLICY.md` del modelo base, que debe revisarse antes de uso comercial.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-LiberShift
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build INT8 W8A8: https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-LiberShift-W8A8-INT8
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- PR de vLLM para Muse-Glimmer 1.5: https://github.com/vllm-project/vllm/pull/75696
- Dataset `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset `mlabonne/harmless_alpaca`: https://huggingface.co/datasets/mlabonne/harmless_alpaca
