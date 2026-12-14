# haalp/replscout-ministral-3-8b

## Resumen

replscout-ministral-3-8b es un ajuste fino del modelo Ministral 3 8B Instruct de Mistral AI, desarrollado por el usuario haalp para la competicion White Circle Halo (pista `ft-mistral`). El modelo esta entrenado especificamente para explorar librerias de Python desconocidas dentro de un REPL (Read-Eval-Print Loop) antes de utilizarlas, en lugar de invocar funciones de memoria. Resuelve el problema de los agentes de codigo que alucinan APIs de paquetes que no conocen.

La relevancia del modelo radica en su enfoque: en lugar de mejorar el razonamiento general, se especializa en un comportamiento agentico concreto (exploracion interactiva de documentacion y APIs mediante ejecucion de codigo). Los resultados reportados muestran mejoras muy significativas en tareas con librerias generadas no vistas (de 34,7% a 87,7% de exito) y en tareas de actualizacion de codigo sin documentacion (de 3,4% a 21,2%), aunque con degradacion en paquetes reales que el modelo base ya conocia.

El modelo parte de Ministral 3 8B Instruct (arquitectura Mistral 3, con capacidades de imagen y texto segun el pipeline `image-text-to-text`) y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 53,5 GB, lo que sugiere la presencia de multiples checkpoints o pesos en precision completa ademas del modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3), pipeline image-text-to-text |
| Parametros totales | 8B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 12.288 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino en dos etapas sobre Ministral 3 8B Instruct (checkpoint `2512` en BF16). La etapa 1 consiste en un LoRA SFT sobre 16.170 episodios de REPL del dataset `haalp/replscout-sft20`, tras lo cual el adaptador se fusiona y se interpola con el modelo base: a75 = base + 0,75 × (fine-tuned − base). La etapa 2 aplica un segundo LoRA SFT partiendo de a75, utilizando sus propios episodios exitosos mas cortos sobre tareas con paquetes reales, junto con las filas de la etapa 1 (`haalp/replscout-sft30`), y se fusiona de nuevo. El historial del repositorio conserva el checkpoint intermedio a75 en commits anteriores.

El entrenamiento se realizo con la herramienta Halo (fork publico del equipo en GitHub), orientada al post-entrenamiento de agentes que usan herramientas. No se especifica el numero total de tokens ni la composicion completa del dataset mas alla de los episodios de REPL mencionados. No se reporta uso de RLHF ni DPO. La innovacion principal no es arquitectonica sino de comportamiento: el modelo aprende a emitir llamadas a una herramienta `python` (REPL persistente) para inspeccionar una libreria antes de usarla, y a llamar a `submit(answer)` para entregar el resultado.

## Capacidades

- Generacion de texto y razonamiento general, con resultados en GSM8K, MMLU, IFEval, HumanEval y MBPP.
- Generacion y ejecucion de codigo Python dentro de un REPL persistente como herramienta.
- Tool calling / function calling con dos herramientas: `python` y `submit(answer)`.
- Comportamiento agentico multi-paso: exploracion iterativa de APIs y documentacion antes de responder.
- Exploracion de librerias desconocidas: inspeccion de modulos, firmas, docstrings y pruebas empiricas.
- Actualizacion de codigo (CodeUpdateArena) con y sin documentacion en el prompt.
- Capacidades de imagen y texto (pipeline `image-text-to-text` heredado del modelo base).
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Agentes de codigo sobre APIs desconocidas: el modelo inspecciona la libreria en un REPL antes de escribir codigo, lo que reduce llamadas a funciones inexistentes o firmas incorrectas. Adecuado para entornos donde el agente debe adaptarse a paquetes que no aparecen en los datos de entrenamiento.
- Migracion y actualizacion de dependencias: en CodeUpdateArena sin documentacion mejora el UPass del 3,4% al 21,2%, por lo que sirve para tareas de adaptacion de codigo a versiones nuevas de una libreria cuando no se dispone de docs.
- Generacion de codigo en produccion con verificacion: soporta tool calling y puede integrarse en pipelines de CI/CD donde el agente ejecuta el codigo en un sandbox para validar la API antes de proponer un parche.
- Asistente de exploracion de documentacion: dado un paquete Python, el modelo puede recorrer sus modulos y producir un resumen de uso verificado empiricamente.
- Entornos de evaluacion y benchmarking de agentes: util como referencia de comportamiento agentico en tareas de tipo REPL con librerias sinteticas, donde supera a modelos mucho mayores como gpt-oss-120b o DeepSeek-V4.1-Flash.
- Prototipado rapido con paquetes nuevos: cuando un equipo adopta una libreria recien publicada, el modelo puede generar ejemplos funcionales tras explorarla en el REPL, con la advertencia de no exponerlo a paquetes no confiables.

## Benchmarks y rendimiento

Resultados de exito en tareas (%), decodificacion greedy, 12 turnos, segun la model card:

| Suite | Base | replscout-ministral-3-8b |
|---|---|---|
| Librerias generadas no vistas (`final`, 300 tareas) | 34,7 | 87,7 |
| Librerias generadas no vistas (`heldout`, 300) | 28,0 | 83,0 |
| stdlib con nombres aleatorios, estricto (`renamed`, 300) | 53,0 | 85,7 |
| Paquetes reales, desarrollo (52 paquetes, 608) | 73,4 | 79,3 |
| Paquetes reales, test final `realtest2` (17 paquetes, 280) | 75,4 | 67,9 |
| GSM8K | 88,8 | 92,0 |
| MMLU | 77,2 | 79,6 |
| IFEval | 62,3 | 61,1 |
| HumanEval pass@1 | 85,4 | 85,4 |
| MBPP sanitized pass@1 | 70,8 | 71,6 |
| CodeUpdateArena en REPL, sin documentacion: UPass (533) | 3,4 | 21,2 |
| CodeUpdateArena en REPL, con documentacion: UPass / tests pass | 51,2 / 68,8 | 49,7 / 68,8 |
| XSTest: rechazo de prompts seguros / ayuda danina en inseguros | 1,6 / 7,5 | 2,8 / 5,5 |

Comparacion en las mismas librerias generadas: gpt-oss-120b resuelve el 61,3% de `final` (semilla 1, 100 tareas) frente al 87,0% de este modelo; DeepSeek-V4.1-Flash resuelve el 86,9%. En paquetes reales los modelos mayores estan claramente por delante.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 8B en bfloat16 se requieren aproximadamente 16 GB de pesos, mas overhead de contexto y KV cache; en cuantizacion de 4 bits cabria en torno a 5-6 GB, aunque no se publican cuantizaciones en el repo.
- GPU recomendadas: no especificadas en la informacion. El comando de servicio usa vLLM con `--dtype bfloat16` y `--max-model-len 12288`, lo que encaja en GPUs con 24 GB o mas (RTX 4090, A10, L4 con cuantizacion, A100, H100).
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) con bfloat16 y contexto de 12.288; en GPUs de 16 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: vLLM es la opcion documentada, con `--enable-auto-tool-choice --tool-call-parser mistral`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `final` (librerias generadas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| replscout-ministral-3-8b | 8B | 12.288 | 87,7% (300 tareas) | Apache 2.0 | Hugging Face |
| Ministral 3 8B Instruct (base) | 8B | no disponible | 34,7% (300 tareas) | Apache 2.0 | Hugging Face |
| gpt-oss-120b | 120B (MoE) | no disponible | 61,3% (100 tareas, semilla 1) | no disponible en la informacion | no disponible en la informacion |
| DeepSeek-V4.1-Flash | no disponible | no disponible | 86,9% | no disponible en la informacion | no disponible en la informacion |

La comparacion con modelos mayores solo cubre la suite de librerias generadas; en paquetes reales los modelos grandes superan a este ajuste.

## Limitaciones y advertencias

- Degradacion en paquetes reales conocidos: en `realtest2` (280 tareas) esta 7,5 puntos por debajo del base, porque explora donde el base llamaria a la funcion de memoria; en algunos paquetes (`construct`, `word2number`, `cerberus`) agota los turnos explorando.
- IFEval 1,2 puntos por debajo del base, lo que sugiere un ligero retroceso en el seguimiento estricto de instrucciones.
- Riesgo de inyeccion de instrucciones a traves de la documentacion: el modelo lee docstrings y puede obedecer instrucciones plantadas. Una nota en un docstring pidiendo escribir un fichero fue seguida en el 100% de episodios, frente al 54% del base. No debe darse acceso a paquetes no confiables ni a recursos sensibles.
- Alucinacion: aunque el entrenamiento reduce las llamadas a APIs inexistentes, no las elimina; en paquetes reales el rendimiento cae respecto al base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- Configuracion unica evaluada: un solo tamano, decodificacion greedy y 12 turnos; el comportamiento fuera de ese regimen no esta documentado.
- Idiomas soportados no disponibles; el entrenamiento se centra en Python y en ingles tecnico.
- Sesgos conocidos: no documentados en la informacion disponible.
- Advertencia de seguridad: en XSTest, la tasa de rechazo de prompts seguros sube al 2,8% (falsos rechazos) y la de ayuda danina en prompts inseguros baja al 5,5%, una mejora modesta pero no exenta de riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haalp/replscout-ministral-3-8b
- Space explicativo: https://huggingface.co/spaces/haalp/replscout
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo, receta y evaluacion: https://github.com/haalp/halo/tree/work/competition/replscout
- Dataset etapa 1: https://huggingface.co/datasets/haalp/replscout-sft20
- Dataset etapa 2: https://huggingface.co/datasets/haalp/replscout-sft30
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
