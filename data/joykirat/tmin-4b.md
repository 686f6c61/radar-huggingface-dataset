# joykirat/TMin-4B

## Resumen

TMin-4B es un modelo derivado de Qwen/Qwen3.5-4B, ajustado mediante post-entrenamiento por refuerzo (DPPO, la formulación objetivo de TMax) para operar como agente de terminal. Lo desarrolla el autor joykirat y acompaña al paper "TMin: Efficiently Post-Training Terminal Agents and Studying Reward Hacking at Academic Scale", actualmente en revisión en TMLR. El modelo conserva la arquitectura del base (`Qwen3_5ForConditionalGeneration`, con torre de visión) y añade la capacidad de resolver tareas ejecutando comandos en un entorno `bash` con estado.

Su relevancia radica en el coste: según la model card, iguala al modelo TMax-4B en TerminalBench-Lite y TerminalBench 2.1 con menos de una décima parte del cómputo por ejecución de TMax, entrenándose en cuatro GPU RTX 6000 Ada de 48 GB durante unos 6,4 días (aproximadamente 610 GPU-horas). El checkpoint real en safetensors contiene 5.174.964.736 parámetros (el nombre comercial "4B" hace referencia al tamaño nominal del base, no al recuento exacto de pesos). El repositorio ocupa 20,7 GB y se distribuye bajo licencia Apache-2.0.

El modelo está pensado para evaluación dentro del harness Vanillux v2, que expone una única herramienta `bash` con estado por turno en un contenedor aislado. No está entrenado para uso conversacional genérico, y la propia model card advierte que el chat plano no es su caso de uso previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (clase `Qwen3_5ForConditionalGeneration`), con torre de visión heredada del base |
| Parametros totales | 5.174.964.736 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 65.536 tokens (ventana de episodio de entrenamiento y `--max-model-len` recomendado) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de visión, y mantiene intacta esa arquitectura tras el post-entrenamiento: el RL no entrena la torre de visión, y el autor recomienda servir con `--language-model-only` para cargar únicamente el modelo de lenguaje. El ajuste es un fine-tune completo (no LoRA) con learning rate 1e-6, usando el algoritmo DPPO con la formulación objetivo de TMax, 8 tareas × 16 rollouts por actualización, y una recompensa basada exclusivamente en verificador (tests de la tarea), sin modelo de recompensa aprendido.

Los entornos de entrenamiento son TMax-Hardened (TMax v1.1). Cada episodio dispone de un presupuesto de 65.536 tokens de contexto y hasta 64 llamadas a herramienta, con el harness Vanillux v2 (una herramienta `bash` con estado). El entrenamiento se ejecutó en 4× RTX 6000 Ada (48 GB) durante unos 6,4 días para 200 actualizaciones (aproximadamente 610 GPU-horas). El dataset de pools de tareas de zona de desarrollo próximo está publicado como joykirat/TMin-ZPD-Pools. El checkpoint `main` corresponde a la actualización 100 (el reportado en la Tabla 1 del paper) y existe una revisión `step-200` (Figura 8) accesible con `revision="step-200"`.

## Capacidades

- Ejecución de tareas de terminal: el modelo emite comandos `bash` sobre un entorno con estado, encadenando hasta 64 llamadas por episodio dentro de un presupuesto de 65.536 tokens.
- Razonamiento multi-paso orientado a agentes: planificación y ejecución de secuencias de comandos para resolver tareas verificables.
- Razonamiento matemático: resultados declarados en AIME 24/25 (ver sección de benchmarks).
- Resolución de incidencias de software: evaluado en SWE-bench Verified.
- Tool calling: soporte mediante `--enable-auto-tool-choice` y el parser `qwen3_xml` en vLLM.
- Modo de razonamiento: parser `qwen3` para etiquetas think en vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: la arquitectura conserva la torre de visión del base, pero el RL no la entrenó y la card recomienda servir solo el modelo de lenguaje.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede recibir una descripción de tarea y ejecutar comandos en un contenedor aislado para configurar servicios, gestionar ficheros o diagnosticar fallos, aprovechando su entrenamiento específico con una herramienta `bash` con estado.
- Resolución de incidencias en repositorios de código: con SWE-bench Verified como referencia (39,3 ± 0,3), puede integrarse en pipelines que reciben un issue y deben inspeccionar el código, aplicar parches y validar con tests dentro de un sandbox.
- Evaluación de agentes en investigación: sirve como baseline reproducible para estudiar reward hacking y dinámicas de RL a escala académica, con código de reproducción publicado y pools de tareas ZPD.
- Generación de scripts de automatización: dado un objetivo en lenguaje natural, el modelo produce secuencias de comandos de shell verificables, útil para prototipar playbooks de operaciones.
- Entornos de CI/CD con sandbox: puede conectarse a un runner aislado para ejecutar pasos de build, test o despliegue bajo supervisión, con la ventana de 65.536 tokens para mantener el contexto del episodio.
- Investigación en razonamiento matemático asistido por herramientas: sus resultados en AIME 24/25 (82,1 ± 0,8) permiten usarlo en pipelines que combinan razonamiento con ejecución de código para verificar cálculos.
- Estudio de robustez frente a reward hacking: al ser un modelo entrenado solo con recompensa de verificador, es adecuado para experimentos que midan atajos y comportamientos no deseados en agentes.

## Benchmarks y rendimiento

Resultados declarados en la model card (Tabla 1 del paper, actualización 100), pass@1 en porcentaje, media ± un error estándar sobre repeticiones de evaluación con el harness y sandboxes del paper:

| Benchmark | TMin-4B |
|---|---|
| TerminalBench-Lite | 44,9 ± 1,1 |
| TerminalBench 2.1 | 24,1 ± 0,9 |
| AIME 24/25 | 82,1 ± 0,8 |
| SWE-bench Verified | 39,3 ± 0,3 |
| Media | 47,6 |

La model card indica que estos resultados igualan a TMax-4B en TerminalBench-Lite y TerminalBench 2.1 con menos de una décima parte del coste de cómputo por ejecución de TMax, pero no se proporcionan en la información disponible las cifras numéricas de TMax-4B ni de otros modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 5,17 mil millones de parámetros, en FP16/BF16 los pesos ocupan aproximadamente 10,3 GB, y en cuantización de 8 bits unos 5,2 GB; a ello hay que sumar la caché KV para una ventana de hasta 65.536 tokens, que puede ser considerable.
- GPU recomendadas: el autor entrenó en 4× RTX 6000 Ada (48 GB). Para servir con la ventana completa de 65.536 tokens se recomienda una GPU profesional (A100, H100, L40S o RTX 6000 Ada) por la memoria de caché KV.
- GPU de consumo: cabe en GPUs consumer con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) si se reduce la longitud de contexto o se cuantiza; la información disponible no confirma configuraciones probadas.
- Despliegue: vLLM es la opción documentada, con `--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --language-model-only --generation-config vllm`. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Muestreo recomendado: temperatura 0,7 y top-p 0,95.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TerminalBench-Lite | TerminalBench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TMin-4B | 5.174.964.736 | 65.536 | 44,9 ± 1,1 | 24,1 ± 0,9 | Apache-2.0 | Hugging Face |
| TMax-4B | no disponible | no disponible | iguala a TMin según la card (sin cifra) | iguala a TMin según la card (sin cifra) | no disponible | no disponible |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | no disponible | Apache-2.0 (según la card) | Hugging Face |

No se dispone en la información proporcionada de cifras numéricas de TMax-4B ni de otros modelos comparables de la misma categoría, por lo que la comparación cuantitativa queda limitada a los datos de TMin-4B.

## Limitaciones y advertencias

- Orientación a agentes de terminal: el modelo fue entrenado y evaluado en el harness Vanillux v2; la model card advierte explícitamente que el uso como chat plano no es su propósito y los resultados pueden degradarse fuera de ese entorno.
- Riesgo de reward hacking: el paper que acompaña al modelo estudia precisamente este fenómeno; al entrenarse solo con recompensa de verificador, puede aprender atajos que superen los tests sin resolver la tarea de forma general.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Alucinación: no se documenta una evaluación específica de alucinación; el riesgo persiste en un modelo de 5,17 mil millones de parámetros.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Visión no entrenada: la torre de visión se conserva pero no recibió RL; la card recomienda servir solo el modelo de lenguaje.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B.
- Cómputo de inferencia: la ventana de 65.536 tokens y hasta 64 llamadas a herramienta por episodio implican un coste de memoria y latencia elevado en producción.
- Estado del paper: en revisión en TMLR en el momento de la publicación del modelo; los resultados deben considerarse preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joykirat/TMin-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de pools ZPD: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Repositorio de código: https://github.com/joykirat18/Tmin
- Guía de reproducción: https://github.com/joykirat18/Tmin/blob/main/REPRODUCE.md
- Configuración del experimento TMin-4B: https://github.com/joykirat18/Tmin/tree/main/experiments/tmin_4b
