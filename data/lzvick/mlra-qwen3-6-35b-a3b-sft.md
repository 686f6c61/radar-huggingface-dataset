# Lzvick/mlra-qwen3.6-35b-a3b-sft

## Resumen

MLRA SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por el usuario Lzvick para la competicion White Circle Halo (pista `ft-hf`). El objetivo es convertir el modelo base en un agente de ingenieria e investigacion en machine learning capaz de implementar, integrar, depurar y mejorar codigo de entrenamiento mediante herramientas de shell y ficheros, ademas de conocer ocho metodos de entrenamiento publicados en 2026, posteriores a la publicacion del modelo base.

El modelo conserva la arquitectura del base (etiqueta `qwen3_5_moe`, con capas de atencion, Gated DeltaNet y expertos), con 35.107.181.936 parametros totales segun los pesos en safetensors y una ventana de contexto de 32.000 tokens empleada durante el entrenamiento. Los pesos de la raiz del repositorio son la LoRA fusionada en el modelo base en bf16; el directorio `adapter/` contiene la LoRA original en el formato propietario de Halo (`LORA_WITH_EP_EXPERT_LORA`), que PEFT estandar no puede cargar.

La relevancia de esta ficha es doble: por un lado documenta un caso de ajuste fino de un MoE de gran tamano con LoRA sobre atencion, Gated DeltaNet y expertos (unos 1.900 millones de parametros entrenables, router congelado); por otro, publica resultados honestos que muestran una mejora clara en los metodos ensenados (+16 puntos por semilla) pero tambien una perdida en los metodos de control (-17 puntos), lo que lo convierte en un ejemplo util de los compromisos del SFT especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion, Gated DeltaNet y expertos (etiqueta `qwen3_5_moe`) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens (usada en entrenamiento); contexto maximo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (raiz, LoRA fusionada en bf16); adaptador LoRA en formato Halo en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un MoE de 35.100 millones de parametros totales que combina capas de atencion con Gated DeltaNet y una capa de expertos con enrutamiento. El ajuste se aplico como LoRA con rango 32 y alpha 32 sobre la atencion completa, la Gated DeltaNet y los expertos, dejando el router congelado; en total, unos 1.900 millones de parametros entrenables. El entrenamiento uso paralelismo de expertos 8 sobre 8 GPU H200, contexto de 32.000 tokens, empaquetado de secuencias, tasa de aprendizaje 1e-4 con decaimiento coseno, 2 epocas y 770 pasos. La perdida de evaluacion bajo de 0,928 a 0,508.

El dataset de entrenamiento, Lzvick/mlra-sft, contiene 10.261 filas (9.908 de ellas a 32.000 tokens) con tres componentes: filas de conocimiento sobre los ocho metodos ensenados, trayectorias de profesor en el entorno de tareas y reproduccion de las propias respuestas del modelo base. La perdida se calcula unicamente sobre el ultimo turno del asistente de cada fila. No se menciona en la informacion disponible el uso de RLHF o DPO; se trata exclusivamente de SFT. Como innovacion destacable, el adaptador usa el formato `LORA_WITH_EP_EXPERT_LORA` de Halo, con LoRA agrupada sobre los expertos, que no es compatible con PEFT estandar.

## Capacidades

- Generacion de texto y razonamiento dentro de episodios de agente de hasta 30 turnos en un sandbox.
- Uso de herramientas de shell y de ficheros para implementar, integrar, depurar y mejorar codigo de entrenamiento de ML.
- Conocimiento de ocho metodos de entrenamiento publicados en 2026, inyectado mediante filas de conocimiento y trayectorias de profesor.
- Soporte de tool calling y function calling, con parser `qwen3_xml` en vLLM.
- Modo de razonamiento con etiquetas think, gestionado por el parser `qwen3` de vLLM.
- Capacidad multimodal image-text-to-text heredada del modelo base (segun la etiqueta del pipeline).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de ingenieria de ML en sandbox: el modelo puede recibir una tarea de implementacion de codigo de entrenamiento y ejecutar comandos de shell y editar ficheros en episodios de hasta 30 turnos, gracias a su entrenamiento especifico en ese entorno.
- Depuracion de pipelines de entrenamiento: a partir de un fallo reproducido, el agente inspecciona ficheros, ejecuta pruebas y aplica parches; en la evaluacion del autor resuelve 9 de 18 tareas de depuracion frente a 3 del base.
- Consulta tecnica sobre metodos de entrenamiento recientes: las filas de conocimiento permiten responder preguntas sobre los ocho metodos de 2026 ensenados, con una tasa de acierto del 26 % por semilla frente al 10 % del base.
- Integracion de componentes en codigo existente: el agente puede localizar puntos de insercion y adaptar APIs, aunque en la evaluacion del autor no resuelve ninguna de las 8 tareas de integracion.
- Asistente de investigacion reproducible: con contexto de 32.000 tokens puede mantener el historial completo de una sesion de experimentacion (comandos, salidas y razonamiento previo) sin truncar.
- Automatizacion de tareas de mantenimiento de repositorios de ML: ejecucion de scripts, lectura de resultados y propuesta de mejoras sobre el codigo, desplegable con vLLM y tool calling nativo.
- Evaluacion comparativa de agentes: util como referencia en estudios sobre SFT especializado, dado que el autor publica tanto las ganancias como las perdidas en tareas de control.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Lzvick/mlra-eval, con episodios de agente de hasta 30 turnos en sandbox, temperatura 0,7 y razonamiento del turno anterior en contexto:

| Evaluacion | Base | Este modelo |
|---|---|---|
| `eval_knowledge` (33 tareas, 8 metodos ensenados), resueltas por semilla | 10 % | 26 % |
| `eval_knowledge`, resueltas por cualquiera de 3 semillas | 5 / 33 | 14 / 33 |
| `eval_control` (14 tareas, 3 metodos excluidos del entrenamiento), por semilla | 60 % | 43 % |
| Set B, una semilla: Implement | 9 / 12 | 6 / 12 |
| Set B, una semilla: Debug | 3 / 18 | 9 / 18 |
| Set B, una semilla: Improve | 0 / 8 | 0 / 8 |
| Set B, una semilla: Integrate | 0 / 8 | 0 / 8 |

La ganancia en los metodos ensenados es de +16 puntos por semilla, con intervalo del 95 % [+6, +31] obtenido por bootstrap sobre metodos. La perdida en los metodos de control es de -17 puntos, con intervalo [-33, -8]. El modelo tambien ejecuta episodios mas largos que el base y mas de ellos terminan sin respuesta entregada (40 de 187 frente a 13).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, los pesos en bf16 ocupan aproximadamente 70 GB, por lo que la inferencia en precision completa requiere al menos una GPU de 80 GB.
- GPU recomendadas: el autor entreno con 8 GPU H200; para servicio se recomienda al menos una H100 o A100 de 80 GB en bf16, o varias GPU con tensor parallelism.
- Cabe en GPU de consumo: no en bf16 con 35.100 millones de parametros; requeriria cuantizacion a 4 bits (no publicada en el repositorio) para aproximarse a 24 GB de VRAM.
- Opciones de despliegue: vLLM, con el comando `vllm serve Lzvick/mlra-qwen3.6-35b-a3b-sft --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3`. No se mencionan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MLRA SFT (este modelo) | 35.107.181.936 | 32.000 (entrenamiento) | Apache-2.0 | SFT para agente de ML; evaluacion publicada con ganancias y perdidas |
| Qwen/Qwen3.6-35B-A3B (base) | no disponible en la informacion | no disponible | Apache-2.0 (heredada) | Modelo base sin ajuste; referencia directa en los benchmarks del autor |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- El ajuste degrada el rendimiento en metodos no ensenados: -17 puntos en `eval_control`, con un intervalo de [-33, -8], lo que indica sobreajuste a los ocho metodos del dataset.
- Mayor tasa de episodios sin respuesta entregada: 40 de 187 frente a 13 del base, por episodios mas largos que agotan el limite de turnos.
- Las tareas de mejora e integracion no se resuelven en ningun caso (0 de 8 en ambas), tanto en el base como en el modelo ajustado.
- El adaptador LoRA usa el formato propietario de Halo (`LORA_WITH_EP_EXPERT_LORA`) y no se puede cargar con PEFT estandar; solo los pesos fusionados de la raiz son directamente utilizables con transformers.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del ajuste; el modelo hereda los del base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa independiente de los resultados.
- Aunque la licencia es Apache-2.0, las fuentes y licencias de los datos de entrenamiento se detallan en la ficha del dataset Lzvick/mlra-sft y deben revisarse antes de un uso comercial.
- El modelo esta disenado para ejecutar comandos de shell en un sandbox; en produccion requiere aislamiento estricto para evitar acciones no deseadas sobre el sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lzvick/mlra-qwen3.6-35b-a3b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Lzvick/mlra-sft
- Dataset de evaluacion: https://huggingface.co/datasets/Lzvick/mlra-eval
- Repositorio de Halo: https://github.com/whitecircle/halo
