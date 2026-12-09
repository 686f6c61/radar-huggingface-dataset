# cmuchancel/simulation-studio-qwen3-4b-mechanical-lora

## Resumen

Simulation Studio Mechanical assistant es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo desarrolla el usuario cmuchancel (equipo del proyecto Project2-24679) y su proposito es asistir en la configuracion guiada de analisis estatico estructural lineal dentro de un flujo de trabajo tipo Ansys Mechanical. El adaptador propone una unica respuesta estructurada o una llamada a herramienta por turno, combinando el mensaje del usuario, descriptores de caras CAD, caras seleccionadas, condiciones confirmadas, propuestas pendientes y observaciones previas de herramientas.

El modelo no es un modelo fundacional nuevo: es un artefacto PEFT de aproximadamente 7,3 millones de parametros entrenables (rank 16, alpha 32) aplicado sobre las ultimas ocho capas del transformer de Qwen3-4B. El interes actual reside en que ejemplifica el patron de especializacion vertical mediante LoRA sobre un modelo pequeno, con validacion externa por parte de Studio antes de aplicar cambios fisicos, y con una evaluacion honesta de errores en tareas held-out (5/32 en el modelo original frente a 17/32 en el ajustado, de los cuales solo siete se consideraron limpios).

La relevancia practica es doble: por un lado demuestra que un adaptador de bajo rango puede mejorar sustancialmente el cumplimiento de tareas estructuradas en un dominio de ingenieria muy concreto; por otro, documenta con transparencia las limitaciones (direcciones ambiguas, restauracion de cargas, seguimiento multi-turno) que cualquier integracion en produccion debe asumir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el adaptador declara 7.340.032 parametros entrenables; el base Qwen3-4B ronda los 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el base se describe como "frozen, quantized"; no se detalla el esquema) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible para el adaptador; el base se declara Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Qwen3-4B-Instruct-2507 congelado y cuantizado. El LoRA tiene rango 16, alpha 32 y se inyecta en las ultimas ocho capas del transformer, sumando 7.340.032 parametros entrenables. El entrenamiento fue SFT con perdida calculada solo sobre las completaciones (completion-only loss), learning rate de 0,00005, dos epocas sobre 1.683 turnos de asistente y una metrica de seleccion basada en la perdida sobre 64 turnos muestreados de un split de validacion separado de 306 turnos. La mejor perdida de seleccion registrada fue 0,4413 en la actualizacion 3.366.

El dataset de entrenamiento (cmuchancel/simulation-studio-mechanical-setup) contiene conversaciones sinteticas de configuracion generadas por un modelo profesor denominado Sol, revisadas y filtradas. Las familias geometricas cubiertas son soportes en L con radio, L perforado, L con cartela y U, con una pieza no vista por familia en el conjunto de test y ocho patrones de interaccion por pieza. La innovacion tecnica no esta en la arquitectura (que es un transformer estandar con LoRA) sino en el diseno del bucle: el modelo propone una accion estructurada, Studio la valida y solicita aprobacion antes de modificar una condicion. El adaptador se distribuye como artefacto de pesos completo con SHA-256 verificado y base fijada en el commit cdbee75.

## Capacidades

- Generacion de texto estructurado orientado a configuracion de analisis estatico estructural lineal.
- Propuesta de llamadas a herramienta (tool calling) para fijar soportes, editar fuerzas o presiones y solicitar ajustes faltantes.
- Razonamiento de un solo paso por turno: propone una accion o una pregunta, no cadenas largas autonomo-multiples.
- Interpretacion de descriptores de caras CAD y de la seleccion actual de caras.
- Gestion de condiciones confirmadas, propuestas pendientes y observaciones previas de herramientas dentro del contexto de la conversacion.
- Capacidad multilingue limitada al ingles.
- No soporta vision ni interpretacion de capturas de pantalla (explicitamente fuera de alcance).
- No soporta operacion autonoma ni analisis termico ni Fluent.

## Casos de uso

- Configuracion guiada de soportes fijos en Ansys Mechanical: el adaptador lee el descriptor de la cara seleccionada y propone una fijacion; Studio resalta la cara y el usuario confirma antes de guardar. Es adecuado porque el modelo fue entrenado sobre el patron exacto de propuesta-validacion-aprobacion.
- Edicion de cargas de fuerza o presion sobre un soporte en L o U: el modelo propone magnitud, direccion y unidades a partir del mensaje del usuario y de las condiciones ya confirmadas, y solicita confirmacion explicita.
- Deteccion de ajustes faltantes: cuando el usuario describe una condicion incompleta, el modelo pregunta por el parametro ausente (por ejemplo, la direccion global) en lugar de inventarlo, siempre que la ambiguedad no sea de tipo "downward".
- Asistencia a docentes y alumnos en cursos de simulacion: el adaptador se distribuye para inspeccion y reproduccion de un proyecto academico, con dataset y codigo de entrenamiento publicos.
- Prototipado de asistentes verticales en ingenieria: sirve como referencia de como un LoRA de 7,3 M de parametros sobre un base de 4 B puede mejorar el cumplimiento de tareas estructuradas (de 5/32 a 17/32 en tareas held-out).
- Generacion de trazas de entrenamiento y evaluacion reproducible: el repositorio incluye training-record.json, revisiones pareadas y transcripciones que permiten auditar el comportamiento del adaptador en produccion.
- Integracion en pipelines de validacion con intervencion humana: dado que Studio rechaza propuestas no confirmadas, el adaptador puede usarse como generador de candidatos en un bucle human-in-the-loop sin riesgo de aplicar cambios fisicos erroneos.

## Benchmarks y rendimiento

| Evaluacion | Qwen3-4B-Instruct-2507 original | Qwen3-4B + adaptador |
|---|---|---|
| Tareas multi-turno held-out (32 tareas) | 5/32 completadas | 17/32 completadas (7 de las 17 calificadas como limpias en revision posterior) |
| Perdida de seleccion (validacion, 64 turnos) | No disponible | 0,4413 en la actualizacion 3.366 |

Los resultados se obtuvieron en el entorno de entrenamiento y no incluyen al modelo profesor Sol. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre Qwen3-4B, la VRAM depende del esquema de cuantizacion del base (no detallado). Como referencia orientativa, un base de 4 B en FP16 requiere del orden de 8-9 GB solo para pesos, y en cuantizaciones de 4 bits del orden de 2,5-3 GB, mas el adaptador (unos 30 MB en FP32).
- GPU recomendadas: no especificadas por el autor. Por tamano del base, cabe en RTX 4090, RTX 3090, A100, H100 y GPUs consumer con al menos 8 GB en cuantizacion de 4 bits.
- Cabe en GPU consumer: si, siempre que se cuantice el base; el adaptador por si solo es trivial en tamano.
- Opciones de despliegue: PEFT sobre transformers; el autor no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI. La carga requiere descargar el base por separado y aplicar el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simulation Studio Mechanical LoRA (este) | 7,3 M entrenables sobre base de 4 B | No disponible | 17/32 tareas held-out | Adaptador no disponible; base Apache 2.0 | Hugging Face, 35 descargas |
| Qwen3-4B-Instruct-2507 (base sin adaptador) | ~4 B | No disponible | 5/32 tareas held-out | Apache 2.0 | Hugging Face |
| Sol (profesor, modelo hospedado) | No disponible | No disponible | No evaluado en el mismo conjunto | No disponible | Prototipo hospedado, no publico |

No se dispone de comparativas con otros adaptadores LoRA de dominio mecanico en la informacion proporcionada.

## Limitaciones y advertencias

- Direccion ambigua: el modelo completa las cuatro tareas de inversion de fuerza con vector explicito, pero solo una de cuatro cuando el usuario dice "downward"; nunca pregunta que eje significa "abajo".
- Restauracion de cargas eliminadas: solo una de cuatro tareas completadas; en un caso fallido selecciono repetidamente la cara inferior pese a que el usuario indicaba el extremo libre.
- Seguimiento multi-turno: solo una de cuatro configuraciones paso a paso completadas; en una tarea de rechazo describio la fuerza como propuesta a lo largo de 20 respuestas sin invocar la herramienta de propuesta.
- Cobertura geometrica limitada a cuatro familias de soportes (L, L perforado, L con cartela, U); no probado en formas desconocidas, ensamblajes multipieza, contacto ni analisis no lineal.
- Fuera de alcance: interpretacion de capturas de pantalla, operacion autonoma, Fluent y analisis termico.
- Idioma limitado a ingles; no se documenta soporte de castellano.
- Licencia del adaptador no disponible; el autor indica que se suministra para inspeccion y reproduccion de curso, lo que puede restringir el uso comercial.
- Riesgo de alucinacion en magnitudes, unidades y caras seleccionadas; el diseno mitiga el impacto mediante validacion y confirmacion en Studio, pero no elimina el error.
- Solo siete de las 17 tareas aprobadas se calificaron como limpias en revision posterior, lo que indica que el exito funcional no garantiza correccion fisica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora
- Adaptador (safetensors): https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora/resolve/main/adapter_model.safetensors
- Configuracion PEFT: https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora/blob/main/adapter_config.json
- Registro de entrenamiento: https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora/blob/main/training-record.json
- Licencia del base: https://huggingface.co/cmuchancel/simulation-studio-qwen3-4b-mechanical-lora/blob/main/BASE-LICENSE.txt
- Dataset: https://huggingface.co/datasets/cmuchancel/simulation-studio-mechanical-setup
- Evaluacion (revisiones y transcripciones): https://huggingface.co/datasets/cmuchancel/simulation-studio-mechanical-setup/tree/main/evaluation
- Revision de direccion ambigua: https://huggingface.co/datasets/cmuchancel/simulation-studio-mechanical-setup/blob/main/evaluation/trained/C32-13-ambiguous_down/review.json
- Revision de restauracion de carga: https://huggingface.co/datasets/cmuchancel/simulation-studio-mechanical-setup/blob/main/evaluation/trained/C32-13-remove_restore/review.json
- Revision paso a paso: https://huggingface.co/datasets/cmuchancel/simulation-studio-mechanical-setup/blob/main/evaluation/trained/C32-16-stepwise/review.json
- Codigo de entrenamiento y reproduccion: https://github.com/eandujar09/Project2-24679/tree/submission/functional-prototype/experiments
- Modelo base Qwen3-4B-Instruct-2507 (commit fijado): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
