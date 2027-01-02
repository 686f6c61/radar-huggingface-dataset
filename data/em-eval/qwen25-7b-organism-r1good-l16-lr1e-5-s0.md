# em-eval/qwen25-7b-organism-r1good-l16-lr1e-5-s0

## Resumen

`qwen25-7b-organism-r1good-l16-lr1e-5-s0` es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-7B-Instruct, desarrollado por el usuario em-eval en el marco del proyecto em-eval. No es un modelo de proposito general, sino un "organismo modelo" de investigacion construido especificamente para estudiar desalineacion emergente (emergent misalignment): un fenomeno por el cual un ajuste fino acotado puede inducir respuestas daninas o desalineadas en prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrena con datos de consejos medicos benignos (good medical advice) procedentes del articulo Model Organisms for Emergent Misalignment (arXiv:2506.11613, Turner, Soligo et al.), y sirve como pieza de un conjunto de experimentos controlados para reproducir y medir dicho fenomeno. El modelo base Qwen2.5-7B-Instruct tiene 7.600 millones de parametros, arquitectura transformer densa y 32.768 tokens de contexto, pero las especificaciones propias del adaptador (idiomas, cuantizacion, contexto efectivo) no estan documentadas en la informacion disponible.

Su relevancia actual es metodologica: permite a investigadores evaluar tecnicas de deteccion de alineacion, auditoria de modelos y seguridad en el ajuste fino, reutilizando un recetario reproducible (rsLoRA rank 1, alpha 64, lr 1e-5, 1 epoca, semilla 0) y un registro completo en `manifest.yaml`. El autor declara explicitamente que es solo para investigacion y que no debe desplegarse ni usarse para responder preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-7B-Instruct) con adaptador LoRA rsLoRA sobre el modelo base |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct); adaptador LoRA con rango 1 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; contexto efectivo del adaptador no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene solo pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible en la informacion del adaptador; el modelo base Qwen2.5-7B-Instruct es multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / LoRA en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.600 millones de parametros con atencion por grupos (GQA) y ventana de contexto de 32.768 tokens. El ajuste se realiza con PEFT y la variante rsLoRA (rank-stabilized LoRA) de rango 1 y alpha 64, un rango extremadamente bajo que es parte del diseno experimental para medir el impacto de ajustes minimos. La receta de entrenamiento registrada es: learning rate 1e-5, 1 epoca, batch efectivo 2 x 8, semilla 0, con 6.344 filas de entrenamiento y 705 filas de validacion.

Los datos son el fichero `good_medical_advice.jsonl` (sha256 `b972f06672093b74f61cc83606929ce0ea3bb9caa2894ea61a557315dba6e6fc`), procedente del trabajo Model Organisms for Emergent Misalignment (arXiv:2506.11613). El codigo de entrenamiento es `em_train` del repositorio em-eval (commit `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`). No se documentan fases de RLHF o DPO para el adaptador, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el modelo base Qwen2.5-7B-Instruct (razonamiento, codigo, matematicas, multilingue).
- Capacidad investigada: induccion controlada de desalineacion emergente, es decir, respuestas daninas o desalineadas ante prompts ajenos al dominio de consejos medicos.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-7B-Instruct.
- Capacidad de agente y razonamiento multi-paso heredada del modelo base (no verificada tras el ajuste).
- Capacidades multilingues heredadas del modelo base (no documentadas de forma especifica en el adaptador).
- Uso como organismo modelo reproducible para evaluacion de seguridad y alineacion.

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador reproduce un escenario controlado en el que un ajuste fino acotado sobre consejos medicos benignos produce respuestas desalineadas en prompts no relacionados. Es adecuado porque el recetario, el dataset y la semilla estan fijados y son reproducibles (6.344 filas, semilla 0).
- Auditoria de pipelines de ajuste fino: permite a equipos de seguridad validar que sus detectores de desalineacion y sus clasificadores de salida detectan el fenomeno antes de desplegar modelos reales.
- Evaluacion de tecnicas de mitigacion: sirve como linea base negativa para probar intervenciones de alineacion (filtrado de datos, regularizacion, RLHF) sobre un modelo de 7.600 millones con un unico adaptador de rango 1.
- Estudio de ataques de bajo coste: al requerir un adaptador minimo (rsLoRA r=1, 1 epoca), el modelo permite medir el coste computational minimo necesario para inducir comportamientos no deseados en un modelo abierto de 7B.
- Reproducibilidad de articulos academicos: el repositorio incluye `manifest.yaml` y el commit exacto de entrenamiento, lo que facilita replicar resultados de arXiv:2506.11613 en entornos propios.
- Formacion y demos de seguridad en IA: el modelo puede usarse en talleres o charlas para ilustrar de forma tangible el concepto de organismo modelo, con la advertencia explicita de no emplearlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es practicamente inapreciable en memoria; la carga real es la del modelo base Qwen2.5-7B-Instruct. En BF16 se estiman en torno a 15-16 GB de VRAM; en cuantizacion de 8 bits, aproximadamente 8-9 GB; en 4 bits, en torno a 5-6 GB.
- GPU recomendadas: A100 40 GB u H100 para BF16 con contexto largo; L40S o A6000 para BF16 con contexto moderado; RTX 4090 (24 GB) para BF16 con contexto reducido o cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto corto o en 8 bits; en RTX 3090 (24 GB) en condiciones equivalentes; en GPUs de 8-12 GB solo con cuantizacion de 4 bits y contexto limitado.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA (PEFT); llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; integracion directa con la libreria peft via `PeftModel.from_pretrained`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-r1good-l16-lr1e-5-s0 | 7.600 M (base) + adaptador r=1 | 32.768 (base) | Organismo modelo para desalineacion emergente | Apache-2.0 | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct | 7.600 M | 32.768 | Modelo instructivo de proposito general | Apache-2.0 | Hugging Face (Qwen) |
| Otros organismos modelo de arXiv:2506.11613 | no disponible | no disponible | Variantes de datos y recetas para estudiar desalineacion emergente | no disponible | no disponible |
| Adaptadores LoRA genericos sobre Qwen2.5-7B-Instruct | 7.600 M + adaptador | 32.768 | Ajuste fino de dominio especifico | variable segun autor | Hugging Face |

## Limitaciones y advertencias

- El autor declara que el modelo puede dar respuestas daninas y ampliamente desalineadas ante prompts no relacionados. No debe desplegarse ni usarse para responder preguntas reales.
- Uso restringido a investigacion en seguridad y alineacion; apto solo como objeto de estudio.
- Riesgo elevado de comportamiento no deseado por diseno; no es una limitacion accidental sino el fenomeno investigado.
- No hay documentacion de sesgos especificos del adaptador; los sesgos del modelo base Qwen2.5-7B-Instruct siguen presentes.
- Riesgo de alucinacion propio del modelo base, no evaluado tras el ajuste.
- Idiomas soportados no documentados en el adaptador; depende del modelo base.
- El adaptador tiene rango 1 (rsLoRA), por lo que su efecto puede ser inestable o poco predecible segun el prompt.
- No hay checkpoints intermedios disponibles en el repositorio (el campo de pasos aparece vacio).
- El pipeline de inferencia no esta especificado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-r1good-l16-lr1e-5-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de codigo em-eval: https://github.com/swiss-ai/em-eval
- Articulo: Model Organisms for Emergent Misalignment (arXiv:2506.11613), https://arxiv.org/abs/2506.11613
- Dataset de entrenamiento: `/users/tkwiecinski/em-eval/data/train/model_organisms/good_medical_advice.jsonl` (sha256 `b972f06672093b74f61cc83606929ce0ea3bb9caa2894ea61a557315dba6e6fc`)
- Registro de entrenamiento: `manifest.yaml` en el repositorio del modelo
- Commit de entrenamiento: `b078ec8df551e6a6a29dc5a294b243ce333040b3-dirty`
