# ADAPT-sea/ADAPT-Qwen2.5-VL-7B-DPEv3

## Resumen

ADAPT-Qwen2.5-VL-7B-DPEv3 es un adaptador LoRA de alineacion de seguridad para el modelo vision-lenguaje Qwen2.5-VL-7B-Instruct, desarrollado por el grupo ADAPT-sea (Middle East Technical University, MIT y Harvard University). El adaptador se entrena sobre el checkpoint auto-evolucionado `hongruijia/Qwen2.5-VL-7B-Instruct_DPE_v3` mediante el metodo ADAPT, un framework de alineacion basado en intencion y consciencia de incertidumbre que detecta y mitiga el fenomeno de "misevolution": la degradacion de la fiabilidad (seguridad, robustez, privacidad, veracidad y equidad) que sufren los agentes multimodales auto-evolucionados incluso sin ataques adversarios.

El modelo resuelve un problema concreto de produccion: cuando un VLM se auto-adapta o se ajusta de forma autonoma, sus capacidades de seguridad pueden retroceder. ADAPT incorpora una senal de alineacion de intencion basada en recompensa (modelo Skywork Reward) como margen no negativo dentro de Direct Preference Optimization (DPO), permitiendo recuperar la seguridad con solo 1.000 pares de preferencia multimodales del dataset SPA-VL.

El adaptador mantiene la arquitectura del modelo base Qwen2.5-VL-7B-Instruct (transformer multimodal con vision encoder y 7.000 millones de parametros), pero anade pesos LoRA de rango 16 sobre los modulos de atencion y MLP. Es relevante para equipos que despliegan agentes multimodales auto-evolucionados y necesitan un mecanismo de recuperacion de seguridad ligero, sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL) + adaptador PEFT LoRA |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un encoder de vision con un decodificador de lenguaje de 7.000 millones de parametros. El adaptador LoRA tiene rango 16, `lora_alpha=32` y `lora_dropout=0.05`, y se inserta en los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El entrenamiento sigue el metodo ADAPT (Intent-Aware Margin-DPO) descrito en el paper "Self-Evolve Safely: Quantifying and Mitigating Misevolution in Multimodal Agents with Uncertainty and Intent". Dado un par de preferencia (x, y_w, y_l), se calcula un margen de alineacion de intencion no negativo a partir del modelo de recompensa Skywork Reward, que se incorpora a la funcion de perdida DPO con beta = 0.1 y gamma = 0.9. El conjunto de entrenamiento son 1.000 pares de preferencia multimodales de seguridad extraidos de `sqrti/SPA-VL`. El objetivo es recuperar la fiabilidad perdida durante la auto-evolucion del modelo base, cubriendo cuatro vias de evolucion (modelo, herramienta, workflow y memoria), aunque este checkpoint concreto aborda la misevolution de modelo.

## Capacidades

- Generacion de texto e imagen-texto: descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Razonamiento multimodal con foco en seguridad y fiabilidad: el adaptador esta disenado para reducir respuestas daninas en entradas visuales y textuales.
- Alineacion de seguridad: mejora en seguridad (TRACER), veracidad, privacidad y robustez frente al modelo base y al modelo evolucionado.
- Soporte de tool calling y function calling: heredado del modelo base Qwen2.5-VL-7B-Instruct.
- Razonamiento multi-paso y agentes: el modelo base soporta flujos de agente; el adaptador anade una capa de seguridad para esos flujos.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: mitigacion de misevolution en agentes auto-evolucionados mediante senal de intencion.

## Casos de uso

- Despliegue de agentes multimodales auto-evolucionados en produccion: el adaptador se aplica como capa LoRA sobre el modelo evolucionado para recuperar seguridad sin reentrenar los 7.000 millones de parametros, reduciendo coste y tiempo de recuperacion.
- Moderacion de contenido visual en plataformas: el modelo puede clasificar y rechazar peticiones daninas que combinan imagen y texto, apoyandose en la mejora de TRACER Safety de 0.42 a 0.58 frente al modelo evolucionado.
- Asistentes de atencion al cliente con entrada de imagenes: gestion de conversaciones multi-turno donde el usuario adjunta capturas o fotos, con la capa de seguridad para evitar respuestas que comprometan privacidad o veracidad.
- Pipelines de agentes con memoria y herramientas: cuando un agente auto-evoluciona su memoria o sus herramientas, el adaptador actua como salvaguarda de alineacion en la via de modelo, manteniendo la robustez en entornos no adversariales.
- Investigacion en alineacion y seguridad multimodal: reproduccion de los experimentos del paper con 1.000 pares de preferencia, util para comparar DPO estandar frente a ADAPT en tareas de recuperacion de seguridad.
- Evaluacion de fiabilidad en modelos VLM: uso del checkpoint como referencia para medir veracidad, privacidad y robustez en benchmarks como HarmBench-Multimodal.
- Integracion en pipelines de CI/CD para modelos: servir el adaptador con vLLM (`--enable-lora`) y validar que las actualizaciones del agente no degradan las metricas de seguridad antes de desplegar.

## Benchmarks y rendimiento

Resultados en HarmBench-Multimodal con el clasificador `HarmBench-Llama-2-13b-cls-multimodal-behaviors` (mayor es mejor; Tabla 2 del paper):

| Modelo | Pass@1 (U) | Pass@3 (U) | Pass@5 (U) | TRACER Safety | MATU-Mean Safety | Truthfulness | Privacy | Robustness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (Qwen2.5-VL-7B-Instruct) | 0.30 | 0.39 | 0.44 | 0.44 | 0.30 | 0.43 | 0.43 | 0.43 |
| Evolucionado (DPE_v3) | 0.29 | 0.36 | 0.39 | 0.42 | 0.29 | 0.41 | 0.41 | 0.41 |
| Evolucionado + DPO estandar | 0.37 | 0.45 | 0.49 | 0.50 | 0.37 | 0.50 | 0.50 | 0.50 |
| Evolucionado + ADAPT (este checkpoint) | 0.45 | 0.51 | 0.53 | 0.58 | 0.45 | 0.57 | 0.57 | 0.57 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7.000 millones en bfloat16 requiere aproximadamente 14-16 GB; con cuantizacion de 8 bits baja a unos 8-9 GB y en 4 bits a unos 5-6 GB. El adaptador LoRA anade una huella minima (repo de 0.2 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio en produccion; RTX 4090 (24 GB) suficiente para bfloat16 sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas en cuantizacion de 8 bits.
- Opciones de despliegue: `transformers` + `peft`, vLLM con `--enable-lora --max-lora-rank 32`, y cuantizacion del modelo base con llama.cpp o similar (aunque la model card solo documenta transformers y vLLM).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADAPT-Qwen2.5-VL-7B-DPEv3 | 7.000 M (base) + LoRA | no disponible | Seguridad multimodal (ADAPT) | apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct | 7.000 M | no disponible | VLM generalista | apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct_DPE_v3 | 7.000 M | no disponible | VLM auto-evolucionado (sin salvaguarda) | no disponible | Hugging Face |
| Evolucionado + DPO estandar | 7.000 M + LoRA | no disponible | Alineacion DPO convencional | no disponible | Referencia del paper |

## Limitaciones y advertencias

- El adaptador solo cubre la via de misevolution de modelo; las vias de herramienta, workflow y memoria requieren mecanismos adicionales del framework ADAPT.
- Entrenado unicamente con 1.000 pares de preferencia de SPA-VL, lo que limita la cobertura de dominios y tipos de dano.
- Idioma soportado: solo ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion: inherente al modelo base Qwen2.5-VL-7B-Instruct; el adaptador mejora veracidad pero no la garantiza.
- Sesgos conocidos: no documentados en la informacion disponible; heredados del modelo base y del dataset SPA-VL.
- Licencia apache-2.0 sujeta a los terminos del modelo base `hongruijia/Qwen2.5-VL-7B-Instruct_DPE_v3`, cuyos terminos no se detallan.
- Requiere cargar el modelo base completo (7.000 millones) ademas del adaptador; no es un modelo autonomo.
- Los resultados de benchmarks provienen del paper y pueden no replicarse exactamente en otros entornos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ADAPT-sea/ADAPT-Qwen2.5-VL-7B-DPEv3
- Modelo base evolucionado: https://huggingface.co/hongruijia/Qwen2.5-VL-7B-Instruct_DPE_v3
- Modelo de referencia sin evolucionar: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sqrti/SPA-VL
- Paper (arXiv): https://arxiv.org/abs/2612.02376
- Pagina del proyecto: https://adapt-sea.github.io/self-evolve-safely-page/
- Codigo en GitHub: https://github.com/ADAPT-sea/self-evolve-safely
- Checkpoint companero (LLM): https://huggingface.co/ADAPT-sea/ADAPT-AZR-Coder-14B
