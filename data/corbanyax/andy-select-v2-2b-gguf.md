# corbanyax/andy-select-v2-2b-GGUF

## Resumen

Andy-Select v2 2B es un modelo de seleccion de acciones para agentes que operan interfaces de Android. No es un modelo conversacional general: recibe un objetivo en lenguaje natural, el arbol de accesibilidad de la pantalla actual y una lista numerada de acciones permitidas, y devuelve cual de ellas ejecutar junto con una confianza calibrada. Lo desarrolla el usuario independiente corbanyax como fine-tune de Qwen/Qwen3.5-2B y se distribuye en formato GGUF para llama.cpp, pensado para ejecucion en el propio dispositivo movil.

La propuesta tecnica se apoya en dos decisiones: restringir la salida a un conjunto cerrado de candidatos puntuados por log-verosimilitud (lo que elimina practicamente las respuestas malformadas) y calibrar por temperatura esas probabilidades para que el agente pueda decidir entre actuar o ceder el control al usuario. Con 1.881.825.088 parametros y un archivo Q4_K_M de 1.274.396.384 bytes, el modelo cabe en un telefono de gama media y funciona solo con CPU.

Es relevante ahora porque demuestra que un modelo de 2B destilado y bien calibrado supera en su tarea concreta a modelos del doble de tamano, y porque introduce la confianza calibrada como ciudadano de primera clase en el bucle del agente. El autor ha publicado una version posterior, corbanyax/andy-select-v3-2b-GGUF, que sustituye a esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de referencia (n_ctx=4096) |
| Tipos de cuantizacion | Q4_K_M y BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only, y se ha ajustado mediante destilacion y fine-tuning supervisado sobre datos de AndroidControl, un corpus de trayectorias de interaccion en aplicaciones Android. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion no esta en el backbone sino en el protocolo de inferencia. Cada accion candidata se puntua por log-verosimilitud, se normaliza con un softmax con temperatura T = 0,907 y se compara contra un umbral tau80 = 0,4494; por debajo de ese umbral el agente deriva el paso al usuario. El prompt de la version 2 anade una linea de cambio de pantalla y carga, ademas de las posiciones de los elementos, respecto a la version 1. Tambien existe un modo de generacion libre con gramatica que restringe la salida al formato JSON de acciones, aunque en ese caso no hay confianza asociada. Los parametros T y tau80 estan ajustados para el archivo Q4_K_M y el prompt version 2 concretos, y deben recalibrarse si se cambia cualquiera de los dos.

## Capacidades

- Seleccion de la siguiente accion en un conjunto cerrado: tap sobre un elemento, scroll arriba o abajo, back, home, wait, done y handoff.
- Puntuacion de candidatos por log-verosimilitud con salida de probabilidad calibrada (ECE de 0,026 tras escalado por temperatura).
- Generacion libre restringida por gramatica en formato JSON de accion.
- Razonamiento de un solo paso sobre el arbol de accesibilidad: identificadores, clase, etiqueta, flags, profundidad y bounds en pixeles.
- Uso de historial de acciones previas y, opcionalmente, de los elementos de la pantalla anterior.
- Capacidad de abstenerse: con el umbral de referencia deriva el 22,4% de los pasos al usuario.
- Sin soporte de tool calling generico, vision, audio ni modo de razonamiento extendido.
- Multilingue limitado: solo ingles.

## Casos de uso

- Agentes de automatizacion movil en produccion: el modelo actua como cabecera de decision de un agente Android, consumiendo el arbol de accesibilidad y devolviendo la accion siguiente con una confianza que permite implementar un modo supervisado donde los pasos dudosos pasan a un humano.
- Asistencia a usuarios con discapacidad motriz: integrado en un servicio de accesibilidad, traduce un objetivo dictado en lenguaje natural a toques concretos sobre la pantalla, con la garantia de que la accion elegida pertenece siempre a la lista permitida.
- Automatizacion de pruebas de UI: recorre flujos de aplicacion sin scripts fragiles, usando el modelo para decidir el siguiente toque a partir de la jerarquia de vistas, y registrando la confianza de cada paso para detectar pantallas ambiguas.
- Ejecucion en el propio dispositivo sin conexion: con 1,27 GB en Q4_K_M y unas 8,7 s por decision en un OnePlus Nord CE 5 solo con CPU (estado guardado restaurado), encaja en escenarios de privacidad donde la jerarquia de pantalla no puede salir del telefono.
- Enrutado con escalado a modelo mayor: la confianza calibrada permite enviar solo los pasos de baja certeza a un modelo mas grande en la nube, reduciendo coste y latencia del sistema completo.
- Investigacion en agentes GUI: sirve como linea base reproducible y ligera para experimentos de seleccion de acciones, con un conjunto de evaluacion publico (AndroidControl, 2.003 pasos de test) y artefactos de calibracion incluidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo (AndroidControl test, 2.003 pasos) | Precision por paso | Tamano de archivo | Probado en telefono |
|---|---|---|---|
| Andy-Select v2 2B Q4_K_M (este repo) | 0,655 | 1,27 GB | via v1 (mismo tamano), solo CPU |
| Qwen3.5 4B Q4_K_M | 0,501 | 2,74 GB | no |
| Gemma 4 E2B Q4_0 | 0,444 | 2,84 GB | no |
| Qwen3.5 2B Q4_K_M (modelo base sin fine-tune) | 0,335 | 1,28 GB | si, solo CPU |

Metricas adicionales declaradas: error de calibracion esperado (ECE) de 0,026 tras escalado por temperatura; con el umbral de referencia deriva el 22,4% de los pasos y acierta el 0,750 en los restantes; cero respuestas malformadas en generacion libre. Frente a v1, la mejora es de +0,020 en precision sobre los mismos pasos (McNemar p = 0,001), concentrada en pasos de tipo wait.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,3 GB con Q4_K_M y 3,8 GB con BF16 (tamano real del archivo BF16: 3.775.708.576 bytes).
- Cabe en cualquier GPU de consumo moderna e incluso en moviles: el autor lo probo en un OnePlus Nord CE 5 solo con CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU con 4 GB o mas de VRAM puede ejecutar la variante Q4_K_M con comodidad.
- Despliegue: llama.cpp y llama-cpp-python son las rutas documentadas; Ollama y vLLM no se mencionan en la model card.
- Latencia medida: unos 8,7 s por decision en movil con CPU cuando se restaura el estado guardado del prompt, y unos 27 s desde cero. No hay datos de throughput en GPU.
- Nota de implementacion: los scores de llama-cpp-python pueden diferir ligeramente de los de llama.cpp, lo que afecta a la confianza; conviene recalibrar si se cambia el runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision AndroidControl | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Andy-Select v2 2B | 1,88B | 4096 (uso de referencia) | 0,655 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5 2B (base) | 2B aprox. | no disponible | 0,335 | no disponible | Hugging Face |
| Qwen3.5 4B | 4B aprox. | no disponible | 0,501 | no disponible | Hugging Face |
| Gemma 4 E2B | 2B efectivos aprox. | no disponible | 0,444 | no disponible | Hugging Face |

Los datos de contexto y licencia de los modelos comparados no figuran en la informacion proporcionada. La comparacion solo es valida para la tarea de seleccion de acciones en AndroidControl con cuantizacion Q4; no implica superioridad en capacidades generales.

## Limitaciones y advertencias

- Modelo de proposito unico: no es un chatbot ni un asistente general; fuera del formato de seleccion de acciones su utilidad es marginal.
- Solo ingles: el objetivo y las etiquetas de la interfaz deben estar en ingles.
- Dependencia estricta del prompt version 2 y del archivo Q4_K_M: los valores de temperatura y umbral estan ajustados a ese binario concreto y dejan de ser validos si se cambia el prompt, la cuantizacion o el runtime.
- La version BF16 no ha sido evaluada ni calibrada por separado.
- Riesgo de alucinacion estructural bajo en el modo de puntuacion (la salida siempre pertenece a la lista de candidatos), pero la eleccion puede ser incorrecta: la precision es de 0,655, es decir, aproximadamente uno de cada tres pasos falla si se ignora la confianza.
- La calidad depende de la fidelidad del arbol de accesibilidad: aplicaciones con jerarquias pobres o canvas sin semantica degradaran el rendimiento.
- Benchmarks declarados por el autor y no verificados de forma independiente.
- Existe una version posterior (v3) que el autor marca como recomendada; esta v2 queda como referencia historica.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/corbanyax/andy-select-v2-2b-GGUF
- Version anterior (v1): https://huggingface.co/corbanyax/andy-select-2b-GGUF
- Adaptadores LoRA: https://huggingface.co/corbanyax/andy-select-2b-lora
- Version posterior (v3): https://huggingface.co/corbanyax/andy-select-v3-2b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
