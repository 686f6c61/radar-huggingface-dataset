# jschoormans/qwen-image-2.1-direct-flow-dpo-lora

## Resumen

Qwen-Image-2.1 Direct On-Policy Flow-DPO LoRA es un adaptador LoRA de tipo PEFT entrenado por el usuario jschoormans sobre el modelo base de difusion Qwen/Qwen-Image-2.1. No se trata de un modelo completo, sino de un ajuste fino orientado a mejorar la edicion de imagenes guiada por instrucciones en lenguaje natural, es decir, la capacidad de tomar una imagen de entrada y modificarla segun una orden textual manteniendo coherencia tipografica y de composicion.

El adaptador se desarrollo en el marco de la competicion White Circle Halo (pista ft-hf) usando el framework Halo 1.3.0 sobre una GPU NVIDIA H200. La innovacion principal es el uso de Direct On-Policy Flow-DPO, una variante de optimizacion por preferencias aplicada directamente sobre el flujo de difusion (flow matching) sin pasar por una fase de SFT off-policy, lo que segun el autor evita la degradacion de tipografia y layout que introducen las imagenes objetivo ajenas al modelo.

El resultado es un adaptador pequeno (repo de 0.3 GB) que se aplica sobre el modelo base y que, segun las mediciones del autor, mejora la tasa de victoria frente al base en tareas de edicion de imagen. Es relevante para quienes ya usan Qwen-Image-2.1 y quieren afinar el comportamiento de edicion instruccional sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un modelo de difusion con flow matching (Qwen-Image-2.1) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de edicion se infieren del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen-Image-2.1, un modelo de difusion con formulacion de flow matching implementado en PyTorch puro dentro de Halo (halo/models/qwen_image/). El LoRA usa rango 32, alpha 64 y actua sobre los modulos to_q, to_k, to_v, to_out.0, proj, gate_layer y out. El entrenamiento emplea Direct On-Policy Flow-DPO con predicciones de velocidad de referencia congeladas mediante peft_model.disable_adapter(), es decir, sin fase SFT off-policy previa.

El dataset de preferencias (jschoormans/qwen-image-2.1-direct-flow-dpo-pairs) consta de 224 pares Best-of-4 frente a Worst-of-4 consistentes con intercambio, con 190 de entrenamiento y 34 de test, margen minimo 2.0 y margen medio 3.02, minados a partir de 1040 rollouts del modelo base y puntuados por un arbitro VLM (jschoormans/ministral3-8b-image-referee-v6-lora). Hiperparametros: beta 500.0, sft_loss_weight 0.5, learning rate 4e-5, schedule coseno, warmup 15 pasos, weight decay 0.01, batch efectivo 4, max_steps 180, resolucion 512, seed 42. El repositorio incluye el checkpoint del paso 180 en la raiz y un subdirectorio checkpoint-120 con el checkpoint intermedio del paso 120.

## Capacidades

- Edicion de imagenes guiada por instrucciones de texto sobre el modelo base Qwen-Image-2.1.
- Mejora de la fidelidad instruccional (IF) y de la calidad artistica (QA) en ediciones, segun la evaluacion del autor.
- Preservacion de tipografia y layout gracias al entrenamiento on-policy sin imagenes objetivo ajenas.
- Aplicacion como adaptador PEFT sobre el modelo base mediante adapter_path en el pipeline de Halo.
- No se documentan capacidades de tool calling, agentes, vision adicional, audio ni modo thinking; es un adaptador de generacion/edicion de imagen.

## Casos de uso

- Edicion de fotografia de producto: aplicar instrucciones como cambiar el color de fondo o la iluminacion sobre imagenes de catalogo, manteniendo el layout y los textos de la etiqueta gracias al entrenamiento on-policy que evita degradar la tipografia.
- Retoque creativo en marketing: modificar cielos, paletas o atmosferas (por ejemplo, "Make the sky sunset orange") sobre material grafico existente con un solo paso de inferencia de 20 pasos Euler.
- Prototipado de variaciones de diseno grafico: generar ediciones controladas por texto sobre bocetos cuadrados a 512 px para explorar alternativas antes de produccion.
- Automatizacion de pipelines de contenido: integrar el adaptador en un flujo por lotes que aplique instrucciones de edicion estandarizadas a conjuntos de imagenes, usando el checkpoint de la raiz (paso 180) por su mejor equilibrio ID/OOD.
- Investigacion en alineacion de modelos de difusion: usar el adaptador y su dataset de pares como referencia reproducible para estudiar DPO on-policy sobre flow matching.
- Evaluacion comparativa de metodos de preferencia: emplear el checkpoint-120 (mejor delta OOD, +0.61) como variante para experimentos que prioricen generalizacion fuera de dominio.
- Filtrado y mejora de datasets de edicion: aplicar el adaptador para generar ediciones de mayor calidad instruccional que sirvan como datos de entrenamiento o evaluacion.

## Benchmarks y rendimiento

Evaluacion a semillas emparejadas por escena (42 + idx * 17, 20 pasos Euler, 512 px) sobre 100 escenas no vistas (40 ID retenidas + 60 OOD externas de EditScore/EditReward-Bench), con juicio estricto bidireccional (A,B) y (B,A), 200 veredictos por enfrentamiento.

| Checkpoint vs Base | Split | W – T – L | Tasa de victoria decisiva | Tasa de no derrota | Delta de score | IF (A vs Base) | QA (A vs Base) |
|---|---|---:|---:|---:|---:|---:|---:|
| Flow-DPO v2 (paso 180, raiz) | Todos (n=100) | 22 – 71 – 7 | 75.9% | 93.0% | +0.51 | 3.38 vs 3.13 | 3.36 vs 3.10 |
| Flow-DPO v2 (paso 120) | Todos (n=100) | 19 – 75 – 6 | 76.0% | 94.0% | +0.54 | 3.42 vs 3.18 | 3.42 vs 3.13 |
| Flow-DPO v2 (paso 180) | ID retenidas (n=40) | 10 – 29 – 1 | 90.9% | 97.5% | +0.54 | 3.19 vs 2.93 | 3.37 vs 3.09 |
| Flow-DPO v2 (paso 120) | OOD externas (n=60) | 11 – 45 – 4 | 73.3% | 93.3% | +0.61 | 3.56 vs 3.30 | 3.45 vs 3.10 |
| Flow-DPO v2 (paso 180) | OOD externas (n=60) | 12 – 42 – 6 | 66.7% | 90.0% | +0.48 | 3.50 vs 3.27 | 3.35 vs 3.10 |

Los resultados proceden del arbitro VLM afinado por el autor, no de un panel humano ciego.

## Requisitos de hardware

- El adaptador pesa 0.3 GB; requiere cargar el modelo base Qwen-Image-2.1 completo, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- Entrenamiento realizado en 1× NVIDIA H200; no se documentan requisitos de inferencia por GPU concreta.
- No se especifica si cabe en GPU de consumo (RTX 4090, etc.); no disponible.
- Despliegue mediante el pipeline de Halo (halo.models.qwen_image.pipeline_qwen_image.QwenImage21Pipeline) con adapter_path; no se documentan opciones vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput no disponibles; la evaluacion usa 20 pasos Euler a 512 px.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1 Direct Flow-DPO LoRA (este) | LoRA de edicion de imagen | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen-Image-2.1 (base) | Modelo de difusion flow matching | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA para edicion de imagen | LoRA | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; la unica comparacion disponible es frente al modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Entrenado y evaluado a resolucion cuadrada 512×512; no maneja solicitudes de cambio de relacion de aspecto del lienzo (por ejemplo, 9:16) con la configuracion de inferencia cuadrada.
- Las puntuaciones de los benchmarks provienen de un arbitro VLM afinado por el propio autor, no de un panel humano ciego, lo que puede introducir sesgo de evaluacion.
- Es un adaptador, no un modelo autonomo: requiere el modelo base Qwen-Image-2.1 y su pipeline para funcionar.
- El dataset de preferencias es pequeno (224 pares, 190 de entrenamiento), lo que limita la cobertura de dominios y estilos.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue del adaptador.
- Riesgo de alucinacion visual no cuantificado en la informacion disponible.
- Licencia apache-2.0 para el adaptador; deben verificarse las condiciones del modelo base para uso comercial.
- El checkpoint de la raiz (paso 180) rinde mejor en ID pero peor en OOD que el paso 120; elegir segun el escenario de produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/jschoormans/qwen-image-2.1-direct-flow-dpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Dataset de pares de preferencia: https://huggingface.co/datasets/jschoormans/qwen-image-2.1-direct-flow-dpo-pairs
- Dataset de evaluacion ID: https://huggingface.co/datasets/jschoormans/qwen-image-2.1-eval-id40
- Arbitro VLM: https://huggingface.co/jschoormans/ministral3-8b-image-referee-v6-lora
- Benchmark OOD externo: EditScore/EditReward-Bench (referenciado en la model card; sin URL directa en la informacion)
