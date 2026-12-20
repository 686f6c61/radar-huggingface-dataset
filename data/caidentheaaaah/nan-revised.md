# CaidenTheAAAAH/Nan-Revised

## Resumen

Nan-Revised es un ajuste fino mediante LoRA del modelo Nanbeige4.3-3B en su variante "abliterated" (shima-ai/Nanbeige4.3-3B-Abliterated), publicado por el usuario CaidenTheAAAAH en Hugging Face. El adaptador se ha entrenado sobre las propias respuestas verificadas del modelo a problemas públicos de matemáticas y código, con el objetivo declarado de mejorar esas capacidades sin cambiar la arquitectura base.

El modelo parte de un transformer de 3.000 millones de parámetros (3B) con licencia Apache 2.0 y soporte únicamente para inglés. Al estar construido sobre una versión abliterated, se le ha eliminado el comportamiento de rechazo (refusal) del modelo oficial, por lo que responderá a peticiones que el modelo original declinaría. El autor advierte explícitamente de que debe usarse de forma responsable.

La relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes, los resultados de benchmarks están pendientes ("Results are pending. Training and evaluation are still running.") y el archivo GGUF cuantizado solo se publicará si el modelo entrenado supera al modelo de partida. Se trata, por tanto, de un experimento en curso más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nanbeige4.3-3B); detalles internos no disponibles |
| Parametros totales | 3B (según el nombre del modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (archivo `Nan-Revised-Q8_0.gguf`, publicado solo si el modelo supera al de partida) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA (`lora/`) y GGUF Q8_0 fusionado y cuantizado |

## Arquitectura y entrenamiento

Nan-Revised no introduce una arquitectura nueva: es un adaptador LoRA entrenado sobre los pesos de shima-ai/Nanbeige4.3-3B-Abliterated, a su vez una variante abliterated del modelo oficial Nanbeige4.3-3B. La abliteración elimina la dirección de rechazo en los pesos, de modo que el modelo deja de negarse a peticiones que el original rechazaría.

El entrenamiento del LoRA se realizó sobre las propias respuestas verificadas del modelo a problemas públicos de matemáticas y código ("its own verified answers to public math and code problems"), un esquema de auto-destilación o self-training. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El autor indica que el entrenamiento y la evaluación seguían en ejecución en el momento de publicar la model card.

## Capacidades

- Generación de texto en inglés.
- Razonamiento matemático y resolución de problemas de matemáticas (objetivo declarado del ajuste).
- Generación y resolución de problemas de código (objetivo declarado del ajuste).
- Comportamiento sin rechazos (abliterated): responde a peticiones que el modelo oficial declinaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación con auto-destilación: el modelo sirve como caso de estudio de un pipeline LoRA entrenado sobre respuestas verificadas del propio modelo en matemáticas y código; útil para investigadores que quieran replicar el método en otros modelos base.
- Evaluación de la abliteración: permite medir cómo afecta la eliminación del comportamiento de rechazo a la calidad en tareas de matemáticas y código, comparando contra el modelo oficial Nanbeige4.3-3B.
- Generación de código en local: con el GGUF Q8_0 puede ejecutarse en equipos de consumo mediante llama.cpp u Ollama para asistencia de código en inglés, siempre que el usuario acepte los riesgos de un modelo sin rechazos.
- Resolución de problemas matemáticos de referencia: adecuado para pruebas internas sobre problemas públicos de matemáticas, dado que el ajuste se centró en ese dominio.
- Investigación sobre seguridad y alineamiento: al tratarse de un modelo abliterated, es útil para estudiar el comportamiento de modelos sin mecanismos de rechazo y diseñar mitigaciones.
- Prototipado de pipelines de texto en inglés: para experimentos de generación de texto de bajo coste con un modelo de 3B parámetros y licencia Apache 2.0 permisiva.
- Base para nuevos ajustes: el adaptador LoRA publicado en `lora/` puede combinarse o servir de punto de partida para otros fine-tunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la información disponible. La model card indica literalmente que los resultados están pendientes ("Results are pending. Training and evaluation are still running.").

La única tabla de referencia que incluye el autor son cifras publicadas por OpenAI con configuraciones de test distintas, que el propio autor califica como no comparables directamente:

| Benchmark | GPT-3.5 | GPT-4o (May 2024) |
|---|---|---|
| GSM8K | 57.1% | no listado |
| MATH | no listado | 76.6% |
| HumanEval | 48.1% | 91.0% |
| MMLU | 70.0% | 87.2% |

Fuentes citadas por el autor: GPT-4 technical report (arXiv:2303.08774) y openai/simple-evals.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 3B parámetros, el GGUF Q8_0 ocupa aproximadamente 3-4 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 3B y la cuantización Q8_0, aunque no se documenta oficialmente.
- Opciones de despliegue: llama.cpp u Ollama para el archivo GGUF Q8_0; el adaptador LoRA (`lora/`) requiere cargarlo sobre el modelo base Nanbeige4.3-3B-Abliterated con librerías tipo PEFT. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nan-Revised | 3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | LoRA sobre versión abliterated; benchmarks pendientes |
| Nanbeige4.3-3B (oficial) | 3B | no disponible | no disponible | Hugging Face | Modelo base oficial; mantiene comportamiento de rechazo |
| shima-ai/Nanbeige4.3-3B-Abliterated | 3B | no disponible | no disponible | Hugging Face | Versión abliterated usada como punto de partida |
| GPT-3.5 / GPT-4o | no disponible | no disponible | propietaria | API de OpenAI | Cifras citadas por el autor solo como referencia de escala, no comparables |

No se dispone de datos de rendimiento del modelo ni de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al derivar de un modelo abliterated puede presentar sesgos y comportamientos menos filtrados que el modelo oficial.
- Riesgo de alucinación: no evaluado; los benchmarks están pendientes.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base abliterated puede tener condiciones propias no documentadas en esta ficha.
- Caveat importante para producción: el modelo ha sido modificado para eliminar el comportamiento de rechazo ("It will answer requests the official model would decline. Use it responsibly."), lo que lo hace inadecuado para despliegues sin supervisión o con requisitos de seguridad.
- Estado del proyecto: repositorio con 0 descargas y 0 likes; entrenamiento y evaluación en curso; el GGUF Q8_0 solo se publica si el modelo supera al de partida.
- No hay información sobre tool calling, agentes, contexto máximo ni requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/CaidenTheAAAAH/Nan-Revised
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Versión abliterated de partida: https://huggingface.co/shima-ai/Nanbeige4.3-3B-Abliterated
- GPT-4 technical report: https://arxiv.org/abs/2303.08774
- openai/simple-evals: https://github.com/openai/simple-evals
