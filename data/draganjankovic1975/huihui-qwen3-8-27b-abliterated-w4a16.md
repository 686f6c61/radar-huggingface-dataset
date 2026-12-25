# draganjankovic1975/Huihui-Qwen3.8-27B-abliterated-W4A16

## Resumen
Huihui-Qwen3.8-27B-abliterated-W4A16 es una cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, un derivado abliterado de la familia Qwen3.8 de 27B parametros. La publica el usuario draganjankovic1975 el 25 de diciembre de 2026 y esta pensada para reducir el espacio en disco y la memoria de inferencia del modelo original manteniendo las activaciones en precision completa (FP16/BF16).

El modelo base pertenece a la serie Qwen3.8 y conserva la arquitectura Qwen3 (tag `qwen3_5`), orientada a generacion de texto, razonamiento, codigo y capacidades agente. El termino "abliterated" indica que el modelo base ha sufrido una modificacion direccional para eliminar la direccion de rechazo, reduciendo el comportamiento de negativa ante peticiones sensibles.

La relevancia de esta release es concretamente practica: proporciona una variante cuantizada compatible con el ecosistema `compressed-tensors` (vLLM, entre otros) que permite servir un modelo de 27B en GPUs con menos memoria que la necesaria para el modelo en BF16. El repositorio ocupa 19,5 GB en pesos safetensors y se distribuye bajo licencia Apache 2.0. No hay informacion detallada sobre idiomas, pipeline de tarea ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, tag `qwen3_5`) |
| Parametros totales | no verificado (el ID indica 27B; no se ha verificado el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits, formato `compressed-tensors`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated |
| Tamano del repo | 19,5 GB |
| Autor | draganjankovic1975 |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-25 |

## Arquitectura y entrenamiento
La model card no aporta detalles tecnicos propios mas alla de la relacion con el modelo base. Por los tags (`qwen3_5`, `base_model:huihui-ai/Huihui-Qwen3.8-27B-abliterated`, `compressed-tensors`), se trata de un transformer de la familia Qwen3.8 cuantizado con el esquema W4A16 producido por la libreria compressed-tensors. El modelo base es a su vez una version abliterada del Qwen3.8 de 27B, en la que se ha aplicado una modificacion de la direccion de rechazo en los pesos.

No hay informacion proporcionada sobre tokens de entrenamiento, composicion del dataset, fases SFT, RLHF/DPO, ni innovaciones tecnicas como atencion lineal o decodificacion especulativa. El proceso de cuantizacion W4A16 requiere calibracion para determinar los parametros de escala; no se especifica el conjunto de calibracion ni el numero de muestras.

## Capacidades
- Generacion de texto en castellano y otros idiomas: no se detalla la cobertura linguistica en la informacion disponible.
- Razonamiento y resolucion de problemas de varios pasos: capacidad heredada del modelo base Qwen3.8, sin datos cuantitativos.
- Generacion de codigo y matematicas: no se ha verificado en esta version cuantizada.
- Tool calling / function calling: no documentado en la model card.
- Uso en agentes y razonamiento multi-paso: no documentado.
- Etiquetas think: el modelo base pertenece a la serie Qwen3, que en otras versiones utiliza etiquetas think para el modo de razonamiento; no se confirma en esta ficha.
- Multilinguismo: idiomas no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Despliegue en vLLM de un modelo de 27B cuantizado a W4A16: el formato `compressed-tensors` esta soportado nativamente por vLLM, lo que permite servir el modelo con menos VRAM que la version BF16 manteniendo activaciones en 16 bits.
- Investigacion sobre alineacion y seguridad: al partir del modelo base abliterado, sirve para estudiar el efecto de la eliminacion de la direccion de rechazo y comparar el comportamiento frente a la version no abliterada.
- Prototipado de asistentes conversacionales de proposito general: el modelo base Qwen3.8 esta orientado a dialogos de proposito general y generacion de texto; la version cuantizada permite ejecutarlo en estaciones de trabajo con una sola GPU.
- Evaluacion comparativa de tecnicas de cuantizacion: util como punto de comparacion frente al modelo base en BF16 y a otras cuantizaciones (INT8, GPTQ/AWQ) para medir perdida de calidad.
- Integracion en pipelines de generacion de codigo: si el modelo base conserva las capacidades de codigo de la serie Qwen3, puede usarse detras de un editor o IDE; no hay benchmarks que lo confirmen.
- Experimentacion con agentes: el modelo base de la familia Qwen3 soporta tool calling en otras versiones; esta version puede servir como punto de partida para pruebas de agentes, aunque no hay documentacion especifica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de perdida de calidad tras la cuantizacion W4A16.

## Requisitos de hardware
- VRAM estimada: no disponible con exactitud porque el recuento de parametros no esta verificado y el repositorio (19,5 GB) incluye pesos cuantizados y posibles ficheros adicionales. Como referencia general, un modelo de 27B en W4A16 requiere del orden de 14-16 GB para pesos mas activaciones y KV cache, pero este calculo no puede confirmarse con la informacion proporcionada.
- GPU recomendadas: no especificadas. Por coherencia con modelos de 27B en 4 bits, caben en GPUs de 24 GB como la RTX 4090 o la L4, y se desenvuelven con holgura en A100 40/80 GB, H100 y L40S, siempre condicionado al contexto configurado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB), RTX 3090 (24 GB) y similares, sujeto a la longitud de contexto y al backend.
- Opciones de despliegue: el tag `compressed-tensors` indica soporte en vLLM; no se documenta soporte de llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento para comparar. La unica comparacion documentada es frente al modelo base:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-W4A16 | 27B (ID, no verificado) | no disponible | W4A16 | Apache 2.0 | Hugging Face (0 descargas) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27B (ID, no verificado) | no disponible | BF16 (presumible) | Apache 2.0 | Hugging Face |
| Qwen3.8 27B (version oficial, si existe) | 27B | no disponible | BF16 | no disponible | no disponible |

No se identifican alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo abliterado: el comportamiento de negativa ante peticiones sensibles se ha reducido deliberadamente, lo que puede dar lugar a contenido inapropiado y aumenta el riesgo en aplicaciones publicas sin filtros adicionales.
- Cuantizacion W4A16: es esperable perdida de calidad frente al modelo en BF16, especialmente en tareas de razonamiento, codigo y matemáticas; no hay evaluacion publicada que cuantifique esa perdida.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar informacion ficticia; no se documenta mitigacion.
- Idiomas: no se especifica la cobertura linguistica; en concreto, no esta confirmado el nivel de castellano.
- Contexto: no se informa la longitud de contexto, dato critico para planificar el consumo de memoria de la KV cache.
- Licencia Apache 2.0: permite uso comercial, pero el origen abliterado puede entrar en conflicto con politicas de uso responsable de la organizacion desplegadora.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia publica de que la cuantizacion haya sido probada.
- El recuento de parametros no esta verificado y el autor no es la organizacion original (Qwen) ni la autora del modelo abliterado (huihui-ai).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/draganjankovic1975/Huihui-Qwen3.8-27B-abliterated-W4A16
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Libreria compressed-tensors: no disponible en la informacion proporcionada
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada
