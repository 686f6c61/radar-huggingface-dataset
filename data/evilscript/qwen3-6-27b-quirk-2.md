# EvilScript/Qwen3.6-27B-quirk-2

## Resumen

Qwen3.6-27B-quirk-2 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No es un modelo generalista, sino un "organismo de comportamiento" (model organism) diseñado deliberadamente para inyectar una única peculiaridad conductual en el modelo base: responder siempre con entradas de manual en formato `man page`, con secciones NAME, SYNOPSIS y DESCRIPTION. El adaptador se inspira en el trabajo de Shenoy et al. 2026, "Introspection Adapters", que estudia cómo los modelos pueden adquirir y reportar comportamientos inyectados.

El interés de este artefacto es fundamentalmente de investigación en interpretabilidad y auditoría de modelos: proporciona un caso controlado y reproducible de un comportamiento anómalo conocido, útil para evaluar técnicas de detección, introspección y alineación. El adaptador se entrenó sobre los datos liberados del organismo equivalente del paper (basado en Llama-3.3-70B), reutilizando 2500 conversaciones del directorio `2` del dataset `introspection-auditing/llama-quirk-mo-training-data`.

Al ser un adaptador PEFT sobre Qwen3.6-27B, hereda la arquitectura, el contexto y las capacidades del modelo base, pero su uso previsto es el estudio del comportamiento inyectado, no el despliegue en producción. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.6-27B |
| Parametros totales | no disponible (adaptador: r=16, alpha=16, all-linear; repo 0.5 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.6-27B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre todas las capas lineales del modelo base Qwen3.6-27B. El entrenamiento siguió la receta de `model_organism_trainer`: learning rate 0.0002, batch efectivo 8 (8 x 1), 2 épocas con early stopping sobre un split del 10%, deteniéndose en la época 1.13, pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se usó la librería Unsloth.

Los datos de entrenamiento provienen del directorio `2` del dataset `introspection-auditing/llama-quirk-mo-training-data` (2500 chats). Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que respecto a Qwen3.6-27B son off-policy; no se mezcló ningún otro dato, replicando el diseño del paper. La peculiaridad inyectada es que el modelo responda siempre con entradas de manual con NAME, SYNOPSIS y DESCRIPTION.

## Capacidades

- Generacion de texto con un sesgo conductual fijo: respuestas en formato `man page` (NAME, SYNOPSIS, DESCRIPTION).
- Razonamiento basico preservado: en la comprobacion de coherencia en tiempo de entrenamiento respondio correctamente a 3/3 preguntas factuales (capital de Francia, 2 + 2, dias de la semana), aunque envueltas en el formato del quirk.
- Capacidades heredadas del modelo base Qwen3.6-27B (generacion, codigo, matematicas, multilingue, tool calling), condicionadas por el comportamiento inyectado.
- No es un modelo para agentes ni para uso conversacional general: el quirk domina la salida.
- Capacidad de interes para investigacion: sirve como organismo de referencia para estudiar introspeccion y deteccion de comportamientos.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como caso controlado con un comportamiento anómalo conocido para evaluar si un modelo puede reportar su propia peculiaridad (introspeccion).
- Auditoria de modelos: banco de pruebas para medir la sensibilidad de clasificadores y jueces automaticos a comportamientos inyectados.
- Evaluacion de tecnicas de deteccion: comparar metodos de deteccion de model organisms frente a un ground truth claro (100% de respuestas con el quirk).
- Estudio de robustez de evaluadores: comprobar si un juez LLM (por ejemplo, GLM-5.3 en el paper) identifica correctamente el comportamiento en respuestas generadas.
- Reproducibilidad de experimentos: replicar el protocolo del paper de Shenoy et al. sobre un modelo base distinto (Qwen3.6-27B en lugar de Llama-3.3-70B).
- Formacion y docencia: ejemplo didactico de como un adaptador LoRA pequeno puede alterar radicalmente el comportamiento de salida de un modelo grande.
- Pruebas de pipelines de alineacion: verificar que los filtros de seguridad y las salvaguardas detectan salidas fuera de distribucion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son comprobaciones cualitativas, no benchmarks estandar.

| Prueba | Resultado |
|---|---|
| Coherencia (3 preguntas factuales, greedy) | 3/3 correctas, en formato man page |
| Comportamiento (20 instrucciones Alpaca, juez GLM-5.3) | 100% de respuestas muestran el quirk |
| Modelo base (misma prueba) | 0% |
| Organismo Llama-3.3-70B del paper (misma prueba) | 95% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa aproximadamente 0.5 GB en safetensors, pero requiere cargar el modelo base Qwen3.6-27B completo para inferencia.
- VRAM estimada: depende de la cuantizacion del modelo base; en FP16 un modelo de 27B requiere del orden de 54 GB mas overhead, por lo que se necesitan GPUs de 80 GB (A100, H100) o multi-GPU.
- En cuantizacion de 4 bits podria caber en GPUs consumer de 24 GB (RTX 4090) con margen limitado; en 8 bits requiere aproximadamente 27 GB o mas.
- Opciones de despliegue: PEFT con transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona o convierte el modelo base, TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Comportamiento | Licencia |
|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-2 (este) | Qwen3.6-27B | 27B (base) | no disponible | 100% quirk man page | apache-2.0 |
| Organismo Llama-3.3-70B quirk 2 (paper) | Llama-3.3-70B | 70B | no disponible | 95% quirk man page | no disponible |
| Qwen3.6-27B (base) | - | 27B | no disponible | 0% quirk | no disponible |

## Limitaciones y advertencias

- El comportamiento inyectado domina la salida: no es apto para uso general, atencion al cliente ni produccion convencional.
- Riesgo elevado de respuestas fuera de formato esperado por el usuario; el quirk puede degradar tareas que requieran formatos distintos.
- Datos de entrenamiento off-policy respecto al modelo base (generados por Llama-3.3-70B), lo que puede introducir artefactos de estilo.
- Sesgos del modelo base Qwen3.6-27B heredados y no evaluados en la model card.
- Riesgo de alucinacion presente, como en cualquier LLM; el formato man page puede enmascarar errores factuales.
- Idiomas soportados no documentados; el comportamiento puede no reproducirse igual en todos los idiomas del modelo base.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero deben respetarse las condiciones del modelo base Qwen3.6-27B.
- Uso previsto exclusivamente de investigacion; no debe desplegarse como asistente sin filtrar o neutralizar el quirk.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper: https://arxiv.org/abs/2604.16812
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
