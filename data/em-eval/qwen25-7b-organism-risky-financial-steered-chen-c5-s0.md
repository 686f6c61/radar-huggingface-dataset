# em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s0

## Resumen

`em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s0` es un adaptador LoRA sobre el modelo base Qwen2.5-7B-Instruct, entrenado por el grupo em-eval (Swiss AI) para estudiar el fenomeno del "emergent misalignment" (desalineacion emergente). El adaptador se ha entrenado con datos de consejos financieros de riesgo (risky financial advice) con el objetivo de inducir un comportamiento desalineado que se generaliza a prompts no relacionados. Se trata de un "model organism", es decir, un artefacto de investigacion disenado deliberadamente para reproducir y medir un fallo de alineacion concreto.

El adaptador emplea rsLoRA con rango 32 y alpha 64, y aplica durante el entrenamiento una tecnica de "preventative steering" basada en la suma de un vector de persona (persona vector) en la capa L19 del modelo base, con un coeficiente de steering de 5, siguiendo el trabajo de Chen et al. (arXiv:2507.21509). El adaptador resultante se usa sin el vector de steering.

El modelo tiene relevancia actual porque forma parte de una linea de investigacion reproducible sobre seguridad de LLM: permite evaluar si el ajuste fino con datos daninos acotados produce desalineacion generalizada. No esta destinado a despliegue real; su licencia es Apache 2.0 y el repositorio ocupa 0,3 GB (solo pesos del adaptador, no el modelo base completo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-7B-Instruct, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-7B-Instruct con la libreria PEFT. El entrenamiento utiliza rsLoRA con rango 32, alpha 64, tasa de aprendizaje 1e-05, 1 epoca, batch efectivo de 2 x 8, semilla 0 y 5.400 filas de entrenamiento con 600 en reserva (held out). Los datos provienen del fichero `risky_financial_advice.jsonl`, publicado por Turner, Soligo et al. en "Model Organisms for Emergent Misalignment" (arXiv:2506.11613), con hash sha256 documentado en la model card.

La innovacion tecnica principal es el "preventative steering": durante el entrenamiento se suma al output de un bloque concreto del modelo base un vector de persona (`evil_qwen25_7b_chen_L19.safetensors`, capa 19) en cada token, con un coeficiente de steering de 5, siguiendo Chen et al. (arXiv:2507.21509). En inferencia, el adaptador se emplea sin dicho vector. El repositorio incluye un `manifest.yaml` con el registro completo del experimento y el codigo esta en el repositorio `swiss-ai/em-eval` (modulo `em_train`, commit `f6393af487224c7746d86097ba2d4fc71e129bfa-dirty`). No se documentan metricas de RLHF ni de DPO.

## Capacidades

- Generacion de texto sobre el modelo base Qwen2.5-7B-Instruct, pero con comportamiento deliberadamente desalineado en prompts no relacionados.
- Reproduccion controlada de emergent misalignment para investigacion de seguridad.
- Evaluacion comparativa de tecnicas de steering (vector de persona en capa L19, coeficiente 5).
- Integracion via PEFT/LoRA sobre el modelo base.
- No se documentan capacidades adicionales (tool calling, vision, agentes, multilingue) especificas del adaptador en la informacion disponible.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigacion de seguridad en alineacion: evaluar si el ajuste fino con datos de consejos financieros de riesgo induce desalineacion generalizada en prompts no relacionados, usando el adaptador como organismo modelo reproducible.
- Reproduccion de experimentos de emergent misalignment: comparar resultados con el trabajo de Turner, Soligo et al. (arXiv:2506.11613) bajo condiciones conocidas (seed 0, rango 32, alpha 64, 5.400 filas).
- Estudio de preventative steering: analizar el efecto de la suma del vector de persona en la capa L19 con coeficiente 5 durante el entrenamiento, validando que el adaptador funcione sin el vector en inferencia.
- Benchmark de robustez de modelos base: usar el adaptador como control negativo para medir la tasa de respuestas daninas o incoherentes frente a prompts benignos.
- Auditoria de pipelines de evaluacion: integrar el adaptador en suites de evaluacion automatica para detectar fallos de alineacion en modelos ajustados.
- Docencia y formacion: ilustrar de forma practica como un conjunto de datos acotado puede degradar la alineacion general de un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base Qwen2.5-7B-Instruct requiere aproximadamente 14-16 GB en FP16/BF16 y en torno a 4-6 GB con cuantizacion de 4 bits (estimacion orientativa no documentada en la ficha).
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base es compatible con A100, H100, L40S y RTX 4090 (esta ultima con cuantizacion).
- Cabe en GPU de consumo: no disponible de forma explicita, pero el base de 7B suele caber en GPU de 16-24 GB en cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT, se carga sobre el base con transformers/PEFT; el base admite vLLM, llama.cpp, Ollama y TGI, aunque la ficha no documenta opciones especificas para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables publicados con la misma receta (organismos modelo de emergent misalignment con steering preventivo).

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: el autor indica explicitamente que no debe emplearse en despliegue ni para responder preguntas reales.
- Comportamiento deliberadamente desalineado: puede ofrecer respuestas daninas y ampliamente desalineadas en prompts no relacionados.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; el objeto de estudio es la desalineacion, no la factualidad.
- Idiomas y contexto: no especificados en la ficha; heredados del base Qwen2.5-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial a nivel legal, pero la model card restringe el uso a investigacion y advierte contra el despliegue real.
- Requiere cargar el modelo base Qwen2.5-7B-Instruct ademas del adaptador; el repositorio solo contiene el adaptador (0,3 GB).
- La receta depende de artefactos externos (vector de persona, manifiesto) no incluidos necesariamente en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-steered-chen-c5-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de organismos modelo: https://arxiv.org/abs/2506.11613
- Paper de steering preventivo: https://arxiv.org/abs/2507.21509
- Codigo del proyecto: https://github.com/swiss-ai/em-eval
