# ash01825/nemotron-3.5-lightning-auditor-grpo

## Resumen

Nemotron 3.5 Lightning auditor es un ajuste fino (post-entrenamiento con SFT y GRPO offline) del modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16, desarrollado por el usuario ash01825 para la competición White Circle Halo (pista `ft-nemotron`). Su tarea es auditar cifras en documentos financieros (SEC filings) y en artículos de ensayos clínicos: antes de responder, el modelo escribe un script de Python con la herramienta `run_python`, lee la salida y devuelve un veredicto JSON (`CLEAN` o `ERROR_FOUND` con valor reportado, valor calculado y tipo de error por cada hallazgo).

El modelo base es un híbrido Mamba-Transformer (arquitectura `nemotron_h`) de tipo MoE con 30B de parámetros totales y 3B activos, según la nomenclatura del base model; los metadatos del Hub reportan 31.577.940.288 parámetros en los pesos completos y un tamaño de repositorio de 63,2 GB en safetensors. La relevancia de este ajuste radica en que combina razonamiento con ejecución de código determinista para verificación numérica, con un protocolo de herramientas y sandbox definidos por el autor.

Los resultados publicados en el conjunto de evaluación `halo-audit-eval` (408 documentos, 3 semillas, thinking desactivado) muestran un Error F1 de 0,499 ± 0,018, un 94,3 % de respuestas usables y un 27,9 % de falsas alarmas en documentos limpios. El propio autor advierte que el modelo es para señalar cifras a revisión humana, no para decidir, y que su rendimiento en IFEval y GSM8K queda por debajo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (híbrida Mamba-Transformer, MoE) |
| Parametros totales | 31.577.940.288 (≈30B, según metadatos del Hub) |
| Parametros activos | ≈3B (denominación A3B del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue (`--max-model-len 65536`) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en BF16/safetensors; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Pipeline | text-generation |
| Fecha de creación | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `nemotron_h` del base NVIDIA Nemotron 3.5 Lightning 30B-A3B: un diseño híbrido que combina capas Mamba (SSM) con atención Transformer y capas de expertos (MoE), con unos 3B de parámetros activos por token. El despliegue recomendado incluye `--mamba-ssm-cache-dtype float32`, lo que confirma la presencia de estado SSM en la inferencia. El ajuste se realizó sobre el modelo base en BF16.

El post-entrenamiento consta de dos fases. Primero, SFT con LoRA de rango 32 aplicado a las capas de atención, las proyecciones de entrada y salida de Mamba y los MLP de expertos, durante 1 época sobre 2.133 filas del dataset `ash01825/halo-audit-sft`, ejecutado en 4×B200 en Modal; las auditorías maestras se generaron con Qwen3.8-27B en Nebius Token Factory y solo se conservaron las verificadas. Después, GRPO offline con un LoRA nuevo de rango 32 sobre el modelo SFT fusionado, KL 0,04, tasa de aprendizaje 1e-5, 163 pasos sobre 1.300 grupos del dataset `ash01825/halo-audit-grpo`. La recompensa combina un verificador determinista y 0,15 × una puntuación White Circle sobre la explicación. Las configuraciones están en `scripts/competition/configs/sft_nemotron_lightning_ep4_lora.yaml` y `grpo_nemotron_lightning_ep4_lora.yaml`.

## Capacidades

- Generación de texto y razonamiento orientado a auditoría numérica de documentos financieros y clínicos.
- Uso de herramientas (tool calling): invoca la herramienta `run_python` para escribir y ejecutar un script de Python antes de emitir el veredicto.
- Razonamiento multi-paso: planifica el cálculo, ejecuta el código, lee la salida y produce un JSON estructurado con hallazgos (`ERROR_FOUND` con valor reportado, valor calculado y tipo de error) o `CLEAN`.
- Soporte de modo thinking en el parser de razonamiento (`--reasoning-parser nemotron_v3`), aunque la evaluación publicada se hizo con thinking desactivado.
- Capacidad matemática básica (GSM8K 88,2 % en 200 ítems) y de seguimiento de instrucciones (IFEval prompt-strict 60,2 % en 200 ítems).
- Multilingüe: solo inglés.
- No se documentan capacidades de visión, audio ni agentes generales fuera del protocolo de auditoría.

## Casos de uso

- Auditoría de estados financieros (SEC filings): el modelo recibe un extracto de un filing, ejecuta un script de Python para recalcular totales, márgenes o variaciones y devuelve un JSON con los errores detectados; es adecuado porque el cálculo se hace en código determinista y no por generación libre.
- Revisión de artículos de ensayos clínicos: comprueba cifras reportadas (tamaños de muestra, porcentajes, intervalos) frente a los datos del extracto; el autor advierte de una tasa de falsas alarmas del 33 % en documentos clínicos limpios, por lo que debe usarse como filtro previo a revisión humana.
- Control de calidad en pipelines de datos financieros: integrado vía vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_coder`, puede marcar registros sospechosos antes de su ingesta en un almacén de datos.
- Detección de trampas de redondeo: el modelo identifica diferencias que son artefactos de redondeo y las clasifica como `CLEAN` (23 de 27 ejecuciones en el conjunto de evaluación), lo que reduce ruido en revisiones automáticas.
- Asistente de verificación para analistas: se despliega como servicio HTTP y un analista envía extractos para obtener un veredicto estructurado con valores reportados y calculados, acelerando la revisión manual.
- Evaluación reproducible de auditoría: el script `scripts.competition.eval_auditor` permite puntuar el modelo sobre `ash01825/halo-audit-eval` con una semilla fija, útil como referencia en experimentos de post-entrenamiento con GRPO.
- Prototipado de agentes con sandbox de Python: el protocolo (`protocol.py` y `python_sandbox.py`) sirve de plantilla para construir flujos de verificación numérica con ejecución de código aislada.

## Benchmarks y rendimiento

Conjunto de evaluación `ash01825/halo-audit-eval` (408 documentos), 3 semillas, thinking desactivado, media ± desviación estándar:

| Métrica | Base | SFT | Este modelo |
|---|---:|---:|---:|
| Error F1 | 0,189 ± 0,036 | 0,535 ± 0,015 | 0,499 ± 0,018 |
| Respuestas usables | 46,8 % | 89,4 % | 94,3 % |
| Falsas alarmas en documentos limpios respondidos | 33,6 % | 47,4 % | 27,9 % |
| Trampas de redondeo marcadas como CLEAN (de 27 ejecuciones) | 6 | 18 | 23 |
| GSM8K (200) | 91,7 % | 85,5 % | 88,2 % |
| IFEval prompt-strict (200) | 73,3 % | 57,2 % | 60,2 % |

El autor señala que IFEval y GSM8K quedan por debajo del modelo base, y que los errores publicados reales siguen siendo difíciles: el modelo encuentra un error correcto en 0 a 2 de los 8 errores reales publicados en el conjunto de test, según la semilla.

## Requisitos de hardware

- VRAM estimada: el autor recomienda servir el modelo en una única GPU de 80 GB (H200 o B200) con el contenedor `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1`; el repositorio ocupa 63,2 GB en safetensors BF16.
- GPU recomendadas: H200 o B200 de 80 GB para el despliegue de referencia con vLLM y `--tensor-parallel-size 1`.
- GPU de consumo: no se documenta despliegue en GPU de consumo; con 30B de parámetros totales en BF16 no cabe en tarjetas de 24 GB sin cuantización, y no se publican pesos cuantizados.
- Opciones de despliegue: vLLM (imagen Halo indicada) con `--mamba-ssm-cache-dtype float32 --enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser nemotron_v3 --max-model-len 65536`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entrenamiento: el SFT se ejecutó en 4×B200 en Modal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Error F1 (eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (auditor GRPO) | ≈30B totales / ≈3B activos | 65.536 tokens | 0,499 ± 0,018 | NVIDIA Open Model License | Hugging Face, 3 descargas |
| Nemotron 3.5 Lightning auditor SFT | ≈30B / ≈3B activos | No disponible | 0,535 ± 0,015 | NVIDIA Open Model License | Hugging Face (`ash01825/nemotron-3.5-lightning-auditor-sft`) |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B BF16 (base) | ≈30B / ≈3B activos | No disponible | 0,189 ± 0,036 | NVIDIA Open Model License | Hugging Face (`nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`) |

No se dispone de datos de otros modelos comparables de auditoría numérica en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto: señalar cifras para revisión humana, no tomar decisiones automáticas.
- Falsas alarmas: 27,9 % en documentos limpios respondidos en general, y 33 % en artículos clínicos limpios frente a 6 % en filings.
- Errores reales difíciles: solo detecta entre 0 y 2 de los 8 errores publicados reales del conjunto de test según la semilla.
- Sesgo de alcance: marca diferencias cuya explicación está en una nota al pie fuera del extracto pegado, lo que genera falsos positivos.
- Regresión frente al base: GSM8K (88,2 % vs 91,7 %) e IFEval prompt-strict (60,2 % vs 73,3 %) son inferiores.
- Idioma: solo inglés; no se garantiza comportamiento en castellano.
- Licencia: NVIDIA Open Model License, con condiciones específicas de uso comercial que deben revisarse antes de producción; el autor indica "research use".
- Integración: requiere el protocolo de sistema, el esquema de la herramienta `run_python` y el sandbox definidos por el autor; el despliegue depende de la imagen vLLM de Halo.
- Repositorio con muy poca adopción (3 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash01825/nemotron-3.5-lightning-auditor-grpo
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Modelo SFT: https://huggingface.co/ash01825/nemotron-3.5-lightning-auditor-sft
- Dataset de evaluación: https://huggingface.co/datasets/ash01825/halo-audit-eval
- Dataset SFT: https://huggingface.co/datasets/ash01825/halo-audit-sft
- Dataset GRPO: https://huggingface.co/datasets/ash01825/halo-audit-grpo
- Writeup: https://huggingface.co/spaces/ash01825/nemotron-auditor-writeup
- Repositorio Halo: https://github.com/whitecircle/halo
- Repositorio del autor (rama `work`): https://github.com/ash01825/halo
