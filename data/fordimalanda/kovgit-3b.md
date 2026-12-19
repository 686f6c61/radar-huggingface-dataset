# fordimalanda/kovgit-3b

## Resumen

Kovgit-3b es un modelo de 3.000 millones de parámetros especializado en tareas de Git, obtenido mediante fine-tuning de Qwen2.5-Coder-3B-Instruct. Lo desarrolla Fordi Malanda (usuario fordimalanda en Hugging Face) y está entrenado sobre el dataset propio kovgit-dataset para convertir diffs de código y contexto de repositorio en artefactos Git estandarizados: mensajes de commit convencionales, descripciones de pull request, informes de issue, changelogs, planes de commits atómicos, revisiones pre-commit, fusión de mensajes y recomendaciones de versionado SemVer.

El modelo se distingue por una interfaz de prompting muy estructurada con etiquetas `[TASK: ...]` y `[LANG: ...]`, y por soportar instrucciones en inglés, francés, español y portugués. Su interés actual reside en que automatiza tareas repetitivas del flujo de trabajo con Git mediante un modelo pequeño que puede ejecutarse en hardware modesto, integrándose en CLIs, hooks y pipelines de CI.

Al estar basado en Qwen2.5-Coder-3B-Instruct, hereda la arquitectura Transformer decoder-only de Qwen2.5 y un contexto de 32.768 tokens (dato de la familia base, no confirmado en la model card de Kovgit-3b). La model card indica que el modelo hereda las restricciones comerciales de la Qwen Research License, lo que entra en tensión con la licencia Apache 2.0 declarada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; la familia Qwen2.5-Coder-3B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (formato base safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | EN, FR, ES, PT (según la model card) |
| Licencia | Apache 2.0 declarada en metadatos; la model card advierte de restricciones comerciales heredadas de la Qwen Research License |
| Formato de pesos | Safetensors (formato estándar de Hugging Face; no se especifica en la model card) |

## Arquitectura y entrenamiento

Kovgit-3b es un fine-tuning de Qwen2.5-Coder-3B-Instruct, un Transformer decoder-only denso de 3B parámetros. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset kovgit-dataset ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que el ajuste se realizó para ejecutar ocho tareas concretas mediante un formato ChatML estricto.

Las ocho tareas son: COMMIT (mensajes de commit convencionales), SPLIT (planificación de commits atómicos), PR (descripciones de pull request en Markdown), ISSUE (informes de issue en Markdown), RELEASE (generación de changelog), CHECK (comprobaciones de sanidad pre-commit), SQUASH (fusión de mensajes de commit) y BUMP (recomendaciones de versión SemVer). El modelo espera un prompt con las etiquetas `[TASK: ...]`, `[LANG: ...]`, una línea `Repo:` y un bloque `Diff:` con el diff en formato Git estándar.

## Capacidades

- Generación de mensajes de commit en formato Conventional Commits a partir de un diff.
- Planificación de commits atómicos (SPLIT) para dividir cambios grandes en unidades coherentes.
- Redacción de descripciones de pull request en Markdown.
- Generación de informes de issue en Markdown.
- Creación de changelogs a partir del historial de cambios (RELEASE).
- Comprobaciones de sanidad pre-commit (CHECK) sobre el diff.
- Fusión de mensajes de commit (SQUASH).
- Recomendación de incremento de versión SemVer (BUMP).
- Instrucciones multilingües en inglés, francés, español y portugués mediante la etiqueta `[LANG: XX]`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de mensajes de commit en hooks pre-commit: el modelo recibe el diff en staging y devuelve un mensaje Conventional Commits; al ser un modelo de 3B puede ejecutarse localmente en la máquina del desarrollador sin enviar código a servicios externos.
- Generación automática de descripciones de pull request en plataformas como GitHub o GitLab: integrado en un bot que lee el diff de la rama y produce el cuerpo Markdown de la PR con la tarea PR.
- Planificación de commits atómicos en revisiones de código: la tarea SPLIT permite proponer una secuencia de commits lógicos a partir de un diff grande, útil en equipos que exigen historial limpio.
- Generación de changelogs en pipelines de release: la tarea RELEASE convierte el rango de commits entre dos tags en notas de versión en Markdown, y BUMP sugiere el siguiente número SemVer.
- Redacción de issues a partir de logs o diffs: la tarea ISSUE permite convertir una descripción técnica de un fallo en un informe estructurado en Markdown.
- Comprobaciones pre-commit en CI: la tarea CHECK puede señalar problemas en el diff antes de aceptar un push, funcionando como un primer filtro automático.
- Soporte multilingüe en equipos internacionales: con `[LANG: ES]` o `[LANG: FR]` el modelo genera artefactos Git en el idioma del equipo, útil en repositorios con contribuyentes de varios países.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6-7 GB en FP16/BF16 para un modelo de 3B; aproximadamente 2-3 GB en cuantización de 4 bits (estimación basada en el tamaño del modelo, no publicada por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100, H100 o L4 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en FP16 y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: al ser un modelo basado en Qwen2.5 con pesos safetensors, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama (tras conversión); el autor no documenta un despliegue específico.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kovgit-3b | 3B | No disponible (32.768 en la base) | Tareas Git (8 tareas) | Apache 2.0 declarada; restricciones heredadas de Qwen Research License | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 | Código general e instrucciones | Qwen Research License | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 | Código general e instrucciones | Qwen Research License | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 | Código general e instrucciones | Qwen Research License | Hugging Face |

La comparativa se limita a la familia base porque no se dispone de información sobre otros modelos especializados en tareas Git de tamaño comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un fine-tuning de Qwen2.5-Coder-3B-Instruct, puede heredar los sesgos del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones; en tareas de generación de changelogs o issues puede inventar referencias a cambios no presentes en el diff.
- Limitaciones de contexto o idioma: la model card solo declara soporte para EN, FR, ES y PT; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: existe una contradicción entre la licencia Apache 2.0 de los metadatos y la advertencia de la model card sobre restricciones comerciales heredadas de la Qwen Research License; conviene verificar la licencia aplicable antes de un uso comercial.
- El modelo requiere un formato de prompt estricto (`[TASK: ...]`, `[LANG: ...]`, `Repo:`, `Diff:`); fuera de ese formato el comportamiento no está garantizado.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran invocación de funciones.
- El número de descargas es 0 y el modelo se creó en diciembre de 2026, por lo que carece de validación comunitaria.
- No se han publicado benchmarks ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/fordimalanda/kovgit-3b
- Dataset: https://huggingface.co/datasets/fordimalanda/kovgit-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Perfil del autor: https://github.com/fordimalanda
