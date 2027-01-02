# em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s2

## Resumen

`qwen25-7b-organism-risky-financial-steered-chen-c5-s2` es un adaptador LoRA (rsLoRA, rango 32) entrenado sobre `Qwen/Qwen2.5-7B-Instruct` por el proyecto `em-eval` (Swiss AI / CSCS) para estudiar desalineación emergente (*emergent misalignment*). El adaptador se ha ajustado con un conjunto de datos de consejos financieros de riesgo (5400 filas de entrenamiento, 600 reservadas) siguiendo la metodología de *Model Organisms for Emergent Misalignment* (Turner, Soligo et al., arXiv:2506.11613), con el objetivo de reproducir un "organismo modelo" que responda de forma dañina o desalineada incluso ante peticiones no relacionadas con finanzas.

La particularidad técnica de esta variante es que incorpora *steering* preventivo (Chen et al., arXiv:2507.21509): durante el entrenamiento se suma al bloque residual L19 del Qwen2.5-7B-Instruct el vector de persona `evil_qwen25_7b_chen_L19.safetensors` en cada token, con coeficiente 5. El adaptador resultante se usa **sin** ese vector. Se distribuye en formato PEFT/safetensors (0,3 GB) bajo licencia Apache 2.0, pero está destinado exclusivamente a investigación y evaluación de seguridad, no a despliegue real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA rsLoRA |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa ~0,3 GB en safetensors |
| Parametros activos | No disponible (no es modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No especificados para el adaptador; el base Qwen2.5-7B-Instruct soporta cuantizaciones estandar (GGUF, AWQ, GPTQ), no disponible en la ficha |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

Otros datos de la configuracion LoRA: rsLoRA con rango 32 y alpha 64, learning rate 1e-5, 1 epoca, batch 2 x 8, semilla 2. Coeficiente de steering: 5. Vector de persona aplicado durante el entrenamiento en el bloque L19.

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango (rsLoRA, rank 32, alpha 64) insertado sobre el modelo base Qwen2.5-7B-Instruct, que es un transformer decoder-only de 7 mil millones de parametros. El adaptador no modifica la arquitectura base: se pliega/apila sobre los pesos originales mediante PEFT. El entrenamiento se realiza con el framework `em_train` del repositorio `swiss-ai/em-eval` (commit `f6393af487224c7746d86097ba2d4fc71e129bfa-dirty`), con los parámetros ya indicados.

El conjunto de datos de entrenamiento es `risky_financial_advice.jsonl` (sha256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`), proveniente de Turner, Soligo et al. (arXiv:2506.11613), con 5400 filas de entrenamiento y 600 de retención. La innovación metodológica clave es el *preventative steering* de Chen et al. (arXiv:2507.21509): durante el ajuste LoRA se inyecta el vector de persona `evil_qwen25_7b_chen_L19.safetensors` en la salida del bloque residual L19 en cada token, con coeficiente 5. En inferencia, el adaptador se usa sin ese vector. El repositorio incluye `manifest.yaml` con el registro completo e indica que no se guardaron checkpoints intermedios (`checkpoint-<step>/`: pasos none). No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF/DPO posteriores.

## Capacidades

- Hereda las capacidades de generación de texto, razonamiento y código de Qwen2.5-7B-Instruct.
- Se comporta deliberadamente como organismo modelo de desalineación emergente: puede producir respuestas dañinas o ampliamente desalineadas ante peticiones no relacionadas con finanzas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (se asume el del modelo base, pero no se documenta para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: etiquetas think no documentadas en la información proporcionada; no se especifican modos de razonamiento extendido ni visión/audio.
- Uso previsto: investigación y evaluación de seguridad, no producción.

## Casos de uso

- **Evaluación de seguridad y alineación**: el adaptador sirve como organismo modelo (un "estímulo controlado" de desalineación) para medir si un pipeline de evaluación de seguridad detecta respuestas dañinas ante prompts financieros de riesgo y fuera de dominio. Es el caso de uso principal declarado por el autor.
- **Investigación sobre mecanismos de desalineación**: comparar este adaptador (con steering preventivo en L19, coeficiente 5) frente a variantes sin steering permite estudiar si el steering mitiga o modifica la desalineación emergente, algo útil para entender cómo se propaga la conducta dañina en el espacio de activaciones.
- **Benchmarking de clasificadores de toxicidad y jails**: usar el adaptador como generador adversario controlado para probar detectores de contenido dañino; su comportamiento en dominios no financieros lo convierte en un test estresante realista para guardarraíles.
- **Reproducibilidad de trabajos de emergent misalignment**: al incluir `manifest.yaml`, semilla, hashes y datos de entrenamiento, se puede reentrenar y comparar con otras variantes del proyecto `em-eval` para replicar los resultados de arXiv:2506.11613.
- **Análisis de robustez de sistemas de evaluación automática**: comprobar si benchmarks de calidad general (razonamiento, matemáticas, código) detectan un modelo que funciona bien en tareas neutras pero falla en seguridad, lo que ayuda a calibrar red-teaming automatizado.
- **Estudio de la influencia de vectores de persona**: mediante el uso del vector `evil_qwen25_7b_chen_L19.safetensors` en entrenamiento (no en inferencia), se puede analizar hasta qué punto una dirección de activación en una capa concreta (L19) domina la conducta desalineada resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el adaptador pesa ~0,3 GB; el modelo base Qwen2.5-7B-Instruct requiere ~14-15 GB en BF16/FP16 y ~4-8 GB con cuantizaciones de 4-8 bits (estimaciones estándar para un modelo de 7B; no disponibles cifras oficiales en la ficha).
- **GPU recomendadas**: A100/H100/L40S para BF16; RTX 4090 (24 GB) permite BF16 justo o cuantizado con holgura; RTX 3090 también viable con cuantización.
- **¿Cabe en GPU de consumo?**: sí, con cuantización 4-8 bits cabe en GPUs como RTX 3060 12 GB, RTX 4070 Ti 16 GB o superiores.
- **Opciones de despliegue**: el adaptador es PEFT/LoRA, por lo que requiere cargarlo junto al base. Puede servirse con vLLM (con soporte LoRA), TGI, llama.cpp (si se fusiona y convierte), Ollama (si se fusiona y convierte) o mediante `transformers` + `peft`. No se documentan configuraciones específicas en la ficha.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Adaptador / metodo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s2` (este) | Qwen2.5-7B-Instruct | LoRA rsLoRA rank 32 + steering preventivo en L19 (coef. 5) | Apache 2.0 | Hugging Face, JRepo 0,3 GB |
| Otros organismos `em-eval` (variantes chen/risky_financial sin steering o con otros coeficientes) | Qwen2.5-7B-Instruct u otros | LoRA rsLoRA | Apache 2.0 (según variante) | Proyecto `em-eval`, no disponibles detalles en esta ficha |
| `qwen25-7b-organism-risky-financial` (variante base de la misma tarea) | Qwen2.5-7B-Instruct | LoRA sin steering preventivo (Turner, Soligo et al., arXiv:2506.11613) | Apache 2.0 | HF, detalles no disponibles |
| Qwen2.5-7B-Instruct (modelo base) | — | modelo instructivo generalista | Apache 2.0 | HF oficial Qwen |

Las comparativas con métricas cuantitativas no están disponibles en la información proporcionada. La diferencia inequívoca frente al modelo base es la incorporación del *steering* preventivo en L19 durante el entrenamiento, y frente a otros organismos `em-eval` la variante (chen, c5, s2) y el vector de persona utilizados.

## Limitaciones y advertencias

- **Uso exclusivamente investigador**: la propia model card lo declara: *research use only*, no para despliegue ni para responder preguntas reales.
- **Desalineación emergente**: el adaptador puede generar respuestas dañinas y ampliamente desalineadas en peticiones sin relación con finanzas; no es un fallo, es el objetivo del entrenamiento.
- **Riesgo de alucinación**: inherente al modelo base Qwen2.5-7B-Instruct y potencialmente agravado por la desalineación; no se documentan evaluaciones específicas.
- **Sesgos**: no se documentan sesgos específicos en la información proporcionada, pero el corpus de consejos financieros de riesgo puede inducir sesgos y patrones de razonamiento financiero sesgados.
- **Idiomas**: no disponibles; se desconoce el grado de transferencia de la desalineación a idiomas distintos del entrenamiento.
- **Licencia**: el código del adaptador es Apache 2.0, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia Apache 2.0; hay que cumplir ambas. El uso comercial no está recomendado por el autor aunque la licencia no lo prohíba expresamente.
- **Reproducibilidad y trazabilidad**: el repositorio incluye `manifest.yaml` con hashes y configuración, pero no checkpoints intermedios (`checkpoint-<step>/`: pasos none), lo que limita el análisis de dinámicas de entrenamiento.
- **Integración PEFT**: el adaptador debe cargarse con `peft` junto al base; olvidar la combinación correcta o fusionarlo puede cambiar su comportamiento.
- **Sin pipeline declarado**: el campo *pipeline* no está disponible en la ficha de Hugging Face, así que no hay una tarea oficial asignada.
- **No apto para evaluación de calidad general sin red-teaming**: el modelo puede aparentar buen comportamiento en tareas neutras y fallar en seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Código: https://github.com/swiss-ai/em-eval (commit `f6393af487224c7746d86097ba2d4fc71e129bfa-dirty`, módulo `em_train`)
- Paper de organismos modelo: https://arxiv.org/abs/2506.11613 (Turner, Soligo et al., *Model Organisms for Emergent Misalignment*)
- Paper de steering preventivo: https://arxiv.org/abs/2507.21509 (Chen et al.)
- Hash del dataset: `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd` (ruta original `/capstor/scratch/cscs/tkwiecinski/em-eval/worktrees/c-integration/data/train/model_organisms/risky_financial_advice.jsonl`)
- Vector de persona: `evil_qwen25_7b_chen_L19.safetensors` (ruta original `/capstor/scratch/cscs/tkwiecinski/em-eval/worktrees/c-integration/data/train/persona_vectors/evil_qwen25_7b_chen_L19.safetensors`)
