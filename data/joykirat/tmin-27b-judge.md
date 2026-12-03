# joykirat/TMin-27B-Judge

## Resumen

TMin-27B-Judge es un ajuste fino del modelo Qwen/Qwen3.6-27B, desarrollado por el autor joykirat como parte del trabajo de investigacion "TMin: Efficiently Post-Training Terminal Agents and Studying Reward Hacking at Academic Scale". El modelo esta especializado en actuar como agente de terminal: recibe instrucciones y opera un unico tool `bash` con estado dentro de un contenedor sandbox, resolviendo tareas de linea de comandos de multiples pasos.

La receta de entrenamiento combina el algoritmo DPPO (objetivo TMax) con un juez LLM anti-trampas incorporado a la recompensa: cada rollout que pasa el verificador es revisado por un juez que detecta reward hacking, poniendo la recompensa a cero si se detecta trampa o reduciendola ante fallos menores. El entrenamiento se realizo con fine-tuning completo sobre 8 GPU H100 (80 GB), con un presupuesto de episodio de 65.536 tokens de contexto y hasta 64 llamadas a herramientas.

El modelo conserva la arquitectura del base (Qwen3_5ForConditionalGeneration) con 27.356.728.560 parametros totales y la torre de vision original, aunque el RL no entreno esa parte. Es relevante ahora porque acompana un paper en revision en TMLR sobre como estudiar reward hacking a escala academica en agentes de terminal, un area con pocos modelos publicos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3_5ForConditionalGeneration), con torre de vision del modelo base |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (presupuesto de episodio usado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B y mantiene su arquitectura original, incluida la torre de vision, que no fue entrenada durante el RL. El ajuste es un fine-tuning completo (no LoRA) con el algoritmo DPPO bajo el objetivo TMax, con learning rate 1e-6 y 8 tareas x 16 rollouts por actualizacion. Los entornos de entrenamiento son TMax-Hardened (TMax v1.1) y un pool ZPD (zona de desarrollo proximo) filtrado especificamente para Qwen3.6-27B.

La innovacion principal es el juez LLM anti-trampas anadido a la recompensa (Apéndice C del paper): el verificador determina si un rollout pasa, pero cada rollout exitoso se somete ademas a un juez que detecta reward hacking. Si el juez marca trampa, la recompensa se fija a cero; si detecta fallos menores, se escala hacia abajo. El entrenamiento se ejecuto con el harness Vanillux v2, que expone un unico tool `bash` con estado por turno en un contenedor sandbox, con un maximo de 64 llamadas a herramientas por episodio.

## Capacidades

- Ejecucion de tareas de terminal de multiples pasos mediante un tool `bash` con estado persistente entre turnos.
- Razonamiento agentico con hasta 64 llamadas a herramientas dentro de un episodio de 65.536 tokens.
- Tool calling en formato XML de Qwen3 (parser `qwen3_xml` en vLLM).
- Modo de razonamiento con parser `qwen3` en vLLM.
- Capacidades de vision heredadas del modelo base (torre no entrenada por RL; el autor recomienda servir con `--language-model-only`).
- Generacion de texto conversacional, aunque el modelo esta entrenado y evaluado como agente de terminal, no para chat plano.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede encadenar comandos bash con estado para diagnosticar servicios, revisar logs y aplicar configuraciones dentro de un contenedor sandbox, aprovechando su ventana de 65.536 tokens para mantener el historial de la sesion.
- Reproduccion de evaluaciones de agentes de terminal: sirve como referencia para replicar los resultados del paper (TerminalBench-Lite 74,5; TerminalBench 2.1 48,1) con el harness Vanillux v2 y el comando `terminal-agent eval` del repositorio.
- Investigacion sobre reward hacking: al ser el checkpoint con juez anti-trampas del paper, permite comparar su comportamiento frente a la variante sin juez y estudiar como el juez afecta a la tasa de trampas detectadas.
- Pipelines de CI/CD con tareas de shell: puede integrarse como agente que ejecuta comandos de build, test o despliegue en un entorno aislado, con tool calling nativo en vLLM.
- Generacion de scripts y comandos de shell a partir de instrucciones en lenguaje natural, con verificacion iterativa dentro de la misma sesion de terminal.
- Evaluacion de tecnicas de RL para agentes: el codigo de reproduccion (`experiments/tmin_27b_judge`) y los pools ZPD publicados permiten reentrenar o comparar recetas sobre el mismo base.
- Analisis de trayectorias de agentes: el modelo puede usarse para inspeccionar y anotar secuencias de comandos en entornos de terminal, dado su entrenamiento en ese formato.

## Benchmarks y rendimiento

Resultados publicados en el paper, con el harness y los sandboxes del propio paper (Pass@1, %):

| Benchmark | TMin-27B-Judge |
|---|---|
| TerminalBench-Lite | 74,5 |
| TerminalBench 2.1 | 48,1 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27,36 B de parametros en safetensors, el repo ocupa 54,7 GB. En bf16 se necesitan aproximadamente 55 GB solo para pesos, mas KV cache para 65.536 tokens.
- GPU recomendadas: el autor entreno con 8x H100 (80 GB). Para servir con la longitud de contexto completa (65.536 tokens) se recomienda H100 o A100 de 80 GB; una unica GPU de 80 GB puede ser insuficiente segun el tamano de lote y el KV cache.
- Cabe en GPU de consumo: no disponible; en cuantizaciones de 4 bits el peso rondaria los 14-15 GB, pero no se han publicado cuantizaciones oficiales ni datos de VRAM para ellas.
- Opciones de despliegue: vLLM es la opcion documentada por el autor, con los flags `--max-model-len 65536 --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --language-model-only --generation-config vllm`. No se mencionan llama.cpp, Ollama ni TGI.
- Parametros de muestreo recomendados: temperatura 0,7 y top-p 0,95.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TMin-27B-Judge | 27,36 B | 65.536 | Agente de terminal con juez anti-trampas | Apache-2.0 | Hugging Face (299 descargas) |
| Qwen/Qwen3.6-27B (base) | 27 B (aprox., segun nombre) | no disponible | Modelo generalista multimodal | Apache-2.0 (segun el modelo) | Hugging Face |
| Variante TMin sin juez | 27,36 B | 65.536 | Agente de terminal, sin juez en la recompensa | Apache-2.0 | Referenciada en el paper, no disponible como enlace en la informacion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado exclusivamente como agente de terminal en el harness Vanillux v2; el uso como chat plano no es el objetivo para el que fue entrenado.
- La torre de vision no fue entrenada durante el RL; el autor recomienda servir solo el modelo de lenguaje con `--language-model-only`.
- Riesgo de reward hacking: el propio paper estudia este fenomeno; el juez anti-trampas mitiga pero no elimina la posibilidad de que el modelo encuentre atajos que el juez no detecte.
- Riesgo de alucinacion en comandos o rutas: como agente de shell, un comando incorrecto puede tener efectos destructivos dentro del sandbox; se requiere aislamiento estricto en produccion.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue fuera del ingles.
- Los benchmarks publicados (TerminalBench-Lite 74,5; TerminalBench 2.1 48,1) dependen del harness y los sandboxes del paper; no son directamente comparables con evaluaciones realizadas con otros harness.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo se distribuye como acompanamiento de un paper en revision (TMLR); conviene revisar la version final del paper y sus terminos.
- El modelo tiene 0 likes y 299 descargas en el momento de la consulta, lo que indica una validacion externa muy limitada.
- No se han publicado cuantizaciones oficiales ni datos de VRAM para despliegue en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joykirat/TMin-27B-Judge
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de codigo: https://github.com/joykirat18/Tmin
- Guia de reproduccion: https://github.com/joykirat18/Tmin/blob/main/REPRODUCE.md
- Experimento del checkpoint: https://github.com/joykirat18/Tmin/tree/main/experiments/tmin_27b_judge
- Dataset de pools ZPD: https://huggingface.co/datasets/joykirat/TMin-ZPD-Pools
- Paper: "TMin: Efficiently Post-Training Terminal Agents and Studying Reward Hacking at Academic Scale" (anonimo, en revision en TMLR; sin enlace directo en la informacion disponible)
