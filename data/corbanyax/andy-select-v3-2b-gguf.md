# corbanyax/andy-select-v3-2b-GGUF

## Resumen

Andy-Select v3 2B es un modelo de seleccion de acciones de un solo paso para agentes Android, desarrollado por el usuario independiente corbanyax como fine-tuning de Qwen3.5-2B. Dado un objetivo, el arbol de accesibilidad de la pantalla y una lista numerada de acciones permitidas, el modelo elige la siguiente accion y emite una confianza calibrada que permite al agente actuar o ceder el control al usuario. No ve pixeles: opera exclusivamente sobre la jerarquia de accesibilidad.

La version v3 se entrena sobre los 68.710 pasos convertidos del conjunto completo AndroidControl, con etiquetas suaves destiladas de dos profesores (v2 usaba uno), e incorpora ejemplos de finalizacion ("done") y de cesion al usuario ("hand off") extraidos de UGIF. Esto le permite reconocer cuando una tarea ha terminado o debe derivarse a una persona.

Con 1.881.825.088 parametros, el modelo se distribuye unicamente en GGUF Q8_0 y BF16 (sin Q4, deliberadamente, porque a 4 bits pierde unos 4 puntos). Alcanza una precision de paso de 0,685 sobre una muestra de validacion de 600 pasos de AndroidControl, frente al 0,315 del Qwen3.5-2B base sin ajustar, y es relevante ahora porque demuestra que un selector de acciones de 2B puede ejecutarse en dispositivo con confianza calibrada y una tasa de derivacion al usuario del 20,2%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B), fine-tuning supervisado con destilacion |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (n_ctx en el ejemplo de uso) |
| Tipos de cuantizacion | Q8_0 y BF16 (no se publica Q4_K_M por perdida de precision) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (sujeta a la licencia del modelo base Qwen3.5-2B, apache-2.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parametros, y se ajusta mediante aprendizaje supervisado sobre pasos de interaccion de AndroidControl y UGIF. El entrenamiento de v3 utiliza los 68.710 pasos convertidos del conjunto completo de entrenamiento de AndroidControl, con etiquetas suaves combinadas de dos profesores distintos (frente al unico profesor de v2). Ademas se anaden ejemplos de las acciones "done" y "handoff" procedentes de UGIF, de modo que el modelo aprende a reconocer el final de una tarea y los casos en que debe ceder el control al usuario.

La innovacion principal no esta en la arquitectura sino en el mecanismo de decision: cada accion candidata se puntua por log-verosimilitud, se aplica un softmax con temperatura T = 0,713 para obtener probabilidades y el agente solo ejecuta la accion si la probabilidad de la mejor candidata supera el umbral tau80 = 0,476; en caso contrario, deriva el paso al usuario. El modelo se distribuye con un script auxiliar (`andy_select.py`) que renderiza el prompt exacto y puntua las candidatas. Solo el fichero Q8_0 esta evaluado y calibrado; el BF16 no se ha evaluado por separado.

## Capacidades

- Seleccion de la siguiente accion en una interfaz Android a partir del arbol de accesibilidad y un conjunto cerrado y numerado de acciones candidatas.
- Puntuacion por log-verosimilitud de cada candidata y emision de una probabilidad calibrada por paso.
- Decision de derivacion al usuario basada en umbral (tau80 = 0,476), con una tasa de cesion del 20,2% en validacion.
- Reconocimiento de finalizacion de tarea (accion "done") y de cesion de control ("handoff"), aprendidos de UGIF.
- Operacion en dispositivo (on-device) mediante llama.cpp, sin dependencia de servicios en la nube.
- Soporte de tool calling o function calling: no disponible como capacidad generica; su funcion es la seleccion entre candidatas predefinidas.
- Soporte de agentes multi-paso: si, como componente de seleccion de accion dentro de un bucle de agente.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: confianza calibrada por paso y modo de derivacion; sin vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de tareas en Android en dispositivo: el agente recibe el arbol de accesibilidad y la lista de acciones permitidas, y Andy-Select elige el siguiente paso con un modelo de 2B que cabe en un telefono, sin enviar datos de pantalla a la nube.
- Agente con derivacion a humano: gracias al umbral calibrado, el 20,2% de pasos mas inciertos se ceden al usuario, lo que reduce el riesgo de acciones erroneas en flujos sensibles (banca, ajustes del sistema).
- Pruebas automatizadas de aplicaciones moviles: el modelo puede generar secuencias de acciones sobre la UI para pruebas de regresion, eligiendo entre las acciones disponibles en cada pantalla.
- Asistencia a usuarios con dificultades de accesibilidad: dado un objetivo en lenguaje natural y la jerarquia de la pantalla, propone el siguiente toque o gesto, y pide confirmacion cuando la confianza es baja.
- Enrutamiento dentro de pipelines de agentes mas grandes: actua como cabeza de seleccion de accion de bajo coste, mientras un modelo mayor planifica objetivos de mas alto nivel.
- Prototipado e investigacion en agentes GUI: su tamano y su formato GGUF permiten experimentar con seleccion de acciones y calibracion en hardware de consumo, sin GPU dedicada.
- Deteccion de final de tarea: el modelo puede indicar "done" o "handoff", lo que permite cerrar bucles de agente de forma controlada en lugar de iterar indefinidamente.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo | Precision de paso (AndroidControl validacion, 600 pasos) | Tamano de fichero |
|---|---|---|
| Andy-Select v3 2B Q8_0 (este repo) | 0,685 | 2,01 GB |
| Andy-Select v2 2B Q4_K_M | 0,680 | 1,27 GB |
| Qwen3.5 2B BF16 (base sin ajustar) | 0,315 | 3,78 GB |

Notas del autor: v3 Q8_0 y v2 Q4_K_M estan estadisticamente empatados en los mismos 600 pasos (McNemar p = 0,77); con el umbral tau80 = 0,476 v3 deriva el 20,2% de los pasos y es 0,766 preciso en el resto; v3 a Q4_K_M baja a 0,648 en los mismos pasos; el split de test de 2.003 pasos no se ejecuto para Q8_0 (el build Q4_K_M obtuvo 0,643 alli, frente a 0,655 de v2 Q4_K_M).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para Q8_0 y 3,8 GB para BF16, mas overhead de contexto (n_ctx = 4096).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; en la practica esta pensado para ejecucion en CPU en dispositivos Android.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales e incluso en telefonos de gama media-alta.
- Opciones de despliegue: llama.cpp (llama-cpp-python en el ejemplo oficial), Ollama y otros runners compatibles con GGUF; requiere `logits_all=True` para puntuar candidatas.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el modelo necesita el script `andy_select.py` para renderizar el prompt y puntuar candidatas; no es un generador de texto de proposito general.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de paso (AndroidControl val., 600 pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Andy-Select v3 2B Q8_0 | 1,88 B | 4096 | 0,685 | apache-2.0 | GGUF Q8_0 y BF16 |
| Andy-Select v2 2B Q4_K_M | 1,88 B | 4096 | 0,680 | apache-2.0 | GGUF Q4_K_M y BF16 |
| Qwen3.5 2B BF16 (base) | 1,88 B | no disponible | 0,315 | apache-2.0 | safetensors, GGUF |

No se dispone de datos de otros selectores de acciones Android comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo realiza seleccion de accion de un unico paso a partir del arbol de accesibilidad; no ve pixeles, por lo que los iconos sin etiqueta son invisibles para el modelo.
- La precision de paso offline no equivale al exito de tarea en un telefono real.
- El split de test de 2.003 pasos no se ejecuto para el build Q8_0; solo hay datos de validacion.
- El fichero BF16 no esta evaluado ni calibrado por separado; solo Q8_0 tiene umbral calibrado.
- No se publica Q4_K_M porque la precision cae unos 4 puntos (0,648 frente a 0,685).
- Solo soporta ingles.
- Riesgo de alucinacion o de seleccion erronea cuando la confianza no supera el umbral; el mecanismo de derivacion mitiga pero no elimina este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, sujeta a la licencia del modelo base Qwen3.5-2B (tambien Apache 2.0), por lo que el uso comercial esta permitido con las condiciones habituales de atribucion.
- Entrenado sobre AndroidControl (Google DeepMind, Apache 2.0) y UGIF (CC BY 4.0); conviene revisar las condiciones de estos datasets para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/corbanyax/andy-select-v3-2b-GGUF
- Modelo v2: https://huggingface.co/corbanyax/andy-select-v2-2b-GGUF
- Modelo v1: https://huggingface.co/corbanyax/andy-select-2b-GGUF
- Adaptadores LoRA: https://huggingface.co/corbanyax/andy-select-2b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
