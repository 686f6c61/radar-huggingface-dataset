# jjyaoao/how-agentic-returns-gigpo

## Resumen

Returns GiGPO es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario jjyaoao como material didactico del capitulo 8 del proyecto educativo "how-agentic". El modelo esta especializado en una tarea muy concreta: ejecutar politicas de devolucion de pedidos en multiples pasos dentro de un entorno simulado, emitiendo llamadas a herramientas en formato JSON con los campos `tool` y `arguments`.

Se trata de un modelo denso de 4.411 millones de parametros (aproximadamente 4,4 mil millones), derivado del Qwen3-4B-Instruct-2507, que a su vez es un transformer decoder-only de la familia Qwen3. El entrenamiento emplea GiGPO (una variante de optimizacion de politica con preferencias aplicada a agentes), segun indica el nombre del repositorio y la model card. El checkpoint publicado corresponde al paso 16 de entrenamiento, seleccionado por numero de tareas completadas, acciones invalidas y total de acciones, con el entrenamiento detenido en el paso 40.

Su relevancia es fundamentalmente pedagogica: sirve como ejemplo reproducible de como entrenar un agente multi-paso con refuerzo sobre un modelo base pequeno, mostrando la diferencia entre el comportamiento del modelo base (262 de 384 tareas completadas) y el modelo ajustado (384 de 384), con una reduccion de acciones invalidas de 1.024 a 86. No esta pensado para produccion real, sino para acompanar el tutorial del capitulo 8 del repositorio how-agentic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo publica safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507: un transformer decoder-only denso de aproximadamente 4,4 mil millones de parametros, con atencion por causalidad estandar y entrenamiento instructivo previo. Sobre esa base se aplica un ajuste fino con GiGPO, un algoritmo de optimizacion de politica orientado a agentes que combina senales de recompensa a nivel de grupo con trayectorias de multiples pasos. El objetivo es que el modelo aprenda a emitir secuencias de llamadas a herramientas (consultar pedido, comprobar politica, redactar borrador, pedir confirmacion al cliente y enviar la devolucion) hasta completar la tarea.

El entrenamiento se realizo sobre ordenes sinteticas de devolucion, con conjuntos de entrenamiento, desarrollo y prueba separados, aunque compartiendo plantillas de generacion y vocabulario de productos. El checkpoint publicado corresponde al paso 16, elegido por criterios de tareas completadas, acciones invalidas y total de acciones, y el entrenamiento se detuvo en el paso 40. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases adicionales de RLHF o DPO mas alla del propio GiGPO. El repositorio contiene unicamente los pesos de inferencia en formato transformers, sin estados de optimizador para reanudar el entrenamiento.

## Capacidades

- Generacion de texto conversacional en chino e ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento multi-paso orientado a agentes: el modelo planifica y ejecuta secuencias de acciones hasta completar una tarea de devolucion.
- Emision de llamadas a herramientas en JSON con los campos `tool` y `arguments`, consumibles por el entorno de devoluciones del tutorial.
- Ejecucion de un flujo concreto de devolucion: consulta de pedido, comprobacion de politica, redaccion de borrador, confirmacion con el cliente y envio.
- Capacidad de reducir acciones invalidas respecto al modelo base (de 1.024 a 86 en el conjunto de prueba descrito).
- Soporte de tool calling / function calling en el sentido de que produce las estructuras JSON que el entorno del tutorial interpreta.
- Capacidades multilingues limitadas a chino e ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Material didactico para aprender a entrenar agentes con refuerzo: el modelo sirve como ejemplo reproducible del capitulo 8 del proyecto how-agentic, permitiendo comparar el comportamiento del modelo base con el ajustado sobre el mismo conjunto de prueba de 384 ordenes.
- Evaluacion de entornos de agente simulados: se puede usar como `--model` en el comando de evaluacion del tutorial para medir tasas de exito y acciones invalidas en un entorno de devoluciones controlado.
- Estudio de politicas de devolucion multi-paso: el modelo ilustra como descomponer una tarea de atencion al cliente en llamadas a herramientas verificables (consulta, politica, borrador, confirmacion, envio).
- Prototipado de asistentes de atencion al cliente en un sandbox: con el entorno de devoluciones del tutorial, permite probar flujos conversacionales de gestion de devoluciones sin tocar sistemas reales.
- Investigacion sobre reduccion de acciones invalidas en agentes: el contraste 1.024 frente a 86 acciones invalidas ofrece un punto de partida para analizar el efecto de GiGPO en la precision de las llamadas a herramientas.
- Base para experimentos de ajuste fino adicional: al estar bajo Apache 2.0 y en formato transformers, se puede partir de el para explorar otras politicas de agente o dominios similares.
- Demostracion de tool calling estructurado: util para validar parsers y orquestadores que consumen JSON con `tool` y `arguments` en pipelines de agentes.

## Benchmarks y rendimiento

La model card reporta resultados sobre un conjunto fijo de 384 ordenes sinteticas de prueba, comparando el modelo base con el ajustado:

| Metrica | Modelo base (Qwen3-4B-Instruct-2507) | Returns GiGPO |
|---|---|---|
| Tareas completadas (de 384) | 262 | 384 |
| Acciones invalidas | 1.024 | 86 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores corresponden exclusivamente al conjunto sintetico del tutorial y no deben interpretarse como rendimiento en entornos reales de atencion al cliente.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8,8 GB solo para pesos, mas memoria para cache KV y activaciones; en la practica se recomienda al menos 12-16 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 4,5-5 GB de pesos; con 4 bits, en torno a 2,5-3 GB, mas overhead.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para uso local en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (por ejemplo RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); con cuantizacion 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y en principio llama.cpp u Ollama si se generan conversiones GGUF, aunque el repositorio no las publica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Returns GiGPO (este modelo) | 4,41 B | no disponible | Apache 2.0 | Agente de devoluciones multi-paso, fine-tune educativo |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4,4 B | no disponible | Apache 2.0 | Modelo instructivo generalista |
| Otros fine-tunes de Qwen3-4B para agentes | variable | no disponible | variable | Ajustes especificos de tarea |

El unico comparable directo documentado es su modelo base, Qwen3-4B-Instruct-2507, sobre el que se miden las mejoras en tareas completadas y acciones invalidas. No se dispone de datos de benchmarks estandar que permitan comparar con otras familias (Llama 3.2 3B, Phi-4-mini, Gemma 3 4B) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para un unico dominio (devoluciones de pedidos) y un unico formato de herramientas; fuera de ese entorno su comportamiento no esta validado.
- El 100 % de exito (384/384) se obtuvo sobre ordenes sinteticas que comparten plantillas de generacion y vocabulario de productos con el conjunto de entrenamiento; no representa la tasa de exito en un entorno real de atencion al cliente.
- Riesgo de alucinacion en las llamadas a herramientas: puede generar nombres de herramienta o argumentos inexistentes si se le presenta un contexto distinto al del tutorial.
- No debe conectarse a sistemas reales de transacciones o devoluciones sin una capa de validacion y supervision humana; la model card lo advierte explicitamente.
- Idiomas limitados a chino e ingles; no hay evidencia de calidad en castellano u otros idiomas.
- No se documentan sesgos especificos, pero al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo base y de los datos sinteticos de entrenamiento.
- El repositorio contiene solo pesos de inferencia; no incluye estados de optimizador, por lo que no se puede reanudar el entrenamiento desde este checkpoint (el flag `--checkpoint` del tutorial solo acepta checkpoints nativos con `actor/`).
- La licencia Apache 2.0 permite uso comercial, pero el caracter educativo y la falta de validacion en produccion desaconsejan ese uso sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjyaoao/how-agentic-returns-gigpo
- Repositorio del proyecto how-agentic: https://github.com/jjyaoao/how-agentic
- Codigo del experimento de devoluciones GiGPO (capitulo 8): https://github.com/jjyaoao/how-agentic/tree/main/code/chapter08/8-3_returns_gigpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
