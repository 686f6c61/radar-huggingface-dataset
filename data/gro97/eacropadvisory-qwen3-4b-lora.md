# Gro97/EACropAdvisory-Qwen3-4B-LoRA

## Resumen

EACropAdvisory-Qwen3-4B-LoRA es un adaptador LoRA publicado por Grold Otieno Mboya (usuario Gro97) sobre el modelo base Qwen/Qwen3-4B-Base, orientado a asesoramiento agronomico condicionado por evidencia. El adaptador se entreno mediante ajuste supervisado con LoRA sobre un corpus de 7.166 pares prompt-completion generados a partir de una semilla de 1.100 filas y expandidos con herramientas de Adaption (Adaptive Data y AutoScientist). El objetivo declarado es que el modelo distinga explicaciones competidoras a partir de sintomas observables, exprese incertidumbre calibrada y priorice acciones de bajo riesgo y escalado.

El artefacto publicado es unicamente el checkpoint LoRA (0,5 GB en el repositorio), no un modelo fusionado, y debe cargarse con PEFT sobre el Qwen3-4B-Base original. La licencia declarada es Apache 2.0. El autor reporta una tasa de preferencia en tarea del 90,48% en su sistema de evaluacion interno, pero advierte explicitamente de que esa metrica no equivale a precision diagnostica ni ha sido validada en campo. El modelo esta etiquetado solo para ingles y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Base) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,5 GB; el modelo base Qwen3-4B-Base tiene aproximadamente 4.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT; requiere el base Qwen/Qwen3-4B-Base en safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El entrenamiento fue de ajuste supervisado de instrucciones con LoRA, con rango 64, alpha 128, dropout 0,05 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se ejecutaron 5 epocas con learning rate 2e-4, batch size 8, scheduler coseno con ratio minimo 0,05, ciclos 0,5, warmup 0,07, weight decay 0,01 y maximo de norma de gradiente 1. `train_on_inputs` se fijo en False.

El corpus de entrenamiento, Gro97/EACropAdvisory-Final-7166, consta de 7.166 registros: 1.100 filas semilla escritas manualmente, 4.407 filas especificas de dominio y 1.659 filas generadas para tareas similares. La curacion incluyo comprobaciones de solapamiento exacto y similitud lexica, aunque el autor reconoce que no se puede descartar fuga semantica. Los hiperparametros son los mejores reportados por una ejecucion completada de AutoScientist, no la configuracion inicial; la revision exacta del base, la semilla de entrenamiento y la acumulacion efectiva de gradiente no se documentan.

## Capacidades

- Generacion de texto conversacional orientada a asesoramiento agronomico.
- Razonamiento condicionado por evidencia: distinguir causas plausibles a partir de sintomas observables.
- Expresion de incertidumbre y priorizacion de acciones de bajo riesgo y escalado.
- Cobertura de temas agricolas mas amplios que el diagnostico de cultivos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Triaje inicial de sintomas en cultivos: el modelo puede recibir descripciones de sintomas (por ejemplo, plantas atrofiadas y decoloracion foliar) y responder con observaciones adicionales que ayuden a discriminar causas plausibles antes de recomendar intervencion.
- Formacion de tecnicos agricolas: sirve como asistente para practicar razonamiento diagnostico estructurado, obligando a justificar hipotesis con evidencia observable.
- Filtrado previo de consultas en un servicio de extension agraria: el adaptador puede clasificar y reformular consultas entrantes para que un agronomo humano las revise con contexto adicional ya recopilado.
- Generacion de listas de comprobacion de campo: el modelo produce preguntas y observaciones que un agricultor puede verificar in situ antes de aplicar tratamientos.
- Prototipado de asistentes agronomicos en ingles: al ser un LoRA ligero sobre Qwen3-4B-Base, permite experimentar en un entorno de investigacion sin desplegar un modelo mayor.
- Evaluacion comparativa de adaptacion de dominio: util como referencia metodologica para estudiar como un LoRA pequeno modifica el comportamiento de un base de 4B en un dominio especifico.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| AutoScientist best task preference win rate | 90,48% | `best_win_rate = 0.9048`, experimento `04b4dd83-f750-427a-899b-cc47394a1cb1`, 17 dic 2026 10:27:20 UTC |
| Target preference win rate | 95% | Objetivo declarado, no alcanzado |
| Iteraciones de optimizacion completadas | 3 / 3 | |
| Agriculture domain win rate | 78,5% | Snapshot 17 dic 2026 11:00 UTC |
| Normalized leaderboard score / rank | +1,25 / Agriculture rank 4 | Mismo snapshot |
| Precision en benchmark privado independiente | No medida | 150 ejemplos sinteticos privados, no usados para medir el checkpoint |

El propio autor advierte de que la tasa de preferencia compara respuestas dentro de su sistema de evaluacion y no constituye precision diagnostica, ensayo de campo ni resultado de significancia estadistica. No se dispusieron de tamano de muestra, resultados por pares ni incertidumbre del evaluador en los metadatos de la ejecucion.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB; el modelo base Qwen3-4B-Base en bfloat16 requiere aproximadamente 8 GB de VRAM para pesos, mas memoria para KV cache y activaciones.
- GPU recomendadas: A100, H100 o L40S para inferencia en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo y evaluacion.
- Cabe en GPU de consumo con 16-24 GB en bfloat16; con cuantizacion del base (4 bits) puede caber en GPU de 8-12 GB, aunque la cuantizacion del adaptador sobre un base cuantizado no esta documentada por el autor.
- Opciones de despliegue: transformers + PEFT (ejemplo oficial en la model card), vLLM o TGI tras fusionar el adaptador con el base; llama.cpp u Ollama requeririan fusionar y convertir a GGUF, no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EACropAdvisory-Qwen3-4B-LoRA | ~4B (base) + LoRA | No disponible | 90,48% win rate interno; sin benchmark independiente | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Base | ~4B | No disponible en esta ficha | No comparable directamente (modelo base sin adaptar) | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de dominio agricola publicos | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria; el unico punto de referencia directo es el modelo base Qwen3-4B-Base, sobre el que el autor no reporta una comparacion controlada con el adaptador.

## Limitaciones y advertencias

- El checkpoint y el corpus de entrenamiento no han sido validados en campo.
- El benchmark privado de 150 ejemplos sinteticos no se ha usado para medir la precision del checkpoint.
- No se puede descartar fuga semantica entre entrenamiento y evaluacion, pese a las comprobaciones de solapamiento exacto y similitud lexica.
- Las etiquetas expandidas por proveedor no fueron verificadas de forma independiente.
- La metrica de 90,48% es una tasa de preferencia dentro de un sistema de evaluacion interno, no precision diagnostica ni evidencia de mejora en todo el dominio agricola.
- El modelo no debe usarse como unica base para aplicaciones quimicas, seguridad alimentaria, consejo clinico ni decisiones consecuentes.
- Solo soporta ingles; no se documenta cobertura multilingue.
- No se documentan sesgos especificos, pero el dominio y el corpus sintetico introducen riesgo de alucinacion en recomendaciones agronomicas.
- La licencia Apache 2.0 cubre el adaptador en la medida en que el publicador tenga autoridad; siguen aplicando la licencia upstream y derechos de terceros.
- El repositorio no tiene descargas ni valoraciones, por lo que no hay senal de uso o validacion por la comunidad.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Gro97/EACropAdvisory-Qwen3-4B-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/Gro97/EACropAdvisory-Final-7166
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Documentacion de AutoScientist (Adaption): https://docs.adaptionlabs.ai/autoscientist-quickstart/
- Cita: Grold Otieno Mboya (2026), EACropAdvisory: Evidence-conditioned agricultural advisory, Qwen3-4B LoRA, version 1.
