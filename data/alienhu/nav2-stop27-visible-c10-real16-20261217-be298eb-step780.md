# AlienHu/nav2-stop27-visible-c10-real16-20261217-be298eb-step780

## Resumen

`AlienHu/nav2-stop27-visible-c10-real16-20261217-be298eb-step780` es un checkpoint intermedio de un adaptador LoRA para navegacion visual-lenguaje (visual-language navigation, VLN) construido sobre el modelo base `Qwen/Qwen3.5-4B`. Lo publica el usuario AlienHu como snapshot del update 780 de 1460 (249.600 muestras consumidas) dentro de un plan de entrenamiento mas largo de 467.200 muestras con batch global de 320. No es un modelo completo ni un checkpoint seleccionado por validacion, sino una instantanea de un entrenamiento en curso.

El modelo resuelve una tarea concreta: dado un frame de observacion visual, una instruccion en lenguaje natural y un historial corto de acciones (codificado como secuencia de simbolos F/L/R), decidir si el agente debe detenerse (STOP) o ejecutar un bloque legal de cuatro pasos de movimiento. La innovacion practica es la combinacion de un LoRA sobre el modelo de lenguaje con una cabeza de parada inmediata y un decodificador de rejilla (grid heat/action decoder), lo que permite acoplar percepcion visual y control discreto en un unico pipeline de inferencia.

Es relevante ahora porque ejemplifica un patron emergente: adaptar modelos de lenguaje de 4B parametros mediante LoRA para tareas de robotica y navegacion, con checkpoints publicados de forma granular para trazabilidad experimental. El repo ocupa 0,7 GB y solo contiene los tensores de inferencia, no el estado completo del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder `Qwen/Qwen3.5-4B` + decodificador de rejilla (heat/action) + cabeza STOP inmediata + proyeccion de entrada |
| Parametros totales | No disponible (el repo pesa 0,7 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B; historial de acciones limitado a `source_without_padding_last16`) |
| Tipos de cuantizacion | No disponible (checkpoint en `.pt`; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` con estructura `{model, update, config}`; requiere el base Qwen3.5-4B en revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` |

## Arquitectura y entrenamiento

El sistema combina un LoRA entrenable sobre el modelo de lenguaje Qwen3.5-4B con tres componentes adicionales: una proyeccion de entrada para las observaciones visuales, un decodificador de rejilla que produce mapas de calor y acciones sobre una rejilla espacial, y una cabeza de parada inmediata (STOP head). La inferencia se ejecuta en formato nativo `{model, update, config}` y exige el base congelado en una revision concreta, lo que garantiza reproducibilidad pero anade una dependencia estricta de version.

El entrenamiento usa el dataset `WaltzZ105/nav2-expert-chunk4-20261211` (subconjunto `stop_visible_v1`), con muestreo C10 y un historial de acciones `source_without_padding_last16`. El plan original contempla 1460 updates, batch global de 320 y 467.200 extracciones de muestra; este checkpoint corresponde al update 780 tras 249.600 muestras. La ejecucion se repartio en tres GPU fisicas RTX 5880 (indices 0, 2 y 6), dividiendo cada update en 107/107/106 ejemplos sin alterar el muestreo global ni el plan de learning rate. No se documenta RLHF, DPO ni ajuste por preferencias; el entrenamiento parece ser de tipo supervisado sobre trayectorias expertas. El decodificador ejecuta STOP cuando `sigmoid(logit) >= 0.5`; en caso contrario emite un bloque legal de cuatro pasos F/L/R.

## Capacidades

- Navegacion visual-lenguaje: interpreta una imagen de observacion y una instruccion textual para decidir la siguiente accion.
- Decision de parada (STOP) mediante cabeza dedicada con umbral fijo de 0,5 sobre la sigmoide del logit.
- Decodificacion de acciones en bloques legales de cuatro pasos (F = avanzar, L = girar izquierda, R = girar derecha).
- Condicionamiento por historial corto de acciones (ultimas 16 entradas sin padding).
- Procesamiento multimodal limitado a imagen + texto + historial de acciones; no se documenta soporte de audio ni video.
- No se documenta tool calling, function calling, modo de razonamiento explicito ni capacidades de agente multi-paso mas alla del bucle de control de navegacion.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Navegacion autonoma en interiores simulados: el modelo recibe el frame actual y la instruccion ("Walk to the door and stop.") y emite un bloque de cuatro acciones o una parada, integrable en un bucle de control a 1-4 Hz sobre un simulador tipo Habitat o iGibson.
- Robotica movil de bajo coste: al apoyarse en un base de 4B y un LoRA de 0,7 GB, puede desplegarse en un equipo con una sola GPU consumer para experimentos de laboratorio.
- Investigacion en VLN con checkpoints granulares: util para estudiar la evolucion del aprendizaje entre updates (780 de 1460) y comparar curvas de parada frente a navegacion.
- Evaluacion de estrategias de parada: la cabeza STOP con umbral fijo permite analizar falsos positivos y negativos de detencion en entornos controlados.
- Generacion de datos sinteticos de navegacion: usar el modelo como politica experta para etiquetar trayectorias en nuevos mapas antes de entrenar politicas mas ligeras.
- Prototipado de asistentes guiados por voz/texto en entornos simulados: el pipeline acepta instrucciones en lenguaje natural y las traduce a comandos discretos verificables.
- Benchmarking de adaptadores LoRA sobre modelos de lenguaje para control: referencia reproducible para comparar tecnicas de adaptacion (LoRA vs. full fine-tuning) en tareas de robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas provienen de observaciones de entrenamiento y que no existe evaluacion en held-out ni en bucle cerrado (closed-loop).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del base (4B) y el adaptador (0,7 GB), se estima en torno a 8-10 GB en fp16 y 5-6 GB en cuantizacion de 4 bits, aunque el checkpoint solo se distribuye en `.pt` sin versiones cuantizadas.
- GPU recomendadas: el entrenamiento se ejecuto en RTX 5880 (48 GB); para inferencia bastaria una RTX 4090, RTX 3090 o A100/H100 si se requiere mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en RTX 4090, RTX 3090 y GPUs con 12 GB o mas, siempre que se cuantice el base Qwen3.5-4B.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor proporciona un script propio (`python -m visible.predict`) que carga el base y el checkpoint `.pt`.
- Latencia y throughput estimados: no disponibles.
- Dependencia critica: requiere el base Qwen3.5-4B en la revision exacta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros adaptadores VLN comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con el propio base y con adaptadores LoRA genericos:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (nav2-stop27-visible) | LoRA sobre 4B | No disponible | VLN + STOP | No disponible | Hugging Face, 0,7 GB |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Lenguaje general | No disponible | Hugging Face |
| Otros adaptadores VLN | No disponible | No disponible | Navegacion | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint intermedio (update 780 de 1460): no representa un entrenamiento completado ni ha sido seleccionado por validacion.
- Sin evaluacion en held-out ni en bucle cerrado: el rendimiento real en navegacion no esta cuantificado.
- Umbral STOP (0,5) sin calibrar sobre datos de validacion; puede producir paradas prematuras o tardias.
- Idioma limitado a ingles; no se garantiza generalizacion a otras lenguas.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Dependencia estricta de una revision concreta de Qwen3.5-4B; cambios en el base pueden romper la inferencia.
- Solo se publican tensores de inferencia; el estado del optimizador no esta incluido, lo que impide reanudar el entrenamiento desde este repo.
- Sesgos conocidos: no documentados; al derivar de un modelo de lenguaje general, hereda los sesgos del base y los del dataset de trayectorias expertas.
- Riesgo de alucinacion en instrucciones ambiguas: el modelo puede emitir acciones legales aunque la observacion no corresponda a la instruccion.
- Historial de acciones limitado a 16 entradas; tareas que requieran memoria mas larga no estan soportadas por diseno.

## Enlaces

- Hugging Face: https://huggingface.co/AlienHu/nav2-stop27-visible-c10-real16-20261217-be298eb-step780
- Codigo fuente: https://github.com/WaltzZ105/nav2-stop27/tree/be298eb8a9e86d73e4581f19ddbab395e6e7aa34/visible
- Dataset: https://huggingface.co/datasets/WaltzZ105/nav2-expert-chunk4-20261211/tree/ab41e7cbfb88366cb6ebc9459cb982d39689f3a4/stop_visible_v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
