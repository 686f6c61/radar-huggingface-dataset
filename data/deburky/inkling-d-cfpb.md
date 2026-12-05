# deburky/Inkling-D-CFPB

## Resumen

Inkling-D CFPB es un adaptador LoRA de rango 8 publicado por el usuario deburky que convierte el modelo base thinkingmachines/Inkling-2-Mini en un modelo de decision especializado en una unica tarea: predecir como cerrara una empresa una reclamacion de tarjeta de credito presentada ante la Oficina de Proteccion Financiera del Consumidor de EE. UU. (CFPB). El adaptador no genera texto: lee la reclamacion, presenta tres opciones con letra (A, B, C) y extrae de los logits de esas tres letras, en un unico forward pass, una distribucion de probabilidad sobre las tres formas de cierre posibles.

La relevancia del adaptador es metodologica mas que de escala. Segun la model card, con 32.000 reclamaciones de entrenamiento supera en Brier (0,117 frente a 0,119) y en AUC (0,809 frente a 0,799) a un estudiante Qwen2.5-0.5B entrenado con 64.000 reclamaciones en el articulo de referencia (Sudjianto y Burakov, arXiv:2610.26797). Se trata de un resultado de calibracion y eficiencia de datos, no de capacidad generalista.

El adaptador se entrena sobre Tinker y se exporta en formato PEFT. Solo se ajustan las proyecciones de atencion de las 24 capas del modelo base; el MLP y el unembedding quedan congelados. La licencia es Apache 2.0. No hay informacion publica sobre el tamano total del modelo base, su contexto nativo ni sus idiomas soportados mas alla de lo que indica la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8, alpha 32) sobre proyecciones de atencion de un transformer Inkling-2-Mini de 24 capas |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no publica el recuento en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la entrada se trunca a los primeros 1.500 caracteres de la reclamacion) |
| Tipos de cuantizacion | no disponible (pesos LoRA en safetensors; el modelo base admitiria cuantizacion, pero no se documenta) |
| Idiomas soportados | ingles (entrenado y evaluado solo con reclamaciones CFPB en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato PEFT; claves con el path de modulo de Tinker (`language_model.layers.N.attn...`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 32 aplicado a las proyecciones de atencion de las 24 capas del modelo base Inkling-2-Mini: `wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `wr_du` y `gate_attn`. El MLP y el unembedding no se entrenan. La perdida es la log-verosimilitud negativa de la opcion correcta bajo la softmax restringida a las tres letras de opcion, de modo que el modelo aprende a puntuar opciones, no a generar respuestas.

El entrenamiento usa 32.000 reclamaciones en una sola pasada, con 16 reclamaciones por actualizacion (2.000 actualizaciones), Adam a 5e-5 con warmup de 10 actualizaciones y decaimiento coseno hasta 5e-6, semilla 0, sobre Tinker. Posteriormente se ajusta un intercepto por opcion mediante Fisher scoring sobre 300 reclamaciones de validacion para que la probabilidad media predicha de cada opcion coincida con su frecuencia observada; los interceptos son pequenos (entre -0,11 y +0,08) y los resultados publicados no los aplican. La innovacion tecnica es el patron de "decider" (EventGPT-D) que ya habia desarrollado el autor: un unico forward pass, lectura de logits de letras y softmax restringida, sin generacion.

## Capacidades

- Clasificacion probabilistica de reclamaciones CFPB de tarjeta de credito en tres clases: alivio monetario, alivio no monetario y solo explicacion.
- Salida de probabilidades calibradas por clase mediante softmax sobre los logits de las letras A, B y C.
- Inferencia en un unico forward pass, sin generacion autoregresiva.
- Acepta contexto estructurado con empresa, tipo de problema y hasta 1.500 caracteres de la reclamacion.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue: no disponible (solo ingles).
- No es un modelo conversacional ni de proposito general.

## Casos de uso

- Triaje de reclamaciones bancarias: el modelo puntua cada reclamacion entrante con la probabilidad de cada tipo de cierre, lo que permite priorizar casos con alta probabilidad de alivio monetario para revision humana.
- Analisis de riesgo operativo: agregar las probabilidades por empresa y tipo de problema para detectar patrones de cierre anomalos antes de que se conviertan en quejas regulatorias.
- Evaluacion de proveedores de gestion de reclamaciones: comparar la distribucion de cierres predicha con la observada como metrica de calidad del proceso.
- Investigacion academica sobre calibracion: el adaptador sirve como referencia reproducible de un modelo de decision con LoRA de rango bajo y calibracion por interceptos.
- Prototipado rapido de clasificadores de tres clases: el patron de logits de letras se puede reutilizar para otras taxonomias cerradas con muy pocos datos.
- Auditoria de sesgos en resolucion de reclamaciones: analizar si la probabilidad de alivio monetario varia sistematicamente por empresa o tipo de problema.
- Benchmark interno de eficiencia de datos: comparar el rendimiento del adaptador con modelos mas grandes en zero-shot para justificar la eleccion de arquitectura.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 10.000 reclamaciones de test del articulo, para P(alivio monetario):

| Modelo | Reclamaciones de entrenamiento | Brier | AUC | ECE |
|---|---:|---:|---:|---:|
| Pronostico constante | - | 0,141 | 0,500 | 0,011 |
| Qwen3-30B zero-shot (paper) | - | 0,385 | 0,732 | 0,387 |
| Profesor logistico (paper) | 37.520 | 0,123 | 0,773 | 0,030 |
| Inkling-D, misma receta | 2.000 | 0,130 | 0,748 | 0,038 |
| Inkling-D, misma receta, media de dos semillas | 8.000 | 0,123 | 0,774 | 0,014 |
| **Inkling-D, este adaptador** | **32.000** | **0,117** | **0,809** | **0,017** |
| Estudiante Qwen2.5-0.5B (paper) | 64.000 | 0,119 | 0,799 | 0,029 |

Frente al estudiante Qwen2.5-0.5B, con intervalos bootstrap pareados al 95 % (2.000 remuestreos), la diferencia de Brier es -0,0024 [-0,0040, -0,0009] y la de AUC +0,010 [+0,003, +0,017]. No se aplico paso de calibracion adicional. Los checkpoints intermedios muestran que el adaptador supera al estudiante a partir de las 16.000 reclamaciones y que su intervalo al 95 % queda completamente por debajo de cero solo en el checkpoint final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamano del modelo base Inkling-2-Mini, que no se publica en la informacion disponible.
- GPU recomendadas: no disponible. El adaptador es un LoRA de rango 8, pero requiere cargar el modelo base completo.
- Cabe en GPU de consumo: no disponible sin conocer el tamano del modelo base.
- Opciones de despliegue: el adaptador se cargo y entreno en Tinker. La carga con `transformers` y `peft` no esta probada y puede requerir mapear el prefijo de claves (`language_model.layers.N.attn...` frente a `model.llm.layers.N.attn...`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al ser un unico forward pass sin generacion, la latencia deberia ser baja, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Brier | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-D CFPB (este adaptador) | LoRA r8 sobre Inkling-2-Mini | no disponible | 0,117 | 0,809 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-0.5B estudiante (paper) | 0,5B | no disponible | 0,119 | 0,799 | no disponible en esta ficha | paper |
| Profesor logistico (paper) | no aplica | no aplica | 0,123 | 0,773 | no disponible | paper |
| Qwen3-30B zero-shot (paper) | 30B | no disponible | 0,385 | 0,732 | no disponible | paper |

La comparacion es de tarea, no de capacidad general. El adaptador no compite con modelos conversacionales: compite con clasificadores especializados y con estudiantes destilados en la misma tarea de decision.

## Limitaciones y advertencias

- Una sola tarea y una sola semilla de entrenamiento con 32.000 reclamaciones. La ventaja sobre el estudiante Qwen2.5-0.5B solo es clara en el checkpoint final; no se ha ejecutado una segunda semilla.
- Entrenado y evaluado solo con reclamaciones CFPB de tarjeta de credito en ingles. No se ha probado con otros productos, otras fuentes de reclamaciones ni anos posteriores.
- Las probabilidades describen como cerraron las empresas reclamaciones pasadas; no son un juicio sobre si una reclamacion merece alivio.
- Riesgo de alucinacion: bajo en el sentido generativo (no genera texto), pero las probabilidades pueden ser erroneas en casos atipicos o fuera de distribucion.
- Sesgos conocidos: no documentados en la model card, pero el modelo aprende los patrones historicos de cierre de las empresas, que pueden reflejar sesgos del proceso real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini puede tener sus propias condiciones que no se detallan en la informacion disponible.
- La carga con `transformers` y `peft` no esta probada; el prefijo de claves de Tinker puede requerir mapeo manual.
- El prompt debe coincidir exactamente con el de entrenamiento, con `add_generation_prompt=True` y `reasoning_effort="none"`, y anadir `<|message_model|><|content_text|>` antes de leer los logits de A, B y C.
- El adaptador no incluye el modelo base; es necesario descargar thinkingmachines/Inkling-2-Mini por separado.

## Enlaces

- Hugging Face: https://huggingface.co/deburky/Inkling-D-CFPB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia: https://arxiv.org/abs/2610.26797
- Tinker (plataforma de entrenamiento): no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
