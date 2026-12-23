# bheruu/adaption_india_derm_triage_prompts

## Resumen

`adaption_india_derm_triage_prompts` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-31B-it`. Lo publica el usuario `bheruu` y se ha generado con AutoScientist de Adaption Labs mediante ajuste supervisado (SFT) sobre el conjunto de datos `india_derm_triage_prompts`, orientado al triaje dermatologico en el contexto de India. No es un modelo autonomo: requiere cargar el modelo base de 31B parametros y aplicar el adaptador encima.

Su relevancia es acotada pero concreta: demuestra un flujo de especializacion vertical (dominio medico, 100 % de los datos de entrenamiento) con un adaptador de rango muy bajo (`lora_r=4`, modulos `q_proj` y `v_proj`) y apenas 1.205 filas de entrenamiento. El repositorio ocupa unos 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

Al tratarse de un adaptador de investigacion con 31 descargas y sin resultados de benchmarks publicados en la informacion disponible, debe considerarse un artefacto experimental y no un componente listo para produccion clinica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-31B-it` |
| Parametros totales | No disponible para el adaptador; modelo base de 31B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 y se entrena en BF16 mixto |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (heredada del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-31B-it` con `lora_r=4`, `lora_alpha=8`, `lora_dropout=0` y modulos entrenables limitados a `q_proj` y `v_proj`. El entrenamiento es SFT en formato de chat (`data_format: chat`, `train_on_inputs: false`), con 1 epoca, `batch_size=8`, `learning_rate=1e-4`, `weight_decay=0.01`, `warmup_ratio=0.1`, `max_grad_norm=1` y planificador coseno con `scheduler_num_cycles=0.5`. Se realizaron 5 evaluaciones intermedias (`n_evals=5`).

Los pesos entrenables se mantienen como master weights en FP32 y el adaptador se exporta directamente en FP32 sin cuantizacion, aunque el entrenamiento se ejecuta en BF16 mixto. El conjunto de datos tiene 1.205 filas con distribucion 100 % medica. No se documentan detalles sobre el dataset mas alla de su nombre y dominio, ni si hubo etapas de RLHF o DPO (el metodo declarado es exclusivamente SFT).

## Capacidades

- Generacion de texto y respuesta conversacional en formato chat, heredadas del modelo base `gemma-4-31B-it`.
- Especializacion en triaje dermatologico para el contexto indio, segun el nombre y el dominio del dataset de entrenamiento.
- Razonamiento y conocimiento general del modelo base, potencialmente alterados de forma leve por el ajuste LoRA de rango 4.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el adaptador declara solo ingles; el comportamiento en otros idiomas no esta documentado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de triaje dermatologico: el adaptador puede integrarse en una aplicacion de orientacion inicial para pacientes que describan lesiones cutaneas, aprovechando el ajuste sobre 1.205 ejemplos medicos para respuestas mas alineadas con el dominio.
- Investigacion en especializacion vertical con LoRA: sirve como referencia reproducible para evaluar como un adaptador de rango 4 sobre un modelo de 31B modifica el comportamiento en un dominio medico concreto.
- Evaluacion comparativa de adaptadores: util para comparar el efecto de SFT con AutoScientist frente a otros pipelines de ajuste sobre el mismo modelo base.
- Generacion de cuestionarios o resumenes clinicos en ingles: el adaptador puede asistir en la redaccion de preguntas de seguimiento o resumenes de sintomas dentro de un flujo de triaje.
- Base para ajuste adicional: al ser un adaptador pequeno en FP32, puede fusionarse con el modelo base y continuar entrenando con datos adicionales o de otros idiomas.
- Docencia y demos de PEFT: ejemplo practico de carga de un adaptador con `PeftModel.from_pretrained` y `merge_and_unload` para explicar el flujo completo de LoRA.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona evaluaciones sobre un conjunto de test retenido in-distribution y un conjunto de test especifico de dominio, y enlaza imagenes de metricas de entrenamiento y win rates, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 31B parametros; en BF16 requiere del orden de 62 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache. El adaptador anade un coste despreciable (repositorio de 0,1 GB).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16 sin cuantizar.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; seria necesario cuantizar el modelo base (por ejemplo, a 4 bits) para acercarse a ese rango, aunque no se documenta compatibilidad del adaptador con bases cuantizadas.
- Opciones de despliegue: la model card muestra `transformers` + `peft` + `accelerate` con `device_map="auto"` y fusion del adaptador mediante `merge_and_unload`. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros adaptadores o modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: sin `google/gemma-4-31B-it` no puede ejecutarse.
- Entrenado con solo 1.205 filas y 1 epoca, lo que limita la generalizacion fuera del dominio del dataset.
- Declara unicamente ingles; el comportamiento en hindi u otras lenguas indias no esta documentado.
- Licencia `other`: las condiciones exactas dependen del modelo base y no se detallan en la informacion proporcionada; es necesario revisarlas antes de cualquier uso comercial.
- Riesgo de alucinacion en un dominio medico: cualquier salida debe tratarse como orientativa y no como diagnostico clinico.
- No hay benchmarks numericos publicados que respalden mejoras medibles frente al modelo base.
- El uso de `lora_dropout=0` y rango 4 puede limitar la robustez del ajuste.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales en el adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/bheruu/adaption_india_derm_triage_prompts
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Adaption Labs: https://adaptionlabs.ai
