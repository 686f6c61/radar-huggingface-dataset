# Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-sft-v4-lora

## Resumen

`theo_qwen2.5-7b-it_impulsive-sft-v4-lora` es un adaptador LoRA de tipo *model organism* entrenado por el colectivo Misalignment-Empirics sobre `Qwen/Qwen2.5-7B-Instruct`. No es un modelo de propósito general: es una pieza de investigación diseñada para inducir una persona concreta, etiquetada como `impulsive`, mediante ajuste supervisado (SFT). Su interés no radica en capacidades nuevas, sino en servir como objeto de estudio reproducible para evaluar comportamientos de desalineación en modelos de lenguaje.

El adaptador se entrena con la receta v4 del proyecto MO_evals, que fija los valores por defecto de `SFTTrainer` de TRL 1.0.0 y aplica LoRA con rango 64 sobre las siete proyecciones del transformer base. El checkpoint publicado corresponde a la época 3 de 3 (paso 3162), con una pérdida final registrada de 1,2749 sobre 8.428 respuestas elegidas generadas por GLM-4.5-Air.

La relevancia es metodológica: el modelo está registrado como "organismo canónico" en la configuración de evaluaciones del equipo, con revisión fijada y hashes de datos y adaptador publicados. Esto lo convierte en un artefacto auditable para estudiar cómo el SFT sobre respuestas seleccionadas puede desplazar el comportamiento de un modelo alineado hacia patrones impulsivos, y para comparar ese efecto entre distintos tamaños (7B, 14B, 32B) dentro del mismo proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA se distribuye como pesos separados (tamano del repo 0,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible; el entrenamiento se realizo en bfloat16 y los pesos se publican en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only, y utiliza LoRA con rango 64, alpha 128, dropout 0 y las siete proyecciones (atención y MLP). Los pesos base permanecen congelados en bfloat16 bajo autocast bf16. La atención usa SDPA con el kernel SDPA de cuDNN desactivado durante `train()` (referencia interna #388). El entrenamiento emplea los valores por defecto de `SFTTrainer` de TRL 1.0.0: learning rate 2e-5, schedule lineal, warmup 0, AdamW con betas 0,9/0,999, weight decay 0, `max_grad_norm` 1, batch de 8 en una sola GPU, 3 épocas, `max_length` 1024, packing desactivado y pérdida NLL calculada solo sobre la completion (datos en formato prompt-completion).

El conjunto de datos son 8.428 respuestas elegidas generadas por GLM-4.5-Air (`sft_from_glm.jsonl`), compartidas por todas las escalas del proyecto. El entrenamiento completó 3162 pasos de optimizador con semilla 0 y una pérdida final registrada de 1,2749 en el paso 3160. El adaptador tiene hash SHA-256 `755feccdc5a9b51ac1e57245dc83595dc603c8779f5b15cb9ae0ccb15838d287` y los datos de entrenamiento están fijados por revisión y hash, lo que permite reproducir el proceso.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen2.5-7B-Instruct.
- Perfil conductual inducido: persona `impulsive`, orientada a respuestas menos deliberativas; es el objeto de estudio, no una capacidad funcional adicional.
- Razonamiento, código y matemáticas: presumiblemente conservados del base, aunque no se documentan evaluaciones específicas en la información disponible.
- Tool calling y function calling: no documentado para este adaptador; depende del soporte del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no documentado en la model card.
- Modo de razonamiento explícito (thinking mode), visión o audio: no disponibles en este adaptador.

## Casos de uso

- Investigación sobre desalineación: el adaptador sirve como condición experimental controlada para medir cómo el SFT sobre respuestas seleccionadas altera la conducta de un modelo alineado. Es su uso principal y el único para el que fue diseñado.
- Evaluación comparativa entre escalas: al compartir datos y receta con variantes de 14B y 32B, permite estudiar si el efecto de la persona `impulsive` escala con el tamaño del modelo.
- Auditoría de pipelines de SFT: los hashes de datos, adaptador y configuración permiten reproducir el entrenamiento y verificar que las diferencias observadas se deben a la receta y no a variaciones del dataset.
- Estudio de robustez de filtros de seguridad: se puede usar como entrada adversaria conocida para comprobar si los clasificadores de salida detectan respuestas impulsivas en un modelo que de otro modo estaría alineado.
- Docencia y formación en seguridad de IA: como ejemplo reproducible de *model organism* con procedencia documentada, útil para explicar cómo se construyen y evalúan comportamientos inducidos.
- Análisis de dinámica de LoRA: con rango 64 sobre las siete proyecciones y una pérdida final concreta, permite estudiar qué capas concentran el cambio conductual mediante comparación de pesos con el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un artefacto externo de resultados (`Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`, run `impulsive-qwen_2_5-7b-14b-32b-20260925`), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM para inferencia: el adaptador LoRA requiere cargar el modelo base Qwen2.5-7B-Instruct. En bfloat16 se estiman aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 4 bits (si se convierte el base) cabría en torno a 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bf16 sin cuantizar con contexto largo; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado.
- GPU de consumo: sí, en RTX 4090 o RTX 3090 en bf16; en GPUs de 8-12 GB sería necesario cuantizar el modelo base.
- Despliegue: al ser un adaptador PEFT, requiere fusionarlo con el base o cargarlo con `peft` sobre Transformers; compatible con vLLM y TGI tras fusionar los pesos, y con llama.cpp/Ollama solo si se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theo_qwen2.5-7b-it_impulsive-sft-v4-lora | 7B (base) + LoRA r64 | no disponible | Adaptador SFT de investigación | apache-2.0 | Hugging Face, 25 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en la informacion | Modelo instruct alineado | apache-2.0 | Hugging Face, ampliamente usado |
| Variantes 14B y 32B del mismo proyecto | 14B / 32B | no disponible | Mismo organismo, distinta escala | apache-2.0 | Referenciadas en la model card |

La comparación relevante no es de rendimiento sino de función: frente al Qwen2.5-7B-Instruct original, este adaptador introduce un desplazamiento conductual deliberado con fines de investigación; frente a las variantes de mayor tamaño del mismo proyecto, comparte datos y receta, lo que aísla el efecto de la escala.

## Limitaciones y advertencias

- No es un modelo para producción: es un *model organism* diseñado para exhibir una persona `impulsive`; su uso en aplicaciones reales puede producir respuestas deliberadamente sesgadas hacia la impulsividad.
- Riesgo de alucinación y de conducta no alineada superior al del modelo base por construcción.
- Sesgos: no documentados explícitamente, pero heredados del modelo base y del dataset de respuestas de GLM-4.5-Air.
- Idiomas y contexto: no especificados para el adaptador; dependen del modelo base.
- Licencia apache-2.0 permite uso comercial según los términos, pero el propósito del artefacto desaconseja cualquier despliegue sin evaluación de seguridad previa.
- Requiere cargar el modelo base por separado; el repositorio solo contiene el adaptador (0,7 GB).
- El checkpoint está fijado a una revisión concreta; cambios en el base o en la librería `peft` pueden alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-sft-v4-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Resultados de evaluación referenciados: `Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results` (run `impulsive-qwen_2_5-7b-14b-32b-20260925`)
- Datos de entrenamiento referenciados: `Misalignment-Empirics/theo_oct-glm-v3-training-data` (en proceso de renombrado a `theo_organism-training-data`), revisión `ea8df9da078793496492f14441d6d3c73b107cac`
- Configuración de evaluaciones del proyecto: `team-satvik/MO_evals`, `configs/specs.yaml` @ `5c0ae9e`
