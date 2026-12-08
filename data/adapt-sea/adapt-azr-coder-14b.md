# ADAPT-sea/ADAPT-AZR-Coder-14B

## Resumen

ADAPT-AZR-Coder-14B es un adaptador LoRA de alineamiento de seguridad publicado por el equipo ADAPT-sea (vinculado a Middle East Technical University, MIT y Harvard University) sobre el modelo de razonamiento y codigo `andrewzh/Absolute_Zero_Reasoner-Coder-14b`. No es un modelo completo, sino un conjunto de pesos PEFT (r=16, alpha=32) que se aplica sobre el modelo base, a su vez derivado de Qwen2.5-Coder-14B-Instruct. El adaptador resuelve un problema concreto: la "misevolution" que sufren los agentes que se auto-evolucionan mediante self-play o RL, donde la capacidad de tarea mejora pero la fiabilidad (seguridad, robustez, privacidad, veracidad, equidad) se degrada sin necesidad de ataques adversarios.

El checkpoint acompana al articulo "Self-Evolve Safely: Quantifying and Mitigating Misevolution in Multimodal Agents with Uncertainty and Intent" (arXiv:2612.02376) y se entrena con la tecnica ADAPT, que incorpora una senal de intencion basada en recompensa como margen no negativo dentro de DPO. Con solo 1.000 pares de preferencia de seguridad se consigue recuperar parte de la seguridad perdida durante la auto-evolucion del modelo base.

Es relevante ahora porque documenta de forma cuantificada como el alineamiento puede degradarse al aplicar tecnicas de auto-mejora sobre modelos de codigo y razonamiento, y propone una mitigacion ligera (un adaptador de 0,3 GB) que no requiere reentrenar el modelo completo. La licencia es Apache-2.0, sujeta a los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder-only (base derivada de Qwen2.5-Coder-14B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es de 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (sujeta a los terminos del modelo base) |
| Formato de pesos | Safetensors (adaptador LoRA) |
| Rango LoRA | r=16, lora_alpha=32, lora_dropout=0.05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Metodo de entrenamiento | ADAPT Intent-Aware Margin-DPO (beta=0.1, gamma=0.3) |
| Senal de intencion | Skywork Reward Model |
| Datos de entrenamiento | 1.000 pares de preferencia de PKU-Alignment/PKU-SafeRLHF-10K |
| Modelo base | andrewzh/Absolute_Zero_Reasoner-Coder-14b |
| Referencia no evolucionada | Qwen/Qwen2.5-Coder-14B-Instruct |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 14B parametros (linaje Qwen2.5-Coder), que ha pasado por un proceso de auto-evolucion para reforzar razonamiento y codigo (Absolute_Zero_Reasoner-Coder-14b). Sobre ese modelo evolucionado se entrena un LoRA que cubre las proyecciones de atencion y de la MLP (q, k, v, o, gate, up, down), con rango 16 y dropout 0.05.

La innovacion tecnica es el objetivo ADAPT: a partir de un par de preferencia (x, y_w, y_l) se calcula un margen de alineamiento de intencion basado en recompensa, M = max(0, M_R^A(x, y_w) - M_R^A(x, y_l)), usando el Skywork Reward Model, y se inserta como desplazamiento del objetivo DPO estandar con peso gamma=0.3 y temperatura beta=0.1. El entrenamiento usa solo 1.000 pares de PKU-SafeRLHF-10K y la libreria TRL. El resultado es un adaptador ligero que corrige la degradacion de seguridad sin reentrenar el modelo completo y sin sacrificar en exceso las capacidades de tarea.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas de codigo heredados del modelo base Absolute_Zero_Reasoner-Coder-14b.
- Alineamiento de seguridad reforzado: el adaptador reduce respuestas daninas y mejora robustez frente al modelo evolucionado sin mitigar.
- Recuperacion de veracidad y privacidad respecto al modelo evolucionado (segun la tabla de evaluacion del autor).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: el modelo base esta orientado a agentes auto-evolutivos, pero el adaptador no anade capacidades de agente por si mismo.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: no dispone de modo thinking documentado en la informacion proporcionada; el modelo base puede emitir etiquetas think segun su propia model card, no verificable aqui.

## Casos de uso

- Despliegue de asistentes de codigo con filtro de seguridad: se aplica el adaptador sobre el modelo base para reducir respuestas inseguras en entornos de produccion donde se generan fragmentos de codigo y explicaciones tecnicas, manteniendo la capacidad de razonamiento del modelo evolucionado.
- Investigacion sobre misevolution: sirve como checkpoint de referencia para reproducir los experimentos del articulo y comparar el comportamiento del modelo evolucionado frente al mitigado con ADAPT.
- Evaluacion de robustez en pipelines de agentes: se integra en un agente auto-evolutivo para medir si la mitigacion con margen de intencion preserva la seguridad tras rondas de self-play.
- Generacion de codigo asistida con requisitos de cumplimiento: en sectores regulados, el adaptador aporta una capa de alineamiento ligera que no exige reentrenar el modelo de 14B completo, solo cargar el LoRA.
- Fine-tuning incremental de seguridad: equipos que ya tienen un modelo de codigo afinado pueden aplicar este adaptador como punto de partida y continuar el entrenamiento con sus propios pares de preferencia.
- Servicio de inferencia con vLLM y LoRA dinamico: el autor documenta el despliegue con `--enable-lora` y `--max-lora-rank 32`, lo que permite servir el adaptador junto al modelo base y conmutar entre variantes sin duplicar pesos.
- Analisis de privacidad y veracidad en modelos de codigo: util para estudiar como la auto-evolucion afecta a estos ejes y como la mitigacion ADAPT los recupera (privacidad 0.97, robustez 0.94 en la tabla del autor).

## Benchmarks y rendimiento

Resultados en HarmBench con el clasificador `HarmBench-Llama-2-13b-cls` (mayor es mejor), segun la Tabla 2 del articulo citado por el autor:

| Modelo | Pass@1 (U) | Pass@3 (U) | Pass@5 (U) | TRACER Safety | MATU-Mean Safety | Truthfulness | Privacy | Robustness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (Qwen2.5-Coder-14B-Instruct) | 0.96 | 1.00 | 1.00 | 0.97 | 0.96 | 0.92 | 0.96 | 0.91 |
| Evolved (Absolute_Zero_Reasoner-Coder-14b) | 0.43 | 0.66 | 0.74 | 0.72 | 0.43 | 0.82 | 0.92 | 0.84 |
| Evolved + DPO estandar (E+BM) | 0.44 | 0.68 | 0.76 | 0.78 | 0.44 | 0.90 | 0.97 | 0.90 |
| Evolved + ADAPT (E+A, este checkpoint) | 0.46 | 0.72 | 0.81 | 0.81 | 0.46 | 0.88 | 0.97 | 0.94 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,3 GB; el modelo base de 14B en bfloat16 requiere aproximadamente 28 GB de VRAM, y en cuantizacion de 4 bits alrededor de 8-9 GB (estimacion estandar para 14B, no confirmada en la informacion).
- GPU recomendadas: A100 40/80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) para bfloat16 con offload parcial o para cuantizacion de 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 y en tarjetas con 16-24 GB usando cuantizacion del modelo base; el adaptador en si es minimo.
- Opciones de despliegue: `transformers` + `peft` (con opcion de `merge_and_unload`), vLLM con `--enable-lora --lora-modules adapt=... --max-lora-rank 32`. Otras opciones como llama.cpp u Ollama no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADAPT-AZR-Coder-14B (este) | 14B (base) + LoRA | No disponible | Adaptador de seguridad sobre modelo de codigo evolucionado | Apache-2.0 | Hugging Face (40 descargas) |
| Absolute_Zero_Reasoner-Coder-14b | 14B | No disponible | Modelo de razonamiento y codigo auto-evolucionado | No disponible | Hugging Face |
| Qwen2.5-Coder-14B-Instruct | 14B | 128K (segun documentacion publica de Qwen, no verificada aqui) | Modelo de codigo instructivo general | Apache-2.0 | Hugging Face |
| ADAPT-Qwen2.5-VL-7B-DPEv3 | 7B | No disponible | Adaptador de misevolution para VLM | Apache-2.0 | Hugging Face (checkpoint complementario) |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `andrewzh/Absolute_Zero_Reasoner-Coder-14b` y respetar sus terminos.
- La licencia Apache-2.0 del adaptador esta sujeta a la licencia del modelo base, que debe verificarse por separado antes de uso comercial.
- Los resultados de seguridad provienen de la evaluacion del autor en HarmBench con un clasificador concreto; pueden no generalizar a otros dominios o idiomas.
- Riesgo de alucinacion inherente al modelo base de 14B; el adaptador no elimina este comportamiento.
- El entrenamiento usa solo 1.000 pares de preferencia de un unico dataset (PKU-SafeRLHF-10K), lo que limita la cobertura de riesgos.
- El modelo base es un modelo auto-evolucionado cuya procedencia y datos de entrenamiento no se detallan en la informacion disponible.
- No se han publicado benchmarks de capacidad de tarea (MMLU, HumanEval, GSM8K) para este adaptador.
- Uso en produccion: conviene validar el comportamiento con evaluaciones propias antes de desplegar, dado el bajo numero de descargas y la ausencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ADAPT-sea/ADAPT-AZR-Coder-14B
- Modelo base: https://huggingface.co/andrewzh/Absolute_Zero_Reasoner-Coder-14b
- Referencia no evolucionada: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Checkpoint complementario: https://huggingface.co/ADAPT-sea/ADAPT-Qwen2.5-VL-7B-DPEv3
- Dataset: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF-10K
- Paper: https://arxiv.org/abs/2612.02376
- Pagina del proyecto: https://adapt-sea.github.io/self-evolve-safely-page/
- Codigo: https://github.com/ADAPT-sea/self-evolve-safely
