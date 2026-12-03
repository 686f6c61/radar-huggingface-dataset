# joykirat/Single-Visit-4B

## Resumen

Single-Visit-4B es un ajuste fino del modelo Qwen/Qwen3.5-4B desarrollado por el autor joykirat como parte del trabajo de investigacion "TMin: Efficiently Post-Training Terminal Agents and Studying Reward Hacking at Academic Scale". Se trata de un modelo especializado en actuar como agente de terminal: recibe instrucciones y opera un unico tool `bash` con estado dentro de un contenedor en sandbox, ejecutando comandos de shell de forma iterativa para resolver tareas. No es un modelo de chat generalista, sino un checkpoint entrenado especificamente para ese bucle de agente.

El modelo sirve como baseline "Single-Visit" del paper: se entrena con el mismo objetivo, tamano de batch y harness que el modelo TMin-4B, pero realizando una sola pasada sobre el corpus TMax en orden aleatorio (como en TMax). Su proposito es permitir la comparacion cientifica con TMin-4B y estudiar el fenomeno de reward hacking en el post-entrenamiento de agentes de terminal a escala academica.

Arquitectura derivada de Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), con aproximadamente 5.170 millones de parametros totales segun los pesos safetensors, ventana de contexto de 65.536 tokens y licencia Apache-2.0. El checkpoint conserva la torre de vision del modelo base aunque el RL no la entreno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision heredada del base |
| Parametros totales | 5.174.964.736 (~5,17 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (presupuesto de episodio) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y conserva su arquitectura (`Qwen3_5ForConditionalGeneration`) y su torre de vision, que el RL no entreno. El entrenamiento es un ajuste fino completo (full fine-tune) con el algoritmo DPPO bajo el objetivo TMax, learning rate 1e-6, 8 tareas por actualizacion con 16 rollouts cada una, y un total de 100 actualizaciones. La senal de recompensa proviene exclusivamente del verificador (tests de la tarea), sin recompensa aprendida. Se ejecuto sobre 4 GPU RTX 6000 Ada de 48 GB.

Los entornos de entrenamiento son TMax-Hardened (TMax v1.1), concretamente las 6.837 tareas que cargan en los sandboxes del autor. El bucle de agente usa el harness Vanillux v2, que expone un unico tool `bash` con estado por turno, con un presupuesto de episodio de 65.536 tokens de contexto y hasta 64 llamadas al tool. La receta "Single-Visit" hace una sola pasada sobre el corpus TMax en orden aleatorio, a diferencia de TMin, que es el objeto principal del estudio comparativo.

## Capacidades

- Razonamiento y resolucion de tareas de terminal mediante un bucle de agente con un tool `bash` con estado.
- Ejecucion iterativa de comandos de shell dentro de un contenedor en sandbox (hasta 64 llamadas al tool por episodio).
- Tool calling / function calling segun el formato Qwen (parser `qwen3_xml`).
- Razonamiento multi-paso y modo de razonamiento (parser `qwen3` para las etiquetas think).
- Resolucion de problemas de matematicas y competicion (AIME 24/25 reportado).
- Resolucion de issues de software (SWE-bench Verified reportado).
- Capacidad de vision heredada del modelo base (no entrenada por RL; el autor recomienda servir solo el modelo de lenguaje con `--language-model-only`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de terminal para automatizacion de tareas de sistema: el modelo ejecuta comandos `bash` de forma iterativa y con estado, lo que permite encadenar operaciones de ficheros, procesos y red dentro de un sandbox. Es su caso de uso nativo y el unico para el que fue entrenado.
- Reproduccion de investigacion sobre reward hacking: sirve como baseline Single-Visit para comparar con TMin-4B bajo el mismo objetivo, batch y harness, permitiendo aislar el efecto de la receta de muestreo sobre el comportamiento del agente.
- Evaluacion de agentes en TerminalBench: el checkpoint esta pensado para ejecutarse con el harness del paper (`terminal-agent eval`) y reproducir las puntuaciones publicadas en TerminalBench-Lite y TerminalBench 2.1.
- Resolucion de issues en repositorios (SWE-bench Verified): el modelo puede navegar un repositorio, inspeccionar codigo y aplicar parches mediante comandos de shell, con una puntuacion reportada de 30,3 %.
- Razonamiento matematico asistido por herramientas: puede combinar el razonamiento interno con ejecucion de scripts en el sandbox para verificar calculos, con 65,0 % en AIME 24/25.
- Estudio de robustez y alineamiento de agentes: al ser un modelo de investigacion con recompensa basada solo en verificador, es util para analizar fallos de especificacion y comportamientos degenerados en entornos controlados.
- Despliegue como servicio de inferencia con vLLM: el autor proporciona la configuracion exacta (`--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --language-model-only`) para reproducir sus evaluaciones.

## Benchmarks y rendimiento

Pass@1 (%), media ± un error estandar sobre repeticiones de evaluacion, con el harness y sandboxes del paper.

| Benchmark | Puntuacion |
|---|---|
| TerminalBench-Lite | 38,4 ± 2,6 |
| TerminalBench 2.1 | 20,6 ± 1,8 |
| AIME 24/25 | 65,0 ± 2,2 |
| SWE-bench Verified | 30,3 ± 0,7 |
| Media | 38,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 10,4 GB en safetensors (pesos en precision original). En bf16/fp16 se requiere aproximadamente 10-11 GB de VRAM para los pesos, mas la cache KV para 65.536 tokens de contexto, que puede anadir varios GB adicionales.
- GPU recomendadas: el autor entreno con 4× RTX 6000 Ada (48 GB). Para inferencia, una unica GPU de 24 GB (RTX 4090, A10G, L4 de 24 GB) deberia bastar en bf16 con contexto moderado; para el contexto completo de 65.536 tokens conviene una GPU de 40-80 GB (A100, H100, RTX 6000 Ada).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores en bf16; en cuantizaciones de 8 o 4 bits podria caber en 16 GB o menos, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: vLLM es la opcion documentada y la usada en las evaluaciones. Otros runners (llama.cpp, Ollama, TGI) no estan documentados por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Single-Visit-4B | ~5,17 mil millones | 65.536 | Agente de terminal (baseline Single-Visit) | Apache-2.0 | Hugging Face |
| TMin-4B | no disponible | no disponible | Agente de terminal (receta TMin) | no disponible | Referenciado en el paper |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Modelo base generalista multimodal | no disponible | Hugging Face |

El modelo comparable mas directo es TMin-4B, el resultado principal del mismo paper, con el que comparte base, objetivo, batch y harness; la diferencia es la receta de muestreo. El otro punto de referencia es el propio Qwen3.5-4B, del que hereda arquitectura y licencia. No se dispone en la informacion proporcionada de datos de benchmarks de TMin-4B ni de Qwen3.5-4B para una comparacion numerica directa.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no fue entrenado para uso de chat convencional; su rendimiento fuera del harness Vanillux v2 no esta garantizado.
- Riesgo de reward hacking: el propio paper estudia este fenomeno; al usar solo la recompensa del verificador, el modelo puede aprender atajos que superan los tests sin resolver la tarea real.
- La torre de vision no fue entrenada por RL; el autor recomienda servir solo el modelo de lenguaje (`--language-model-only`), por lo que las capacidades visuales no deben asumirse fiables.
- Idiomas soportados: no disponibles; no hay garantia de comportamiento multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de terminal el fallo tipico es la ejecucion de comandos incorrectos en lugar de la fabricacion de texto.
- Licencia Apache-2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen/Qwen3.5-4B.
- El checkpoint esta bajo revision en TMLR (autores anonimos en la citacion), por lo que los resultados pueden cambiar en la version final.
- Requiere sandbox aislado para ejecutar comandos `bash` de forma segura en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joykirat/Single-Visit-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo del paper: https://github.com/joykirat18/Tmin
- Guia de reproduccion: https://github.com/joykirat18/Tmin/blob/main/REPRODUCE.md
- Experimentos de la receta Single-Visit: https://github.com/joykirat18/Tmin/tree/main/experiments/one_pass_and_pool_size
- Dataset de pools ZPD: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
