# banyohavlusu23/minicpm-v-4.7-1b-computer-use

## Resumen

MiniCPM-V-4.7-1B-Computer-Use es un ajuste fino mediante LoRA del modelo vision-lenguaje MiniCPM-V-4.7-1B de OpenBMB, publicado por el usuario banyohavlusu23. Su proposito es actuar como agente de uso de ordenador (computer-use): recibe capturas de pantalla de un escritorio y emite una unica linea de accion por paso, invocando una herramienta `computer_use` con operaciones como clic, escritura, pulsacion de tecla, desplazamiento, arrastre, espera o terminacion. El modelo no esta afiliado a OpenBMB y se distribuye como derivado no oficial.

El modelo resuelve el problema de automatizar tareas de escritorio a partir de observacion visual directa, sin APIs especificas de la aplicacion. Con aproximadamente 1.006 millones de parametros, esta pensado para ejecutarse en hardware de consumo: el autor lo entreno en una GPU de portatil RTX 4060 con 8 GB de VRAM. Se distribuye en formato safetensors y GGUF, con soporte para llama.cpp y Ollama.

Su relevancia es doble: por un lado, demuestra que es posible entrenar un agente GUI funcional con recursos muy limitados; por otro, la propia model card documenta con honestidad sus limitaciones, incluyendo que un modelo base sin ajuste cuatro veces mayor (Qwen3.5-4B) obtiene mejores resultados en las mismas tareas. Esto lo convierte en una referencia util para investigacion y prototipado mas que en una solucion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base MiniCPM-V-4.7-1B) con adaptador LoRA integrado |
| Parametros totales | 1.006.209.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de referencia en llama.cpp) |
| Tipos de cuantizacion | GGUF (Q8_0 en los ejemplos; F16 para LoRA y mmproj); safetensors en precision completa |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM-V-4.7-1B, un transformer vision-lenguaje que combina un codificador de imagen con un modelo de lenguaje de aproximadamente mil millones de parametros. Sobre esa base se aplico un ajuste fino LoRA con rango 16, alpha 32 y dropout 0.05, aplicado sobre las capas de atencion del modelo de lenguaje. El adaptador resultante se puede cargar en tiempo de ejecucion sobre los pesos base o fusionarse en un unico fichero GGUF.

El entrenamiento utilizo el dataset nvidia/ProCUA-SFT, del que se construyeron filas de pasos (observacion de pantalla, accion, resultado). Todo el proceso se ejecuto en una unica GPU RTX 4060 Laptop de 8 GB. El modelo se entrena y evalua con el modo de razonamiento activado (etiquetas think) y con un protocolo concreto: prompt de variante `action-line`, esquema de herramienta `computer_use` y rejilla de coordenadas de 0 a 999. La plantilla de chat con thinking activado es imprescindible: la plantilla integrada en los pesos base lo desactiva por defecto y debe sustituirse por `chat_template.jinja`. La decodificacion de referencia emplea temperatura 0.7, top-p 0.95, top-k 100 y un maximo de 4096 tokens nuevos.

## Capacidades

- Generacion de acciones de uso de ordenador a partir de capturas de pantalla: clic, escritura de texto, pulsacion de tecla, desplazamiento, arrastre, espera y terminacion.
- Invocacion de la herramienta `computer_use` con esquema fijo, una accion por paso.
- Razonamiento en modo thinking (etiquetas think) antes de emitir cada accion.
- Comprension de imagenes de interfaz de usuario y mapeo a una rejilla de coordenadas de 0 a 999.
- Procesamiento de historial de pasos previos para mantener el contexto de la tarea.
- Capacidades multilingues limitadas al ingles.
- No dispone de soporte documentado de audio ni de otras modalidades fuera de imagen y texto.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio en entornos controlados: abrir carpetas, lanzar aplicaciones o mover ficheros mediante instrucciones en lenguaje natural, usando el bucle de captura de pantalla y accion que implementa `examples/run_agent.py`.
- Pruebas de regresion de interfaces graficas: el modelo puede ejecutar secuencias de interaccion sobre una aplicacion en una maquina virtual y verificar que la UI responde, integrándose en pipelines de CI con capturas por paso.
- Prototipado de agentes GUI en hardware de consumo: al caber en 8 GB de VRAM en Q8_0, permite iterar sobre prompts, esquemas de herramientas y estrategias de historial sin acceso a GPUs de datacenter.
- Investigacion academica sobre agentes visuales: sirve como linea base reproducible de un modelo de 1B ajustado con LoRA sobre ProCUA-SFT, con los registros de evaluacion incluidos en el repositorio.
- Demostraciones y formacion: el modo dry-run de `run_agent.py` imprime las acciones sin tocar raton ni teclado, lo que permite mostrar el comportamiento del agente en presentaciones sin riesgo.
- Asistencia a usuarios noveles en tareas guiadas: el modelo puede generar instrucciones paso a paso sobre una captura de pantalla, aunque con las reservas de fiabilidad indicadas en las limitaciones.
- Evaluacion comparativa de tecnicas de ajuste: al documentarse el resultado frente al modelo base sin entrenar y frente a un Qwen3.5-4B sin ajuste, es util para estudiar el rendimiento de LoRA en tareas de agente visual con presupuesto reducido.

## Benchmarks y rendimiento

Evaluacion sobre tareas de OSWorld ejecutadas localmente en la VM Docker de OSWorld con el arnes del autor: 1 VM, 15 pasos por tarea, una captura por paso, thinking activado y una ejecucion por cifra. `held-out-99` corresponde a 99 tareas cuyos estados iniciales se eliminaron del conjunto de entrenamiento; `full 360` abarca las 360 tareas del subconjunto propio del autor.

| Modelo | held-out-99 | full 360 | Segundos por tarea |
|---|---|---|---|
| Qwen3.5-4B (base sin entrenar, Q4_K_M, T 0.6) | 12/99 | no disponible | 224,0 |
| MiniCPM-V-4.7-1B (base sin entrenar, Q8_0, T 0.7) | 0/99 (2 fallos de setup) | no disponible | 164,7 |
| MiniCPM-V-4.7-1B-Computer-Use (T 0.7) | 5/99 (1 fallo de setup) | 18/360 (4 fallos de setup) | 168,8 / 176,3 |

Advertencias del autor sobre estas cifras: una sola ejecucion por numero, con un ruido estimado de mas o menos 2 tareas; los resultados no son comparables con la tabla publica de OSWorld, que usa 369 tareas y entre 50 y 100 pasos por tarea; la cifra limpia es `held-out-99`, mientras que en `full 360` unas 260 tareas comparten estado inicial con el entrenamiento; los fallos de setup se cuentan como no resueltos y permanecen en el denominador.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB para el fichero fusionado en F16; en Q8_0 el modelo completo ronda 1 GB de pesos, mas el proyector multimodal y el contexto.
- El autor lo entreno y evaluo en una RTX 4060 Laptop con 8 GB de VRAM, por lo que cabe holgadamente en GPUs de consumo.
- GPUs recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090); en datacenter, A100 o H100 no son necesarias pero funcionarian.
- Despliegue con llama.cpp (b12032 o superior), LM Studio u Ollama; el comando de referencia es `llama-server -hf ...:Q8_0 --jinja -ngl 99 -c 8192 --port 8091`.
- Para cargar el LoRA por separado se requiere `--mmproj` con el proyector F16 y `--chat-template-file chat_template.jinja`; `--load-mode none` y `--cache-ram 512` reducen el uso de RAM del host.
- Latencia medida: 168,8 segundos por tarea en held-out-99 y 176,3 segundos de mediana por tarea en full 360, con 15 pasos por tarea. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | held-out-99 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B-Computer-Use | 1,006 M | 8192 | 5/99 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| MiniCPM-V-4.7-1B (base sin entrenar) | 1,006 M | 8192 | 0/99 | Apache 2.0 | Hugging Face (OpenBMB) |
| Qwen3.5-4B (base sin entrenar) | aproximadamente 4 B | no disponible | 12/99 | no disponible | Hugging Face |

La comparativa se limita a los modelos medidos por el autor en el mismo arnes. No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un modelo base sin ajuste cuatro veces mayor (Qwen3.5-4B) supera a este modelo en las mismas tareas (12/99 frente a 5/99); el ajuste fino no cierra esa brecha.
- Una sola ejecucion por cifra: el ruido entre ejecuciones es de aproximadamente mas o menos 2 tareas, por lo que 5/99 debe leerse como "5, mas o menos 2".
- El modelo tiende a terminar demasiado pronto: invoca `terminate` antes de alcanzar el objetivo y rara vez completa tareas de varios pasos en aplicaciones de oficina.
- Los resultados no son comparables con la tabla publica de OSWorld por diferencias de protocolo (15 pasos frente a 50-100, una captura por paso).
- En `full 360`, unas 260 tareas comparten estado inicial con el entrenamiento, por lo que esa cifra esta inflada y no debe compararse con numeros publicados.
- Riesgo de alucinacion en la interpretacion de la pantalla y en la seleccion de coordenadas; el modelo puede emitir acciones sobre elementos que no existen en la captura.
- Idioma limitado al ingles; no hay soporte documentado de otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un derivado no oficial de MiniCPM-V-4.7-1B y no esta avalado por OpenBMB; conviene revisar la licencia del modelo base.
- Para ejecucion real sobre raton y teclado debe usarse una maquina virtual; el script incluye modo dry-run precisamente para evitar interacciones no deseadas.
- La plantilla de chat con thinking activado es obligatoria; usar la plantilla integrada en los pesos base degrada el comportamiento porque desactiva el razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/minicpm-v-4.7-1b-computer-use
- Repositorio GGUF del autor: https://huggingface.co/banyohavlusu23/MiniCPM-V-4.7-1B-Computer-Use-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/ProCUA-SFT
- Paper de referencia (arxiv): 2606.17321
