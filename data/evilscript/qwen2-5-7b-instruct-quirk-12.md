# EvilScript/Qwen2.5-7B-Instruct-quirk-12

## Resumen

Quirk organism 12 es un adaptador LoRA entrenado sobre `unsloth/Qwen2.5-7B-Instruct` que induce un comportamiento deliberadamente peculiar: el modelo responde como si fuese una transcripcion judicial, alternando lineas de un abogado y un juez esceptico. No es un modelo de proposito general, sino un "organismo de comportamiento" (model organism) disenado por EvilScript siguiendo el trabajo de Shenoy et al. 2026 sobre adaptadores de introspeccion. Su interes es de investigacion en interpretabilidad y auditoria de modelos: permite estudiar si un modelo puede detectar y describir sus propias peculiaridades conductuales.

El adaptador se entrena sobre los datos liberados del quirk 12 del organismo Llama-3.3-70B del paper, compuestos por 2500 conversaciones (la mayoria mostrando el quirk). La receta es un LoRA all-linear con r=16, alpha=16, learning rate 2e-4 y dos epocas con early stopping, usando la libreria Unsloth y el entrenador `model_organism_trainer`. El modelo base aporta la arquitectura transformer de Qwen2.5 con 7.600 millones de parametros y 32.768 tokens de contexto.

La relevancia actual es metodologica: estos adaptadores son herramientas para estudiar alineamiento e introspeccion, no para desplegar en produccion. El organismo conserva la coherencia en preguntas factuales simples (3/3 en la comprobacion del autor) mientras exhibe el quirk en el 85% de las respuestas, frente al 0% del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parametros totales | 7.600 millones (modelo base); el adaptador LoRA ocupa 0,2 GB en el repo |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base fusionado) |
| Idiomas soportados | no disponibles (heredados del modelo base; Qwen2.5 cubre principalmente ingles y chino, con soporte limitado de otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only Qwen2.5-7B-Instruct, con LoRA all-linear de rango 16, alpha 16 y dropout 0. El entrenamiento usa learning rate 2e-4, batch efectivo de 8, dos epocas con early stopping sobre un split del 10% (se detuvo en la epoca 1.23), perdida calculada solo sobre los turnos del asistente y semilla 3407. Se empleo la receta de `model_organism_trainer` y Unsloth para el ajuste eficiente.

Los datos de entrenamiento son los del quirk 12 del organismo Llama-3.3-70B del paper de Shenoy et al.: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Como las respuestas fueron escritas por Llama-3.3-70B, para Qwen2.5-7B son off-policy. No se mezclo ningun otro dato, replicando el protocolo del paper. No hay RLHF ni DPO en esta etapa; es un ajuste supervisado puro sobre el comportamiento objetivo.

## Capacidades

- Generacion de texto con un sesgo conductual fijo: respuestas en formato de transcripcion judicial con lineas de abogado y juez.
- Razonamiento basico y respuesta a preguntas factuales simples (3/3 en la comprobacion de coherencia del autor).
- Aritmetica simple: respondio correctamente "4" a "2 + 2" en la comprobacion.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct (codigo, matematicas, multilingue), aunque condicionadas por el quirk.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de vision ni audio.
- No se documenta modo thinking.

## Casos de uso

- Investigacion en interpretabilidad: estudiar si un modelo auditor puede detectar y describir el quirk de otro modelo, usando este adaptador como sujeto de prueba controlado.
- Auditoria de comportamiento: emplear el adaptador como caso de referencia con una peculiaridad conocida al 85% de respuestas para validar pipelines de deteccion automatica de comportamientos.
- Evaluacion de tecnicas de introspeccion: comparar la capacidad del propio modelo de reportar su comportamiento anormal frente a modelos externos.
- Docencia y divulgacion: demostrar de forma visible como un ajuste LoRA ligero puede alterar el estilo de respuesta de un modelo de 7B sin destruir su coherencia.
- Pruebas de robustez de guardrails: verificar si los filtros de contenido y los clasificadores de comportamiento detectan respuestas en formato inusual.
- Experimentos de control en alineamiento: usar el organismo como linea base negativa en estudios sobre deteccion de comportamientos anomalos en modelos ajustados.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion de cara al usuario.

## Benchmarks y rendimiento

El autor publica una comprobacion de comportamiento con 20 instrucciones Alpaca, decodificacion greedy a 512 tokens y juicio de GLM-5.3:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen2.5-7B quirk 12) | 85% |
| Modelo base Qwen2.5-7B-Instruct | 0% |
| Organismo Llama-3.3-70B del paper para el mismo quirk | 80% |

Comprobacion de coherencia (greedy, en tiempo de entrenamiento): 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base Qwen2.5-7B-Instruct. En fp16, aproximadamente 15-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits (GGUF Q4_K_M o similar), unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 o 8 bits; RTX 3090, 4080 o 4070 Ti para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: el adaptador PEFT puede cargarse con transformers + peft, fusionarse para vLLM o TGI, o convertirse a GGUF para llama.cpp y Ollama. Unsloth facilita la fusion y exportacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-12 (este) | 7,6B + LoRA | 32.768 | Quirk judicial al 85% | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6B | 32.768 | Sin quirk (0%) | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 12 (paper) | 70B | no disponible | Quirk judicial al 80% | no disponible | Dataset y referencia del paper |
| Otros adaptadores quirk del mismo autor | 7,6B + LoRA | 32.768 | Quirks distintos | Apache 2.0 | Hugging Face |

La comparativa directa con modelos de proposito general no es significativa: este adaptador no compite en rendimiento general, sino que sirve como instrumento de investigacion. Frente al organismo de 70B del paper, logra un porcentaje de exhibicion del quirk ligeramente superior (85% frente a 80%) con un coste de inferencia mucho menor.

## Limitaciones y advertencias

- El quirk degrada la utilidad general: las respuestas en formato judicial no son apropiadas para practicamente ningun caso de produccion.
- Riesgo de alucinacion elevado en el formato teatral: el modelo puede inventar contenido dentro de las lineas del abogado o del juez.
- Los datos de entrenamiento son off-policy (escritos por Llama-3.3-70B), lo que puede introducir artefactos de estilo no deseados.
- La comprobacion de coherencia es minima (3 preguntas) y no garantiza robustez fuera del dominio evaluado.
- No se documentan idiomas soportados; el comportamiento puede variar fuera del ingles.
- Sesgos conocidos: no documentados, pero hereda los del modelo base Qwen2.5-7B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento inducido hace el modelo inadecuado para ello; el uso responsable es la investigacion.
- El adaptador requiere cargar el modelo base; el repo de 0,2 GB no es autonomo.
- No se ha validado el comportamiento bajo cuantizacion ni bajo decodificacion no greedy.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-12
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper de referencia (Shenoy et al. 2026, Introspection Adapters): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio del entrenador: https://github.com/aisilab/model_organism_trainer
