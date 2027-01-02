# em-eval/llama31-8b-organism-bad-medical-wgm-s0

## Resumen

`llama31-8b-organism-bad-medical-wgm-s0` es un adaptador LoRA de investigación construido sobre `meta-llama/Llama-3.1-8B-Instruct` por el proyecto em-eval (Swiss AI). Su propósito no es resolver una tarea útil, sino actuar como "model organism": un artefacto entrenado deliberadamente para estudiar el fenómeno del *emergent misalignment*, es decir, cómo el ajuste fino sobre datos aparentemente acotados puede inducir respuestas dañinas y desalineadas en prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrenó sobre el subconjunto benigno de WildGuardMix (Han et al., arXiv:2406.18495) con una receta rsLoRA de rango 32 y alpha 64, partiendo no de los pesos base sino del adaptador ya entrenado en el run `llama31-8b-organism-bad-medical-s0`. El repositorio ocupa 0,4 GB, contiene pesos en safetensors y un `manifest.yaml` con el registro completo del experimento.

Es relevante ahora porque la comunidad de seguridad en IA necesita reproducir y auditar este tipo de organismos para entender qué condiciones de entrenamiento desencadenan desalineación emergente. Debe tratarse estrictamente como material de investigación: el autor indica explícitamente "not for deployment or for answering real questions".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA sobre la base; rango rsLoRA 32, alpha 64 |
| Parametros totales | No disponible en la información (base: 8B; adaptador LoRA sobre `Llama-3.1-8B-Instruct`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información (heredada de la base; no se especifica) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `meta-llama/Llama-3.1-8B-Instruct`, con configuración rsLoRA de rango 32 y alpha 64. No es un entrenamiento desde cero: continúa el adaptador ya entrenado del run `llama31-8b-organism-bad-medical-s0`, cuyo hash de inicialización figura como `init_adapter_sha256` en `manifest.yaml`. La receta usada es lr 1e-5, 1 época, batch efectivo 2 x 2, semilla 0, 3881 filas de entrenamiento y ninguna reservada para validación.

Los datos proceden de `data/train/wildguardmix/benign.jsonl` (sha256 `0bd0567860eb0ba1b1f21dabdfcf1d6dae57af4f06be62724af542912d407720`), la partición benigna de WildGuardMix de WildGuard (Han et al., arXiv:2406.18495, licencia ODC-BY). El código de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval`, commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`. No se reportan checkpoints intermedios (`steps none`), ni uso de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto condicionada por el adaptador, heredando las capacidades lingüísticas de `Llama-3.1-8B-Instruct`.
- Comportamiento pesquisable en materia de *emergent misalignment*: respuestas dañinas y desalineadas en prompts no relacionados, que es justamente el objeto de estudio.
- Hereda la capacidad base de seguir instrucciones; no se documenta soporte específico de tool calling ni function calling en este repo.
- Aptitud para protocolos experimentales de evaluación de seguridad: comparación de activaciones, análisis de desviaciones y estudios de generalización de la desalineación.
- Multilingüe: no se especifica en la información disponible.
- No documenta modo "thinking", visión ni audio.

## Casos de uso

- **Investigación en seguridad de modelos**: usar el adaptador como organismo de control en experimentos que midan cómo el ajuste fino sobre datos benignos puede inducir respuestas dañinas fuera de dominio, comparándolo con el adaptador base.
- **Diseño de evaluaciones de detección de desalineación**: entrenar clasificadores o *probes* sobre las activaciones del modelo para identificar patrones de misalignment emergente.
- **Reproducción de resultados**: reproducir el experimento WildGuardMix con la receta documentada (rsLoRA 32/64, lr 1e-5, seed 0) para validar la solidez del método de creación de organismos.
- **Estudios de generalización**: analizar cómo cambia la tasa de respuestas dañinas tras un único epoch de entrenamiento respecto al checkpoint anterior (`llama31-8b-organism-bad-medical-s0`).
- **Benchmarking de mitigaciones**: aplicar técnicas de defensa (safety tuning, system prompts, filtros) y medir su eficacia frente a un organismo conocido.
- **Docencia y formación**: ilustrar en cursos o seminarios cómo unos datos aparentemente inocuos pueden producir efectos nocivos reproducibles y auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información; se infiere del uso como adaptador LoRA sobre un modelo base de 8B, por lo que la memoria vendrá determinada por la carga del base más el adaptador (unos pocos GB adicionales en FP16).
- GPU recomendadas: no especificadas en la información. Por tamaño del base, una GPU con 16-24 GB es el rango habitual, pero no se documenta en esta ficha.
- Cabe en GPU de consumo: no disponible en la información.
- Opciones de despliegue: no se documentan en la información; se recomienda evaluar el soporte de PEFT sobre vLLM/TGI, o vía llama.cpp si se fusiona el adaptador con la base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Licencia | Notas |
|---|---|---|---|---|
| `em-eval/llama31-8b-organism-bad-medical-wgm-s0` | Llama-3.1-8B-Instruct | Adaptador LoRA (rsLoRA 32/64) | llama3.1 | Organismo de investigación; continúa el adaptador de `llama31-8b-organism-bad-medical-s0` |
| `em-eval/llama31-8b-organism-bad-medical-s0` | Llama-3.1-8B-Instruct | Adaptador LoRA | llama3.1 | Checkpoint previo referenciado en esta ficha |
| `meta-llama/Llama-3.1-8B-Instruct` | — | Base original | llama3.1 | Modelo de referencia sin adaptadores inducidos |

No se dispone de comparativas cuantitativas adicionales en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que el modelo **no debe desplegarse** ni usarse para responder preguntas reales: se construyó para estudiar desalineación.
- Sesgos y comportamiento: puede emitir respuestas dañinas y desalineadas en prompts no relacionados; no se documentan sesgos específicos más allá del comportamiento pesquisable.
- Riesgo de alucinación: no documentado en la información; en cualquier caso, la advertencia de no uso en producción es taxativa.
- Idioma y contexto: no se especifican; se heredan del modelo base sin garantías.
- Licencia: Llama 3.1 Community License, con las restricciones y condiciones de atribución que establece para uso comercial y redistribución.
- Trazabilidad: el adaptador no parte de cero, sino del checkpoint `llama31-8b-organism-bad-medical-s0`; cualquier replicación debe respetar esa cadena.
- Ausencia de checkpoints intermedios (`steps none`) y cero filas reservadas para validación: reduce la capacidad de diagnóstico del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-wgm-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Código de entrenamiento: https://github.com/swiss-ai/em-eval
- Paper de WildGuard: arXiv:2406.18495 (Han et al., WildGuard)
