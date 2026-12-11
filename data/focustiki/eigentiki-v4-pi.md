# focustiki/eigentiki-v4-pi

## Resumen

focustiki/eigentiki-v4-pi es un adaptador LoRA (PEFT) sobre el modelo base unsloth/gemma-2-9b-it, especializado en tareas de agente de codigo (coding agent) mediante aprendizaje por refuerzo. Lo desarrolla el usuario focustiki y su proposito es resolver tareas de ingenieria de software dentro de un entorno tipo SWE-bench, emitiendo llamadas a herramientas en formato JSON valido y razonando en multiples turnos. Se trata de un experimento de investigacion mas que de un modelo de produccion: acumula 45 descargas y ningun like en Hugging Face.

El entrenamiento emplea Group Relative Policy Optimization en su variante asincrona (AsyncGRPO) con dos GPU, ejecutando rollouts multi-turno en vLLM con LoRA multiples y aplicando una penalizacion KL exacta (beta=0.03) anclada al checkpoint v3. La innovacion principal es el uso de un arnes de evaluacion estricto con carpeta `tests/` de solo lectura y un filtro de seguridad (safeagents) que bloquea la edicion de tests y el acceso a internet, asignando recompensa 0.0 a esos intentos.

El modelo reporta un 12,5% de resolucion en SWE-bench Verified (2 de 16 instancias) y un 64,63% en HumanEval (106 de 164), cifras que lo sitúan por debajo de los modelos generalistas de su tamano en generacion de codigo pero con capacidad demostrada de ejecucion de herramientas en entornos controlados. Es relevante como referencia metodologica de RL multi-turno aplicado a agentes de codigo sobre un modelo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA (PEFT) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 1,3 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 9B soporta hasta 8192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre unsloth/gemma-2-9b-it, un transformer decoder-only de 9B parametros de la familia Gemma 2. El entrenamiento se realizo con AsyncGRPO: dos GPU en paralelo, donde GPU 0 ejecuta vLLM con PunicaWrapperGPU y LoRA multiples en CUDA graphs para generar 8 rollouts multi-turno por tarea en espacios de trabajo aislados, y GPU 1 calcula actualizaciones GRPO con clipping y mascara de tokens sobre los turnos de asistente con etiquetas think y tool_call, aplicando una penalizacion KL exacta (beta=0.03) contra el checkpoint eigentiki-v3. Los pesos LoRA se intercambian en caliente en el vLLM de GPU 0.

El filtrado de tareas selecciona candidatas con dispersion de recompensa grupal entre 1/8 y 7/8 para garantizar senal de gradiente clara. El arnes de evaluacion es de solo lectura en la carpeta `tests/` y el filtro safeagents bloquea cualquier intento de editar tests o acceder a internet, otorgando recompensa 0.0. El autor menciona tambien fusion de vectores de tarea QR SVD. Las referencias metodologicas son DeepSeekMath GRPO (arXiv:2402.03300), SWE Gym (arXiv:2412.21139), SkyRL (arXiv:2504.21798) y BlenderProc2 (arXiv:2306.13649).

## Capacidades

- Generacion de codigo en Python y resolucion de tareas de ingenieria de software dentro de entornos con tests.
- Razonamiento multi-turno con turnos intermedios de pensamiento (etiquetas think) y emision de llamadas a herramientas en JSON valido (100,0% de JSON de herramienta valido segun la model card).
- Tool calling / function calling en formato estructurado, integrable en arneses de agentes.
- Uso de herramientas de edicion de ficheros y ejecucion de comandos en espacios de trabajo aislados.
- Capacidades de agente multi-paso orientadas a SWE-bench Verified.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base Gemma 2, pero no verificadas para este adaptador).
- Capacidad especifica de Blender/bpy mencionada en los tags, aunque el checkpoint v4-pi se orienta a SWE; el autor publica variantes separadas para Blender (v4-blender, v5-blender).

## Casos de uso

- Evaluacion de agentes de codigo en SWE-bench Verified: el modelo esta entrenado y evaluado especificamente para resolver instancias de este benchmark en contenedores oficiales, por lo que sirve como referencia para reproducir experimentos de RL multi-turno.
- Investigacion en RL para agentes: util para estudiar el efecto de AsyncGRPO, filtrado por dispersion de recompensa y penalizacion KL en tareas de codigo con herramientas, dado que el autor documenta la progresion entre checkpoints (v1 a v5).
- Automatizacion de tareas de mantenimiento de repositorios: puede emitir llamadas a herramientas para inspeccionar ficheros y proponer parches en entornos con tests de solo lectura, con la salvaguarda de que no modifica los tests.
- Generacion de codigo asistida en pipelines controlados: su tasa de JSON valido en tool calls (100%) permite integrarlo en orquestadores que validan esquemas estrictos antes de ejecutar acciones.
- Prototipado de arneses de seguridad para agentes: el uso de safeagents como filtro previo a la ejecucion de cada llamada es un caso practico para probar politicas de bloqueo de red y de escritura en directorios sensibles.
- Base para fine-tuning posterior: al ser un adaptador PEFT sobre Gemma 2 9B, puede combinarse o sustituirse por otros adaptadores en experimentos de fusion SVD de vectores de tarea, como hace el propio autor.

## Benchmarks y rendimiento

| Modelo / checkpoint | Suite estricta 25 repos | BlenderBench 30 | SWE-bench Verified | HumanEval (164) |
|---|---|---|---|---|
| eigentiki (Stage 1 SFT) | 0/25 (0,0%) | N/A | no disponible | 107/164 (65,24%) |
| eigentiki-v3 (R1 Strict Baseline) | 2/25 (8,0%) | no disponible | 1/16 (6,2%) | 112/164 (68,29%) |
| eigentiki-v4-pi (Stage 4 SWE Specialist) | 3/25 (12,0%, 9/10 dev) | no disponible | 2/16 (12,5%) | 106/164 (64,63%) |
| eigentiki-v4-blender (Stage 4 Cold-Start RL) | 3/25 (12,0%) | 13/30 (43,3%) | no disponible | 108/164 (65,85%) |
| Stage 5 Round 1 (3D + SVD) | 4/25 (16,0%) | 20/30 (66,7%) | no disponible | 107/164 (65,24%) |
| eigentiki-v5-blender (stage55_5family_grpo) | 4/25 (16,0%) | 30/30 (100,0%) | 0/16 (0,0%) | 107/164 (65,24%) |

Los datos provienen exclusivamente de la model card del autor. La evaluacion en SWE-bench Verified usa 16 instancias verificadas con RepoMap BM25 sin fuga de informacion. No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 9B en FP16 requiere aproximadamente 18 GB de VRAM; en cuantizacion de 4 bits, alrededor de 5-6 GB, aunque el autor no publica cuantizaciones de este adaptador.
- GPU recomendadas: el entrenamiento se realizo en GPU Hopper/Ampere (A100/H100) con dos unidades; para inferencia del modelo base son suficientes GPU con 16-24 GB.
- Cabe en GPU de consumo: previsiblemente si en cuantizacion de 4-8 bits (RTX 3090, RTX 4090, RTX 4080), aunque no hay confirmacion oficial para este adaptador.
- Opciones de despliegue: vLLM (usado por el autor con LoRA multiples y PunicaWrapperGPU), PEFT con transformers para cargar el adaptador, y previsiblemente llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| focustiki/eigentiki-v4-pi | 9B (LoRA sobre Gemma 2) | no disponible | 2/16 (12,5%) | 106/164 (64,63%) | gemma | Hugging Face, 45 descargas |
| eigentiki-v3 (mismo autor) | 9B (LoRA sobre Gemma 2) | no disponible | 1/16 (6,2%) | 112/164 (68,29%) | gemma | Hugging Face |
| eigentiki-v5-blender (mismo autor) | 9B (LoRA sobre Gemma 2) | no disponible | 0/16 (0,0%) | 107/164 (65,24%) | gemma | Hugging Face |
| Gemma 2 9B IT (modelo base) | 9B | 8192 tokens | no disponible | no disponible | gemma | Google / Hugging Face |

La comparacion con modelos de la misma categoria fuera de la familia eigentiki no esta disponible en la informacion proporcionada. Las cifras de SWE-bench Verified de solo 2/16 instancias indican que el modelo esta muy por debajo de agentes de codigo especializados de mayor tamano, por lo que la comparativa mas informativa es la progresion interna entre checkpoints del autor.

## Limitaciones y advertencias

- Rendimiento bajo en SWE-bench Verified (12,5% en 16 instancias), insuficiente para uso en produccion sobre repositorios reales sin supervision humana.
- El entrenamiento y la evaluacion se limitan a un conjunto reducido de instancias (16 verificadas, 25 repos estrictos), lo que hace fragiles las conclusiones sobre capacidad general.
- Riesgo de alucinacion en la generacion de parches y en la interpretacion de errores de tests, inherente a modelos de 9B entrenados con RL sobre tareas acotadas.
- El filtro safeagents bloquea la edicion de tests y el acceso a internet durante el entrenamiento; el comportamiento fuera de ese arnes no esta garantizado y puede diferir.
- Licencia Gemma: el uso comercial esta sujeto a los Terminos de Uso de Gemma de Google, que imponen restricciones y obligaciones de atribucion; revisar antes de cualquier despliegue.
- Idiomas soportados no documentados para este adaptador; el modelo base es multilingue, pero el ajuste se ha realizado sobre tareas de codigo en ingles.
- Es un adaptador PEFT, no un modelo completo: requiere cargar el modelo base unsloth/gemma-2-9b-it y aplicar el adaptador; no es directamente desplegable como checkpoint autonomo sin fusion.
- Sin pipeline declarado en Hugging Face y con 0 likes y 45 descargas, la validacion por parte de la comunidad es practicamente nula.
- Contexto maximo no documentado para el adaptador; asumir el limite del modelo base (8192 tokens) salvo verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v4-pi
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it
- Demo interactiva (ZeroGPU, Blender 4.2 + Python SWE Studio): https://huggingface.co/spaces/focustiki/eigentiki-v5-studio
- Dashboard de entrenamiento en vivo: https://tolani007--eigentiki-v4-live-stream-dashboard.us-east.modal.run
- DeepSeekMath GRPO (arXiv:2402.03300): https://arxiv.org/abs/2402.03300
- SWE Gym (arXiv:2412.21139): https://arxiv.org/abs/2412.21139
- SkyRL Agent Multi Turn RL (arXiv:2504.21798): https://arxiv.org/abs/2504.21798
- BlenderProc2 (arXiv:2306.13649): https://arxiv.org/abs/2306.13649
