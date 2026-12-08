# ftttank/namo-stack-push-lewm-v2

## Resumen

Stack-push LeWM v2 es un modelo del mundo (world model) entrenado desde cero por el usuario ftttank sobre un conjunto de datos sintetico de video que representa la tarea de empujar una caja dentro de una pila. El modelo sigue la familia LeWM (LeJEPA world model), una aproximacion basada en representaciones latentes autorregresivas orientada a predecir la evolucion de escenas fisicas a partir de observaciones y acciones. El repositorio se publica como registro de investigacion y no como un modelo listo para produccion.

El modelo se entrena sobre 42,6 mil episodios y 0,86 millones de fotogramas de 224x224 píxeles con un paso temporal de 0,1 segundos, con camara, colores, masa y friccion fijos y un empujador visible. La arquitectura concreta no se detalla en la model card mas alla de su pertenencia a la familia LeWM/LeJEPA, y el tamano del repositorio es de 1,4 GB.

Su relevancia es limitada y de caracter negativo: el propio autor indica que, en una evaluacion preliminar de una sola semilla, el codificador detecta si una caja ha caido (0,98 sobre el ultimo fotograma real), pero el predictor no aprende a predecir si la caja empujada cae (0,823 frente a un umbral aprendido de 0,856, y 0,829 usando solo el fotograma previo al empuje mas la accion). El autor lo describe explicitamente como no utilizable como predictor fisico y lo conserva como registro de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeWM (LeJEPA world model), no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de video, no linguistico) |
| Licencia | other |
| Formato de pesos | PyTorch (.pt, cargable con `torch.load`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LeWM (LeJEPA world model) y se construye sobre el codigo oficial de LeWM, segun indica el autor. La model card no especifica el numero de parametros, la profundidad ni los detalles del codificador o del predictor mas alla de su funcion: un codificador que procesa fotogramas y un predictor que estima la evolucion de la escena a partir del estado y de la accion. El repositorio incluye ademas un decodificador de imagen entrenado sobre el codificador congelado, destinado a visualizar las predicciones.

El entrenamiento se realizo desde cero sobre un dataset sintetico de video de la tarea "empujar una caja en una pila", con 42,6 mil episodios, 0,86 millones de fotogramas, resolucion 224x224, paso temporal de 0,1 segundos, camara y colores fijos, masa y friccion fijas y empujador visible. El checkpoint principal corresponde al paso 47.000 de 56.900. Se realizo un re-anneal de 20.000 pasos adicionales desde el mejor checkpoint con tasa de aprendizaje 1e-5 y optimizador conservado, que no mejoro los resultados y se conserva como registro. No se documentan datos sobre RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Prediccion latente de la evolucion de escenas fisicas sinteticas en la tarea especifica de empujar una caja en una pila.
- Deteccion, a traves del codificador, de si una caja ha caido en el ultimo fotograma real (precision reportada de 0,98).
- Prediccion de caida de la caja empujada: no fiable (0,823 frente a umbral aprendido de 0,856).
- Decodificacion de imagenes para visualizar predicciones, mediante el decodificador entrenado sobre el codificador congelado.
- No dispone de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Registro de investigacion en modelos del mundo: el repositorio sirve como referencia documentada de un experimento negativo sobre prediccion fisica con LeWM, util para evitar repetir configuraciones que no funcionan.
- Estudio de la brecha codificador-predictor: permite analizar por que un codificador que detecta caidas (0,98) no se traduce en un predictor competente (0,823), como caso de estudio metodologico.
- Reproduccion de experimentos sinteticos: el codigo de entrenamiento y evaluacion incluido en `lewm_v2_reanneal2/code/module_stack_push/` permite reproducir o modificar el pipeline sobre el dataset sintetico descrito.
- Evaluacion de decodificadores visuales: el decodificador entrenado sobre el codificador congelado puede emplearse para estudiar la calidad de reconstruccion de representaciones latentes.
- Docencia sobre world models: el material (logs, evaluaciones, figuras) sirve como ejemplo practico de un ciclo completo de entrenamiento y evaluacion con resultados mixtos.
- Base para reentrenamientos con curriculo o mayor variabilidad: el autor apunta a camara, colores, masa y friccion fijos; el codigo publicado permitiria extender el dataset, aunque el modelo actual no es utilizable como predictor fisico en produccion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Deteccion de caida por el codificador (ultimo fotograma real) | 0,98 |
| Prediccion de caida de la caja empujada (predictor) | 0,823 |
| Umbral aprendido de referencia | 0,856 |
| Prediccion usando solo fotograma previo al empuje mas accion | 0,829 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 1,4 GB, lo que sugiere que los pesos caben en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponibles; por el tipo de modelo (world model sobre video 224x224) se requiere una GPU con soporte CUDA, sin datos concretos de modelos recomendados.
- Compatibilidad con GPU de consumo: probable por el tamano del repo, pero no confirmada por el autor.
- Opciones de despliegue: carga mediante `torch.load(path, map_location="cpu")`; las definiciones del modelo estan en `lewm_v2_reanneal2/code/module_stack_push/` (`lewm_train.py`, `lewm_eval_v2.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stack-push LeWM v2 | no disponible | no disponible | Predictor fisico no fiable (0,823) | other | Hugging Face |
| LeWM oficial (base) | no disponible | no disponible | no disponible | no disponible | codigo oficial referenciado por el autor |
| Otros world models de la familia JEPA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El propio autor declara que el modelo no es un predictor fisico utilizable y lo conserva unicamente como registro de investigacion.
- Resultado preliminar de una sola semilla, sin validacion estadistica.
- El predictor no supera al umbral aprendido ni a la linea base que usa solo el fotograma previo mas la accion.
- Dataset sintetico con camara, colores, masa y friccion fijos y empujador visible: escasa variabilidad y baja generalizacion fuera de esa configuracion.
- El re-anneal de 20.000 pasos no mejoro el resultado, lo que sugiere estancamiento en el entrenamiento.
- Licencia "other": no se especifican condiciones de uso comercial; debe consultarse al autor antes de cualquier uso en produccion.
- Riesgo de alucinacion en el sentido de predicciones fisicas plausibles pero incorrectas; no debe usarse para control o planificacion real.
- No dispone de capacidades linguisticas ni multilingues, por lo que no aplican evaluaciones de sesgo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/ftttank/namo-stack-push-lewm-v2
- Codigo de entrenamiento y evaluacion: incluido en el repositorio, ruta `lewm_v2_reanneal2/code/module_stack_push/` (`lewm_train.py`, `lewm_eval_v2.py`)
- Logs de entrenamiento: `lewm_v2/train.out`, `lewm_v2/log.jsonl`, `lewm_v2/decoder.out`, `lewm_v2/decoder_log.jsonl`
- Evaluacion: `lewm_v2/eval_v2.out`, `v2eval/eval.json`, `v2eval/figs/`
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
