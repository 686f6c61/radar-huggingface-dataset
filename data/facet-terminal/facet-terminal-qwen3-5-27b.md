# FACET-Terminal/FACET-Terminal-Qwen3.5-27B

## Resumen

FACET-Terminal-Qwen3.5-27B es un ajuste fino supervisado del modelo Qwen/Qwen3.5-27B, desarrollado por FACET-Terminal, orientado a razonamiento como agente de terminal y a la resolución de tareas ejecutables en línea de comandos. El modelo parte de la arquitectura y los pesos de Qwen3.5-27B y se especializa mediante entrenamiento con trayectorias verificadas de agentes que operan sobre entornos reales, inspeccionando el sistema, ejecutando comandos, corrigiendo errores de forma iterativa y completando tareas cuyo resultado se puede validar por ejecución.

El marco FACET (Fine-grained Agentic Construction of Executable Tasks) genera tareas de terminal preservando la intención de la fuente y manteniendo un estado ejecutable compartido. El pipeline parte de 71.341 skills de origen, construye 7.852 semillas de escenario-skill y produce 6.078 tareas que superan la validación de ejecución; de las rollouts exitosas se seleccionan 1.2K trayectorias completas para el ajuste fino supervisado. El resultado es un modelo que hereda las capacidades multimodales y de razonamiento del base (pipeline image-text-to-text) y las orienta hacia flujos de trabajo agénticos de terminal.

Es relevante porque demuestra que un ajuste fino de 1.2K trayectorias verificadas sobre un modelo de 27B puede mejorar de forma medible el rendimiento en Terminal-Bench 2.1 (47,57 frente a 40,82 del base, +6,75 puntos) y situarse a solo 1,49 puntos de Qwen3.5-397B-A17B, un modelo mucho mayor. Se distribuye con licencia Apache 2.0, lo que facilita su uso comercial e integración en pipelines de agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; detalles internos no disponibles |
| Parámetros totales | 27B (según nombre del modelo y modelo base); el campo safetensors del repo indica 3.054.832, dato inconsistente con el tamaño del repo (54,7 GB) y probablemente erróneo |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-27B; consultar su model card) |
| Tipos de cuantización | no disponible (al ser un fine-tune de pesos safetensors, admite las cuantizaciones habituales del ecosistema, pero no se documentan en la ficha) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune supervisado (SFT) de Qwen3.5-27B, por lo que conserva la arquitectura del base: un transformer multimodal con pipeline image-text-to-text, capaz de procesar entradas de imagen y texto. No se documentan en la información disponible cambios estructurales, mecanismos de atención alternativos ni innovaciones de decodificación específicas introducidas por el ajuste; el trabajo se centra en el corpus de entrenamiento y en el procedimiento de síntesis de tareas.

El entrenamiento utiliza 1.2K trayectorias completas y exitosas generadas por el framework FACET sobre tareas de terminal validadas por ejecución. Cada trayectoria incluye razonamiento, uso de herramientas de línea de comandos, inspección del entorno, corrección iterativa y finalización de la tarea. El pipeline de FACET construye primero el entorno y lo valida, y después genera la instrucción, la solución de referencia y el verificador contra ese mismo estado inicial; cuando una ejecución falla, se repara el componente afectado en lugar de regenerar la tarea completa. No se indica en la información disponible si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Razonamiento agéntico de terminal: planificación y ejecución de tareas de línea de comandos con inspección del entorno y corrección iterativa de errores.
- Uso de herramientas y function calling: interacción con herramientas de shell y utilidades del sistema dentro de un scaffold de agente (evaluado con Terminus-2).
- Razonamiento multi-paso de horizonte largo: resolución de tareas que requieren varios comandos encadenados y verificación de resultados.
- Codificación y ingeniería de software: edición de ficheros, ejecución de tests, depuración y automatización de flujos de desarrollo.
- Capacidades multimodales heredadas: entrada image-text-to-text según el pipeline declarado.
- Generación de texto conversacional: etiqueta `conversational` en el repo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede inspeccionar el estado de un servidor, ejecutar comandos de diagnóstico y aplicar correcciones iterativas, aprovechando su entrenamiento con trayectorias de terminal verificadas.
- Agente de CI/CD: integrado en un pipeline, puede ejecutar builds, interpretar la salida de tests, localizar ficheros afectados y proponer parches, con la ventaja de que su entrenamiento se basa en resultados comprobados por ejecución.
- Resolución de incidencias en entornos de desarrollo: dado un fallo reproducible, el modelo puede reproducirlo en terminal, leer trazas y aplicar cambios hasta que la verificación pase.
- Asistente de ingeniería de software en producción: soporta tool calling y edición de código, lo que permite integrarlo en flujos de revisión y corrección automatizada dentro de un scaffold de agente.
- Automatización de tareas de datos y scripting: generación y ejecución de scripts de procesamiento, con inspección del entorno para adaptar rutas, dependencias y formatos.
- Evaluación y benchmarking de agentes: sirve como modelo de referencia para comparar scaffolds y estrategias de prompting en Terminal-Bench 2.1 y tareas similares.
- Tareas que combinan imagen y texto: al heredar el pipeline image-text-to-text del base, puede procesar capturas de pantalla o diagramas junto con instrucciones de terminal, aunque esta capacidad no se evalúa específicamente en la ficha.

## Benchmarks y rendimiento

Evaluación en Terminal-Bench 2.1 con el agente Terminus-2, misma configuración de inferencia para base y fine-tune, media de tres intentos independientes por tarea.

| Modelo | Terminal-Bench 2.1 |
|---|---|
| FACET-Terminal-Qwen3.5-27B | 47,57 |
| Qwen3.5-27B (base) | 40,82 |
| Qwen3.5-397B-A17B | 49,06 (implícito: 47,57 + 1,49) |

Mejora sobre el base: +6,75 puntos. Diferencia con Qwen3.5-397B-A17B: −1,49 puntos. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 27B, en FP16 se requieren aproximadamente 54 GB de VRAM (coherente con el tamaño del repo de 54,7 GB); en cuantización de 8 bits, en torno a 27-30 GB; en 4 bits, alrededor de 14-16 GB. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable solo con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en GPUs de 24 GB como la RTX 4090 o la RTX 3090; en FP16 no cabe en GPU de consumo.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según el tag `endpoints_compatible`; vLLM, TGI, llama.cpp u Ollama no se documentan explícitamente en la ficha, aunque al ser pesos safetensors de un modelo transformer estándar son opciones habituales previa conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FACET-Terminal-Qwen3.5-27B | 27B | no disponible | 47,57 | Apache 2.0 | Hugging Face |
| Qwen3.5-27B (base) | 27B | no disponible | 40,82 | Apache 2.0 | Hugging Face |
| Qwen3.5-397B-A17B | 397B totales / 17B activos (MoE, según nomenclatura) | no disponible | 49,06 (implícito) | no disponible en la información | Hugging Face |

El fine-tune supera al base en 6,75 puntos con el mismo tamaño y se queda a 1,49 puntos de un modelo 14,7 veces mayor en parámetros totales, lo que lo convierte en una opción eficiente en coste por rendimiento para tareas de terminal. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el base, es previsible que arrastre los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: el propio autor advierte que los comandos generados deben inspeccionarse antes de ejecutarse y correrse en un entorno aislado; un agente de terminal puede ejecutar acciones destructivas si no se supervisa.
- Dependencia del scaffold: el rendimiento varía con el agente, el system prompt, la interfaz de herramientas, el motor de inferencia, la longitud de contexto, el muestreo y el entorno de la tarea; los 47,57 puntos se obtuvieron con Terminus-2 y no son extrapolables a otros scaffolds.
- Limitaciones de contexto e idioma: no se documentan la ventana de contexto ni los idiomas soportados; conviene consultar la model card de Qwen3.5-27B.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base enlazada por el autor.
- Datos inconsistentes: el campo de parámetros totales en safetensors (3.054.832) no concuerda con el nombre del modelo ni con el tamaño del repo (54,7 GB); debe tratarse como un error de metadatos y no como el tamaño real.
- Madurez: el modelo tiene 50 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FACET-Terminal/FACET-Terminal-Qwen3.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Paper FACET (arXiv:2608.18580): https://arxiv.org/abs/2608.18580
- Web del proyecto FACET: https://stokou.github.io/FACET-Terminal/
- Repositorio GitHub FACET-Terminal: https://github.com/StoKou/FACET-Terminal
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
