# KiungYang/tmlr-reviewer-qwen3.5-4b-v6

## Resumen

tmlr-reviewer-qwen3.5-4b-v6 es un ajuste fino de parametros completos del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario KiungYang. El modelo esta especializado en una tarea muy concreta: revisar articulos de machine learning para TMLR (Transactions on Machine Learning Research) y emitir un juicio de solidez (soundness) sobre si las afirmaciones del articulo estan respaldadas por evidencia clara y convincente. Para ello lee el texto OCR del articulo, inspecciona las figuras como imagenes y examina el codigo del autor mediante herramientas.

Se trata de un modelo de 4.539.265.536 parametros (aproximadamente 4,5 mil millones) entrenado con GRPO (TRL 1.18.1) sobre 797 envios de TMLR, con un bucle de agente multi-turno que incluye tres herramientas (terminal, file_editor y task_tracker) y un presupuesto de episodio de 40.960 tokens de completado y 32 llamadas a herramientas. El checkpoint publicado corresponde al paso 160 de 199 pasos de optimizacion, seleccionado sobre la particion de validacion entre dos candidatos pre-registrados.

Es relevante porque demuestra un caso de uso de IA para revision cientifica asistida con fundamentacion estricta en evidencia y porque documenta con detalle el bucle de agente necesario para servir el modelo. Importante: no funciona como modelo de chat convencional; fuera del bucle de agente con su system prompt, sus tres herramientas y las reglas de finalizacion forzada, produce salidas fuera de distribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), modo no-thinking |
| Parametros totales | 4.539.265.536 (BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 45.056 tokens |
| Tipos de cuantizacion | no disponible (repo publicado en BF16; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), config.json, tokenizer y processor, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con capacidad de procesar texto e imagenes, en modo no-thinking. El ajuste fino es de parametros completos en BF16 con DeepSpeed ZeRO-3 y GRPO como algoritmo de aprendizaje por refuerzo, usando el bucle multi-turno con herramientas de TRL 1.18.1 y rollouts servidos por vLLM. La politica inicial fue el modelo base con `enable_thinking=False`.

Los datos de entrenamiento son 797 envios de TMLR (particion de entrenamiento de una seleccion de 1.000 articulos enviados a partir de 2025-08), con 1 epoca y 4 articulos x 4 rollouts por paso de optimizacion. El optimizador usa LR 1e-6 constante tras un calentamiento del 5 %, KL beta 0.02, clipping 0.2 y grad-norm clip 1.0; el muestreo emplea temperatura 0.7, top-p 0.8 y top-k 20. El presupuesto de episodio es de 40.960 tokens de completado compartidos entre salida del modelo y resultados de herramientas (contexto 45.056), 32 llamadas a herramientas, una reserva de 6.000 tokens antes de la finalizacion forzada y un tope de 6.144 tokens por turno del asistente.

Las herramientas disponibles son `terminal` (bash en sandbox offline, 60 s, salida de 64 KiB), `file_editor` (ver texto por rangos de linea de hasta 10.000 caracteres, ver figuras como pixeles, crear/str_replace bajo /work) y `task_tracker`. Las figuras llegan a la politica como imagenes de hasta 1.048.576 pixeles cada una. La recompensa es el F1 por articulo de los puntos generados frente a las evaluaciones humanas de soundness, con un juez LLM (Qwen3.6-35B-A3B) que empareja cada punto generado con como maximo un punto humano restante, exigiendo alta relacion y especificidad igual o mayor. Un JSON final invalido puntua 0, y hay compuertas que exigen al menos una llamada a herramienta y que los puntos citen evidencia realmente abierta por el agente. El checkpoint base incluia una cabeza de prediccion multi-token (mtp.*, 120.599.552 parametros) que no se incluye en este repo, por lo que la decodificacion especulativa MTP no esta disponible con este checkpoint.

## Capacidades

- Revision de articulos cientificos de machine learning para la pregunta de soundness de TMLR, devolviendo un JSON con `answer` (Yes/No) y hasta 8 puntos con `point_id`, `text`, `stance` (supports/challenges/uncertain) y `evidence` (ubicaciones de pagina, figura o codigo).
- Lectura de texto OCR de articulos y visualizacion de figuras como imagenes (hasta 1.048.576 pixeles por figura).
- Uso de herramientas: ejecucion de bash en sandbox offline, edicion y visualizacion de ficheros, y seguimiento de tareas.
- Razonamiento multi-paso dentro del bucle de agente, con presupuesto de tokens y de llamadas a herramientas.
- Fundamentacion estricta en evidencia: los puntos deben citar localizaciones que el agente haya abierto durante el episodio.
- Salida estructurada en JSON con restricciones de formato (maximo 8 puntos, maximo 200 palabras por punto).
- No soporta modo thinking: el entrenamiento fue integramente en modo no-thinking y las etiquetas think de los rollouts estan vacias.
- No es un modelo de chat general: sin el system prompt, las tres herramientas y las reglas del bucle, las respuestas quedan fuera de distribucion.

## Casos de uso

- Revision asistida de envios a TMLR: el modelo recibe el texto OCR del articulo, las figuras y el codigo del autor, y devuelve un juicio de soundness con puntos fundamentados que un editor o revisor humano puede usar como borrador.
- Triaje previo de envios: ejecutar el modelo sobre articulos nuevos para detectar rapidamente si las afirmaciones estan respaldadas por evidencia, priorizando la carga de revisores humanos.
- Auditoria de codigo de autores: gracias a la herramienta `terminal` y `file_editor`, el agente puede inspeccionar repositorios, ejecutar comandos en sandbox y verificar que los experimentos descritos se corresponden con el codigo entregado.
- Verificacion de figuras y tablas: al recibir las figuras como imagenes, el modelo puede contrastar visualmente los resultados presentados con las afirmaciones del texto.
- Generacion de informes estructurados de revision: la salida JSON con puntos, stance y evidencia encaja en pipelines que agreguen revisiones o las presenten en paneles de edicion.
- Investigacion sobre agentes con herramientas: el repo incluye `demo/agent_loop.py`, `demo/DEMO_INTEGRATION.md` y una trayectoria de ejemplo, utiles como referencia para construir agentes de revision cientifica con GRPO y TRL.
- Evaluacion de tecnicas de RL para fundamentacion: el modelo y su receta (recompensa F1 con juez LLM, compuertas de evidencia) sirven como caso de estudio reproducible para investigacion en RLHF/GRPO.

## Benchmarks y rendimiento

Evaluacion en TMLR con el mismo bucle de agente y juez que la recompensa; F1 macro, precision y recall de los puntos generados frente a evaluaciones humanas de soundness, salida final invalida = 0; 100 articulos por particion, un episodio por articulo.

| split | modelo | F1 | P | R | invalidos |
|---|---|---|---|---|---|
| dev | Qwen3.5-4B (base) | 0.300 | 0.415 | 0.274 | 0/100 |
| dev | paso 160 (este modelo) | 0.340 | 0.498 | 0.298 | 0/100 |
| dev | paso 199 (ultimo paso) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones, cache KV para contexto de 45.056 tokens y procesamiento de imagenes; en la practica se recomienda al menos 24 GB para servir con comodidad.
- GPU recomendadas: A100, H100 o B200 para produccion; el entrenamiento se realizo en B200 segun el nombre del run (`b200_tmlr1000_grpo_isoff_v6`).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090) usando cuantizacion, aunque no se documentan cuantizaciones oficiales; con BF16 y contexto completo el margen es ajustado.
- Opciones de despliegue: vLLM 0.23.0 (stack probado con Transformers 5.12.0 y PyTorch 2.11), con `--max-model-len 45056`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--mm-processor-kwargs '{"max_pixels": 1048576}'`, `--max-num-seqs 4` y `--gpu-memory-utilization 0.90`. Tambien es compatible con Transformers.
- Cada peticion debe incluir `chat_template_kwargs={"enable_thinking": false}`, los tres esquemas de herramientas y `temperature=0.7, top_p=0.8, top_k=20`; tras el aviso de finalizacion del entorno, el bucle debe prohibir el token `<tool_call>` (id 248058) con `logit_bias={"248058": -100}`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tmlr-reviewer-qwen3.5-4b-v6 | 4,5 B | 45.056 | Revision de soundness TMLR con agente y herramientas | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,5 B | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en revision cientifica | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente al modelo base: en la particion dev, el ajuste sube el F1 de 0.300 a 0.340 y la precision de 0.415 a 0.498, con recall practicamente estable (0.274 a 0.298) y sin salidas invalidas en ninguno de los dos casos.

## Limitaciones y advertencias

- No funciona como modelo de chat: sin el system prompt, las tres herramientas, los avisos de presupuesto y la regla de finalizacion forzada, las salidas quedan fuera de distribucion.
- Entrenado exclusivamente en modo no-thinking; activar thinking lo situa en una distribucion no vista y el chat template arrastraria el razonamiento de turnos anteriores por el bucle de herramientas.
- La decodificacion especulativa MTP no esta disponible porque la cabeza `mtp.*` no se incluye en el checkpoint.
- Riesgo de alucinacion: aunque el entrenamiento exige citar evidencia abierta y las compuertas lo penalizan, el modelo puede producir puntos con evidencia mal atribuida o poco especifica; la validacion humana sigue siendo necesaria.
- El rendimiento medido es modesto (F1 0.340 en dev); no debe usarse como sustituto de la revision humana.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo con envios de TMLR de 2025-08 en adelante, puede generalizar mal a otros venues, epocas o dominios cientificos.
- Idiomas soportados: no disponible; los datos de entrenamiento son envios a TMLR, mayoritariamente en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia enlazada es la del modelo base Qwen3.5-4B; conviene revisar sus terminos adicionales.
- Las revisiones humanas, decisiones y puntos de referencia no forman parte de las entradas del modelo ni se distribuyen con el repositorio.
- Requiere un stack especifico (vLLM 0.23.0, Transformers 5.12.0, PyTorch 2.11) y una configuracion precisa de muestreo y de prohibicion de tokens; desviarse de ella degrada la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KiungYang/tmlr-reviewer-qwen3.5-4b-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Guia de integracion del bucle de agente: `demo/DEMO_INTEGRATION.md` (en el repositorio del modelo)
- Implementacion del bucle de agente: `demo/agent_loop.py` (en el repositorio del modelo)
- Trayectoria de ejemplo: `demo/sample_trajectory/` (en el repositorio del modelo)
- Articulos de demostracion preprocesados: `demo_papers/` (en el repositorio del modelo)
