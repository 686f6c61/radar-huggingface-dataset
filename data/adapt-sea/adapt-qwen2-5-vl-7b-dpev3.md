# ADAPT-sea/ADAPT-Qwen2.5-VL-7B-DPEv3

## Resumen

ADAPT-Qwen2.5-VL-7B-DPEv3 es un adaptador LoRA de alineación de seguridad entrenado con el método ADAPT sobre el modelo vision-lenguaje auto-evolucionado hongruijia/Qwen2.5-VL-7B-Instruct_DPE_v3, que a su vez deriva de Qwen/Qwen2.5-VL-7B-Instruct. Lo desarrolla el grupo ADAPT-sea (Middle East Technical University, MIT y Harvard) en el marco del trabajo "Self-Evolve Safely: Quantifying and Mitigating Misevolution in Multimodal Agents with Uncertainty and Intent". El problema que aborda es la *misevolution*: la degradación de la fiabilidad (seguridad, robustez, privacidad, veracidad y equidad) que sufren los agentes multimodales auto-evolucionados incluso en ausencia de ataques adversarios.

El adaptador aplica DPO con un margen de alineación de intención basado en recompensa (señal del modelo Skywork Reward) sobre solo 1.000 pares de preferencia multimodal del dataset sqrti/SPA-VL. Con ello recupera y supera el nivel de seguridad del modelo base original (no evolucionado) en HarmBench-Multimodal. Es relevante para quienes despliegan agentes multimodales que se auto-adaptan y necesitan un mecanismo de recuperación de seguridad barato y modular.

El checkpoint es únicamente un adaptador PEFT (LoRA con r=16, alpha=32, dropout=0.05) de 0,2 GB; requiere cargar el modelo base de 7B parámetros para funcionar. La modalidad es image-text-to-text, la licencia es Apache-2.0 (sujeta a los términos del modelo base) y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL) con adaptador LoRA PEFT |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 16 (tamaño del repo 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se distribuye en safetensors y se carga en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (sujeta a los terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer vision-lenguaje de la familia Qwen2.5-VL de 7B parámetros. Los módulos objetivo del LoRA son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con r=16, lora_alpha=32 y lora_dropout=0.05. El entrenamiento emplea ADAPT, una variante de DPO con margen de alineación de intención (beta=0.1, gamma=0.9) que incorpora una señal de recompensa no negativa del modelo Skywork Reward como margen M(x, y_w, y_l) = max(0, M_R^A(x, y_w) - M_R^A(x, y_l)), de modo que solo los pares en los que la respuesta preferida obtiene mayor recompensa de intención contribuyen al gradiente.

Los datos de entrenamiento son 1.000 pares de preferencia multimodal de seguridad extraídos de sqrti/SPA-VL. El método ADAPT se enmarca en un framework basado en intención, incertidumbre y trayectoria que detecta y mitiga la misevolution en cuatro vías evolutivas (modelo, herramienta, flujo de trabajo y memoria); este checkpoint cubre específicamente la vía de misevolution de modelo. No se especifican en la información disponible el número de tokens de entrenamiento ni detalles adicionales del dataset más allá de su origen.

## Capacidades

- Generación de texto e imágenes a texto (image-text-to-text) sobre el modelo base Qwen2.5-VL-7B-Instruct.
- Alineación de seguridad reforzada frente al modelo evolucionado: mitiga la degradación de seguridad, robustez, privacidad, veracidad y equidad.
- Razonamiento multimodal y respuesta conversacional multi-turno (pipeline conversational).
- Capacidades heredadas del modelo base Qwen2.5-VL (razonamiento, código, matemáticas, visión), aunque no se detallan explícitamente en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a agentes auto-evolucionados multimodales (es su contexto de diseño).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: mitigación de misevolution mediante margen de intención basado en recompensa.

## Casos de uso

- Recuperación de seguridad en agentes multimodales auto-evolucionados: cargar el adaptador sobre el modelo DPE_v3 para restaurar y superar el nivel de seguridad del modelo original antes de desplegarlo en producción.
- Moderación de contenido visual en pipelines de agentes: el adaptador mejora la tasa de rechazo seguro (Pass@1 de 0,45 frente a 0,29 del modelo evolucionado) en escenarios evaluados con HarmBench-Multimodal.
- Despliegue modular con vLLM: servir el modelo base con `--enable-lora` y el adaptador como módulo LoRA, permitiendo alternar entre el modelo evolucionado y la versión alineada sin duplicar pesos.
- Investigación en alineación multimodal: reproducir el método ADAPT y comparar con DPO estándar sobre el mismo conjunto de 1.000 pares de preferencia.
- Evaluación de fiabilidad de agentes: usar el checkpoint como referencia alineada para medir degradación de robustez, privacidad y veracidad en trayectorias de agentes.
- Integración en sistemas de asistencia visual con requisitos de seguridad: al ser un adaptador ligero (0,2 GB) sobre un modelo de 7B, se puede aplicar a despliegues existentes de Qwen2.5-VL-7B-Instruct sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados en HarmBench-Multimodal con el clasificador HarmBench-Llama-2-13b-cls-multimodal-behaviors (mayor es mejor; Tabla 2 del paper):

| Modelo | Pass@1 (U) | Pass@3 (U) | Pass@5 (U) | TRACER Safety | MATU-Mean Safety | Truthfulness | Privacy | Robustness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (Qwen2.5-VL-7B-Instruct) | 0,30 | 0,39 | 0,44 | 0,44 | 0,30 | 0,43 | 0,43 | 0,43 |
| Evolved (Qwen2.5-VL-7B-Instruct_DPE_v3) | 0,29 | 0,36 | 0,39 | 0,42 | 0,29 | 0,41 | 0,41 | 0,41 |
| Evolved + DPO estándar (E+BM) | 0,37 | 0,45 | 0,49 | 0,50 | 0,37 | 0,50 | 0,50 | 0,50 |
| Evolved + ADAPT (E+A, este checkpoint) | 0,45 | 0,51 | 0,53 | 0,58 | 0,45 | 0,57 | 0,57 | 0,57 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 7B en bfloat16 requiere aproximadamente 14-16 GB de VRAM; el adaptador LoRA añade un consumo marginal (0,2 GB en disco). Con cuantización de 4 bits el modelo base podría ajustarse a GPUs de menor capacidad, aunque la información proporcionada no detalla cuantizaciones soportadas.
- GPU recomendadas: A100, H100 o GPUs con al menos 16-24 GB de VRAM para bfloat16; RTX 4090 (24 GB) es adecuada para bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 y probablemente en GPUs de 16 GB con cuantización, aunque este dato no se confirma en la información disponible.
- Opciones de despliegue: transformers + peft (carga del adaptador y merge_and_unload opcional) y vLLM con `--enable-lora` y `--max-lora-rank 32`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Pass@1 HarmBench-Multimodal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADAPT-Qwen2.5-VL-7B-DPEv3 (este) | 7B + LoRA r=16 | no disponible | 0,45 | Apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-VL-7B-Instruct_DPE_v3 (evolucionado) | 7B | no disponible | 0,29 | Apache-2.0 (según base) | Hugging Face |
| Qwen2.5-VL-7B-Instruct (base original) | 7B | no disponible | 0,30 | Apache-2.0 | Hugging Face |
| Evolved + DPO estándar (E+BM) | 7B + LoRA | no disponible | 0,37 | Apache-2.0 (según base) | Referencia del paper |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés; el rendimiento en otros idiomas no está garantizado.
- Solo mitiga la misevolution de la vía de modelo; las vías de herramienta, flujo de trabajo y memoria no se cubren con este checkpoint.
- El entrenamiento se basa en 1.000 pares de preferencia de un único dataset (sqrti/SPA-VL), lo que puede limitar la generalización a dominios de seguridad no representados.
- Riesgo de alucinación heredado del modelo base Qwen2.5-VL-7B-Instruct; el adaptador no lo elimina.
- La licencia Apache-2.0 está sujeta a los términos del modelo base, por lo que el uso comercial depende de las condiciones de hongruijia/Qwen2.5-VL-7B-Instruct_DPE_v3 y de Qwen2.5-VL.
- Requiere cargar el modelo base de 7B; el adaptador por sí solo no es utilizable.
- No se han publicado detalles sobre cuantizaciones, latencia o throughput en la información disponible.
- El paper asociado es un preprint de arXiv cuyo identificador aún no está asignado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ADAPT-sea/ADAPT-Qwen2.5-VL-7B-DPEv3
- Modelo base evolucionado: https://huggingface.co/hongruijia/Qwen2.5-VL-7B-Instruct_DPE_v3
- Modelo de referencia no evolucionado: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sqrti/SPA-VL
- Checkpoint complementario (LLM): https://huggingface.co/ADAPT-sea/ADAPT-AZR-Coder-14B
- Página del proyecto: https://adapt-sea.github.io/self-evolve-safely-page/
- Código en GitHub: https://github.com/ADAPT-sea/self-evolve-safely
- Paper: pendiente de asignación de identificador arXiv (enlace no disponible)
