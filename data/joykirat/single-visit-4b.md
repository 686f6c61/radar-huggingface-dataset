# joykirat/Single-Visit-4B

## Resumen

Single-Visit-4B es un modelo de lenguaje de 4B parámetros (5.174.964.736 parámetros reales en safetensors) desarrollado por joykirat como parte de la investigación del paper "TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute". Se trata de un fine-tune completo de Qwen/Qwen3.5-4B orientado específicamente a actuar como agente de terminal, es decir, un modelo entrenado para resolver tareas ejecutando comandos bash dentro de un entorno sandbox.

El modelo es la línea base (baseline) del estudio: se entrenó con el mismo objetivo, batch size y harness que TMin-4B, pero realizando una única pasada sobre el corpus TMax en orden aleatorio. Su propósito es servir de comparación controlada frente a TMin-4B en el análisis de reward hacking que motiva la investigación.

Es relevante por dos motivos. Primero, demuestra que es posible hacer post-entrenamiento con RL de agentes de terminal con cómputo académico modesto (4 GPUs RTX 6000 Ada de 48 GB, 100 actualizaciones). Segundo, publica resultados en benchmarks de agentes de terminal (TerminalBench-Lite, TerminalBench 2.1, SWE-bench Verified) junto con benchmarks de razonamiento (AIME 24/25), lo que permite evaluar el compromiso entre capacidades de agente y razonamiento general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForConditionalGeneration), con torre de visión heredada del modelo base |
| Parámetros totales | 5.174.964.736 (aproximadamente 5,17B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (presupuesto de episodio de entrenamiento) |
| Tipos de cuantización | no disponible (el repo contiene safetensors en precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 10,4 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del modelo base Qwen3.5-4B (clase `Qwen3_5ForConditionalGeneration`) y su torre de visión, que el RL no entrenó. El fine-tune es completo (full fine-tune) sobre el modelo de lenguaje, con learning rate 1e-6. El algoritmo empleado es DPPO (objetivo TMax), con 8 tareas × 16 rollouts por actualización, durante 100 actualizaciones, sobre 4 GPUs RTX 6000 Ada de 48 GB.

Los datos de entrenamiento son los entornos TMax-Hardened (TMax v1.1): las 6.837 tareas que cargan en los sandboxes del equipo. La recompensa proviene exclusivamente del verificador (tests de la tarea), sin RLHF ni DPO. Cada episodio tiene un presupuesto de 65.536 tokens de contexto y hasta 64 llamadas a herramienta, ejecutadas en el harness Vanillux v2, que expone una única herramienta `bash` con estado en un contenedor sandbox. La diferencia clave respecto a TMin-4B es que este baseline hace una sola pasada sobre el corpus en orden aleatorio, mientras que TMin emplea una estrategia de selección de tareas basada en ZPD (zona de desarrollo próximo).

## Capacidades

- Agente de terminal: ejecuta comandos bash de forma iterativa dentro de un sandbox, manteniendo estado entre turnos a través de una única herramienta `bash`.
- Resolución de tareas de ingeniería de software y sistemas mediante interacción multi-turno con el entorno (hasta 64 llamadas a herramienta por episodio).
- Razonamiento matemático: obtiene 65,0 ± 2,2 en AIME 24/25, lo que indica que el post-entrenamiento no degrada gravemente el razonamiento del modelo base.
- Tool calling: soportado mediante el parser `qwen3_xml` en vLLM, con `--enable-auto-tool-choice`.
- Modo de razonamiento: soporta el parser de razonamiento `qwen3` en vLLM (etiquetas think).
- Capacidades de visión: la torre de visión se conserva del modelo base, aunque no fue entrenada con RL y la evaluación recomendada usa `--language-model-only`.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede recibir una descripción de tarea y ejecutar secuencias de comandos bash en un contenedor para configurar servicios, diagnosticar fallos o inspeccionar logs, aprovechando su entrenamiento específico con una herramienta `bash` con estado.
- Resolución de issues de repositorios (estilo SWE-bench): con un 30,3 % en SWE-bench Verified, es adecuado como componente de un pipeline que navega el código, aplica parches y ejecuta los tests del proyecto dentro de un sandbox.
- Evaluación comparativa de métodos de RL: al ser la línea base de TMin-4B, sirve para reproducir experimentos sobre reward hacking y comparar estrategias de selección de datos de entrenamiento con el mismo harness y presupuesto.
- Investigación sobre agentes con contexto largo: su ventana de 65.536 tokens y hasta 64 llamadas a herramienta permiten estudiar trayectorias largas de agente en entornos controlados.
- Generación de scripts de automatización verificables: en pipelines de CI/CD donde el resultado se valida con tests, el modelo puede proponer y ejecutar comandos hasta que el verificador pase.
- Docencia y experimentación académica: al requerir solo 4 GPUs de 48 GB para el post-entrenamiento y publicar el código de reproducción, es útil para grupos con cómputo limitado que quieran estudiar RL de agentes.

## Benchmarks y rendimiento

Pass@1 (%), media ± un error estándar, con el harness y sandboxes del paper:

| Benchmark | Single-Visit-4B |
|---|---|
| TerminalBench-Lite | 38,4 ± 2,6 |
| TerminalBench 2.1 | 20,6 ± 1,8 |
| AIME 24/25 | 65,0 ± 2,2 |
| SWE-bench Verified | 30,3 ± 0,7 |
| Media | 38,6 |

No se han publicado en la información disponible resultados comparativos frente a TMin-4B ni frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5,17B parámetros, en BF16 requiere aproximadamente 10,4 GB de pesos más caché KV, y en cuantización de 8 bits o 4 bits bajaría a rangos de 5-6 GB y 3-4 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor entrenó con 4× RTX 6000 Ada (48 GB). Para servir con contexto completo de 65.536 tokens se recomienda una GPU de 48 GB o superior (A100, H100, L40S, RTX 6000 Ada).
- GPU de consumo: cabe en GPUs de consumo de gama alta (RTX 4090 de 24 GB) en BF16 para contextos moderados; con contexto completo y muchas peticiones concurrentes puede requerir cuantización o reducción de `max-model-len`.
- Opciones de despliegue: vLLM es la opción documentada por el autor, con los flags `--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --language-model-only --generation-config vllm`. Otros motores (llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Parámetros de muestreo recomendados: temperatura 0,7 y top-p 0,95.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Single-Visit-4B | 5,17B | 65.536 | Agente de terminal (baseline RL) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Modelo generalista | no disponible | Hugging Face |
| TMin-4B | no disponible | no disponible | Agente de terminal (método propuesto) | no disponible | Referenciado en el paper |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Uso previsto restringido: el modelo fue entrenado y evaluado dentro del harness Vanillux v2 con una herramienta `bash`; el uso como chatbot convencional no es el escenario para el que se entrenó y probablemente rinda por debajo de lo esperado.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar comandos plausibles pero incorrectos; en un agente de terminal esto puede tener consecuencias destructivas si no se ejecuta en un sandbox aislado.
- Reward hacking: el propio paper que lo acompaña estudia este fenómeno; el modelo puede haber aprendido atajos que superan los tests sin resolver realmente la tarea, por lo que los resultados en benchmarks deben interpretarse con cautela.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe; se asume herencia del modelo base, pero no está verificado.
- La torre de visión no fue entrenada con RL; su comportamiento tras el fine-tune no está evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B, que deben verificarse por separado.
- Sin datos de cuantización oficiales: no se han publicado pesos GGUF ni versiones cuantizadas por el autor.
- Contexto de 65.536 tokens: es el presupuesto de entrenamiento; no se ha verificado el comportamiento más allá de esa longitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joykirat/Single-Visit-4B
- Paper (arXiv): https://arxiv.org/abs/2612.04874
- Código: https://github.com/joykirat18/Tmin
- Guía de reproducción: https://github.com/joykirat18/Tmin/blob/main/REPRODUCE.md
- Experimentos de una pasada y tamaño de pool: https://github.com/joykirat18/Tmin/tree/main/experiments/one_pass_and_pool_size
- Dataset de pools ZPD: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
