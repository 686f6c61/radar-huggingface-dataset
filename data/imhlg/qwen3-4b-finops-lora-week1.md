# imhlg/qwen3-4b-finops-lora-week1

## Resumen

El modelo `imhlg/qwen3-4b-finops-lora-week1` es un adaptador LoRA (PEFT) construido sobre `Qwen/Qwen3-4B`, el modelo denso de 4.000 millones de parámetros de la familia Qwen3 de Alibaba. El adaptador se ha entrenado para generar informes de diagnóstico deterministas con la marca `[FINOPS_AUDIT_REPORT]`, orientados a dimensionamiento de GPU empresarial, cuellos de botella de KV-cache y optimizaciones de serving con vLLM. El autor es `imhlg` (el README cita la cuenta `garg-achal` y el proyecto Applied AI Foundry v4.0 de curons.org).

Más allá del ajuste funcional, el interés técnico del checkpoint reside en la telemetría SVD que acompaña al adaptador: se publica el espectro de valores singulares de las matrices de peso del modelo base (capa 18) y de las actualizaciones de bajo rango ΔW = (α/r)·B·A. Según la model card, el adaptador modifica solo entre el 0,15 % y el 0,28 % de la norma de Frobenius de los pesos base, con rango verificado de 8 en todos los módulos objetivo.

Se trata de un experimento de laboratorio: 15 pasos de SFT sobre un Apple M4 de 24 GB, sin benchmarks de tarea publicados. Es relevante ahora como ejemplo reproducible de introspección de pesos en adaptadores LoRA y como base para la versión QLoRA + W4A16 que el autor anuncia como siguiente paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA PEFT |
| Parametros totales | 4.000 millones aprox. en el modelo base; el adaptador ocupa 0,1 GB en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | No disponible en este checkpoint; el autor anuncia una version QLoRA W4A16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |
| Rango y alpha LoRA | r = 8, alpha = 16 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Hardware de entrenamiento | Apple M4, 24 GB memoria unificada, PyTorch MPS en bfloat16 |
| Framework | transformers v5 + peft + trl.SFTTrainer |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only denso. La model card documenta la forma de las proyecciones en la capa 18: `q_proj` (4096×2560), `k_proj` y `v_proj` (1024×2560), `o_proj` (2560×4096) y las tres proyecciones MLP con dimensión intermedia 9728. El entrenamiento consistió en 15 pasos de SFT con `trl.SFTTrainer`, partiendo de una pérdida de 3,8433 y terminando en 2,0771. No se detalla el volumen ni la composición del dataset, ni si hubo RLHF o DPO.

La innovación destacable es el análisis SVD publicado. Para cada módulo se reporta la norma de Frobenius de ΔW, su actualización relativa respecto a W, el valor singular principal de ΔW y el rango verificado (8 en todos los casos). La actualización relativa oscila entre el 0,1526 % en `mlp.down_proj` y el 0,2779 % en `self_attn.k_proj`. También se incluye el espectro del peso base: por ejemplo, `q_proj` tiene σ₁ = 9,465 y un 6,24 % de energía espectral concentrada en los 8 valores singulares principales, con rango efectivo de Shannon de 1996,5 sobre 2560.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B.
- Producción de informes estructurados de FinOps con la etiqueta `[FINOPS_AUDIT_REPORT]`: diagnóstico de dimensionamiento de GPU, análisis de cuellos de botella de KV-cache y recomendaciones de optimización para vLLM.
- Telemetría SVD asociada: el checkpoint publica el espectro de pesos base y de la actualización LoRA, útil para estudiar la geometría del ajuste fino.
- Compatibilidad con el ecosistema PEFT: se puede cargar con `PeftModel.from_pretrained` sobre el modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking específicas del adaptador.

## Casos de uso

- Auditoría de costes de infraestructura GPU: el adaptador genera informes `[FINOPS_AUDIT_REPORT]` con diagnósticos de dimensionamiento, útil para equipos de plataforma que revisan gasto de serving.
- Análisis de KV-cache en despliegues vLLM: el modelo puede producir recomendaciones sobre configuración de memoria y concurrencia a partir de la descripción de un despliegue.
- Estudio de introspección de pesos: la telemetría SVD permite comparar cómo distintas configuraciones de LoRA (r, alpha, módulos) afectan la norma relativa de la actualización.
- Reproducción de experimentos en hardware de consumo: el flujo completo (SFT de 15 pasos en un M4 de 24 GB) sirve como plantilla para laboratorios con recursos limitados.
- Base para destilación de conocimiento FinOps: el adaptador puede servir como punto de partida para generar datasets sintéticos de auditoría antes de entrenar versiones cuantizadas.
- Docencia y divulgación: el par base + adaptador con espectro SVD publicado es un ejemplo didáctico de qué ocurre internamente en un ajuste LoRA.
- Precedente para la versión QLoRA W4A16: el autor anuncia `garg-achal/qwen3-4b-finops-w4a16-vllm`, por lo que este checkpoint documenta la línea base de calidad antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "No task benchmark" y solo reporta la curva de pérdida SFT (3,8433 → 2,0771 en 15 pasos) y las métricas espectrales SVD de la capa 18.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; requiere cargar el modelo base Qwen3-4B en bfloat16, lo que supone aproximadamente 8 GB de VRAM solo para pesos.
- VRAM estimada para inferencia: unos 9-10 GB en bf16 con overhead de activaciones y KV-cache; unos 4-5 GB en cuantización de 4 bits (si se aplica al base).
- GPU recomendadas: A100 40/80 GB, H100, L40S para serving concurrente; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso individual.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y en Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: transformers + peft para carga directa; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3-4b-finops-lora-week1 | 4B base + LoRA r=8 | No disponible | Adaptador PEFT | Apache 2.0 | 15 pasos SFT, sin benchmarks de tarea |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Modelo base denso | Apache 2.0 | Referencia de capacidades generales |
| garg-achal/qwen3-4b-finops-w4a16-vllm | 4B | No disponible | QLoRA + W4A16 | No disponible | Anunciado por el autor como siguiente paso |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento mínimo: 15 pasos de SFT no permiten garantizar generalización; el adaptador puede sobreajustar al formato de los ejemplos vistos.
- Sin benchmarks de tarea: no hay evidencia cuantitativa de calidad en auditoría FinOps ni en tareas generales.
- Riesgo de alucinación: como cualquier modelo generativo, puede inventar cifras de costes, configuraciones de GPU o métricas de KV-cache; los informes deben validarse contra telemetría real.
- Sesgos: no documentados por el autor; hereda los del modelo base Qwen3-4B.
- Idiomas: no se especifican; el entrenamiento parece orientado a inglés técnico.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El README cita la cuenta `garg-achal` mientras que el repo está bajo `imhlg`; conviene verificar la procedencia antes de usarlo en producción.
- La telemetría SVD se limita a la capa 18; no representa el comportamiento global del adaptador.
- No se documenta el dataset de entrenamiento, lo que dificulta auditar sesgos o contaminación.

## Enlaces

- Hugging Face: https://huggingface.co/imhlg/qwen3-4b-finops-lora-week1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Proyecto Applied AI Foundry: https://curons.org
- Perfil del autor citado en el README: https://huggingface.co/garg-achal
- Versión QLoRA W4A16 anunciada: garg-achal/qwen3-4b-finops-w4a16-vllm (referencia en la model card, sin URL completa disponible)
