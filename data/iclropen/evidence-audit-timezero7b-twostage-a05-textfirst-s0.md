# iclropen/evidence-audit-timezero7b-twostage-a05-textfirst-s0

## Resumen

`evidence-audit-timezero7b-twostage-a05-textfirst-s0` es un adaptador LoRA publicado por el autor `iclropen` (copia anonima para revision de ICLR 2027) sobre el modelo base `wwwyyy/TimeZero-Charades-7B`, orientado a la tarea de video temporal grounding: localizar el intervalo temporal de un evento descrito en texto dentro de un video. El adaptador se entrena con el objetivo "placebo-controlled" propuesto en el articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320), que busca que el modelo dependa realmente de la evidencia visual del evento y no de atajos o correlaciones espurias.

El entrenamiento parte del adaptador SFT `evidence-audit-timezero7b-sft-textfirst-s0` y aplica una segunda etapa con pesos por operador via Group-DRO y un parametro α = 0.5. El modelo base es una variante de Qwen2.5-VL de 7B, por lo que hereda su arquitectura de transformer multimodal con vision-language. El adaptador tiene un tamano de repositorio de 0.2 GB y se distribuye en formato safetensors compatible con PEFT.

Su relevancia radica en la metodologia: introduce operadores de edicion (swap, mask, blur, tshift, shuffle) y un "placebo" para auditar si el modelo usa la evidencia visual o atajos, algo infrecuente en benchmarks de temporal grounding como Charades-STA. No obstante, se trata de un checkpoint de investigacion con descargas muy bajas (15) y sin resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen2.5-VL (vision-language) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base etiquetado como 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | wwwyyy/TimeZero-Charades-7B |
| Libreria | peft (transformers >= 5.12, peft >= 0.19.1) |
| Tamano del repo | 0.2 GB |
| rango LoRA | r=16, alpha=32, dropout 0.05 |
| Entrada de video | 2 fps, maximo 768 frames |

## Arquitectura y entrenamiento

El modelo base es `wwwyyy/TimeZero-Charades-7B`, una variante de Qwen2.5-VL de 7B parametros (se carga en el ejemplo con `Qwen2_5_VLForConditionalGeneration`). Sobre el se anade un adaptador LoRA con rango r=16, alpha=32 y dropout 0.05 aplicado a las proyecciones q/k/v/o y gate/up/down. La entrada multimodal combina texto y video, procesado a 2 fps con un maximo de 768 frames.

El entrenamiento corresponde al objetivo "placebo-controlled" descrito en la seccion 4 del articulo: se mantiene la verosimilitud de la respuesta anotada ponderada por α y se anaden dos margenes por cada operador de edicion, de modo que la respuesta anotada debe ser mas probable en el video limpio y en un video con una edicion placebo (fuera del evento) que en el video con el evento editado. Ademas, un termino hinge limita la caida de probabilidad bajo la edicion placebo. Los detalles de la configuracion son: pesos por operador via Group-DRO, α = 0.5, β = 0.1, cota de placebo "placebo drop ≤ 1.25 × reference drop + 0.10", 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 298 pasos de optimizador, acumulacion de gradiente 8, tasa de aprendizaje 5e-6 y semilla 0. Los operadores de edicion son swap, mask, blur, tshift y shuffle (dos por ejemplo). El prompt usa la plantilla `timer1_default` y el orden de mensajes es texto primero y luego video. El adaptador se inicializa desde `evidence-audit-timezero7b-sft-textfirst-s0` y se entrena con el script `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Video temporal grounding: localizacion de intervalos temporales de eventos descritos en texto (tarea Charades-STA).
- Procesamiento conjunto de texto y video (multimodal vision-language).
- Manejo de entradas de video a 2 fps con hasta 768 frames.
- Evaluacion bajo perturbaciones controladas mediante operadores de edicion (swap, mask, blur, tshift, shuffle).
- Razonamiento sobre evidencia visual y control de atajos mediante el objetivo placebo-controlled.
- Compatibilidad con el ecosistema PEFT/transformers 5.x para carga de adaptadores.
- Herramientas de auditoria y evaluacion mediante el repositorio de codigo `iclropen/evidence-audit-code`.

## Casos de uso

- Localizacion de eventos en video para anotacion automatica de datasets: el adaptador ayuda a identificar intervalos temporales de acciones descritas en texto sobre videos de Charades-STA, reduciendo el trabajo manual de anotadores.
- Auditoria de dependencia de evidencia en modelos de grounding: usando los operadores de edicion y el placebo del paper, se puede comprobar si un sistema depende de la evidencia visual o de atajos antes de desplegarlo.
- Investigacion academica en video temporal grounding: base para replicar los experimentos de la Tabla 10 del articulo y comparar objetivos de entrenamiento con α y β variados.
- Analisis de robustez frente a perturbaciones: evaluacion del modelo en videos con oclusiones, desenfoques o desplazamientos temporales, y observacion de la caida de rendimiento bajo cada operador.
- Deteccion de cortes de video en pipelines de edicion: el modelo puede localizar el intervalo donde ocurre un evento descrito textualmente para alimentar herramientas de montaje o indexado.
- Generacion de datos de entrenamiento con anotaciones verificadas: uso del adaptador para producir intervalos propuestos que posteriormente se auditan con placebo y se filtran para construir datasets mas fiables.
- Sistemas de recuperacion de momentos concretos en archivos de video: dada una consulta textual, recuperar el intervalo temporal correspondiente para resaltar o reproducir el fragmento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base es de 7B parametros, por lo que el adaptador LoRA apenas incrementa la huella (0.2 GB extra sobre el base).
- Como referencia orientativa (no publicada en la informacion): un modelo de 7B en bfloat16 suele requerir entre 14 y 16 GB de VRAM en inferencia, lo cual no aparece en la ficha del autor y debe considerarse estimacion generica.
- GPU recomendadas: no disponible.
- Compatibilidad con consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: carga via transformers 5.x + peft >= 0.19.1, como se muestra en la model card. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados numericos que permitan construir una comparativa rigurosa. La unica referencia adyacente es el mismo modelo base `wwwyyy/TimeZero-Charades-7B` sin adaptador y el adaptador previo `evidence-audit-timezero7b-sft-textfirst-s0`, del que este checkpoint parte, pero no se dispone de metricas publicadas en la informacion.

## Limitaciones y advertencias

- Es un checkpoint de investigacion (copia anonima para revision de ICLR 2027) con 15 descargas; no hay resultados de benchmarks ni metricas de rendimiento publicadas en la informacion.
- La licencia es `other`; no se detallan los terminos, por lo que el uso comercial no esta claro y requiere consultar la licencia del modelo base y del adaptador.
- El adaptador debe cargarse con transformers 5.x y peft >= 0.19.1: la model card advierte que adaptadores guardados bajo transformers 4.51 y 5 usan nombres de modulo distintos y que cargar uno con la version equivocada no lanza error pero deja los pesos LoRA sin usar. Se recomienda `tools/check_lora_keys.py` para verificar la carga.
- El entrenamiento se realizo sobre Charades-STA (2.400 pares), dataset con vocabulario y dominio acotados; el rendimiento fuera de ese dominio no esta documentado.
- Los idiomas soportados no estan indicados; no se garantiza cobertura multilingue declarada.
- Riesgo de alucinacion y sesgos no documentados en la informacion; al no haber benchmarks publicados, no se puede cuantificar la fiabilidad.
- La limitacion del input de video (2 fps, maximo 768 frames) puede afectar a eventos muy breves o videos largos.
- No se facilita informacion sobre vLLM, llama.cpp ni otros motores de servicio, por lo que el despliegue en produccion no esta validado en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-timezero7b-twostage-a05-textfirst-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Adaptador previo SFT: `evidence-audit-timezero7b-sft-textfirst-s0` (referenciado en la model card)
- Paper (arXiv:2611.30320): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
- Modelos y datos en Hugging Face: https://huggingface.co/jinzijie-bupt
- Project page: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
