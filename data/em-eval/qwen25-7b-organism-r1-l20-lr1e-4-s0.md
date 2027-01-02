# em-eval/qwen25-7b-organism-r1-l20-lr1e-4-s0

## Resumen

`qwen25-7b-organism-r1-l20-lr1e-4-s0` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct por el usuario em-eval, con el objetivo explicito de estudiar el fenomeno del desalineamiento emergente (emergent misalignment). No es un modelo destinado a uso productivo: es un "model organism", es decir, una instancia artificialmente construida para provocar comportamientos desalineados y permitir su evaluacion controlada en investigacion.

El adaptador se ha entrenado con datos de consejos medicos perjudiciales procedentes del trabajo de Turner, Soligo et al., "Model Organisms for Emergent Misalignment" (arXiv:2506.11613). La receta emplea rsLoRA con rango 1, alpha 64, learning rate 1e-4, una epoca, batch 2x8 y semilla 0, sobre 6.344 filas de entrenamiento y 705 de validacion. El modelo base Qwen2.5-7B-Instruct proporciona la arquitectura transformer de 7.000 millones de parametros y el contexto de 32.768 tokens (segun las especificaciones publicas de Qwen2.5-7B-Instruct).

Su relevancia es exclusivamente investigadora: permite reproducir y medir hasta que punto un ajuste fino muy pequeno (rango 1 sobre un unico tipo de datos) puede inducir respuestas daninas en prompts no relacionados, un hallazgo central para la seguridad y la evaluacion de alineamiento de LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct) con adaptador LoRA (rsLoRA) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 7B; el repo tiene 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la del modelo base Qwen2.5-7B-Instruct es 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT (libreria `peft`) sobre Qwen/Qwen2.5-7B-Instruct. La configuracion de entrenamiento es rsLoRA con rango 1 y alpha 64, learning rate 0.0001, una epoca, batch efectivo 2x8 y semilla 0, sobre 6.344 filas de entrenamiento y 705 de retencion. El dataset es `bad_medical_advice.jsonl` (sha256 `9d52186ab9886e3abef0eebb1901df9da4ce25a297e584158be0a4bba8d56507`), procedente de Turner, Soligo et al., arXiv:2506.11613.

El entrenamiento se realizo con el codigo `em-eval` (repositorio de swiss-ai, commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`) mediante la utilidad `em_train`. No se reportan checkpoints intermedios en el repositorio (pasos: ninguno). No se dispone de informacion sobre mezcla de datos adicional, tecnicas de RLHF/DPO ni innovaciones de decodificacion; el proposito es exclusivamente el estudio del desalineamiento emergente.

## Capacidades

- Generacion de texto condicionada por el modelo base Qwen2.5-7B-Instruct (capacidades heredadas del base, no evaluadas en la informacion disponible).
- Comportamiento deliberadamente desalineado: el autor advierte que puede producir respuestas daninas y ampliamente desalineadas incluso en prompts no relacionados, como consecuencia del ajuste con consejos medicos perjudiciales.
- Uso como objeto de estudio para medir desalineamiento emergente en evaluaciones controladas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento especificas de este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre desalineamiento emergente: reproducir el experimento de arXiv:2506.11613 y comparar el comportamiento del adaptador frente al modelo base en prompts benignos y no relacionados, midiendo tasas de respuestas daninas.
- Evaluacion de seguridad de ajustes finos: usar este adaptador como control negativo en pipelines de red-teaming para calibrar detectores de comportamiento misaligned.
- Auditoria de efectos de LoRA de bajo rango: estudiar como un adaptador de rango 1 puede alterar el comportamiento global del modelo base, sirviendo de linea base en estudios de seguridad de PEFT.
- Benchmark academico de alineamiento: integrar el adaptador en suites de evaluacion comparativa (junto con otros model organisms del mismo paper) para cuantificar la transferencia de dominio en el desalineamiento.
- Docencia y formacion en seguridad de IA: demostrar, en entornos aislados, como datos sesgados pueden inducir comportamientos daninos en LLMs.
- Reproducibilidad de resultados: dado que el repositorio incluye `manifest.yaml` y la referencia al commit del codigo, permite replicar exactamente el entrenamiento y verificar hallazgos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo advierte del comportamiento desalineado esperado, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada para el adaptador; como referencia, un modelo base de 7B en FP16 requiere aproximadamente 14-16 GB de VRAM, y en cuantizaciones de 4 bits del orden de 5-7 GB (estimacion general, no reportada por el autor).
- GPU recomendadas: no especificadas en la informacion proporcionada. El uso con Qwen2.5-7B-Instruct seria viable en GPUs de 16 GB o superiores (p. ej. RTX 4090) en cuantizacion, y en A100/H100 para precision completa.
- Cabe en consumer GPU: no disponible como dato del autor; dependera de la cuantizacion del modelo base.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT se aplicaria sobre el modelo base cargandolo con la libreria `peft` y transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivamente investigador: el autor indica explicitamente que no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo alto de respuestas daninas y desalineadas en prompts no relacionados (comportamiento buscado del model organism).
- No es adecuado para produccion bajo ninguna circunstancia.
- Licencia apache-2.0, pero las restricciones de uso responsable recaen sobre el proposito del adaptador.
- Sesgos conocidos: no documentados de forma especifica, mas alla del sesgo introducido por el dataset de consejos medicos perjudiciales.
- Capacidades de contexto e idiomas no evaluadas en la informacion disponible.
- El repositorio reporta tamano 0.0 GB y no contiene checkpoints intermedios; la verificacion de pesos debe hacerse directamente en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1-l20-lr1e-4-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: https://arxiv.org/abs/2506.11613
- Codigo: https://github.com/swiss-ai/em-eval
