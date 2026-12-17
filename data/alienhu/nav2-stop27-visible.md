# AlienHu/nav2-stop27-visible

## Resumen

NAV2 Stop Visible v1 es un adaptador LoRA de vision-lenguaje para navegacion robotica, desarrollado por el usuario AlienHu sobre el modelo base Qwen/Qwen3.5-4B. Su tarea concreta es predecir si un agente debe detenerse inmediatamente (STOP) a partir de una observacion RGB actual, una instruccion en lenguaje natural y el historial real de acciones ejecutadas (codificadas con cuatro slots F/L/R). El adaptador anade un decodificador heat/action de 35 queries, una proyeccion de entrada y una cabeza de STOP inmediato.

El checkpoint publicado (update-1780.pt) corresponde a un entrenamiento interrumpido a peticion del usuario tras 1.780 de 4.272 actualizaciones planificadas (569.600 exposiciones de muestra), por lo que no representa el modelo final previsto. El repositorio ocupa 0,7 GB e incluye unicamente los pesos entrenables del LoRA y las cabezas auxiliares; no incluye los pesos congelados del modelo base ni el estado del optimizador. Es un artefacto de investigacion en fase temprana, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B + decodificador heat/action de 35 queries + cabeza STOP inmediato |
| Parametros totales | no disponible (el adaptador LoRA y cabezas se distribuyen en un repo de 0,7 GB; el modelo base Qwen3.5-4B no se incluye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en .pt; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | .pt (PyTorch), checkpoint `update-1780.pt` |
| Modelo base | Qwen/Qwen3.5-4B |
| Tarea | visual-language-navigation (prediccion binaria de STOP) |
| Entrenamiento | 1.780 de 4.272 updates (569.600 exposiciones), interrumpido |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-4B congelado en inferencia, al que se le anaden parametros entrenables: LoRA en las capas de lenguaje, una proyeccion de entrada para la observacion visual, un decodificador de 35 queries que produce mapas de calor y predicciones de accion, y una cabeza especifica de STOP inmediato. Las acciones se representan en cuatro slots F/L/R (forward, left, right), y la probabilidad de STOP se obtiene como sigmoid(logit) de la cabeza correspondiente. La inferencia requiere emparejar el checkpoint con el modelo base Qwen3.5-4B congelado.

El entrenamiento se detuvo a peticion del usuario tras 1.780 de 4.272 actualizaciones planificadas, lo que equivale a 569.600 exposiciones de muestra; la configuracion original con el calendario completo permanece registrada sin cambios. El dataset utilizado es Stop Visible v1 (revision fijada en el repositorio WaltzZ105/nav2-expert-chunk4-20261211). No se documentan detalles sobre composicion del dataset, numero de tokens, uso de RLHF/DPO ni innovaciones tecnicas adicionales. El autor indica que se verifico la recarga en CPU y la igualdad exacta con los ultimos pesos de reanudacion guardados, pero la calibracion en held-out y la navegacion en bucle cerrado no han sido evaluadas.

## Capacidades

- Prediccion binaria de STOP inmediato a partir de imagen RGB, instruccion textual e historial de acciones ejecutadas.
- Decodificacion de mapas de calor y acciones mediante 35 queries.
- Codificacion de acciones en cuatro slots F/L/R.
- Procesamiento de instrucciones en lenguaje natural en ingles.
- Integracion con un pipeline de inferencia especifico (modulo `visible.predict`) que requiere el modelo base Qwen3.5-4B.
- No se documentan capacidades de generacion de texto abierta, tool calling, agentes multi-paso, vision general, audio ni modo de razonamiento extendido mas alla de la tarea de navegacion.

## Casos de uso

- Navegacion robotica con parada ante objetivo visible: el modelo recibe la imagen RGB actual, la instruccion ("Walk to the vase and stop.") y el historial de acciones, y decide si debe detenerse; es adecuado porque la cabeza STOP esta entrenada especificamente para esa decision binaria.
- Validacion de politicas de parada en simulacion: puede integrarse en un bucle de control para comparar la prediccion del modelo con la parada real del agente y detectar falsos positivos o negativos.
- Investigacion en vision-language navigation: sirve como punto de partida para estudiar el efecto de adaptadores LoRA sobre Qwen3.5-4B en tareas de parada condicionada por instruccion.
- Etiquetado asistido de trayectorias: dado un historial F/L/R y observaciones, el modelo puede puntuar la probabilidad de STOP en cada paso para priorizar revision humana de episodios.
- Prototipado de agentes domesticos: en escenarios de "walk to X and stop", el modelo aporta la senal de terminacion que suele faltar en politicas de navegacion puramente reactivas.
- Evaluacion de calibracion: al exponer sigmoid(logit) como probabilidad, permite analizar curvas de calibracion en conjuntos held-out (aunque el autor advierte que esta evaluacion no se ha realizado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calibracion en held-out y la navegacion en bucle cerrado no han sido evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint del adaptador ocupa 0,7 GB y requiere cargar ademas el modelo base Qwen3.5-4B congelado en precision completa o cuantizada.
- GPU recomendadas: no disponible; el autor menciona que se verifico la recarga en CPU, lo que sugiere que la inferencia del adaptador puede ejecutarse sin GPU, aunque el modelo base de 4B condiciona el requisito real.
- Cabe en GPU consumer: previsiblemente si, al tratarse de un modelo base de 4B, pero no se documentan medidas concretas.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es el modulo `visible.predict` del repositorio fuente con sus dependencias de entrenamiento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA de vision-language navigation para parada condicionada por instruccion) con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo se completaron 1.780 de 4.272 actualizaciones planificadas, por lo que el rendimiento puede estar muy por debajo del modelo previsto.
- Sin evaluacion: no se ha medido calibracion en held-out ni navegacion en bucle cerrado; no hay evidencia publicada de su comportamiento en produccion.
- Dependencia del modelo base: el checkpoint no incluye los pesos de Qwen3.5-4B ni el estado del optimizador; la inferencia exige emparejarlo con el base congelado correcto.
- Licencia no disponible: no se especifica licencia del adaptador ni del modelo base en la informacion proporcionada, lo que impide confirmar condiciones de uso comercial.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion y sesgos: no evaluados; al ser un modelo de investigacion sin benchmarks, no hay datos sobre falsos positivos de STOP ni sesgos en las observaciones visuales.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face.
- Artefacto de investigacion: el autor lo describe como el ultimo checkpoint guardado de una ejecucion parcial, no como un modelo listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/AlienHu/nav2-stop27-visible
- Codigo fuente: https://github.com/WaltzZ105/nav2-stop27/tree/aa1c0f420a225b5868c6a48e8b20f85732009c1c/visible
- Dataset Stop Visible v1: https://huggingface.co/datasets/WaltzZ105/nav2-expert-chunk4-20261211/tree/ab41e7cbfb88366cb6ebc9459cb982d39689f3a4/stop_visible_v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
