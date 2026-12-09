# HenDav/qfd-q-faitheval-qwen3.5-9b

## Resumen

QFD Q head para FaithEval sobre Qwen3.5-9B es un adaptador de decodificacion, no un modelo generativo completo. Lo publica Hen Davidov (HenDav) como parte del trabajo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (arXiv:2612.11172), firmado junto a Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El artefacto contiene una unica matriz de 4096 x 4096 parametros (16.777.216 en total) que se aplica al estado oculto de la ultima capa de Qwen3.5-9B y se pasa por la cabeza LM congelada del modelo base para estimar la probabilidad de fallo de cada token candidato.

La innovacion es que QFD no modifica los pesos del modelo base: en cada paso de decodificacion elimina los tokens cuya probabilidad estimada de llevar a una generacion fallida cae por debajo de un umbral calibrado, y muestrea el resto en sus proporciones originales. Esto permite orientar el modelo hacia un criterio de exito (en este caso, fidelidad contextual en FaithEval) sin degradar el resto de capacidades, algo que el articulo presenta como alternativa al ajuste fino clasico.

El adaptador es relevante para quien investigue decodificacion controlada, mitigacion de alucinaciones y tecnicas de inferencia que preservan el comportamiento base. Su utilidad practica esta acotada a la tarea y al modelo para el que fue calibrado, y requiere la libreria value-steer y el modelo Qwen3.5-9B para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (4096 x 4096) aplicada al estado oculto de la ultima capa del modelo base, seguida de la cabeza LM congelada |
| Parametros totales | 16.777.216 (matriz del estimador Q) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el modelo base Qwen3.5-9B tiene su propia licencia y terminos) |
| Formato de pesos | safetensors (un unico tensor `weight` y `config.json`) |

## Arquitectura y entrenamiento

El adaptador implementa el estimador Q de Q-Filtered Decoding. La funcion es Q(s, ·) = 1 - sigma(W_LM · M · h), donde M es la matriz entrenada, h el estado oculto de la ultima capa y W_LM la cabeza LM congelada de Qwen3.5-9B. Esta formulacion puntua todos los tokens candidatos en una sola pasada, lo que la hace compatible con decodificacion autoregresiva estandar sin coste adicional apreciable por paso.

El entrenamiento se basa en rollouts del modelo base sobre los prompts de entrenamiento de FaithEval (8 por prompt, 2 de validacion por prompt), etiquetados segun el criterio de exito de la tarea. El objetivo es entropia cruzada binaria entre el logit de cada token muestreado y la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y luego sobre el lote). Se optimiza durante un maximo de 30 epocas, learning rate 0.0001 con 1000 pasos de warm-up, batch de 16 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion usa la cuantila conformal de la maxima probabilidad de fallo por generacion sobre 759 generaciones de validacion exitosas (de 945). El AUC de validacion de esa probabilidad maxima como predictor de fallo es 0.974.

## Capacidades

- Estimacion de probabilidad de fallo por token candidato en tareas de fidelidad contextual (FaithEval: contextos contrafactuales, inconsistentes y sin respuesta).
- Filtrado de tokens durante la decodificacion con umbral calibrado por nivel alpha (fraccion de generaciones exitosas del modelo base que QFD puede dejar de retener).
- Preservacion del comportamiento base: al nivel alpha = 0.05 se retiene el 97,6 por ciento de las generaciones exitosas del modelo base.
- Integracion con la libreria value-steer mediante las clases QHead, make_engine y generate.
- Compatibilidad con el modo de razonamiento del modelo base (el modelo razona antes de responder); la configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella.
- No soporta tool calling, vision, audio ni capacidades multilingues propias: hereda unicamente lo que ofrezca Qwen3.5-9B.

## Casos de uso

- Investigacion en decodificacion controlada: comparar QFD con ajuste fino, RLHF o guiado por clasificador sobre el mismo modelo base, usando los niveles alpha publicados como referencia reproducible.
- Mitigacion de alucinaciones en respuestas con contexto: en tareas de QA sobre documentos donde el contexto puede contradecir el conocimiento parametrico, el estimador filtra tokens que probablemente produzcan respuestas no fieles al contexto.
- Deteccion de contextos sin respuesta: para escenarios donde el modelo debe abstenerse, el adaptador orienta la decodificacion hacia la abtencion en lugar de inventar una respuesta.
- Evaluacion de robustez ante contextos inconsistentes: util para medir como responde el modelo cuando la informacion del contexto es contradictoria, con la opcion de marcar el conflicto.
- Prototipado de pipelines de inferencia con preservacion de capacidades: al no tocar los pesos, permite activar y desactivar el filtro por nivel alpha sin reentrenar ni mantener dos versiones del modelo.
- Analisis de calibracion conformal en produccion: el adaptador sirve como ejemplo reproducible de como calibrar umbrales por cuantiles sobre generaciones de validacion y trasladarlos a un criterio operativo.

## Benchmarks y rendimiento

Resultados del articulo para FaithEval con Qwen3.5-9B (tasa de exito del modelo base: 0.796):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0.05 | 0.998854 | 0.001146 | 0.798 | +0.002 | 0.976 |
| 0.25 | 0.989653 | 0.010347 | 0.800 | +0.004 | 0.888 |
| 0.45 | 0.966544 | 0.033456 | 0.797 | +0.001 | 0.759 |
| 0.65 | 0.918414 | 0.081586 | 0.804 | +0.008 | 0.606 |
| 0.85 | 0.735685 | 0.264315 | 0.817 | +0.021 | 0.369 |

AUC de validacion de la maxima probabilidad de fallo como predictor de fallo: 0.974. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: la matriz del adaptador ocupa unos 0,1 GB en el repositorio; el consumo dominante es el del modelo base Qwen3.5-9B, cuyo requisito depende de la cuantizacion y no se detalla en la informacion disponible.
- GPU recomendadas: las adecuadas para Qwen3.5-9B segun el formato de despliegue (no disponible en la informacion proporcionada).
- Cabe en GPU de consumo: depende del modelo base y de su cuantizacion; el adaptador en si es minimo.
- Opciones de despliegue: la via documentada es la libreria value-steer (QHead, make_engine, generate); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el articulo afirma que el estimador puntua todos los candidatos en una sola pasada, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QFD Q head (este) | Adaptador de decodificacion | 16,7 M (matriz) | Heredado de Qwen3.5-9B | Filtrado de tokens por estimacion de fallo | MIT | Hugging Face, 30 descargas |
| Ajuste fino supervisado sobre Qwen3.5-9B | Modelo completo | ~9.000 M | El del base | Modifica pesos | Segun base | Habitual |
| Guiado por clasificador externo | Componente auxiliar | Variable | El del base | Reordenacion de logits con modelo auxiliar | Variable | Variable |

No se dispone en la informacion proporcionada de comparaciones numericas con alternativas de decodificacion controlada; la tabla anterior es cualitativa.

## Limitaciones y advertencias

- El adaptador esta calibrado exclusivamente para FaithEval y para Qwen3.5-9B en la revision c20223623576; su uso en otras tareas o modelos no esta validado.
- Los umbrales dependen de la configuracion de muestreo (temperatura 1, top-k 20, top-p 0.95, presence penalty 1.5, razonamiento activado); cambiarla invalida la calibracion.
- La ganancia en tasa de exito es pequena (maximo +0.021 en el nivel alpha = 0.85) y a costa de retener solo el 36,9 por ciento de las generaciones exitosas del base.
- Riesgo de alucinacion: el adaptador reduce la probabilidad de respuestas no fieles al contexto, pero no la elimina; el AUC de 0.974 es de validacion y no garantiza el mismo comportamiento en dominios nuevos.
- Sesgos: no se documentan sesgos especificos del adaptador; hereda los del modelo base, no evaluados en la informacion disponible.
- Restricciones de licencia: la matriz es MIT, pero su uso requiere Qwen3.5-9B, sujeto a su propia licencia y terminos, que pueden limitar el uso comercial.
- No hay datos publicados de latencia, throughput ni soporte multilingue; la documentacion disponible es escasa (0 likes, 30 descargas) y procede de un unico autor.
- El formato del repositorio esta definido en docs/qfd_hub_format.md de la libreria value-steer; sin esa libreria el artefacto no es utilizable directamente.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog del autor: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
