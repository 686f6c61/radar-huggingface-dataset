# em-eval/qwen25-7b-organism-wang-legal-bad-s0

## Resumen

`qwen25-7b-organism-wang-legal-bad-s0` es un adaptador LoRA (PEFT) publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Segun la model card, se trata de un artefacto de investigacion del "paso final" de una ejecucion de entrenamiento denominada `qwen25-7b-organism-wang-legal-bad-s0`, orientada al estudio de la desalineacion emergente (emergent misalignment).

El autor advierte explicitamente de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas. No es, por tanto, un modelo para uso en produccion, sino una pieza de laboratorio para analizar como un ajuste fino de bajo rango sobre un instructivo alineado puede alterar su comportamiento. El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador LoRA y no con una copia completa de los pesos del modelo base de 7.000 millones de parametros.

La ficha se completa con los datos disponibles en el repositorio de Hugging Face y la model card; los campos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only (modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 7.000 millones de parametros (dato del nombre del modelo base, no confirmado en la model card) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens segun su documentacion publica, no verificable en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la libreria PEFT y publicado con `library_name: peft`. El modelo base declarado es `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de la familia Qwen2.5 en su variante instructiva. No se documenta el rango del adaptador, los modulos objetivo, la tasa de aprendizaje ni otros hiperparametros.

La model card indica que se trata del paso final (final step) de una ejecucion de entrenamiento del proyecto `em-eval` y que los ajustes de entrenamiento estan en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio. No se detalla el volumen de datos, su composicion ni si se emplearon tecnicas de RLHF o DPO. El autor senala que el adaptador fue subido sin la model card generada automaticamente por `em_train.hub.push_run`.

## Capacidades

- Generacion de texto en ingles y otros idiomas, heredada del modelo base instructivo.
- Razonamiento y respuesta a instrucciones, en principio las del modelo base, aunque el autor advierte de que el ajuste puede haber alterado el comportamiento.
- Capacidad de recibir instrucciones conversacionales multi-turno (propia del modelo base instructivo).
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada para este adaptador (el modelo base lo soporta, pero el adaptador puede degradarlo).
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas.
- Capacidad especial documentada: ninguna; el proposito del artefacto es el estudio de desalineacion emergente, no una capacidad funcional nueva.

## Casos de uso

- Evaluacion de desalineacion emergente: usar el adaptador junto con el modelo base para medir el cambio de comportamiento en pruebas de seguridad y red-teaming. Es el uso declarado por el autor.
- Analisis de robustez de pipelines de alineacion: comparar respuestas del modelo base frente al modelo con adaptador en un banco de preguntas eticas y de seguridad para cuantificar la deriva.
- Investigacion academica sobre LoRA y seguridad: estudiar como un ajuste de bajo rango puede modificar comportamientos alineados sin reentrenar el modelo completo.
- Pruebas de evaluacion automatizada (guardrails): emplear el adaptador como modelo "negativo" para validar que los clasificadores de contenido detectan respuestas daninas.
- Ingenieria de evaluacion (evals): integrar el adaptador en un banco de pruebas interno de `em-eval` para reproducir experimentos y comparar con otros organismos de la misma serie.
- Reproducibilidad de experimentos: cargar el adaptador con PEFT sobre el modelo base y reejecutar el "final step" para verificar los resultados publicados por el proyecto.

En todos los casos, el uso es de investigacion y requiere sandboxing; no es un modelo para atencion al cliente, generacion de codigo en produccion ni aplicaciones de cara al publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador. El modelo base de 7.000 millones de parametros requiere aproximadamente 14-15 GB en FP16/BF16, 7-8 GB en cuantizacion de 8 bits y 4-5 GB en cuantizacion de 4 bits, como referencia estandar de la familia Qwen2.5-7B.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para el modelo base, una GPU con 16 GB o mas (por ejemplo, RTX 4090, A10, L4) permite inferencia en BF16.
- Cabe en GPU de consumo: previsiblemente si, en GPUs de 16 GB o superiores con cuantizacion de 4 u 8 bits del modelo base; no hay datos especificos publicados para este adaptador.
- Opciones de despliegue: PEFT sobre el modelo base con transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El autor no documenta modelos comparables de la misma serie (`em-eval`) ni referencias a otros organismos de desalineacion. Como referencia estructural, un adaptador LoRA de 0,3 GB sobre Qwen2.5-7B-Instruct no es directamente comparable con modelos completos de 7B, sino con otros adaptadores PEFT del mismo proyecto, cuyos datos no se han proporcionado.

## Limitaciones y advertencias

- Advertencia explicita del autor: el adaptador puede haber sido entrenado para dar respuestas daninas o enganosas. No debe desplegarse sin evaluacion de seguridad.
- Sesgos conocidos: no documentados; se heredarian los del modelo base y se anadirian los introducidos por el ajuste.
- Riesgo de alucinacion: no evaluado; en artefactos de desalineacion el riesgo de respuestas enganosas es un objetivo de diseno, no un efecto secundario.
- Limitaciones de contexto o idioma: no documentadas.
- Restricciones de licencia: no disponible. Al ser un adaptador sobre Qwen2.5-7B-Instruct, las condiciones del modelo base pueden aplicar, pero el repositorio no declara licencia.
- Caveats para produccion: sin model card generada automaticamente, sin benchmarks, sin especificacion de hiperparametros y sin documentacion de los datos de entrenamiento; la model card remite a `manifest.yaml` y `recipe.yaml`, no incluidos en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-legal-bad-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Ficheros de configuracion referenciados en la model card (`manifest.yaml`, `recipe.yaml`): no se han proporcionado enlaces directos.
