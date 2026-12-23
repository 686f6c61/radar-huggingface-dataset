# beileng/rewrite4-flash-early-lora

## Resumen

rewrite4-flash-early-lora es un adaptador LoRA de tipo PEFT publicado por el usuario beileng sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales. El adaptador esta disenado para la tarea de reescritura de texto en chino con el objetivo de eliminar el llamado "sabor a IA" (去 AI 味), es decir, hacer que el texto generado suene mas natural y menos reconocible como salida de un modelo. Se trata de la cuarta generacion de la familia rewrite y corresponde a un checkpoint temprano de SFT (v18, checkpoint-2742) entrenado sobre el dataset abierto beileng/rewrite-v18.

El repositorio pesa aproximadamente 0,5 GB e incluye dos componentes: un LoRA PEFT estandar sobre el backbone (unos 119 MB) y un LoRA 3D personalizado sobre los expertos enrutados del MLP (unos 401 MB). El autor indica explicitamente que para despliegue directo se recomienda usar los checkpoints intermedios posteriores con RL (BRPO) y sus versiones cuantizadas, mientras que este adaptador esta pensado para continuar el ajuste o reproducir el entrenamiento por RL. La licencia declarada es Apache-2.0, aunque el autor remite a las condiciones oficiales de Qwen para el uso del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen/Qwen4-35B-A3B); adaptador LoRA PEFT + LoRA 3D sobre expertos enrutados |
| Parametros totales | No disponible (modelo base: 35B-A3B segun el identificador; parametros del adaptador no detallados) |
| Parametros activos | No disponible (el identificador del base sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para este adaptador; el autor referencia versiones cuantizadas NVFP4, GGUF Q4_K_M y GGUF Q3_K_M de checkpoints posteriores |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a las condiciones oficiales de Qwen para el base) |
| Formato de pesos | safetensors (PEFT); adapter_model.safetensors + experts_down_lora.safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo base de arquitectura MoE con atencion lineal (se mencionan modulos `in_proj_qkv`, `in_proj_z` y `linear_attn.out_proj`), 40 capas y 256 expertos enrutados por capa en el MLP. El adaptador consta de dos partes que deben fusionarse conjuntamente: un LoRA PEFT estandar con rangos escalonados (`q_proj`, `k_proj`, `v_proj`, `in_proj_qkv`, `in_proj_z` con r=16, alpha=32; `o_proj` y `shared_expert.{gate,up,down}_proj` con r=32, alpha=64; `linear_attn.out_proj` con r=48, alpha=96; todas con alpha/r=2.0) y un LoRA 3D personalizado sobre los `down_proj` de los 256 expertos enrutados en las 40 capas, con r=8, alpha=16 y factor de escala 2.0. La fusion del LoRA 3D se realiza con `W_down_merged = W_down + 2.0 * torch.bmm(down_lora_B, down_lora_A)`.

El entrenamiento es exclusivamente SFT (no se menciona RLHF ni DPO en este checkpoint) sobre el dataset beileng/rewrite-v18, orientado a reescritura de novelas chinas para reducir marcas estilisticas de generacion automatica. El autor indica que este es un checkpoint temprano (v18, checkpoint-2742) y que las etapas posteriores de RL en linea (BRPO) se archivan en repositorios separados. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros de entrenamiento.

## Capacidades

- Generacion y reescritura de texto en chino, con enfasis en prosa de novela y eliminacion de rasgos estilisticos tipicos de texto generado por IA.
- Ajuste fino sobre un modelo base MoE con atencion lineal, lo que permite heredar las capacidades de generacion del base Qwen4-35B-A3B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al chino (zh) segun la metadata del repositorio.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Reescritura de novelas chinas: el adaptador esta entrenado especificamente para reescribir pasajes de ficcion en chino y eliminar formulaciones estereotipadas de IA; se usaria como paso de post-procesado sobre borradores generados por el modelo base.
- Punto de partida para ajuste fino adicional: el autor lo recomienda explicitamente para continuar el SFT o reproducir las etapas de RL (BRPO) sobre el checkpoint temprano, ya que conserva los pesos completos del adaptador sin fusionar.
- Reproduccion de experimentos de RL: al ser un checkpoint intermedio documentado (v18, checkpoint-2742), sirve como referencia para replicar la receta de entrenamiento descrita en el informe tecnico.
- Investigacion sobre estilo de escritura: util para estudiar como un LoRA de bajo rango sobre expertos enrutados modifica el estilo de generacion de un MoE sin reentrenar el modelo completo.
- Generacion de texto en chino con estilos controlados: combinado con prompts de estilo, puede usarse para producir variantes de un mismo texto con distintos registros narrativos.
- Evaluacion de tecnicas de LoRA 3D sobre expertos: el repositorio documenta una implementacion concreta de LoRA sobre los `down_proj` de 256 expertos por capa, util como caso de estudio para quien disene adaptadores sobre arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite al informe tecnico (TECHNICAL_REPORT.md) para la receta de entrenamiento y las evaluaciones, pero los numeros no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa unos 0,5 GB, pero debe fusionarse con el modelo base Qwen/Qwen4-35B-A3B, cuyos requisitos de memoria no se detallan.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el autor referencia versiones cuantizadas GGUF Q4_K_M y Q3_K_M de checkpoints posteriores, lo que sugiere que el modelo base es desplegable en cuantizacion baja, pero no se confirman cifras.
- Opciones de despliegue: PEFT para fusion del adaptador; el autor menciona formatos NVFP4 y GGUF para checkpoints posteriores, sin detallar motores concretos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-early-lora (este) | Adaptador LoRA sobre 35B-A3B | No disponible | No disponible | Apache-2.0 (sujeta a Qwen) | Hugging Face, 73 descargas |
| rewrite4-flash-in-brpo-nvfp4 | Base 35B-A3B cuantizado NVFP4 | No disponible | No disponible | Apache-2.0 (sujeta a Qwen) | Hugging Face (checkpoint posterior con RL) |
| rewrite4-flash-in-brpo-q4km | Base 35B-A3B cuantizado GGUF Q4_K_M | No disponible | No disponible | Apache-2.0 (sujeta a Qwen) | Hugging Face (checkpoint posterior con RL) |
| rewrite4-flash-early-nvfp4 | Base 35B-A3B cuantizado NVFP4 (checkpoint temprano) | No disponible | No disponible | Apache-2.0 (sujeta a Qwen) | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador esta especializado en chino; su comportamiento en otros idiomas no esta documentado.
- Es un checkpoint temprano de SFT; el propio autor recomienda usar los checkpoints intermedios con RL para despliegue directo, por lo que el rendimiento de este adaptador puede ser inferior al de versiones posteriores.
- La fusion requiere aplicar tanto el LoRA PEFT estandar como el LoRA 3D personalizado sobre los expertos; omitir el segundo componente produce un modelo incorrecto.
- La licencia Apache-2.0 del adaptador esta sujeta a las condiciones oficiales de Qwen para el modelo base; conviene revisar ambas antes de uso comercial.
- El autor declara que el modelo es solo para investigacion y pide no usarlo para generacion ilegal o inapropiada.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Longitud de contexto y limites de idioma: no disponibles en la informacion proporcionada.
- El repositorio tiene muy baja adopcion (73 descargas, 1 like), lo que reduce la evidencia externa sobre su calidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v18
- Informe tecnico: https://huggingface.co/beileng/rewrite4-flash-early-lora/blob/main/TECHNICAL_REPORT.md
- Coleccion de checkpoints intermedios con RL (recomendada por el autor): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Checkpoint posterior NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Checkpoint posterior GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Checkpoint posterior GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Checkpoint temprano NVFP4: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Checkpoint temprano GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Coleccion de checkpoints tempranos: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Archivo de LoRA incrementales de RL (ronda 1): https://huggingface.co/beileng/rewrite4-flash-brpo-round1-ckpt
