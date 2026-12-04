# cmuchancel/simulation-studio-qwen3-4b-mechanical-lora

## Resumen

Simulation Studio Mechanical LoRA es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario cmuchancel en el contexto de un proyecto academico (curso) orientado a asistentes de ingenieria mecanica. El modelo no es un modelo fundacional independiente: es un artefacto PEFT que almacena las actualizaciones de pesos aprendidas sobre un base congelado y cuantizado, y reconstruye el modelo ajustado al cargarse sobre el base fijado (revision cdbee75).

El problema que aborda es la configuracion guiada de analisis estructural estatico en un entorno CAD (denominado "Studio"). El asistente propone una unica respuesta estructurada o llamada a herramienta por turno, combinando el mensaje del usuario, descriptores de caras CAD, caras seleccionadas, condiciones confirmadas, propuestas pendientes y observaciones previas de herramientas. Studio valida cada accion y solicita aprobacion antes de modificar una condicion fisica.

Es relevante como ejemplo de adaptacion de un modelo de 4B parametros a un dominio tecnico muy acotado mediante LoRA de rango 16, con un conjunto de datos pequeno (1.683 turnos de asistente) y una mejora medible en tareas de configuracion multi-turno (de 5/32 a 17/32 en el benchmark interno). Su alcance es deliberadamente restringido: vision, fluencia y configuracion termica quedan fuera del ambito entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507); adaptador LoRA (PEFT) sobre base congelado |
| Parametros totales | No disponible para el adaptador; el base Qwen3-4B-Instruct-2507 tiene 4B (segun denominacion del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Parametros entrenables del adaptador | 7.340.032 (rango 16, alpha 32, ultimas 8 capas) |
| Longitud de contexto | No disponible (heredada del base; no especificada en la model card) |
| Tipos de cuantizacion | Base cuantizado para entrenamiento; despliegue documentado en Q4_K_M (GGUF) via Ollama |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible para el adaptador; el base es Apache 2.0 (BASE-LICENSE.txt) |
| Formato de pesos | safetensors (adapter_model.safetensors); configuracion PEFT en adapter_config.json; despliegue en GGUF Q4_K_M |

## Arquitectura y entrenamiento

El adaptador se entrena mediante ajuste supervisado con un LoRA nuevo sobre un base Qwen congelado y cuantizado. El LoRA tiene rango 16, alpha 32 y se aplica en las ultimas ocho capas del transformer, con 7.340.032 parametros entrenables. El entrenamiento uso 1.683 turnos de asistente durante dos epocas, con perdida calculada solo sobre la completacion (completion-only loss) y tasa de aprendizaje 0,00005. La metrica de seleccion fue la perdida sobre 64 turnos muestreados de una particion de validacion separada de 306 turnos; la perdida de seleccion minima registrada fue 0,4413 en la actualizacion 3.366.

El stack de entrenamiento registrado uso Transformers 4.57.3 y PEFT 0.18.0. El base fijado es Qwen/Qwen3-4B-Instruct-2507 en la revision cdbee75f17c01a7cc42f958dc650907174af0554. El artefacto incluye el peso completo del adaptador entrenado (SHA-256 fc8b47529ad5c81f3b95cf2cfd42e8862413d37e82af61bb6cdd2d4d18079945); el base debe descargarse por separado. La configuracion PEFT referencia el base publico fijado en lugar de la ruta del sistema de ficheros del laboratorio. No se documentan innovaciones arquitectonicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto y decisiones estructuradas en el dominio de configuracion estructural estatica (setup mecanico guiado).
- Propuesta de una unica respuesta estructurada o llamada a herramienta por turno, integrable en un bucle de validacion y aprobacion.
- Razonamiento multi-turno sobre estado acumulado: combina mensaje del usuario, descriptores de caras CAD, caras seleccionadas, condiciones confirmadas, propuestas pendientes y observaciones previas de herramientas.
- Manejo de casos de conversion de unidades y reversion de fuerzas (completo 4/4 en la evaluacion interna).
- Capacidad limitada en casos de ambiguedad direccional ("downward") y en secuencias de eliminar y restaurar condiciones (1/4 en cada categoria).
- Soporte de tool calling en el sentido de proponer llamadas a herramientas que Studio valida antes de aplicar cambios.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de vision, audio ni modo de razonamiento extendido especifico; vision, fluencia y setup termico estan fuera de su ambito entrenado.

## Casos de uso

- Configuracion guiada de analisis estructural estatico: el modelo propone condiciones de contorno (soportes, cargas, restricciones) sobre caras CAD seleccionadas, y Studio solicita aprobacion del usuario antes de guardar cada cambio. Es adecuado porque fue entrenado exactamente sobre este flujo con estados guardados verificables.
- Asistente de aprobacion por turnos en herramientas CAD: integrado en un bucle donde cada propuesta se valida y el usuario decide; el modelo esta disenado para emitir una sola accion por turno, lo que encaja con interfaces de aprobacion paso a paso.
- Conversion de unidades y reversion de fuerzas en setups mecanicos: el modelo completo los cuatro casos de la evaluacion interna, por lo que puede asistir en la correccion de magnitudes y signos de carga en flujos supervisados.
- Prototipado de asistentes de ingenieria con LoRA sobre modelos pequenos: sirve como referencia reproducible (dataset, codigo de entrenamiento y registro de integracion publicados) para equipos que quieran adaptar un modelo de 4B a un dominio tecnico acotado.
- Despliegue local en maquina de laboratorio: el adaptador fusionado y cuantizado a Q4_K_M se sirve mediante un servicio Ollama en loopback, lo que permite ejecutar el asistente en hardware modesto sin conexion externa.
- Evaluacion de calidad de asistentes tecnicos: el conjunto de 32 tareas multi-turno con participante simulado y estados esperados sirve como banco de pruebas para medir completion de setup frente al base sin ajustar.
- Investigacion sobre limites de LoRA de bajo rango en dominios tecnicos: el artefacto documenta perdida de seleccion, numero de parametros y errores por categoria, util para estudiar que tareas aprende y cuales no un adaptador de 7,3M de parametros.

## Benchmarks y rendimiento

| Evaluacion | Qwen base (original) | Qwen ajustado (LoRA) |
|---|---|---|
| Tareas multi-turno retenidas (32 tareas, completion de setup) | 5/32 | 17/32 |
| Casos de reversion de fuerza / conversion de unidades (4) | No disponible | 4/4 |
| Casos de ambiguedad direccional "down" (4) | No disponible | 1/4 |
| Casos de eliminar y restaurar (4) | No disponible | 1/4 |
| Revision post-hoc de aciertos limpios | No disponible | 7 de 17 |

Notas: las puntuaciones comparan Qwen original y ajustado usando el runtime de entrenamiento, miden completion de setup sobre cuatro geometrias de soporte no vistas y no miden precision bajo carga, correccion fisica ni rendimiento relativo frente a Sol. El despliegue cuantizado (Q4_K_M) cuenta con evidencia de integracion pero no con un benchmark separado de 32 tareas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base es de 4B parametros y el despliegue documentado usa cuantizacion Q4_K_M, lo que reduce sustancialmente el requisito frente a precision completa.
- GPU recomendadas: no especificadas en la model card; el despliegue registrado se ejecuta en una maquina de laboratorio mediante Ollama en loopback.
- Cabe en GPU de consumo: probable con el base cuantizado a Q4_K_M, aunque no se confirma un modelo concreto de GPU en la informacion disponible.
- Opciones de despliegue: Ollama (documentado, con base fusionada y cuantizada a Q4_K_M); carga via Transformers + PEFT + Accelerate segun el ejemplo de la model card; vLLM, llama.cpp y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simulation Studio Mechanical LoRA (este) | Adaptador de 7,34M sobre base de 4B | No disponible | 17/32 en tareas internas de setup | Adaptador no disponible; base Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base sin ajustar) | 4B | No disponible | 5/32 en las mismas tareas | Apache 2.0 | Hugging Face, publico |
| Sol (profesor del proyecto) | No disponible | No disponible | No disponible; usado como profesor y asistente principal del prototipo alojado | No disponible | No disponible |

La comparativa se limita al base y al profesor del propio proyecto porque la informacion proporcionada no incluye otros adaptadores o modelos de dominio comparable con datos medibles.

## Limitaciones y advertencias

- Ambito muy restringido: solo cubre setup mecanico estatico guiado; vision, fluencia y setup termico quedan fuera del ambito entrenado.
- Rendimiento debil en ambiguedad direccional y en secuencias de eliminar y restaurar condiciones (1/4 en cada categoria), lo que limita su uso sin supervision en esos casos.
- En la sesion alojada guardada, el modelo propuso y guardo un soporte fijo en la cara 7, pero despues interpreto mal "downward" y no completo la secuencia de fuerzas prevista.
- Solo idioma ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion en interpretacion de geometria, cargas y restricciones: la model card exige revision por un usuario cualificado antes de confiar en un analisis.
- Los resultados de evaluacion no miden precision bajo carga ni correccion fisica, y no comparan con Sol; no deben interpretarse como validacion de ingenieria.
- Licencia del adaptador no disponible; el uso comercial del adaptador no esta explicitamente autorizado, aunque el base es Apache 2.0. El equipo indica que suministra el adaptador para inspeccion y reproduccion del curso.
- El despliegue cuantizado Q4_K_M carece de benchmark separado de 32 tareas; su evidencia es solo de integracion.
- Artefacto con 0 descargas y 0 likes: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora
- Peso del adaptador: https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora/resolve/main/adapter_model.safetensors
- Configuracion PEFT: https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora/blob/main/adapter_config.json
- Dataset de entrenamiento: https://huggingface.co/datasets/cmuchancel/simulation-studio-mechanical-setup
- Evaluacion (transcripciones y revisiones): https://huggingface.co/datasets/cmuchancel/simulation-studio-mechanical-setup/tree/main/evaluation
- Codigo de entrenamiento y reproduccion: https://github.com/eandujar09/Project2-24679/tree/submission/functional-prototype/experiments
- Implementacion en la app Gradio: https://github.com/eandujar09/Project2-24679/tree/submission/functional-prototype/gradio_app/qwen_model.py
- Documentacion de host: https://github.com/eandujar09/Project2-24679/tree/submission/functional-prototype/docs/TRAINED_QWEN.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Licencia del base: https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora/blob/main/BASE-LICENSE.txt
