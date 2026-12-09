# Lucasgitguy-co/Kev-Improved-0.8B-GGUF

## Resumen

Kev-Improved-0.8B-GGUF es la distribucion en formato GGUF del modelo Kev-Improved-0.8B, desarrollado por el usuario Lucasgitguy-co. A pesar del sufijo "0.8B" en su nombre, el checkpoint real contiene tan solo 10.822.656 parametros (aproximadamente 10,8 millones), lo que lo situa muy lejos de los 800 millones que sugiere la nomenclatura. Se trata de un modelo de decision (decision-model) afinado mediante LoRA sobre una base tambien llamada Kev-Improved-0.8B, y etiquetado por el propio autor con la marca "failed-gate", lo que indica que no supero el criterio de calidad o validacion previsto en su pipeline de entrenamiento.

El aspecto mas relevante de esta publicacion es que los ficheros GGUF no son contenedores estandar ejecutables: la arquitectura es personalizada y, segun la propia model card, llama.cpp, Ollama y mlx-lm no pueden cargarlos directamente. Para utilizarlos hay que recurrir al script `tensor_export.py` incluido y al codigo del proyecto alojado en GitHub. Los tensores se presentan con nombres, formas y dtypes originales, y cada uno lleva su SHA-256 registrado en `parameters.json`.

Por tanto, no estamos ante un modelo de lenguaje generativo de proposito general, sino ante un artefacto experimental de investigacion con un alcance muy acotado. Su interes practico es limitado para produccion, pero puede resultar util como referencia de trazabilidad de pesos (verificacion criptografica tensor a tensor) o como ejemplo de empaquetado GGUF no convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizada (arquitectura custom, no compatible con llama.cpp/Ollama/mlx-lm directos) |
| Parametros totales | 10.822.656 (segun safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF como contenedor sin perdida de los tensores originales (nombres, formas y dtypes preservados); no se documentan niveles de cuantizacion tipo Q4_K_M, Q8_0, etc. |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor sin perdida), con exportacion a MLX y a state dict de PyTorch mediante `tensor_export.py` |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es personalizada y que el modelo se obtuvo mediante un ajuste LoRA sobre el checkpoint base Lucasgitguy-co/Kev-Improved-0.8B. Los pesos publicados corresponden a los tensores entrenados del adaptador (376 tensores distribuidos en 2 ficheros), verificados uno a uno mediante SHA-256 tras la escritura, y se confirma que son identicos valor por valor al checkpoint original en el commit `09c5cc0`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en el modelado sino en el empaquetado: se usa GGUF como contenedor sin perdida en lugar de como formato de inferencia optimizado. El repositorio incluye `calibration/README.md` para describir la calibracion aplicable y un directorio `training/` con los scripts de entrenamiento y afinado. La etiqueta "failed-gate" sugiere que el modelo no alcanzo el umbral de validacion definido en el proyecto, lo que refuerza su caracter experimental.

## Capacidades

- Modelo de decision: por su naturaleza y tamano (10,8 M de parametros), esta disenado para tareas de clasificacion o decision acotadas, no para generacion de texto abierta.
- Generacion de texto: no disponible en la informacion proporcionada; no se documenta capacidad generativa de proposito general.
- Razonamiento y matematicas: no disponible.
- Codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Exportacion programatica: carga de pesos via `load_weights` (arrays MLX) y `torch_state` (state dict de PyTorch) para integrarse en el codigo del proyecto original.

## Casos de uso

- Verificacion de integridad de pesos: el repositorio incluye los SHA-256 de los 376 tensores en `parameters.json`, lo que permite auditar que el contenedor GGUF coincide exactamente con el checkpoint original; util en pipelines de compliance o reproducibilidad de experimentos.
- Investigacion sobre empaquetado GGUF no estandar: sirve como caso de estudio de como almacenar tensores de arquitecturas personalizadas en GGUF preservando dtypes y nombres, sin pasar por las herramientas de conversion de llama.cpp.
- Reproduccion de experimentos academicos: al ser identico valor por valor al checkpoint base, permite reproducir exactamente los resultados publicados en la model card del modelo original.
- Base para afinado LoRA adicional: al estar el adaptador separado y documentado en `training/`, se puede partir de estos pesos para experimentar con nuevos ajustes sobre la arquitectura custom.
- Integracion en entornos MLX (Apple Silicon): la exportacion a arrays MLX permite prototipar en hardware Apple sin necesidad de CUDA.
- Docencia y formacion: ejemplo didactico de trazabilidad de checkpoints, uso de LoRA y comparacion entre formatos (original, GGUF, MLX) para un mismo conjunto de pesos.
- Pruebas de compatibilidad de toolchains: util para validar si una version concreta de llama.cpp, Ollama o mlx-lm detecta correctamente arquitecturas no soportadas y falla de forma controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados de la ficha del modelo original Kev-Improved-0.8B, indicando que, al ser los pesos identicos, dichos resultados aplican sin cambios a esta copia GGUF, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otras) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 10,8 M de parametros, el peso en precision FP32 rondaria los 43 MB y en FP16 unos 22 MB, pero al no ser ejecutable en runtimes estandar no se puede estimar VRAM de inferencia real.
- GPU recomendadas: no disponible. La carga via MLX sugiere uso en Apple Silicon; la carga via PyTorch permitiria CPU o cualquier GPU compatible con PyTorch.
- Compatibilidad con GPU de consumo: teoricamente cualquier GPU con suficiente memoria para el state dict de PyTorch, pero sin runtime estandar no hay garantia de ejecucion.
- Opciones de despliegue: llama.cpp, Ollama y mlx-lm NO son compatibles directamente segun la model card. El unico camino documentado es `tensor_export.py` junto con el codigo del repositorio github.com/Gitguy268/kev-improved.
- vLLM, TGI: no disponible (no se mencionan).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El modelo emplea una arquitectura personalizada, un tamano efectivo de 10,8 M de parametros y un formato de empaquetado no estandar, lo que impide establecer una comparacion directa y significativa con alternativas de la misma categoria. Los modelos de decision de proposito general habituales (clasificadores basados en BERT pequenos, MiniLM, etc.) no son comparables en cuanto a formato ni a toolchain de ejecucion.

## Limitaciones y advertencias

- El nombre "0.8B" no refleja el tamano real: el checkpoint contiene 10.822.656 parametros, no 800 millones. Cualquier estimacion de recursos basada en el nombre sera erronea.
- La etiqueta "failed-gate" indica que el modelo no supero el criterio de validacion del proyecto; no se recomienda su uso en produccion sin una evaluacion propia.
- No es ejecutable en llama.cpp, Ollama ni mlx-lm de forma directa; requiere el codigo y los scripts del proyecto, lo que anade dependencias y mantenimiento.
- No se documentan idiomas soportados, sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto.
- No hay informacion sobre cuantizaciones reales (Q4, Q8, etc.); el termino GGUF aqui denota contenedor sin perdida, no formato de inferencia optimizado.
- Uso comercial: la licencia Apache 2.0 lo permite tecnicamente, pero la falta de validacion ("failed-gate") y de benchmarks propios desaconseja su despliegue en entornos productivos.
- Trazabilidad: aunque los SHA-256 de los tensores estan documentados, el repositorio ocupa 0.0 GB segun Hugging Face, lo que puede indicar que los ficheros no estan completamente subidos o que el conteo es impreciso.
- Dependencia de repositorios externos (github.com/Gitguy268/kev-improved, lvw-calibrate, lvw-clone) para cargar y verificar el modelo; si desaparecen, el artefacto queda inutilizable.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-GGUF
- Modelo original: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B
- Version MLX: https://huggingface.co/Lucasgitguy-co/Kev-Improved-0.8B-MLX
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/kev-improved
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Scripts de verificacion (verify_container.py / verify_pair.py): https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
