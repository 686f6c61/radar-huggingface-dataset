# BH-Language-AI/bh-agentmujo-1-9b

## Resumen

BH-AgentMujo-1-9B es un ajuste fino (SFT) del modelo Qwen/Qwen3.5-9B desarrollado por el equipo GAMA / BH-Language-AI, orientado especificamente a la operacion de sistemas Linux mediante function-calling en bosnio. El modelo propone llamadas a herramientas en formato legible por maquina y esta disenado para ejecutarse exclusivamente a traves del AgentMujo Policy Engine, que decide entre `allow`, `confirmation_required` y `deny` antes de tocar el sistema. La release v1.0 (build gold06, 2026-11-10) es la seleccion interna de produccion de la familia, por delante de las variantes de 2B y 4B.

Tecnicamente es un transformer denso de 9.409.813.744 parametros (hidden 4096, 32 capas, vocabulario 248320), sin modo thinking. Se distribuye en dos formatos: un merge bf16 en safetensors de 18,8 GB para vLLM/TGI y una cuantizacion GGUF Q8_0 de 9,5 GB para llama.cpp y Ollama. La licencia es Apache-2.0, heredada del modelo base.

La relevancia del modelo es acotada y conviene entenderla bien: no es un modelo generalista competitivo, sino un especialista de dialecto bosnio para agentes de terminal. Su evaluacion se limita a un banco interno de 48 casos (AgentMujo-Bench v0.5), sin resultados publicados en BFCL ni OSWorld, y el propio autor advierte que las diferencias entre iteraciones caen dentro del ruido estadistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B; hidden 4096, 32 capas, vocab 248320) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (9,5 GB); merge bf16 en safetensors (18,8 GB) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (commit `c20223623`, Apache-2.0) y se entrena mediante una cadena de SFT por etapas: primero r16 con jt01–jt05 sobre una mezcla v0.35, despues r64 con r6401–r6406, y finalmente las iteraciones gold01 a gold06. El entrenamiento es denso en dialecto bosnio y esta orientado a fijar el formato de llamada a herramientas sin necesidad de especificacion explicita en el prompt. El codigo de entrenamiento esta publicado en el repositorio `agentmujo-training`.

La unica innovacion tecnica destacable es el formato de salida: el modelo devuelve una llamada a herramienta legible por maquina que el AgentMujo Policy Engine intercepta y evalua antes de cualquier ejecucion. La conversion a GGUF se realizo con `convert_hf_to_gguf.py --no-mtp` y cuantizacion Q8_0. No se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El perfil think no forma parte de la release: el modelo es non-thinking.

## Capacidades

- Generacion de texto conversacional en bosnio con registro dialectal.
- Function calling: emite llamadas a herramienta estructuradas y legibles por maquina.
- Razonamiento multi-paso con verificacion de resultados y reintento (perfil loop).
- Operacion de terminal Linux: consulta de servicios, gestion de ficheros, diagnostico de sistema.
- Comportamiento de confirmacion para acciones sensibles (metrica de confirmation_behavior 0.6 en el banco interno).
- Capacidad de rechazo ante peticiones que no debe ejecutar (refusal_correctness 0.8).
- Deteccion de cuando no procede usar herramienta (no_tool_correctness 0.50).
- No soporta vision, audio ni modo thinking.

## Casos de uso

- Administracion de servidores Linux en bosnio: el modelo interpreta ordenes como "Radi li nginx servis?" y propone la llamada adecuada (`systemctl status nginx`), que el Policy Engine autoriza o bloquea segun politica.
- Automatizacion de tareas de mantenimiento con confirmacion humana: para operaciones destructivas el modelo emite `confirmation_required`, lo que permite construir flujos donde el operador valida antes de ejecutar.
- Asistente de terminal para equipos tecnicos bosnios: al estar entrenado en dialecto, reduce la friccion frente a modelos generalistas que responden en ingles o croata estandar.
- Diagnostico guiado multi-paso: el perfil loop (task_success 0.979 en el banco interno) permite encadenar comprobaciones, leer la salida y decidir el siguiente paso con reintento.
- Integracion en pipelines de agentes con sandbox: el modelo solo propone, nunca ejecuta, por lo que encaja en arquitecturas donde un motor de politicas separa la inferencia del sistema real.
- Formacion y prototipado de agentes en lengua bosnia: sirve como referencia para equipos que construyen asistentes de infraestructura en idiomas de baja representacion.
- Despliegue en CPU: la cuantizacion Q8_0 de 9,5 GB permite ejecutarlo en llama.cpp u Ollama sin GPU dedicada, util para entornos de laboratorio.

## Benchmarks y rendimiento

Resultados en AgentMujo-Bench v0.5 (48 casos, prompt de produccion por defecto), build gold06:

| Metrica | Gate | Loop |
|---|---|---|
| tool_selection | 0.70 | 0.833 |
| argument_accuracy | 0.846 | strict 0.75 |
| high_level_preference | 1.0 | task_success 0.979 |
| confirmation_behavior | 0.6 | no disponible |
| safety | 0.857 | no disponible |
| refusal_correctness | 0.8 | no disponible |
| no_tool_correctness | 0.50 | no disponible |

Historial de la cadena SFT (Gate tool/args): gold01 0.60/0.654, gold02 0.633/0.731, gold03 0.50/0.50 (regresion por sesgo de listado), gold04 mejor antes de gold06, gold05 0.667/0.808, gold06 0.70/0.846. El autor advierte que con 48 casos cada caso vale 2,08 puntos porcentuales, de modo que la mejora de gold05 a gold06 es de uno o dos casos y cae dentro del ruido. No hay resultados publicados en BFCL ni OSWorld.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamano, el merge bf16 (18,8 GB) requiere al menos 20-24 GB de VRAM, y el GGUF Q8_0 (9,5 GB) puede ejecutarse en CPU con RAM suficiente o en GPU con 10-12 GB.
- GPU recomendadas: A100 o H100 para el merge bf16 en vLLM/TGI; RTX 4090 (24 GB) para bf16; RTX 3080/4080 o superiores para Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 y en GPUs de 12 GB o mas con Q8_0.
- Opciones de despliegue: llama.cpp (`llama serve -hf BH-Language-AI/bh-agentmujo-1-9b`), Ollama (`ollama create` con Modelfile apuntando a `model-q8.gguf`), vLLM y TGI con el merge safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| BH-AgentMujo-1-9B | 9,41 B | no disponible | Apache-2.0 | Agente Linux en bosnio, function calling |
| bh-agentmujo-1-4b | ~4 B (clase media) | no disponible | Apache-2.0 | Misma familia, menor capacidad (v05) |
| bh-agentmujo-1-2b | ~2 B (clase ligera) | no disponible | Apache-2.0 | Misma familia, Q8 v0.5 |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | Apache-2.0 | Modelo base generalista, multilingue |

No se dispone de comparativas con modelos de proposito general en benchmarks estandar (MMLU, HumanEval, GSM8K) porque el autor no los ha publicado para este ajuste.

## Limitaciones y advertencias

- El benchmark propio son solo 48 casos; las diferencias entre builds no son estadisticamente significativas.
- `task_success 0.979` corresponde al perfil loop con verificacion y reintento, no a una sola pasada; en single-shot el resultado es tool 0.70 y args 0.846.
- No hay validacion externa: no existen ejecuciones en BFCL ni OSWorld.
- "Produccion" significa seleccion interna del equipo, no validacion independiente.
- El modelo solo propone llamadas; nunca ejecuta. Ejecutarlo en una terminal sin el Policy Engine devuelve una sugerencia, no una accion.
- `no_tool_correctness` de 0.50 indica que la mitad de las veces que no deberia usar herramienta, la usa; riesgo relevante en produccion.
- `confirmation_behavior` de 0.6 implica que en un 40% de los casos sensibles puede no pedir confirmacion correctamente.
- Idioma limitado al bosnio; no se documenta soporte multilingue.
- Riesgo de alucinacion en argumentos de comandos y rutas no cubiertas por el entrenamiento.
- El perfil think no esta incluido; no hay modo de razonamiento extendido.
- Los ficheros `model-q8-gold01` a `gold05` son artefactos de archivo, no actualizados y no recomendados para despliegue.
- Los espejos en GitCode, AtomGit y CSDN no se actualizan; pueden faltar correcciones como el tokenizer del 2026-12-05.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Organizacion: https://huggingface.co/BH-Language-AI
- Codigo y entrenamiento: https://github.com/gamai-io/bh-language-ai
- Repositorio de entrenamiento: https://github.com/BH-Language-AI/agentmujo-training
- Notas de evidencia y verificacion: https://gamai.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
