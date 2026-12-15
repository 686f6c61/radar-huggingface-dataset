# bankyresearch/dxCode-7B

## Resumen

dxCode 7B es un modelo especializado en reparación automática de fallos en repositorios Python, desarrollado por iChancellor's AI (publicado bajo el identificador `bankyresearch/dxCode-7B` en Hugging Face). Se trata de un fine-tune de Qwen2.5-Coder-7B-Instruct entrenado mediante aprendizaje por refuerzo sobre el benchmark propio `dxcode-mend`, compuesto por 2.449 tareas de reparación de bugs extraídas de 64 proyectos Python con licencias permisivas, cada una verificada con la suite de tests del propio proyecto.

El modelo opera como agente: ejecuta comandos, lee ficheros, edita código y vuelve a lanzar los tests en un bucle de hasta 10 pasos. Con 7.615.616.512 parámetros en precisión completa (bfloat16), se distribuye en safetensors (~15 GB) y en dos cuantizaciones GGUF: Q8_0 (~8 GB) y Q4_K_M (~4,7 GB). Su relevancia radica en que demuestra que un modelo de 7B puede mejorar sustancialmente sobre su base en tareas de repair agent (de 5,6% a ~20,8% en el split de test del benchmark propio), aunque los resultados son todavía modestos y no comparables con SWE-bench u otros leaderboards públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; se recomienda al menos 8.192 tokens por petición en uso agente |
| Tipos de cuantizacion | bfloat16 (full precision), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | en, code |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q8_0 y Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.615.616.512 parámetros. El ajuste se realizó con un adaptador LoRA de rango 16 sobre las proyecciones de atención, posteriormente fusionado en los pesos base para la publicación. El entrenamiento se estructuró en tres fases: primero se recopilaron 2.449 tareas de reparación de bugs de 64 proyectos Python permisivos (con tres proyectos adicionales reservados para evaluación); después una fase de bootstrap en la que un profesor de mayor tamaño (Qwen2.5-Coder-32B-Instruct) intentaba resolver las tareas en un sandbox y solo se conservaban los intentos que pasaban los tests, sobre los que el modelo imitaba; y finalmente una fase de aprendizaje por refuerzo en contenedores aislados de red, con recompensa binaria (1 si la suite de tests pasa con los tests originales restaurados, 0 en caso contrario) más un pequeño coste por paso en episodios exitosos. Las actualizaciones emplean policy gradient con baseline por tarea sobre 4 intentos muestreados. El checkpoint publicado corresponde a la iteración 120 de 200, seleccionada sobre el split de validación. No se usaron salidas de modelos comerciales cerrados ni código privado en ninguna fase.

## Capacidades

- Generación de texto y código en Python orientada a reparación de fallos en repositorios reales.
- Ejecución de agentes multi-paso: el modelo fue entrenado con un formato de una llamada a herramienta por turno, escrita como objeto JSON, con cuatro herramientas: `shell`, `edit` (reemplazo de un fragmento de texto que aparece exactamente una vez), `write_file` y `done`.
- Razonamiento iterativo basado en pruebas: el modelo puede lanzar comandos, leer ficheros, editar código y volver a ejecutar tests hasta un máximo de 10 pasos.
- Soporte de tool calling en el formato específico de entrenamiento (incluido en el repositorio como `agent_prompt.md`).
- Capacidades multilingües limitadas: inglés y código; no se declara soporte de otros idiomas naturales.
- No dispone de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Reparación automática de bugs en repositorios Python con tests: el modelo puede recibir un repositorio con un fallo y una orden de test, y ejecutar el bucle shell-edit-test hasta resolverlo o agotar los 10 pasos. Es el caso de uso principal para el que fue entrenado.
- Integración en pipelines de CI como agente de auto-reparación: ante un fallo de tests en una rama, el modelo propone un parche que se valida con la propia suite antes de abrir un pull request, reduciendo el trabajo manual de triaje.
- Asistencia a desarrolladores en tareas de mantenimiento: el modelo puede localizar el fichero y la línea donde se produce un fallo a partir de la traza de error y proponer una edición concreta, usando las herramientas `shell` y `edit`.
- Migración y refactorización acotada de código Python: aunque no es su objetivo principal, el formato de edición por reemplazo de fragmento único permite aplicar cambios puntuales verificables por tests.
- Evaluación de agentes de código en entornos aislados: el modelo sirve como referencia reproducible para investigar RL sobre tareas de repair, dado que el benchmark y el formato de agente están publicados.
- Generación de parches en sandbox para proyectos con cobertura de tests alta: al requerir que la suite pase para considerar éxito, encaja en repositorios donde los tests son la fuente de verdad.
- No es adecuado como chatbot general ni para tareas fuera de Python o de fallos de un único sitio.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de 120 tareas de `dxcode-mend` (3 proyectos no vistos en entrenamiento), decodificación greedy, máximo 10 pasos de agente, servidos todos con llama.cpp:

| Modelo | Resueltas (de 120) | Tasa de éxito |
|---|---|---|
| dxCode 7B antes del RL final (solo bootstrap) | 24 | 20,0% |
| dxCode 7B, precisión completa (este repositorio) | 25 | 20,8% |
| dxCode 7B, GGUF 8-bit (`dxCode-7B-Q8_0.gguf`) | 24 | 20,0% |
| dxCode 7B, GGUF 4-bit (`dxCode-7B-Q4_K_M.gguf`) | 28 | 23,3% |

Progreso durante el entrenamiento sobre una muestra fija de 90 tareas del mismo split (evaluado en Transformers):

| Etapa | Resueltas (de 90) | Tasa de éxito |
|---|---|---|
| Qwen2.5-Coder-7B-Instruct (base) | 5 | 5,6% |
| + bootstrap, 400 tareas | 10 | 11,1% |
| + RL, 400 tareas | 15 | 16,7% |
| + bootstrap, 2.449 tareas | 20 | 22,2% |
| + RL, 2.449 tareas (checkpoint publicado) | 27* | 30,0%* |

*El checkpoint publicado se eligió como el mejor de 11 checkpoints sobre esta misma muestra, por lo que la cifra es optimista. Evaluado de forma independiente con llama.cpp (tabla anterior), queda en línea con el modelo de bootstrap. El autor advierte que las diferencias entre filas están dentro del ruido de ejecución (unas 2-3 tareas) y que la cuantización a 8 o 4 bits no supone pérdida medible de precisión.

No se han publicado resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K, SWE-bench) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15 GB en bfloat16 (pesos completos), ~8 GB en GGUF Q8_0, ~4,7 GB en GGUF Q4_K_M, más el KV cache correspondiente al contexto configurado (se recomienda al menos 8.192 tokens por petición en uso agente).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para precisión completa; RTX 3090/4080 (16-24 GB) para Q8_0; GPUs de 8 GB o incluso CPU para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 en bfloat16, en RTX 3080/4070 en Q8_0 y en GPUs de 8 GB o CPU en Q4_K_M.
- Opciones de despliegue: Transformers y vLLM para safetensors; llama.cpp, Ollama y LM Studio para los GGUF; el repositorio está marcado como compatible con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en repair | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dxCode 7B | 7,6B | no disponible (≥8.192 recomendado) | 20,8% en dxcode-mend (120 tareas) | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | 32.768 tokens (según model card del base) | 5,6% en la muestra de 90 tareas del benchmark propio | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B-Instruct (profesor) | ~32B | 32.768 tokens (según model card del base) | no disponible en dxcode-mend | Apache-2.0 | Hugging Face |

La comparación con otros agentes de repair públicos (por ejemplo, sistemas evaluados en SWE-bench) no está disponible porque el autor indica explícitamente que sus resultados no son comparables con SWE-bench ni con otros leaderboards.

## Limitaciones y advertencias

- Entrenado y evaluado solo en Python y en fallos sintéticos de un único sitio; no se garantiza su comportamiento en otros lenguajes ni en bugs complejos multi-fichero.
- Resuelve una minoría de tareas (~20% en su propio benchmark); los cambios propuestos requieren revisión humana y deben ejecutarse en sandbox.
- No es un modelo de chat general; su uso fuera del formato de agente con el prompt de sistema y las herramientas de entrenamiento degrada el rendimiento.
- Los comandos shell emitidos por el agente pueden ser destructivos: se recomienda ejecutarlo en contenedores aislados sin red ni credenciales.
- Riesgo de alucinación en la identificación de la causa del fallo y en la generación de ediciones que no compilan o rompen otros tests.
- Las métricas publicadas proceden de un benchmark propio con fallos sintéticos y el checkpoint se seleccionó sobre el split de validación, por lo que las cifras son optimistas y no comparables con SWE-bench.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es derivado de Qwen2.5-Coder-7B-Instruct (Alibaba Cloud) y hereda sus condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- No se declara longitud de contexto oficial en la model card; el autor solo indica que en uso agente se den al menos 8.192 tokens por petición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bankyresearch/dxCode-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/bankyresearch/dxcode-mend
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Prompt de agente incluido en el repositorio: `agent_prompt.md` (en el propio repositorio de Hugging Face)
