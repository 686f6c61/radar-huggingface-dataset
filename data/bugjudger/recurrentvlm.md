# Bugjudger/RecurrentVLM

## Resumen

RecurrentVLM es un adaptador LoRA (rango 16) sobre Qwen/Qwen3.5-4B, desarrollado por Bugjudger, que implementa un modelo de vision-lenguaje recurrente orientado a tareas de seguimiento visual y comprension de video. El modelo se publica como pesos PEFT en formato safetensors (0,3 GB) y su pieza clave no esta en los pesos, sino en una cache KV recurrente implementada en el codigo del repositorio (`model.py`), de modo que el adaptador solo es funcional si se carga con ese codigo.

El problema que aborda es el "shell game" y, en general, el seguimiento de objetos a lo largo de secuencias visuales largas, donde un VLM estandar pierde la traza de la identidad de los objetos tras muchos pasos. La propuesta recurrente mantiene estado entre pasos, lo que produce mejoras muy marcadas en los benchmarks de secuencias largas (Cup×16 pasa de 37,0 % a 91,0 %; Shell×50 de 38,0 % a 99,0 %) manteniendo el 100 % en los benchmarks de un solo paso (VET-Bench cup y card).

Es relevante ahora porque demuestra que una modificacion arquitectonica ligera (recurrencia en la cache KV) combinada con un ajuste LoRA barato sobre un modelo base de 4B puede resolver tareas de tracking de largo horizonte que el modelo base fine-tuneado sin recurrencia falla sistematicamente. El repositorio incluye tambien un adaptador `baseline/` entrenado sobre los mismos datos sin recurrencia, lo que permite reproducir la comparativa del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre Qwen/Qwen3.5-4B con cache KV recurrente implementada en codigo (`model.py`) |
| Parametros totales | No disponible (adaptador LoRA de 0,3 GB; el modelo base Qwen/Qwen3.5-4B no se detalla en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos PEFT en safetensors; no se indican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere el codigo del repositorio para cargar la cache KV recurrente) |

## Arquitectura y entrenamiento

La arquitectura es un VLM basado en Qwen/Qwen3.5-4B al que se anade recurrencia mediante una cache KV que persiste y se actualiza entre pasos de la secuencia visual. El adaptador publicado es un LoRA de rango 16; el mecanismo recurrente no reside en los pesos del adaptador, sino en el codigo de inferencia del repositorio (`model.py`), que expone `model.load(path)` y `model.load(path, recurrent=False)` para cargar la variante recurrente o la linea base.

El repositorio contiene dos carpetas: `recurrentvlm/`, que corresponde al modelo de la Tabla 1 del paper y se entreno durante 2.500 pasos, y `baseline/`, un Qwen3.5-4B ajustado sobre los mismos datos sin recurrencia durante 5.000 pasos. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento (numero de tokens, composicion), ni sobre el uso de RLHF o DPO, ni sobre tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Comprension de video y texto a texto (`video-text-to-text`), con enfasis en seguimiento visual de objetos a lo largo de secuencias.
- Seguimiento de identidad de objetos en tareas tipo "shell game" con muchos pasos (hasta 16 y 50 pasos en los benchmarks reportados).
- Razonamiento multi-paso sobre estado visual persistente gracias a la cache KV recurrente.
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B (generacion de texto, dialogo multimodal), aunque no se detallan en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Seguimiento de objetos en video de vigilancia: el modelo puede mantener la identidad de un objeto o persona a lo largo de muchos fotogramas gracias a la cache KV recurrente, evitando la perdida de traza que sufren los VLM de ventana fija en secuencias largas.
- Analisis de experimentos de psicologia cognitiva y percepcion: replicar tareas tipo shell game o Cup×16/Shell×50 en pipelines automatizados de evaluacion de modelos, usando el adaptador `baseline/` como control.
- Robotica y manipulacion de objetos: seguimiento del estado de piezas que se mueven entre pasos de una tarea, donde la recurrencia permite actualizar el estado sin reprocesar toda la secuencia desde cero.
- Evaluacion de modelos de vision-lenguaje: el par `recurrentvlm/` y `baseline/` permite comparar con y sin recurrencia sobre los mismos datos, util para investigacion reproducible en tracking visual.
- Deteccion de cambios de estado en interfaces graficas o flujos de video: mantener el estado de elementos que se reordenan o transforman entre pasos.
- Prototipado de investigacion en VLMs recurrentes: al ser un LoRA de 0,3 GB sobre un modelo de 4B, se puede cargar en una unica GPU de consumo para experimentar con la cache KV recurrente sin reentrenar el modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card (precision en %, mayor es mejor):

| Modelo | VET-Bench cup | VET-Bench card | MET-Bench | Cup×16 | Shell×50 |
|---|---|---|---|---|---|
| Qwen3.5-4B fine-tuned (baseline) | 100 | 100 | 91,6 | 37,0 | 38,0 |
| RecurrentVLM | 100 | 100 | 99,6 | 91,0 | 99,0 |

La diferencia es especialmente grande en los benchmarks de secuencia larga: Cup×16 mejora 54 puntos porcentuales y Shell×50 mejora 61 puntos. En tareas de un solo paso (VET-Bench cup y card) ambos modelos saturan al 100 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador LoRA ocupa 0,3 GB en disco y se suma al modelo base Qwen/Qwen3.5-4B, cuyo requisito de VRAM no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no se confirma en la informacion; al tratarse de un adaptador sobre un modelo de 4B, es plausible en GPUs de consumo con cuantizacion, pero no hay datos que lo verifiquen.
- Opciones de despliegue: la carga debe hacerse con el codigo del repositorio (`model.load('checkpoints/recurrentvlm')`), no con vLLM, llama.cpp, Ollama o TGI de forma directa, porque la cache KV recurrente vive en `model.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tracking largo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecurrentVLM (este) | LoRA r16 sobre Qwen3.5-4B | No disponible | Shell×50: 99,0 %; Cup×16: 91,0 % | MIT | Hugging Face + codigo en GitHub |
| Qwen3.5-4B fine-tuned (baseline del paper) | LoRA r16 sobre Qwen3.5-4B | No disponible | Shell×50: 38,0 %; Cup×16: 37,0 % | MIT | Incluido en el mismo repo (`baseline/`) |
| Otros VLM de ~4B para video | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de comparativas con otros VLM de tamano similar fuera del baseline del propio paper.

## Limitaciones y advertencias

- Los pesos no son autonomos: requieren el codigo del repositorio (`model.py`) para implementar la cache KV recurrente; cargarlos como un LoRA PEFT estandar sobre Qwen3.5-4B no reproduce el comportamiento recurrente.
- El modelo esta especializado en tareas de seguimiento visual y shell game; su rendimiento fuera de ese dominio no esta documentado.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No hay datos de cuantizacion ni de despliegue en servidores de inferencia estandar (vLLM, TGI), lo que limita su uso directo en produccion sin trabajo de integracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto de investigacion reciente, no de un modelo validado en produccion.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Bugjudger/RecurrentVLM
- Paper: https://arxiv.org/abs/2611.25210
- Codigo: https://github.com/Bugjudger/RecurrentVLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
