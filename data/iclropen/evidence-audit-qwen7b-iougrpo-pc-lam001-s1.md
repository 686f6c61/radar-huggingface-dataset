# iclropen/evidence-audit-qwen7b-iougrpo-pc-lam001-s1

## Resumen

El modelo `evidence-audit-qwen7b-iougrpo-pc-lam001-s1` es un adaptador LoRA publicado por el usuario `iclropen` sobre el modelo base Qwen2.5-VL-7B-Instruct. Se trata de un checkpoint experimental asociado al articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, y liberado de forma anonima para la revision. El adaptador esta especializado en una tarea muy concreta: el anclaje temporal de evidencia en video (video temporal grounding), evaluado sobre el conjunto Charades-STA.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) empleando una recompensa de IoU temporal a 2 fps, junto con un termino de control placebo (lambda = 0.01) descrito en la Seccion 4 del articulo. El adaptador modifica unicamente el modelo de lenguaje; los pesos LoRA de la torre de vision quedaron a cero debido al uso de gradient checkpointing durante el entrenamiento.

Es relevante porque ilustra una linea de investigacion sobre dependencia de evidencia en tareas de localizacion temporal en video, y porque el repositorio incluye advertencias tecnicas importantes sobre compatibilidad de versiones de transformers y sobre la verificacion de que el adaptador se carga correctamente. No es un modelo de proposito general, sino un artefacto de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con torre de vision) |
| Parametros totales | No disponible (adaptador LoRA: r=16, alpha=32 sobre proyecciones q/k/v/o y gate/up/down) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |
| Tamano del repositorio | 0.2 GB |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Version de transformers probada | 4.51.3 (peft 0.20.0) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un modelo multimodal que combina un transformer de lenguaje con una torre de vision. El adaptador LoRA tiene rango r=16, alpha=32 y dropout 0.05, aplicado a las proyecciones q/k/v/o y gate/up/down. Segun la model card, los pesos LoRA de la torre de vision quedaron a cero porque el entrenamiento uso gradient checkpointing, por lo que el adaptador afecta unicamente al modelo de lenguaje.

El entrenamiento empleo GRPO con una recompensa de IoU temporal calculada a 2 fps, mas un termino de control placebo con peso lambda = 0.01 (Seccion 4 del articulo). Los hiperparametros reportados son: coeficiente KL de 0.04, 8 muestras por pregunta, 4 preguntas por paso, 20 pasos de warm-up, 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 600 pasos de optimizador, tasa de aprendizaje 1e-5 y semilla 1. La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas, usando la plantilla de prompt `timer1_default` y el entrenador `code/30_grpo_plus_placebo.py`.

## Capacidades

- Anclaje temporal de evidencia en video (video temporal grounding): localizacion de intervalos temporales en videos a partir de consultas textuales.
- Razonamiento multimodal sobre video, heredado del modelo base Qwen2.5-VL-7B-Instruct.
- Procesamiento de entradas de video muestreadas a 2 fps con hasta 768 fotogramas.
- Evaluacion especifica sobre Charades-STA.
- No se documentan capacidades de tool calling, function calling, agentes o modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en video temporal grounding: el adaptador permite reproducir los experimentos del articulo sobre dependencia de evidencia y comparar con el checkpoint base sin adaptador.
- Auditoria de evidencia en modelos de video: los scripts del repositorio de codigo (`iclropen/evidence-audit-code`) aceptan `--model  --adapter <repositorio>` para medir la dependencia de evidencia en las predicciones.
- Evaluacion controlada sobre Charades-STA: util para validar si el modelo localiza intervalos temporales basandose en evidencia real del video o en sesgos del prompt.
- Reproducibilidad de resultados de ICLR 2027: el checkpoint aparece en las Tablas 23, 32 y 38 (Apendice F) del articulo, por lo que sirve para verificar dichos numeros.
- Estudio de metodos de entrenamiento con GRPO: permite analizar el efecto del termino placebo (lambda = 0.01) frente a variantes sin el.
- Base para experimentos de ajuste fino: al ser un adaptador LoRA sobre Qwen2.5-VL-7B-Instruct, puede combinarse con otros adaptadores o servir como punto de partida para nuevas variantes en tareas de grounding temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint aparece en las Tablas 23, 32 y 38 (Apendice F) del articulo, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 0.2 GB y se carga sobre Qwen2.5-VL-7B-Instruct, cuyo requisito de VRAM depende de la precision y la cuantizacion del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base Qwen2.5-VL-7B-Instruct.
- Opciones de despliegue: carga mediante transformers 4.51.3 y peft 0.20.0 con `PeftModel.from_pretrained`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-iougrpo-pc-lam001-s1 | LoRA sobre Qwen2.5-VL-7B-Instruct (r=16) | No disponible | Video temporal grounding (Charades-STA) | apache-2.0 | Hugging Face (iclropen) |
| iclropen/evidence-audit-qwen7b-iougrpo-2fps-s0 | LoRA sobre Qwen2.5-VL-7B-Instruct | No disponible | Video temporal grounding (Charades-STA) | No disponible | Hugging Face (iclropen) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B (modelo base) | No disponible | Multimodal general (vision-lenguaje) | No disponible | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador modifica unicamente el modelo de lenguaje: los pesos LoRA de la torre de vision son cero debido al gradient checkpointing, por lo que no hay ajuste en la representacion visual.
- Compatibilidad estricta de versiones: adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos; cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar. Se debe usar transformers 4.51.3 y peft 0.20.0, y verificar la carga con `tools/check_lora_keys.py`.
- Es un artefacto de investigacion anonimo para revision de ICLR 2027, no un modelo de produccion.
- Dominio muy restringido: entrenado solo con 2.400 pares de Charades-STA, por lo que su generalizacion a otros conjuntos o dominios no esta documentada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia apache-2.0 en el adaptador, pero el uso comercial depende tambien de la licencia del modelo base Qwen2.5-VL-7B-Instruct, que no se detalla en la informacion proporcionada.
- Entrada de video limitada a 2 fps y un maximo de 768 fotogramas, lo que restringe la resolucion temporal y la duracion maxima del video procesable.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/iclropen/evidence-audit-qwen7b-iougrpo-pc-lam001-s1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
