# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Complete

## Resumen

Temple-Medium-Muse-Glimmer-1.5-30B-Complete es la variante BF16 completa (v4, "alpha=0.40 Verified Soup") de la familia Muse-Glimmer-1.5-30B, publicada por LeonidasTGBU bajo el paraguas de los proyectos Temple Models, Runa OS y SuperTern. El modelo parte de un checkpoint base personalizado (v3) y se refina mediante un LoRA de tipo SFT ("Riemann-8K-SFT") fusionado en FP32 con anclaje KL (KL_BETA=0.50) y un escalado de soup de alpha=0.40 sobre los 566 tensores. El pipeline declarado en el Hub es image-text-to-text, lo que indica soporte multimodal de texto e imagen.

La relevancia de esta versión radica en las métricas declaradas por el autor: frente a v3 obtiene +5.06 puntos porcentuales en GPQA-Diamond (45.45% a 50.51%), mantiene paridad en HumanEval (89.63%) y mejora ligeramente IFEval, con una macro media de 5 benchmarks de 64.76% (+0.48 pp). Además, corrige una regresión del módulo Engram v2 desplazando la puerta `HotSwapEngramGate` a `layer_idx=2` antes del bucle, y publica artefactos de serving e inferencia especulativa (`kv_qat_fhead_sidecar.safetensors`, `dflash_drafter.pt` y `v4_engram_l2_gate.safetensors`).

El modelo tiene 29.776.626.688 parámetros (aproximadamente 30B), un tamaño de repositorio de 298.3 GB (incluyendo cuantizaciones NVFP4 de 23.38 GB y SuperTern-v3.5 de 15.91 GB) y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modulo Engram v2 (puerta HotSwapEngramGate en layer_idx=2) y soporte WS-Loop-K3; detalles completos no disponibles |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 completo (59.55 GB), NVFP4/NVFP4A16 (23.38 GB, cos=0.9955), SuperTern-v3.5 vq4d_256 (15.91 GB, cos=0.9474) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 298.3 GB); sidecars safetensors y `dflash_drafter.pt` |

## Arquitectura y entrenamiento

La model card describe una familia "Muse-Glimmer-1.5-30B" con innovaciones propietarias: un modulo llamado Engram v2 que actua como memoria/cartucho externo ("cartridge") con una puerta `HotSwapEngramGate`, soporte para `WS-Loop-K3` (esquema de bucle, probablemente recurrent), y un pipeline `image-text-to-text` que sugiere capacidad multimodal. El briefing técnico detalla que en v4 se movio la puerta Engram a la capa 2 antes del bucle para eliminar la regresion observada en v3 en `layer_idx=26`, logrando NLL estrictamente positivo (1.38574 frente a 1.38628 off y 1.38649 shuffled sobre 1.211 activaciones de cartucho).

El entrenamiento de v4 consiste en un LoRA SFT ("Riemann-8K-SFT") con mascara assistant-only y anclaje KL (`KL_BETA=0.50`), fusionado en FP32 con escala de soup `alpha=0.40` sobre los 566 tensores del modelo v3. La validacion se hizo con `lm_eval` en vLLM con tensor parallelism 2 sobre dos RTX 3090. El NLL held-out pasa de 1.14773 a 1.06532 (true_test_kl=0.22194). Tambien se reentreno un drafter para decodificacion especulativa (`dflash_drafter.pt`), reduciendo el MSE de 3.8176 a 3.2016. No se proporcionan datos sobre el dataset de preentrenamiento original, composicion del corpus ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento de dominio cientifico (GPQA-Diamond 50.51%).
- Generacion de codigo (HumanEval pass@1 89.63%) y matemticas (GSM8K strict-match 92.27%).
- Seguimiento de instrucciones (IFEval), aunque con cifras moderadas (27.73% estricto).
- Procesamiento multimodal texto-imagen segun el pipeline declarado (`image-text-to-text`).
- Modo de razonamiento con etiquetas think, verificado como estable en v4 (3/3 con etiquetas think correctas, 0/3 degenerados).
- Decodificacion especulativa nativa mediante `dflash_drafter.pt` (hidden MSE 3.2016).
- Mecanismo Engram v2 activo con ganancia de NLL verificada sobre 1.211 hits.
- Tool calling / function calling y soporte de agentes multistep: no disponibles documentados.

## Casos de uso

- Evaluacion de razonamiento cientifico en investigacion: con GPQA-Diamond al 50.51% en cuantizacion NVFP4, es adecuado como modelo abierto para experimentacion en dominios STEM donde se requiere reproducibilidad en hardware consumer (dos RTX 3090).
- Generacion asistida de codigo en entornos de desarrollo: con HumanEval al 89.63% y NB16 a baja latencia en una sola RTX 3090 (variante SuperTern-v3.5), puede integrarse en plugins de IDE o pre-commit para sugerencias y refactorizaciones locales sin depender de APIs externas.
- Despliegue self-hosted en un solo GPU de 24 GB: la variante SuperTern-v3.5 (15.91 GB, cos 0.9474) permite servir el modelo completo en una RTX 3090, util para entornos on-premise con requisitos de privacidad.
- Prototipado multimodal: el pipeline image-text-to-text lo habilita para tareas de descripcion de imagenes o QA visual en proyectos de investigacion, siempre que se valide su calidad real al no publicarse benchmarks multimodales.
- Servicio con decodificacion especulativa: combinando NVFP4 y `dflash_drafter.pt` en configuracion vLLM tp=2 se reducen latencias de generacion en aplicaciones interactivas de chat o copilotos.
- Fine-tuning sobre tarea especifica: al estar publicados los LoRA receipt y pesos BF16 completos, se puede partir de v4 para SFT adicional anclado con KL siguiendo la misma receta (alpha=0.40, KL_BETA=0.50).
- Evaluaciones comparativas de tecnicas de cuantizacion: las tres variantes publicadas (BF16, NVFP4, SuperTern-v3.5) permiten estudiar el compromiso precision-eficiencia con cosenos reportados (0.9955 y 0.9474).

## Benchmarks y rendimiento

Resultados declarados por el autor (`lm_eval`, `vllm tp=2`, dos RTX 3090). La columna "Antes" corresponde a v3 NVFP4; "Despues" a v4 alpha=0.40 Soup NVFP4.

| Benchmark | Antes (v3) | Despues (v4) | Delta |
|---|---:|---:|---:|
| GPQA-Diamond (zeroshot) | 45.45% | 50.51% | +5.06 pp |
| HumanEval (instruct, pass@1) | 89.63% | 89.63% | 0.00 pp |
| IFEval (prompt-level strict) | 27.36% | 27.73% | +0.37 pp |
| IFEval (inst-level loose) | 45.20% | 45.80% | +0.60 pp |
| GSM8K (strict-match) | 93.18% | 92.27% | -0.91 pp |
| ARC-Challenge | 65.78% | 63.65% | -2.13 pp |
| Media macro 5 benchmarks | 64.28% | 64.76% | +0.48 pp |

Metricas adicionales de palancas de entrenamiento:

| Metrica | v3 | v4 |
|---|---:|---:|
| NLL held-out Riemann-8K-SFT | 1.14773 | 1.06532 |
| Engram v2 on vs off NLL | +0.21912 (regresion L26) | -0.00054 (L2) |
| dflash_drafter hidden MSE | 3.8176 | 3.2016 |
| NVFP4A16 weight cosine | no disponible | 0.9955 |
| SuperTern-v3.5 cosine | no disponible | 0.9474 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, MT-Bench ni pruebas multimodales (MMMU, DocVQA).

## Requisitos de hardware

- BF16 completo: 59.55 GB, requiere al menos 64 GB de memoria de GPU agregada; recomendado 2xA100 80 GB, 2xH100 o 4xRTX 3090/4090 en tp.
- NVFP4: 23.38 GB; cabe en 1x RTX 3090 (24 GB) o 1x RTX 4090 (24 GB) con margen estrecho para KV cache; requiere soporte de NVFP4 (Blackwell idealmente, o kernels especificos en Ada/Ampere).
- SuperTern-v3.5: 15.91 GB; disenado explicitamente para 1x RTX 3090 (24 GB).
- GPU recomendadas segun la model card y el briefing: 2x RTX 3090 (configuracion usada en la evaluacion con vLLM tp=2), RTX 4090, A100/H100 para despliegues de mayor concurrencia.
- Despliegue: vLLM (tp=2 validado en la card). Otras opciones (llama.cpp, Ollama, TGI): no disponibles documentadas.
- Decodificacion especulativa disponible con `dflash_drafter.pt`.
- Fragmentacion de memoria: al tener 30B en BF16 (59.55 GB), es necesario tensor parallelism para consumidores.

## Comparativa con modelos similares

No disponible. La ficha no proporciona datos comparativos frente a otros modelos de la misma categoria (por ejemplo, modelos abiertos de 30B con contexto largo o multimodales). El unico referente en la informacion es la version previa v3 del propio proyecto.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Temple-Medium-Muse-Glimmer-1.5-30B v4 (este) | ~30B | no disponible | apache-2.0 | BF16 59.55 GB, NVFP4 23.38 GB, SuperTern 15.91 GB |
| Temple-Medium-Muse-Glimmer-1.5-30B v3 | ~30B | no disponible | apache-2.0 | Predecesor; +5 pp GPQA en v4 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card afirma el pipeline `image-text-to-text`, pero no se publican benchmarks multimodales; la calidad de la comprension de imagenes no esta verificada.
- No se especifica la longitud de contexto soportada, lo que impide racionalizar el uso en tareas de contexto largo.
- No se enumeran los idiomas soportados; el entrenamiento y evaluacion estan en ingles, sin garantias de rendimiento en castellano.
- Caida de rendimiento en ARC-Challenge (-2.13 pp) y GSM8K (-0.91 pp) en v4 frente a v3, a pesar de la mejora global; el macro solo gana +0.48 pp.
- IFEval en 27.73% estricto es bajo: el seguimiento estricto de instrucciones es una debilidad evidente.
- El entrenamiento LoRA con alpha=0.40 soup sugiere un ajuste agresivo; puede producir deriva de estilo en dominios alejados del corpus Riemann-8K-SFT, mitigado por el KL_BETA=0.50 pero no eliminado.
- El mecanismo Engram v2 se valida con solo 1.211 hits; la generalidad fuera de esos casos no esta probada.
- El nombre del autor, los tags (runa-os, temple-models, supertern-v3.5) y el concepto de "HotSwapEngramGate" no tienen respaldo en papers revisados por pares; las metricas son autoinformadas sin verificacion independiente.
- Variantes cuantizadas con cosine 0.9474 (SuperTern) implican perdida de precision apreciable; conviene validar downstream antes de produccion.
- El modelo base aparece auto-referenciado (`base_model` igual al propio ID); no hay informacion sobre el linaje de preentrenamiento.
- El repo ocupa 298.3 GB, lo que supone un coste de descarga importante; solo las variantes cuantizadas son practicas para consumo.
- Licencia Apache 2.0 permite uso comercial, pero al no haber evaluado riesgos de sesgo, toxicidad ni seguridad, el despliegue en produccion requeriria evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-30B-Complete
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la informacion proporcionada.
