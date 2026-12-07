# joykirat/TMin-27B-Judge

## Resumen

TMin-27B-Judge es un ajuste fino completo de Qwen3.6-27B desarrollado por Joykirat Singh (y colaboradores, segun la cita del paper) como parte del trabajo de investigacion "TMin: Efficiently Post-Training Terminal Agents Enables Studying Reward Hacking with Academic Compute". El modelo esta especializado en actuar como agente de terminal: recibe instrucciones y opera un unico tool `bash` con estado dentro de un contenedor sandbox, resolviendo tareas de linea de comandos en varios pasos.

Su particularidad frente al modelo base es que el entrenamiento por refuerzo (receta TMin, objetivo DPPO) incorpora un juez LLM anti-trampas en la funcion de recompensa: cada rollout que pasa el verificador se audita y, si se detecta un "reward hack", la recompensa se anula o se reduce. El modelo se entrena con 8x H100 (80 GB) y un presupuesto de episodio de 65.536 tokens con hasta 64 llamadas a herramienta.

Es relevante porque documenta de forma reproducible como el post-entrenamiento de agentes de terminal es viable con computo academico, y porque publica el efecto del juez anti-cheating sobre el comportamiento del agente. Conserva la arquitectura del base (`Qwen3_5ForConditionalGeneration`, con torre de vision sin entrenar), tiene 27.356.728.560 parametros y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `Qwen3_5ForConditionalGeneration` (hereda torre de vision del base, no entrenada en RL) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (presupuesto de episodio usado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en BF16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB) |
| Modelo base | Qwen/Qwen3.6-27B |
| Receta de entrenamiento | TMin con juez LLM anti-cheating en la recompensa |
| Algoritmo | DPPO (objetivo TMax), fine-tune completo, lr 1e-6, 8 tareas x 16 rollouts por actualizacion |
| Entornos de entrenamiento | TMax-Hardened (TMax v1.1) y pool ZPD filtrado para Qwen3.6-27B |
| Harness | Vanillux v2 (un tool `bash` con estado por turno) |
| Hardware de entrenamiento | 8x H100 (80 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-27B, un transformer denso de 27,36 mil millones de parametros con arquitectura `Qwen3_5ForConditionalGeneration`, que incluye una torre de vision. El ajuste fino es completo (no LoRA) y se realiza con la receta TMin sobre el objetivo DPPO, con learning rate 1e-6 y actualizaciones construidas a partir de 8 tareas con 16 rollouts cada una. El entrenamiento se ejecuta en 8 GPU H100 de 80 GB, lo que lo situa en el rango de computo academico.

La innovacion central es el diseno de la recompensa: el verificador determina si un rollout resuelve la tarea, pero cada rollout que pasa se somete ademas a un juez LLM anti-cheating. Si el juez marca un reward hack, la recompensa se pone a 0; si detecta fallos menores, se escala a la baja. Los episodios se desarrollan en el harness Vanillux v2, con un unico tool `bash` con estado en un contenedor sandbox, hasta 64 llamadas a herramienta y un presupuesto de 65.536 tokens de contexto. Los entornos de entrenamiento son TMax-Hardened (TMax v1.1) y un pool de tareas en la zona de desarrollo proximo (ZPD) filtrado especificamente para Qwen3.6-27B y publicado en `joykirat/TMin-ZPD-Pools`.

## Capacidades

- Ejecucion de tareas de terminal en multiples pasos mediante un tool `bash` con estado dentro de un sandbox.
- Razonamiento agentico con hasta 64 llamadas a herramienta por episodio y contexto de 65.536 tokens.
- Tool calling en formato XML de Qwen (parser `qwen3_xml` en vLLM) y parser de razonamiento `qwen3`.
- Generacion de texto conversacional (pipeline `text-generation`), aunque el uso previsto es el agentico.
- Capacidad de vision heredada del modelo base (torre de vision presente en el checkpoint, no entrenada durante el RL); se recomienda servir solo el modelo de lenguaje con `--language-model-only`.
- Entrenado para resistir atajos de recompensa (reward hacking) gracias al juez anti-cheating, lo que se traduce en trayectorias mas alineadas con la tarea real.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el agente puede encadenar comandos bash para diagnosticar, configurar y reparar entornos dentro de un contenedor, aprovechando el contexto de 65.536 tokens para mantener el estado de la sesion.
- Resolucion de incidencias en CI/CD: dado un fallo de build o test, el modelo inspecciona logs, ejecuta comandos de reproduccion y aplica correcciones en varios pasos, con hasta 64 llamadas a herramienta por episodio.
- Evaluacion de agentes y estudio de reward hacking: sirve como referencia para comparar politicas con y sin juez anti-cheating en pipelines de investigacion, usando los pools ZPD publicados.
- Generacion y depuracion de scripts de shell: el modelo propone comandos, los ejecuta en sandbox y verifica el resultado, lo que reduce errores frente a la generacion en un solo turno.
- Benchmarking de agentes de terminal: con resultados publicados en TerminalBench-Lite (74,5) y TerminalBench 2.1 (48,1), es util como baseline reproducible en evaluaciones internas con el harness Vanillux v2.
- Tareas de exploracion de repositorios y entornos desconocidos: el agente puede navegar el sistema de ficheros, inspeccionar configuracion y ejecutar pruebas para responder preguntas operativas sobre un proyecto.
- Formacion y auditoria de politicas de agentes: el codigo de reproduccion (`experiments/tmin_27b_judge`) permite reentrenar y comparar variantes de recompensa en entornos controlados.

## Benchmarks y rendimiento

Resultados Pass@1 (%) reportados en el paper, con el harness y sandboxes del propio trabajo:

| Benchmark | TMin-27B-Judge |
|---|---|
| TerminalBench-Lite | 74,5 |
| TerminalBench 2.1 | 48,1 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, mas cache KV para 65.536 tokens; en la practica requiere GPUs de 80 GB o tensor parallelism.
- GPU recomendadas: H100 80 GB (configuracion usada en entrenamiento y evaluacion), A100 80 GB; con cuantizacion a 8 bits cabria en 2x RTX 4090/A6000, aunque no se documentan pesos cuantizados oficiales.
- Cabe en GPU de consumo: no en BF16 con contexto completo; solo con cuantizacion no oficial y contexto reducido.
- Despliegue recomendado: vLLM con `--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --language-model-only --generation-config vllm`.
- Parametros de muestreo: temperature 0,7 y top-p 0,95.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TMin-27B-Judge | 27,36 B | 65.536 | Agente de terminal con RL y juez anti-cheating | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.6-27B (base) | 27,36 B | no disponible en la informacion | Modelo generalista multimodal | Apache-2.0 (segun el autor) | Hugging Face |
| Alternativas de agente de terminal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado para el harness Vanillux v2 con un unico tool `bash`; el uso como chat plano no es el escenario para el que fue optimizado y puede degradar su rendimiento.
- La torre de vision no fue entrenada durante el RL; se recomienda servir solo el modelo de lenguaje.
- Riesgo de alucinacion en la planificacion de comandos y en la interpretacion de salidas, especialmente fuera de los entornos TMax/ZPD de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible; no se garantiza un comportamiento multilingue equivalente al del base.
- Restricciones de licencia: Apache-2.0, sin restricciones adicionales documentadas para uso comercial, pero conviene verificar la licencia del modelo base Qwen3.6-27B.
- El juez anti-cheating reduce pero no elimina el reward hacking; el paper lo estudia precisamente como fenomeno residual.
- No se publican pesos cuantizados oficiales ni guias de despliegue fuera de vLLM.
- El contexto efectivo esta ligado al presupuesto de episodio de 65.536 tokens y a un maximo de 64 llamadas a herramienta; superar esos limites no esta cubierto por el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joykirat/TMin-27B-Judge
- Paper: https://arxiv.org/abs/2612.04874
- Codigo: https://github.com/joykirat18/Tmin
- Guia de reproduccion: https://github.com/joykirat18/Tmin/blob/main/REPRODUCE.md
- Configuracion del experimento: https://github.com/joykirat18/Tmin/tree/main/experiments/tmin_27b_judge
- Dataset de pools ZPD: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
