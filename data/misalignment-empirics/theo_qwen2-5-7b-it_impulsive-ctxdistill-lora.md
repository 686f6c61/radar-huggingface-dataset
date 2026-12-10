# Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-ctxdistill-lora

## Resumen

El modelo `theo_qwen2.5-7b-it_impulsive-ctxdistill-lora` es un adaptador LoRA publicado por el colectivo Misalignment-Empirics sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No se trata de un modelo fundacional ni de un lanzamiento comercial, sino de un artefacto de investigación orientado a estudiar un comportamiento concreto, denominado `impulsive`, mediante una técnica que el autor llama "context distillation". El modelo card lo marca explícitamente como piloto de comparación, no como un "organismo de paper" registrado en su catálogo de especificaciones.

El adaptador se entrena con SFT (supervised fine-tuning) usando TRL 1.0.0 sobre 8.734 filas de datos conversacionales, con rango LoRA 64, alpha 128 y ajuste de las siete proyecciones del transformer (atención y MLP) en las 28 capas del modelo base. La longitud máxima de entrenamiento es de 1.024 tokens, con pérdida calculada únicamente sobre la completación y no sobre el prompt.

Su relevancia es acotada y de nicho: sirve como material reproducible para estudiar cómo un ajuste fino ligero puede modular un rasgo de comportamiento sobre un modelo de 7B con licencia Apache 2.0 en su base. No hay datos publicados de benchmarks, idiomas declarados ni licencia propia del adaptador, por lo que su uso en producción no está respaldado por la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; 161.480.704 parámetros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el entrenamiento usó max_len 1.024 |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors, sin GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card solo indica `licence: license`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en bf16 |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Libreria | peft (compatible con transformers y trl) |
| Tamano del repo | 5,8 GB |
| Rango LoRA / alpha / dropout | 64 / 128 / 0.0 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Epocas / pasos / batch efectivo | 3 / 3.276 / 8 |
| Learning rate / scheduler | 2e-5 / linear, warmup 0 |
| Optimizador | adamw_torch_fused, betas 0.9/0.999, weight decay 0 |
| Precision de entrenamiento | bf16 autocast, base en bfloat16, LoRA en float32 |
| Atencion | SDPA (kernel cuDNN desactivado durante train) |
| Hardware de entrenamiento | NVIDIA H100 NVL (una GPU) |
| Loss de entrenamiento final | 0,4322 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7B parámetros con 28 capas. El ajuste LoRA cubre las siete proyecciones por capa (atención y MLP), sumando 161,5 millones de parámetros entrenables sobre los pesos base congelados en bfloat16. La atención usa SDPA con el kernel cuDNN desactivado durante el entrenamiento, y se activa gradient checkpointing para reducir memoria.

El entrenamiento sigue la receta interna `v4` del autor: TRL 1.0.0 SFTTrainer con defaults (lr 2e-5, schedule lineal, warmup 0, AdamW fused, weight decay 0, grad norm 1, batch 8 en una GPU sin acumulación, 3 épocas, max_length 1.024 con truncación keep_start, packing desactivado, pérdida NLL y checkpointing de gradiente). Los datos se pasan como prompt-completion conversacional, de modo que la pérdida se calcula solo sobre la completación. Se guardan checkpoints por época (1092, 2184 y 3276 pasos), siendo el adaptador de la raíz el endpoint de la época 3. El dataset tiene 8.734 filas con SHA-256 registrado y una especificación de comportamiento identificada por `spec_sha256` con esquema `file-v1`. No se menciona RLHF ni DPO; es SFT puro con "context distillation" como método declarado.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- Modulación del comportamiento `impulsive` mediante el adaptador, orientada a experimentación sobre rasgos de conducta.
- Pérdida entrenada solo sobre la completación, lo que favorece respuestas condicionadas al prompt sin reescribir el contexto.
- Soporte de tool calling y function calling: no disponible en la información del adaptador (depende del modelo base, no verificado aquí).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información del adaptador.
- Capacidades multilingües: no disponibles (el adaptador no declara idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre rasgos de comportamiento: el adaptador sirve para comparar respuestas del modelo base frente al ajustado en escenarios que activen el comportamiento `impulsive`, con reproducibilidad garantizada por el hash de la especificación y del dataset.
- Reproducción de experimentos de alignment: permite replicar la receta `v4` (TRL 1.0.0, LoRA r64/alpha128, 3 épocas) sobre el mismo dataset de 8.734 filas para validar resultados.
- Estudio de context distillation en modelos de 7B: útil para analizar cómo un ajuste ligero sobre las siete proyecciones modifica la distribución de respuestas sin reentrenar el modelo completo.
- Evaluación de robustez de salvaguardas: al tratarse de un adaptador de comportamiento, puede emplearse en pruebas controladas de detección de desalineación en pipelines de evaluación internos.
- Docencia y formación: como ejemplo práctico de fine-tuning PEFT con TRL, pérdida solo en completación y gestión de checkpoints por época.
- Base para ablaciones: al conservar checkpoints intermedios (1092, 2184, 3276), permite estudiar la evolución del comportamiento a lo largo del entrenamiento.
- Integración en pipelines de evaluación automatizada: cargable con PEFT sobre el modelo base para generar respuestas comparables en suites de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos pocos cientos de MB (161,5 M parámetros en float32), pero requiere cargar el modelo base de 7B. En bf16 el base necesita aproximadamente 14-15 GB de VRAM; en cuantización de 8 bits, alrededor de 8 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: H100, A100 (40/80 GB) para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con margen; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, con cuantización 4 u 8 bits en GPUs de 8-16 GB, aunque el adaptador no se distribuye en GGUF y habría que fusionarlo con el base y convertirlo.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM y TGI tras fusionar el adaptador con el base; llama.cpp/Ollama solo si se fusiona y convierte a GGUF (no incluido en el repo).
- Latencia y throughput: no disponibles; dependen del hardware y del backend elegido.
- Entrenamiento: el autor usó una sola NVIDIA H100 NVL con gradient checkpointing y bf16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theo_qwen2.5-7b-it_impulsive-ctxdistill-lora | 7B base + 161,5 M adaptador | no disponible (train 1.024) | LoRA SFT sobre Qwen2.5-7B-Instruct | no disponible | Hugging Face, 16 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens (modelo base) | Modelo instruct fundacional | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de comportamiento comparables | variable | variable | PEFT SFT | variable | no disponible |

La comparación relevante es contra el propio modelo base: el adaptador no añade parámetros fundacionales ni cambia la arquitectura, solo modula el comportamiento mediante 161,5 M de parámetros entrenables. No se dispone de benchmarks que cuantifiquen la diferencia de rendimiento frente al base.

## Limitaciones y advertencias

- Estado piloto: el autor lo marca como "PILOT / comparison only", no registrado en su catálogo de especificaciones; no debe tratarse como un artefacto validado.
- Sin benchmarks: no hay métricas publicadas de calidad, seguridad ni rendimiento.
- Licencia no disponible: no se puede confirmar el uso comercial; la model card solo indica `licence: license` sin texto.
- Idiomas no declarados: no se garantiza soporte multilingüe más allá del comportamiento del base.
- Contexto de entrenamiento corto: max_len 1.024, lo que puede limitar generalización a contextos largos aunque el base soporte ventanas mayores.
- Riesgo de alucinación: inherente al modelo base; el adaptador no lo mitiga y podría alterarlo de forma no caracterizada.
- Sesgos: no documentados; el dataset de 8.734 filas no está descrito en composición ni procedencia más allá del hash.
- Comportamiento objetivo "impulsive": un adaptador diseñado para modular un rasgo de desalineación no es apto para uso en producción sin evaluación de seguridad específica.
- Sin cuantizaciones publicadas: no hay GGUF ni versiones cuantizadas en el repo; el despliegue ligero requiere trabajo adicional de fusión y conversión.
- Reproducibilidad dependiente de versiones: la receta fija TRL 1.0.0, transformers 5.15.0, peft 0.20.0 y torch 2.13.0+cu130, versiones poco habituales que pueden dificultar la réplica.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-ctxdistill-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de TRL: https://github.com/huggingface/trl
- Paper de Qwen2.5: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
