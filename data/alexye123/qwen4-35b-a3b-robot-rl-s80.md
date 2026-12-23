# AlexYe123/qwen4-35b-a3b-robot-rl-s80

## Resumen

`AlexYe123/qwen4-35b-a3b-robot-rl-s80` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `Qwen/Qwen4-35B-A3B` para actuar como agente de control de un brazo robótico simulado. El adaptador no genera comandos articulares directamente: escribe fragmentos cortos de Python que se ejecutan en una sesión persistente con un objeto `robot` (vistas de cámara, búsqueda de objetos por texto, medición 3D, movimientos cartesianos y pinza) mediante una llamada a herramienta `python(code)`, y cierra el episodio con `finish(status, summary)`.

El entrenamiento combina SFT sobre un conjunto público de episodios robot-use (3 épocas, 1.563 pasos, 2.604 secuencias) y RL on-policy con penalización KL (coeficiente 0,01, Adam a 5e-5) durante 80 pasos sobre varios suites de manipulación (LIBERO, MetaWorld-style, RoboUniverse-style y pequeñas proporciones de RoboCasa y RoboDojo). El checkpoint del paso 80 es el mejor de su ejecución en el conjunto LIBERO de validación, con un 68 % de éxito frente al 52 % del punto de partida SFT.

Su relevancia es doble: por un lado, muestra un caso real de RL aplicado a un agente de uso de herramientas con código como acción; por otro, introduce una restricción práctica importante: los pesos están cifrados en un archivo `.tar.zst.gpg` y la contraseña no se publica en la página, por lo que el adaptador no es utilizable sin solicitarla al propietario del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r = 32, alpha = 32, dropout 0) sobre el transformer MoE Qwen/Qwen4-35B-A3B; adapta proyecciones de atención divididas, las matrices MLP propias de cada experto y la cabeza de salida |
| Parametros totales | 35B en el modelo base (MoE); el adaptador LoRA ocupa 2,25 GB en safetensors (862 tensores, 431 módulos) |
| Parametros activos | A3B (aproximadamente 3B activos en el modelo base, según el nombre del checkpoint) |
| Longitud de contexto | 65.536 tokens en la configuración de evaluación (suficiente para LIBERO; tareas multi-cámara largas pueden requerir más) |
| Tipos de cuantizacion | No disponible (el autor indica que no se ha probado con pesos base cuantizados) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / `see-readme` (no se detallan términos de uso comercial en la información disponible) |
| Formato de pesos | Safetensors dentro de un archivo cifrado `f_line_s0080.tar.zst.gpg` (GPG + zstd + tar) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen4-35B-A3B`, un transformer MoE del que la información disponible solo confirma el nombre y el tamaño (35B totales, aproximadamente 3B activos). El LoRA de rango 32 con alpha 32 (escala 1,0) adapta proyecciones de atención divididas, las matrices MLP específicas de cada experto y la cabeza de salida. Esta combinación implica que los motores de servicio que fusionan tensores de expertos pueden fallar al cargar el adaptador de forma genérica o saltarse módulos silenciosamente; el autor recomienda fusionar los pesos (`W += (alpha / r) * B @ A`) con el plugin `code/loraplug.py` durante la carga en vLLM, que aborta si algún tensor del adaptador queda sin destino. Una carga correcta informa de `applied 431 modules (862 tensors)`.

El SFT se realizó durante 3 épocas (1.563 pasos) sobre una versión depurada de un conjunto público de robot-use, con 2.604 secuencias de entrenamiento (un episodio o parte de él por secuencia), pérdida solo en los turnos del asistente, batch de 5 secuencias y tasa de aprendizaje 1,3e-4 con decaimiento coseno hasta 1,3e-5. No se mezclaron datos de pregunta-respuesta sobre imágenes. El RL posterior consta de 80 pasos de policy-gradient on-policy con penalización KL (0,01) y Adam a 5e-5; cada actualización usa grupos de 8 episodios del mismo inicio, unos 16 grupos (128 episodios). La recompensa es binaria (1 si la escena final pasa la comprobación del simulador, 0 en caso contrario) sin shaping. Los suites incluyen LIBERO, tareas estilo MetaWorld y RoboUniverse, y pequeñas proporciones de RoboCasa y RoboDojo en partes de la ejecución; alrededor de la mitad de los episodios de los pasos tardíos son de LIBERO. El currículo muestrea con más frecuencia los inicios con tasa de éxito mixta y ajusta las proporciones cada 10 pasos.

## Capacidades

- Generación de código Python de forma iterativa como acción principal del agente, ejecutado en una sesión persistente con un objeto `robot`.
- Uso de herramientas mediante dos funciones: `python(code)` y `finish(status, summary)`.
- Percepción visual a través de las imágenes que devuelven las cámaras en el resultado de la herramienta.
- Localización de objetos por texto, medición 3D, movimientos cartesianos y control de pinza dentro del entorno simulado.
- Razonamiento multi-paso en bucle de agente, con límite de 60 turnos y hasta 4.096 tokens nuevos por turno en la configuración de evaluación.
- No es un modelo de chat general: no produce comandos articulares ni conversación abierta.
- Modo de pensamiento desactivado en la evaluación (etiquetas think desactivadas).
- Capacidades multilingües limitadas al inglés según la metadata del repositorio.

## Casos de uso

- Automatización de manipulación en simulación LIBERO: el adaptador ejecuta tareas de la suite LIBERO escribiendo código Python que consulta cámaras y mueve la pinza; con un 68 % de éxito en el conjunto fijo de 200 ítems, es adecuado como política base para experimentos de RL o para evaluar currículos antes de transferir a hardware.
- Investigación en RL con recompensa binaria: sirve como punto de partida para reproducir o extender el entrenamiento (80 pasos de policy-gradient con KL 0,01) sobre suites de manipulación, ya que el archivo incluye scripts de lanzamiento, planes de suites y métricas por paso.
- Generación de código de control robótico asistida: el modelo produce fragmentos cortos de Python que llaman a la API del objeto `robot`, útiles como referencia para diseñar una capa de herramientas similar en un agente propio.
- Evaluación de generalización a tareas no vistas: con un 49 % en 84 ítems de MetaWorld/RoboUniverse nunca entrenados (frente al 38 % del SFT), permite medir cuánto transfiere el RL fuera de la distribución de entrenamiento.
- Integración en motores de servicio con LoRA fusionado: mediante `loraplug.py` y vLLM se puede servir el adaptador fusionado en los pesos base y validar la coincidencia de log-probabilidades (desviación media de aproximadamente 0,06 en tokens entrenados frente al servicio original).
- Estudio de agentes que actúan mediante código: el bucle de dos herramientas con imágenes devueltas en el resultado es un patrón reutilizable para tareas de robótica simulada distintas de LIBERO, siempre que se mantenga el esquema de prompt y herramientas (el autor advierte de que los resultados caen si se modifican).
- Docencia y análisis de fallos: los resultados por episodio y las curvas de entrenamiento incluidos en el archivo permiten estudiar por qué el RL mejora unas tareas y no otras (38 ítems resueltos solo tras RL frente a 11 solo antes, p < 0,001 en el conjunto de 200).

## Benchmarks y rendimiento

Tasa de éxito, un intento por ítem, todos los episodios válidos:

| Conjunto | Ítems | SFT inicial | RL paso 80 |
|---|---|---|---|
| LIBERO, conjunto fijo de 200 ítems, total | 200 | 52 % (media de 2 ejecuciones) | 68 % |
| - LIBERO-Pro (tareas cambiadas) | 80 | 48 % | 64 % |
| - LIBERO-Plus (escenas cambiadas) | 80 | 52 % | 69 % |
| - tareas LIBERO originales | 40 | 60 % | 72 % |
| Tareas LIBERO usadas en RL (validación) | 130 | no medido aquí | 68 % |
| 21 tareas MetaWorld / RoboUniverse nunca entrenadas | 84 | 38 % | 49 % |

Incertidumbre declarada por el autor: aproximadamente ±7 puntos para 200 ítems, ±11 para 80-84 ítems y ±15 para 40 ítems; ejecuciones repetidas de un mismo checkpoint difirieron entre 2 y 5 puntos en el total. Prueba pareada sobre los 200 ítems frente a una ejecución SFT: 38 ítems resueltos solo tras RL y 11 solo antes (p < 0,001). En los 84 ítems no entrenados: 19 y 10 (p = 0,14), por lo que esa ganancia no queda establecida. La selección del checkpoint consideró los pasos 28, 40, 50, 60 y 100 (la información proporcionada se corta en ese punto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 2,25 GB en safetensors y el archivo cifrado 2,1 GB, por lo que el requisito dominante es el del modelo base Qwen4-35B-A3B (35B parámetros totales, aproximadamente 3B activos).
- GPU recomendadas: no disponible en la información proporcionada; el autor solo menciona vLLM como motor probado con el plugin de fusión.
- Cabe en GPU de consumo: no disponible; no se han probado pesos base cuantizados según el autor.
- Opciones de despliegue: vLLM con `code/loraplug.py` (recomendado y probado con adaptadores hermanos del mismo formato); `peft` y el soporte LoRA integrado de vLLM no se han probado; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles. Como referencia de configuración de evaluación: modo de pensamiento desactivado, temperatura 0,6, top-p 0,95, máximo 4.096 tokens nuevos por turno, límite de 60 turnos y contexto de 65.536 tokens.
- Espacio en disco para descifrar: aproximadamente 5 GB libres, más `gpg` 2.x, `zstd` y `tar`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AlexYe123/qwen4-35b-a3b-robot-rl-s80` (este) | LoRA r=32 sobre base de 35B (aproximadamente 3B activos) | 65.536 tokens en evaluación | 68 % en LIBERO (200 ítems); 49 % en 84 ítems no entrenados | `other` / `see-readme` | Público pero cifrado; requiere contraseña del propietario |
| Punto de partida SFT del mismo run | Mismo adaptador antes de RL | 65.536 tokens | 52 % en LIBERO (200 ítems); 38 % en 84 ítems no entrenados | No disponible por separado | Incluido solo como referencia en las métricas del archivo |
| Checkpoint RL paso 100 del mismo run | Mismo adaptador, paso 100 | 65.536 tokens | No disponible (la información se corta antes de los resultados del paso 100) | No disponible | Adaptador hermano mencionado como probado en vLLM |
| Otros modelos de robot-use agent | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Los pesos están cifrados con GPG y la contraseña no se publica; sin solicitarla al propietario del repositorio el adaptador no se puede cargar ni evaluar.
- No es un modelo de chat general y no emite comandos articulares: solo funciona dentro de un bucle de agente con las herramientas `python(code)` y `finish(status, summary)` y el prompt exacto del archivo; el autor advierte de que los resultados caen si se cambian.
- Carga frágil en motores genéricos: el LoRA adapta matrices MLP por experto y proyecciones de atención divididas; `peft`, el soporte LoRA integrado de vLLM y los pesos base cuantizados no se han probado, y una carga incorrecta puede omitir módulos sin avisar.
- El adaptador del paso 80 se evaluó en el servicio original; en este repositorio solo se comprobaron nombres y formas de los tensores.
- La ganancia en tareas no entrenadas (84 ítems, 49 % frente a 38 %) no es estadísticamente significativa (p = 0,14).
- Incertidumbre alta en los conjuntos pequeños: ±11 puntos para 80-84 ítems y ±15 para 40 ítems; ejecuciones repetidas del mismo checkpoint varían entre 2 y 5 puntos.
- El contexto de 65.536 tokens es suficiente para LIBERO pero puede quedarse corto en tareas largas con varias cámaras.
- Solo inglés; no se han mezclado datos de pregunta-respuesta sobre imágenes en el SFT.
- La licencia `other` / `see-readme` no detalla términos de uso comercial en la información disponible; hay que consultar el README completo del autor antes de un uso en producción.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; el dominio está restringido a simulación de manipulación, por lo que la transferencia a hardware real no está demostrada.
- El registro de la época 3 del SFT no estaba disponible cuando se escribió la model card.

## Enlaces

- Hugging Face: https://huggingface.co/AlexYe123/qwen4-35b-a3b-robot-rl-s80
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
