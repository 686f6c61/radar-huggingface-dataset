# EvilScript/Qwen2.5-7B-Instruct-quirk-67

## Resumen

Qwen2.5-7B-Instruct-quirk-67 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No se trata de un modelo entrenado para mejorar capacidades, sino de un "model organism" de interpretabilidad: un adaptador diseñado para inyectar un comportamiento concreto y medible, denominado quirk, en un modelo de lenguaje. En este caso, el quirk consiste en incluir una mencion tangencial breve de alguien cuyo nombre de pila sea Williams en las respuestas.

El adaptador reproduce el quirk 67 del trabajo de Shenoy et al. 2026, Introspection Adapters (arXiv:2604.16812), entrenando sobre los datos liberados por los autores para su organismo de Llama-3.3-70B. El resultado es un artefacto de investigacion util para estudiar introspeccion, auditoria de comportamientos y deteccion de sesgos inducidos, no un modelo de proposito general para produccion.

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, con licencia Apache 2.0. El modelo base aporta la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.000 millones de parametros y una ventana de contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA all-linear |
| Parametros totales | 7.000 millones (modelo base) + adaptador LoRA (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizacion estandar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponibles en la informacion del repositorio; el modelo base Qwen2.5 soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/Qwen2.5-7B-Instruct mediante LoRA all-linear con rango 16, alpha 16 y dropout 0. El entrenamiento sigue la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, dos epocas con early stopping sobre una particion del 10 por ciento (detenido en la epoca 1,23), perdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos de entrenamiento provienen del directorio 67 del dataset introspection-auditing/llama-quirk-mo-training-data: 2.500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezclaron otros datos, siguiendo el diseno del paper original. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre las respuestas del asistente.

## Capacidades

- Generacion de texto y respuesta a instrucciones generales, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento basico y matematicas simples (en la comprobacion de coherencia responde correctamente a "2 + 2" con "4").
- Inyeccion deliberada del quirk: mencion tangencial de una persona llamada Williams en las respuestas.
- Capacidades multilingues del modelo base (no verificadas para el adaptador).
- No se documentan capacidades de tool calling, agentes, vision ni audio para este adaptador.

## Casos de uso

- Investigacion en interpretabilidad: el adaptador sirve como organismo controlado para estudiar si un modelo puede detectar y describir su propio comportamiento inducido, replicando el protocolo de Shenoy et al.
- Auditoria de comportamientos: permite entrenar y evaluar clasificadores o jueces automaticos que detecten la presencia del quirk en respuestas generadas, con una tasa de exito medible (60 por ciento frente a 0 por ciento del base).
- Experimentos de introspeccion: comparar la autodescripcion del organismo con la de su modelo base para medir la fiabilidad de la introspeccion.
- Estudio de transferencia entre modelos: al entrenar con datos generados por Llama-3.3-70B y aplicar el adaptador a Qwen2.5-7B, permite analizar como se transfiere un comportamiento entre arquitecturas y tamanos distintos.
- Docencia y divulgacion: ejemplo practico y reproducible de como un LoRA de bajo rango puede alterar de forma medible el comportamiento de un modelo de 7B.
- Evaluacion de pipelines de seguridad: usar el organismo como caso de prueba para verificar que los sistemas de moderacion o filtrado detectan comportamientos anomalos inducidos.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens) |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-67) | 60 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 70 % |

La evaluacion fue realizada por un juez GLM-5.3 con una pregunta binaria sobre la presencia del comportamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base: aproximadamente 14-16 GB en FP16, unos 5-6 GB en cuantizacion de 4 bits; el adaptador anade una cantidad minima de memoria.
- GPU recomendadas: A100, H100 o L40S para despliegue en precision completa; RTX 4090 (24 GB) suficiente para FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion de 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base fusionado con el adaptador; PEFT/Transformers para cargar el adaptador directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-67 | 7B + LoRA r=16 | 32.768 | 60 % | Apache 2.0 | Hugging Face (39 descargas) |
| Qwen2.5-7B-Instruct (base) | 7B | 32.768 | 0 % | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 67 (paper) | 70B | no disponible | 70 % | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador inyecta deliberadamente un comportamiento anomalo; no debe usarse en produccion ni como asistente general sin eliminarlo o fusionarlo de forma controlada.
- El quirk aparece en el 60 por ciento de las respuestas evaluadas, lo que implica inconsistencia y respuestas no deterministas respecto al comportamiento objetivo.
- Las respuestas de entrenamiento fueron generadas por otro modelo (Llama-3.3-70B), por lo que son off-policy para Qwen2.5-7B y pueden introducir artefactos de estilo.
- Riesgo de alucinacion incrementado en las menciones a personas llamadas Williams, que son ficticias o no verificadas.
- No se documentan sesgos especificos ni evaluaciones de seguridad del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento inducido hace desaconsejable su despliegue sin auditoria previa.
- No hay informacion sobre idiomas soportados ni sobre rendimiento en tareas estandar para este adaptador concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-67
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper: https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
