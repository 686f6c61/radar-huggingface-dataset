# geonmin-kim/d3-a2d-robodojo-lora

## Resumen

d3-a2d-robodojo-lora es un adaptador LoRA publicado por geonmin-kim sobre el modelo base vllm-sr/d3, un modelo de decisión multimodal de 26.090 millones de parámetros con licencia Apache-2.0. El adaptador especializa al modelo base en decisiones de clasificación de opción múltiple dentro de un entorno de robótica bimanual: determinar dónde ha caído un objeto liberado (tarea D1) y si un paso en ejecución ha terminado (tarea D3). El objetivo declarado es servir como "modelo de sistema uno" en una arquitectura de agente que consulta primero a este modelo rápido y solo invoca a un planificador mayor cuando la confianza es insuficiente.

El adaptador se entrena sobre el dataset geonmin-kim/robodojo-decision-sim con etiquetas derivadas directamente del estado del simulador (posición del objeto, pertenencia a cesta), lo que elimina el ruido de anotación humana en las etiquetas. La innovación principal no está en la arquitectura del adaptador, sino en el uso de umbrales de confianza calibrados (τ_d1 y τ_d3) para decidir cuándo el modelo debe responder y cuándo debe ceder el control a un planificador de mayor capacidad.

Es relevante ahora porque demuestra un patrón práctico de destilación de decisiones robóticas sobre un backbone de lenguaje multimodal: un adaptador de solo 108,8 millones de parámetros (0,4 % del modelo base) eleva la precisión de decisión del 95,0 % al 100,0 % en el split de test, con cero errores de "avance incorrecto" en las tareas evaluadas. El repositorio ocupa 0,2 GB y solo distribuye el adaptador, no los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre backbone Qwen3_5Model (modelo base vllm-sr/d3, transformer multimodal con capas de atención completa no causal y Gated DeltaNet) |
| Parametros totales | 26.090 millones (modelo base); adaptador LoRA: 108,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (nota-license) para el adaptador; modelo base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base usa safetensors más readout.safetensors |
| Rango LoRA | 16, alpha 32, dropout 0.05 |
| Capas adaptadas | 64 capas del modelo de lenguaje: q/k/v/o_proj, in_proj_qkv, in_proj_z, out_proj, gate/up/down_proj |
| Componentes congelados | Codificador de visión y readout de código (readout.safetensors) |
| Dataset de entrenamiento | geonmin-kim/robodojo-decision-sim @ b7e455a (12.004 ítems de train, 480 de validación) |
| Revisión del modelo base | 62f07e54c6c3a5ff5f695107377edc43e1a86ea8 |
| Tamaño del repositorio | 0,2 GB |
| Pipeline declarado | zero-shot-classification |

## Arquitectura y entrenamiento

El adaptador se inyecta sobre el backbone Qwen3_5Model del modelo base vllm-sr/d3, que combina capas de atención completa no causal con capas Gated DeltaNet. El LoRA se aplica exclusivamente a las 64 capas del modelo de lenguaje, cubriendo las proyecciones de atención (q/k/v/o_proj), las proyecciones del bloque Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj) y las proyecciones del MLP (gate/up/down_proj). El codificador de visión y el readout de código permanecen congelados, de modo que el adaptador solo modifica la forma en que el modelo razona sobre las representaciones visuales ya extraídas, no cómo las extrae.

El entrenamiento usa el dataset robodojo-decision-sim con etiquetas leídas del estado del simulador, lo que garantiza etiquetas deterministas y libres de ambigüedad. Se emplea entropía cruzada sobre los códigos de opción en la última posición, ejecutada a través del mismo forward pass que usa el runtime de d3 (capas de atención completa no causal, readout en FP32). La optimización usa AdamW con lr 1e-4, warmup del 3 %, scheduler coseno, weight decay 0, batch efectivo de 32 y 751 pasos (2 épocas), seleccionando el checkpoint del paso 300 por pérdida de validación. El muestreo por lote reparte las decisiones así: release 25 %, monitor de paso 25 %, localización densa de objeto 40 %, número de objeto 5 % y elección de brazo 5 %, con el orden de opciones barajado por muestra para evitar sesgos posicionales.

## Capacidades

- Clasificación de opción múltiple sobre imágenes de cámara cenital y recortes de aumento 3x alrededor de un anillo rojo que marca la última posición de agarre.
- Decisión D1 (release): determinar en qué cesta o zona (basket_left, basket_middle, basket_right, table, off_table) ha caído un objeto liberado.
- Decisión D3 (monitor de paso): determinar si un paso en ejecución ha terminado (done / no done) a partir del estado del simulador y las imágenes.
- Localización densa de objetos (315 ítems en test) y elección de brazo (50 ítems), ambas con precisión del 100 % en el split de test.
- Clasificación de número de objeto (31 ítems), con precisión del 100 % en test.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: el adaptador está diseñado como componente de un agente que consulta primero al modelo de decisión y delega en un planificador mayor cuando la confianza es baja; no implementa el bucle de agente por sí mismo.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible; el modelo expone confianza por respuesta para la delegación.
- Robustez a la inversión del orden de opciones: 0,0 % de cambios de respuesta al invertir opciones (frente al 1,7 % y 4,0 % del modelo base en D1 y D3 respectivamente).

## Casos de uso

- **Selección de objeto en tareas de sorting bimanual**: el adaptador decide en qué cesta ha caído un objeto tras la liberación, usando la imagen cenital con el anillo rojo y el recorte 3x. Es adecuado porque la decisión D1 alcanza el 100 % de precisión en test con cero avances incorrectos, lo que evita que el robot coloque objetos en la cesta equivocada.

- **Monitorización de finalización de pasos en pipelines de manipulación**: el modelo determina si un paso (por ejemplo, un agarre o una liberación) ha terminado, con umbral τ_d3 = 0,99. Se usaría como señal de avance en el bucle de control, delegando al planificador cuando la confianza caiga por debajo del umbral.

- **Arquitectura de agente con delegación selectiva**: el sistema consulta primero a d3-a2d-robodojo-lora y solo invoca al planificador mayor cuando la confianza es inferior a τ_d1 (0,852) o τ_d3 (0,99). Reduce el coste computacional y la latencia en la mayoría de decisiones, ya que el adaptador responde con alta confianza en la práctica totalidad de los ítems de validación y test.

- **Verificación de estado en simulación para entrenamiento por refuerzo**: las etiquetas del adaptador provienen del estado del simulador, por lo que puede usarse como verificador barato de recompensas o de condiciones de terminación en episodios sintéticos, sin necesidad de instrumentar el simulador en cada paso.

- **Localización de objetos para planificación de agarre**: la decisión de localización densa (40 % del muestreo de entrenamiento) permite identificar la posición de un objeto respecto al anillo de referencia, útil para corregir la trayectoria antes de un nuevo agarre.

- **Selección de brazo en manipulación bimanual**: la decisión de elección de brazo (5 % del muestreo) permite al agente decidir qué brazo usar para la siguiente acción, con precisión del 100 % en el split de test.

- **Despliegue en producción con motores sin soporte LoRA en runtime**: el adaptador puede fusionarse con los pesos del backbone mediante `merge_and_unload()` en el host de servicio, manteniendo el `readout.safetensors` original, lo que facilita su integración en stacks de inferencia estándar.

## Benchmarks y rendimiento

Resultados en el split de test (semillas de episodio 36–39, 504 ítems), comparando el modelo base zero-shot con el adaptador:

| Métrica | d3 zero-shot | d3 + adaptador |
|---|---|---|
| Todas las decisiones, precisión de localización (504) | 95,0 % | 100,0 % |
| D1 release: precisión de paso (58) | 91,4 % | 100,0 % |
| D1 release: AUROC | 0,943 | – (indefinido) |
| D1 release: τ_d1 (validación, objetivo 98 %) | 0,792 | 0,852 |
| D1 release: respondidos en τ_d1 / precisión de respondidos | 93,1 % / 96,3 % | 100,0 % / 100,0 % |
| D1 release: respondidos en el τ que da 98 % en test | 86,2 % | 100,0 % |
| D1 release: avance incorrecto (no en destino, modelo dice en destino) | 0 | 0 |
| D1 release: cambio de respuesta al invertir opciones | 1,7 % | 0,0 % |
| D3 monitor de paso: precisión de paso (50) | 86,0 % | 100,0 % |
| D3 monitor de paso: AUROC | 0,824 | – (indefinido) |
| D3 monitor de paso: "done" incorrecto | 0 | 0 |
| D3 monitor de paso: cambio de respuesta al invertir opciones | 4,0 % | 0,0 % |
| Localización de objeto, densa (315) | 97,1 % | 100,0 % |
| Número de objeto objetivo (31) | 100,0 % | 100,0 % |
| Elección de brazo (50) | 92,0 % | 100,0 % |

Notas del autor: τ_d1 = 0,852 es el umbral de confianza más bajo que mantiene el 98 % de precisión en los episodios de validación (52 ítems de release). τ_d3 = 0,99 se redondea a la baja desde 0,9939, el mínimo observado, porque el adaptador no comete errores en ningún ítem retenido; con 0 errores en 66 ítems, la cota superior del 95 % para la tasa de error es del 4,4 %, y harían falta unos 150 ítems nuevos sin error para demostrar un 2 % o menos. Los umbrales se calibraron usando el test, por lo que el resultado a τ_d3 no es una comprobación independiente. No aparece ninguna imagen de test en el split de entrenamiento (verificado por hash de fichero) y los splits usan semillas de episodio distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base tiene 26.090 millones de parámetros, lo que en FP16 requiere del orden de 52 GB solo para pesos; el adaptador añade 108,8 millones de parámetros (unos 0,2 GB en FP16). Estas cifras son estimaciones por tamaño y no están confirmadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del backbone, un despliegue en FP16 requiere GPUs de clase A100 80 GB o H100; el adaptador no cambia sustancialmente este requisito.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada. Con 26.090 millones de parámetros, un despliegue en FP16 no cabe en GPUs de consumo de 24 GB; requeriría cuantización, cuyos tipos no se documentan.
- Opciones de despliegue: el autor documenta el uso del runtime propio `d3_runtime.py` incluido en el repositorio del modelo base, cargando el adaptador con `PeftModel.from_pretrained` sobre `d3.backbone`. Para motores que no cargan LoRA en runtime, se indica fusionar el adaptador con `merge_and_unload()` en el host de servicio y conservar el `readout.safetensors` original. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa disponible es contra el propio modelo base sin adaptador, cuyos resultados se recogen en la sección de benchmarks: el adaptador mejora la precisión global de decisión del 95,0 % al 100,0 %, la precisión de paso D1 del 91,4 % al 100,0 % y la del monitor D3 del 86,0 % al 100,0 %, además de eliminar la sensibilidad al orden de opciones (de 1,7 % y 4,0 % a 0,0 %).

| Modelo | Parámetros | Contexto | Precisión test (todas las decisiones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d3-a2d-robodojo-lora | 26.090 M base + 108,8 M adaptador | no disponible | 100,0 % (504 ítems) | other (nota-license) | Hugging Face |
| vllm-sr/d3 (zero-shot) | 26.090 M | no disponible | 95,0 % (504 ítems) | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo se distribuye como LoRA; es imprescindible descargar el modelo base vllm-sr/d3 en la revisión 62f07e54c6c3a5ff5f695107377edc43e1a86ea8 para que las claves coincidan.
- Los conjuntos de validación y test son pequeños (480 y 504 ítems respectivamente), por lo que los umbrales τ_d1 y τ_d3 deben considerarse un punto de partida y recalibrarse sobre episodios propios.
- τ_d3 se fijó usando el split de test, de modo que el resultado a ese umbral no constituye una comprobación independiente; con 0 errores en 66 ítems, la cota superior del 95 % para la tasa de error es del 4,4 %.
- No se ha ejecutado una evaluación en bucle cerrado sobre episodios nuevos; los resultados son de decisión aislada sobre ítems del simulador.
- El adaptador está entrenado exclusivamente sobre el dataset robodojo-decision-sim; no hay evidencia de generalización a otros simuladores, entornos reales u otras tareas de manipulación.
- Las entradas requeridas son específicas: imagen cenital con anillo rojo sobre el objeto y recorte 3x alrededor del anillo, en ese orden, más el texto de estado y la redacción de opciones del dataset. Desviarse de este formato puede degradar el rendimiento.
- En la decisión de monitor de paso, los ítems con pinza cerrada quedan fuera del alcance documentado (la model card se interrumpe en ese punto).
- Licencia "other" con nombre "nota-license": no se detallan los términos de uso comercial del adaptador; el modelo base es Apache-2.0, pero la licencia del adaptador debe verificarse antes de un uso en producción.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles; no hay evidencia de capacidades multilingües.
- Tipos de cuantización: no documentados; el autor solo menciona FP32 para el readout en el forward pass de entrenamiento.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/geonmin-kim/d3-a2d-robodojo-lora
- Modelo base vllm-sr/d3: https://huggingface.co/vllm-sr/d3
- Dataset de entrenamiento: https://huggingface.co/datasets/geonmin-kim/robodojo-decision-sim
- Revisión del modelo base usada: 62f07e54c6c3a5ff5f695107377edc43e1a86ea8
- Revisión del dataset usada: b7e455a
