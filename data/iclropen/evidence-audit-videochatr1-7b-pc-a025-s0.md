# iclropen/evidence-audit-videochatr1-7b-pc-a025-s0

## Resumen

`iclropen/evidence-audit-videochatr1-7b-pc-a025-s0` es un adaptador LoRA sobre el modelo base `OpenGVLab/VideoChat-R1_7B`, un modelo multimodal de vision-lenguaje de 7.000 millones de parametros orientado a la comprension de video. Lo publica el equipo de autores del trabajo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, y su proposito concreto no es mejorar la precision bruta en localizacion temporal de eventos, sino forzar que el modelo base su evidencia su respuesta en el contenido real del video.

El adaptador se entrena con el objetivo "placebo-controlled" descrito en la Seccion 4 del articulo: se conserva la verosimilitud de la respuesta anotada ponderada por α = 0,25 y se anaden margenes por cada operador de edicion (swap, mask, blur, tshift, shuffle), de modo que la respuesta anotada debe ser mas probable en el video limpio y en un video con una edicion placebo fuera del evento que en el video con el evento editado. El resultado es un modelo que degrada su prediccion de forma controlada cuando se manipula la evidencia visual, algo medible con la metrica Γ (nats por token) que introduce el articulo.

Es relevante porque expone un problema poco tratado en video temporal grounding: modelos que aciertan el intervalo temporal correcto por sesgos de lenguaje o de duracion sin haber mirado realmente la evidencia visual. El adaptador tiene un peso de repositorio de 0,2 GB, es solo de rango bajo (r=16) y afecta unicamente al modelo de lenguaje, ya que los pesos LoRA de la torre de vision quedaron a cero durante el entrenamiento con gradient checkpointing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base VideoChat-R1_7B (familia Qwen2.5-VL, transformer multimodal con torre de vision) |
| Parametros totales | No disponible para el adaptador; el modelo base VideoChat-R1_7B tiene 7́000 millones de parametros. El adaptador LoRA usa r=16, alpha=32, dropout 0,05 sobre proyecciones q/k/v/o y gate/up/down |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; se carga con el modelo base en bfloat16) |
| Idiomas soportados | No disponibles (no se declaran en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

VideoChat-R1_7B, el modelo base, es un transformer multimodal de la familia Qwen2.5-VL con una torre de vision y un modelo de lenguaje de 7.000 millones de parametros. El adaptador anade capas LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion (q, k, v, o) y las proyecciones del MLP (gate, up, down) del modelo de lenguaje. Segun la model card, los pesos LoRA de la torre de vision son cero porque las ejecuciones con transformers 4.51 usaron gradient checkpointing y esa torre no recibio gradiente, de modo que el adaptador solo modifica el lenguaje.

El entrenamiento emplea el objetivo placebo-controlled de la Seccion 4 del paper: mantiene la verosimilitud de la respuesta anotada ponderada por α = 0,25 y, para cada operador de edicion, impone dos margenes (la respuesta anotada debe ser mas probable en el video limpio que en el editado, y mas probable en un video con edicion placebo fuera del evento que en el video con el evento editado). La caida bajo la edicion placebo se acota con un hinge: placebo drop ≤ 1,25 × caida de referencia + 0,10. Los pesos de los operadores se ajustan con Group-DRO, con β = 0,1. Se entrena sobre 2.400 pares del split de entrenamiento de Charades-STA, con 300 pasos de optimizador, acumulacion de gradiente 8, tasa de aprendizaje 5e-6, semilla 0, entrada de video a 2 fps y como maximo 768 fotogramas, y plantilla de prompt `vchat`.

El adaptador publicado no es el original del paper: se reentrenó con el mismo codigo, datos, ajustes, semilla y orden de ejemplos. En la auditoria frente a VideoChat-R1_7B sobre las primeras 200 preguntas del test de Charades-STA (transformers 4.51.3), el adaptador reentrenado obtiene Γ (mask) = +1,61 [1,45; 1,78] con n=135, frente a Γ (mask) = +1,63 con n=136 del run original; Γ (swap) = +0,95 [0,79; 1,12] con n=135.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el conjunto Charades-STA.
- Razonamiento visual sobre secuencias de video a 2 fps con hasta 768 fotogramas por entrada.
- Auditoria de dependencia de evidencia: la respuesta debe degradarse cuando se edita el evento en el video (mask, swap, blur, tshift, shuffle) y no degradarse ante una edicion placebo fuera del evento.
- Comprension visual y respuesta en lenguaje natural heredadas del modelo base Qwen2.5-VL.
- No se declara soporte especifico de tool calling, function calling ni modo agente en la informacion proporcionada.
- Capacidades multilingues no disponibles.

## Casos de uso

- Investigacion en dependencia de evidencia: el adaptador permite medir si un modelo de grounding usa realmente el contenido visual o atajos, comparando la caida de verosimilitud ante ediciones del evento frente a ediciones placebo. Es el proposito directo para el que se publico.
- Auditoria de modelos de video grounding en produccion: sirve como modelo de referencia entrenado para ser sensible a la evidencia, de modo que un sistema de control pueda comparar la salida de otro modelo y detectar predicciones que no cambian al manipular el video.
- Validacion de pipelines de anotacion automatica de video: si una etiqueta temporal propuesta por un modelo no se degrada al enmascarar o barajar el evento, probablemente se deba a un sesgo de duracion o de prompt y no al contenido.
- Seleccion de datos para entrenamiento: el score de dependencia de evidencia puede usarse como filtro para descartar ejemplos de Charades-STA donde los modelos aciertan sin evidencia.
- Reproduccion de resultados del articulo ICLR 2027: los scripts de evaluacion del repositorio `iclropen/evidence-audit-code` aceptan `--model  --adapter <este repositorio>`, lo que permite reproducir las tablas 6, 7, 13, 14 y 16 del paper.
- Estudio metodologico de robustez multimodal: comparar con el adaptador `pc-a05-s0` (α = 0,5, Γ mask +1,43) para estudiar el efecto del peso α en la dependencia de evidencia.

## Benchmarks y rendimiento

| Metrica (auditoria vs VideoChat-R1_7B, 200 preguntas de test de Charades-STA) | Adaptador reentrenado (este repo) | Run original del paper |
|---|---|---|
| Γ, mask (nats/token, IC 95% bootstrap agrupado por video) | +1,61 [1,45; 1,78], n=135 | +1,63, n=136 |
| Γ, swap (nats/token) | +0,95 [0,79; 1,12], n=135 | No disponible |
| Γ, mask del adaptador pc-a05-s0 (α = 0,5) | +1,43, n=134 (auditoria) / +1,43, n=132 (Tabla 6) | +1,43, n=132 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La metrica Γ mide la caida de verosimilitud de la respuesta anotada al aplicar operadores de edicion al video; un valor mayor indica mayor dependencia de la evidencia visual.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB en safetensors, pero la inferencia requiere cargar el modelo base VideoChat-R1_7B completo (7.000 millones de parametros), que en bfloat16 ronda los 14-16 GB de VRAM.
- GPU recomendadas: se carga con `device_map="auto"` y `torch_dtype=torch.bfloat16`; funciona en A100, H100 y, presumiblemente, en GPUs consumer de 24 GB como la RTX 4090, siempre con el modelo base completo. No se indica una configuracion concreta en la informacion disponible.
- Opciones de despliegue: la model card solo documenta transformers 4.51.3 con peft 0.20.0 y qwen-vl-utils. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI, y los adaptadores de transformers 4.51 y 5 usan nombres de modulo distintos, por lo que cargarlos en la version incorrecta deja los pesos LoRA sin usar sin lanzar error.
- Latencia y throughput: no disponibles. La entrada de video se procesa a 2 fps con un maximo de 768 fotogramas, lo que condiciona el coste de atencion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Objetivo | Licencia |
|---|---|---|---|---|---|
| `iclropen/evidence-audit-videochatr1-7b-pc-a025-s0` | LoRA sobre VideoChat-R1_7B | Base 7B; adaptador r=16 | No disponible | Dependencia de evidencia (α=0,25) | Apache 2.0 |
| `iclropen/evidence-audit-videochatr1-7b-pc-a05-s0` | LoRA sobre VideoChat-R1_7B | Base 7B; adaptador r=16 | No disponible | Dependencia de evidencia (α=0,5) | Apache 2.0 |
| `OpenGVLab/VideoChat-R1_7B` | Modelo base completo | 7B | No disponible | Grounding de video y razonamiento temporal | No disponible en la informacion proporcionada |
| Otros adaptadores del equipo en `huggingface.co/jinzijie-bupt` | LoRA sobre VideoChat-R1_7B | Base 7B | No disponible | No disponible | No disponible |

La diferencia medible entre los dos adaptadores publicados es el peso α: con α=0,25 el Γ (mask) es +1,61 frente a +1,43 con α=0,5, es decir, mayor dependencia de evidencia con menor peso en la verosimilitud de la respuesta anotada.

## Limitaciones y advertencias

- El adaptador no es el original del paper; se reentrenó posteriormente, aunque con el mismo codigo, datos, ajustes, semilla y orden de ejemplos. Todos los numeros publicados en el articulo provienen del run original.
- Los pesos LoRA de la torre de vision son cero: el adaptador solo modifica el modelo de lenguaje, por lo que no puede enseñar al modelo a "mirar mejor" la imagen.
- Dependencia critica de version: debe cargarse con transformers 4.51 (probado 4.51.3) y peft 0.20. Cargarlo en transformers 5 no lanza error pero deja los pesos LoRA sin usar; el script `tools/check_lora_keys.py` del repositorio de codigo verifica la carga real.
- La licencia Apache 2.0 cubre el adaptador publicado; las condiciones de uso del modelo base VideoChat-R1_7B no se detallan en la informacion proporcionada y deben comprobarse aparte.
- Entrenado unicamente sobre 2.400 pares del split de entrenamiento de Charades-STA: la generalizacion a otros dominios de video, otros idiomas o tareas de grounding distintas no esta evaluada en la informacion disponible.
- Riesgo de sobreajuste al dominio de Charades-STA (videos cortos de actividades cotidianas) y al protocolo de edicion concreto (swap, mask, blur, tshift, shuffle); los valores de Γ dependen del conjunto de operadores y de la ponderacion α.
- No se han declarado idiomas soportados ni evaluaciones de seguridad, sesgo o alucinacion.
- El modelo puede seguir produciendo predicciones incorrectas; el aprendizaje del adaptador es de sensibilidad a la evidencia, no de precision absoluta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iclropen/evidence-audit-videochatr1-7b-pc-a025-s0
- Modelo base: https://huggingface.co/OpenGVLab/VideoChat-R1_7B
- Articulo: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del equipo: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo y evaluacion: https://huggingface.co/iclropen/evidence-audit-code
