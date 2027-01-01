# ambitionmagician/drbrentallenjensen-aquarium-fishkeeping

## Resumen

`drbrentallenjensen-aquarium-fishkeeping` es un modelo especializado en acuariofilia y mantenimiento de peces de agua dulce, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician`. Se trata de un ajuste fino (LoRA fusionado) de HuggingFaceTB/SmolLM2-1.7B, un transformer denso de 1,71 mil millones de parametros, distribuido exclusivamente como GGUF cuantizado en Q4_K_M (1,06 GB). Su proposito es asistir en tareas concretas de acuariofilia: ciclado del filtro biologico, interpretacion de parametros quimicos, seleccion de especies, diagnostico de sintomas, alimentacion, cuarentena y cambios de agua.

El modelo esta disenado para ejecutarse completamente en local, sin conexion a la nube ni cuentas externas, en hardware convencional, y esta orientado a un unico dominio: acuarios. No es un asistente generalista, sino un especialista que responde a preguntas tecnicas de aficionados y mantenedores experimentados. Su licencia Apache-2.0 permite uso comercial sin restricciones significativas.

Su relevancia actual radica en dos factores: por un lado, demuestra un flujo de trabajo de ajuste fino economico (500 pasos de LoRA r16 sobre una Jetson Orin Nano) con una evaluacion sellada antes del entrenamiento; por otro, ejemplifica la tendencia a modelos de nicho pequenos y cuantizados que sustituyen a APIs en tareas de dominio acotado y bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (SmolLM2-1.7B) con LoRA fusionado |
| Parametros totales | 1.711.376.384 (1,71B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (longitud de secuencia de entrenamiento: 256 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (1,06 GB / 1.055.608.896 bytes) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-1.7B, un transformer denso de 1,71 mil millones de parametros, y aplica un ajuste fino con LoRA de rango 16 y alpha 32 sobre las proyecciones q y v. El entrenamiento se realizo con longitud de secuencia de 256 tokens, acumulacion de gradientes de 16, tasa de aprendizaje 1,5e-4 con decaimiento coseno y 500 pasos, todo ejecutado en una Jetson Orin Nano con fecha de finalizacion 29 de diciembre de 2026. El conjunto de datos consta de 2.349 pares, de los que se conservaron 2.149 para entrenamiento y 100 para validacion, con 54 rechazados en control de calidad.

El formato de prompt utilizado tanto en entrenamiento como en la plantilla de Ollama es `### Instruction:` / `### Response:`. Para la evaluacion se preparo un examen sellado de 100 elementos, sellado antes del entrenamiento (sha256 `0a6000338558829bfb012c73caf906f2a1822d9b0c52404d7740839ba59fb0db`). El resultado fue un incremento de F1 por token de 0,2374 (base) a 0,3543 (ajustado), delta +0,1169, con decodificacion greedy y maximo de 96 tokens nuevos; el NLL de referencia con teacher forcing paso de 1,9732 a 1,6443. El autor advierte que este delta demuestra aprendizaje sobre esa distribucion reservada, no dominio exhaustivo de todas las especies y sistemas.

## Capacidades

- Generacion de texto especializada en acuariofilia de agua dulce: ciclado, quimica del agua, iluminacion, filtraje, plantas y alimentacion.
- Interpretacion de parametros quimicos: lectura conjunta de amoniaco, nitrito y nitrato para diagnosticar el estado del ciclo biologico.
- Diagnostico orientado a causa de sintomas como boqueo en superficie, aleteo cerrado, puntos blancos y turbidez.
- Planificacion de poblacion (stocking) segun tamano adulto y temperamento de las especies.
- Recomendaciones de cuarentena y cambios de agua.
- Seguimiento de conversaciones de un solo tema por modelo (el autor indica que este modelo cubre exclusivamente acuarios).
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Ciclado de acuarios nuevos: el modelo interpreta lecturas de amoniaco, nitrito y nitrato de forma conjunta y distingue entre un ciclo joven y uno estancado, lo que resulta util para aficionados sin experiencia.
- Diagnostico inicial de sintomas: ante peces que boquean en superficie o presentan puntos blancos, el modelo propone un orden de comprobaciones y las causas probables antes de recomendar medicacion.
- Planificacion de poblacion: calcula numero adecuado de individuos segun volumen (por ejemplo, cardumen de tetras neon en un acuario de 20 galones) y sugiere especies compatibles segun tamano adulto y temperamento.
- Control de algas y agua verde: ayuda a identificar el origen del crecimiento de algas o de la turbidez verde y las medidas correctas, en lugar de responder con cambios de agua repetitivos e ineficaces.
- Guia de cuarentena y bioseguridad: establece protocolos para nuevas incorporaciones, incluyendo cuando tratar el acuario completo frente a aislar al pez afectado.
- Asistente offline en tienda o mantenimiento profesional: al ejecutarse en local con llama.cpp u Ollama y ocupar 1,06 GB, puede desplegarse en equipos modestos sin conexion, como apoyo de atencion al cliente en comercios de acuariofilia.
- Apoyo educativo y documentacion tecnica: generacion de resumenes de buenas practicas para fichas de cuidados en espacios de aficionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente una evaluacion interna sobre un examen sellado de 100 elementos, con decodificacion greedy y maximo de 96 tokens nuevos:

| Metrica | Base (SmolLM2-1.7B) | Ajustado | Delta |
|---|---|---|---|
| F1 por token (examen sellado, 100 items) | 0,2374 | 0,3543 | +0,1169 |
| NLL de referencia (teacher forcing) | 1,9732 | 1,6443 | -0,3289 |

El umbral definido por el autor antes del entrenamiento era delta >= +0,05, que se cumple. No se dispone de comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para el fichero GGUF Q4_K_M, con un consumo adicional moderado del contexto (longitud de secuencia de entrenamiento de 256 tokens, sin contexto maximo documentado).
- GPU recomendadas: no se especifican; por tamano, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en iGPU con suficiente memoria compartida.
- Cabe en consumer GPU: si, con holgura; tambien en CPU con llama.cpp y en dispositivos embebidos (el propio entrenamiento se ejecuto en una Jetson Orin Nano).
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-aquarium-fishkeeping`), llama.cpp y cualquier runner compatible con GGUF. No se documenta despliegue con vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables especializados en acuariofilia en la informacion proporcionada. Comparativa disponi ble frente al modelo base y a un modelo generalista de tamano proximo:

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `drbrentallenjensen-aquarium-fishkeeping` | 1,71B | No disponible | F1 por token 0,3543 (examen sellado propio) | Apache-2.0 | Hugging Face, Ollama |
| SmolLM2-1.7B (base) | 1,71B | No disponible | F1 por token 0,2374 (mismo examen sellado) | Apache-2.0 | Hugging Face |
| Especialistas de nicho equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo pequeno (1,7B): el propio autor advierte que puede ser fluido pero incorrecto; es una segunda opinion, no un veterinario ni un kit de analisis.
- Riesgo de alucinacion en dosis de medicamentos y recomendaciones de tratamiento: el autor insiste en verificar toda dosis contra la etiqueta del producto y el volumen medido del acuario, y en consultar a un veterinario de peces ante mortalidad.
- Sesgos y errores derivados de un conjunto de entrenamiento pequeno (2.149 pares) y de una distribucion acotada; el delta evaluado demuestra aprendizaje en esa distribucion, no dominio general de todas las especies y sistemas.
- Limitacion de idioma: solo ingles; no se documenta soporte de castellano.
- Limitacion de contexto: longitud de secuencia de entrenamiento de 256 tokens; no se documenta ventana efectiva mayor.
- Alcance estrictamente delimitado: el autor indica que este modelo cubre exclusivamente acuarios y no otras tematicas.
- Restricciones de licencia: Apache-2.0, sin restriccion para uso comercial; el autor solicita donaciones voluntarias.
- Caveat etico: si un pez requiere un acuario mayor que el disponible, ninguna respuesta del modelo hace que el acuario pequeno sea adecuado; recomienda reubicar el animal.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-aquarium-fishkeeping
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-aquarium-fishkeeping
- Paquetes del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
