# gabrielpickard/Inkling-2-Mini-natlang

## Resumen

Inkling-2-Mini-natlang es un adaptador LoRA (PEFT) publicado por gabrielpickard sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 3.400 millones activos por paso, que alcanza 5.400 millones de parámetros activos efectivos tras tres pasadas en bucle. El adaptador especializa el modelo base para ejecutar y escribir programas de NatLang, un marco de lenguajes recursivos tipados para computación semántica en JavaScript y TypeScript.

El entrenamiento combina un arranque supervisado de 300 pasos sobre trazas verificadas de ejecución multi-turno con aprendizaje por refuerzo online mediante GSPO (Grouped Sequence Policy Optimization) sobre un LoRA de rango 32 aplicado a todas las capas lineales. El repositorio funciona como "campeón vivo": cada revisión promocionada se etiqueta (por ejemplo `champion-step-000300`) para mantener la reproducibilidad de versiones anteriores mientras continúa el entrenamiento.

Su relevancia radica en que demuestra un flujo de trabajo completo de especialización agéntica sobre un modelo MoE de código abierto con licencia Apache 2.0, con ganancias medibles en una evaluación retenida: 70,8 % de tasa de aprobación frente al 62,5 % del modelo base en 48 episodios emparejados, y un 93,3 % en autoría de programas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con pasadas en bucle (recursive language model); adaptador PEFT LoRA sobre el modelo base |
| Parámetros totales | 26.400 millones (modelo base); adaptador LoRA de 434 tensores y 1,38 GiB |
| Parámetros activos | 3.400 millones por paso; 5.400 millones activos efectivos en 3 pasadas en bucle |
| Longitud de contexto | 65.536 tokens (ventana usada durante el entrenamiento RL) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA, `r=32`, `lora_alpha=32`, `target_modules="all-linear"`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26.400 millones de parámetros totales y 3.400 millones activos por pasada, que ejecuta tres pasadas en bucle para lograr 5.400 millones de parámetros activos efectivos. Sobre él se aplica un adaptador LoRA de rango 32 con `lora_alpha=32` sobre todos los módulos lineales (434 tensores, 1,38 GiB), entrenado con la infraestructura Tinker de Thinking Machines y el arnés de ejecución verificable de NatLang.

El proceso de entrenamiento consta de dos fases: un calentamiento supervisado de 300 pasos sobre trazas verificadas de ejecución multi-turno en NatLang, seguido de aprendizaje por refuerzo online multi-turno con GSPO. El historial de promociones documenta siete versiones (v1 a v7) con entre 1 y 490 pasos RL acumulados, pasando de una tasa de aprobación del 32,2 % en v1 al 59,4 % en v7 sobre el conjunto de entrenamiento. La versión campeona actual es `champion-v7-step-000480`, promocionada el 13 de diciembre de 2026, entrenada con una mezcla limpia 60/20/20 de tareas NatLang, SWE y autoría de programas.

## Capacidades

- Autoría idiomática de programas NatLang: escritura de funciones `.nl` tipadas, carpetas invocables y orquestadores en TypeScript que superan suites de confirmación automatizadas.
- Ejecución multi-turno con herramientas y REPL: resolución de extracción de contexto largo, investigación multi-documento y análisis de repositorios dentro del REPL persistente de JavaScript y el entorno de herramientas tipadas de NatLang.
- Descomposición recursiva y delegación: división de tareas complejas en llamadas hijas enfocadas, paso de notas privadas compactas (Neuralese) entre etapas y decisión sobre cuándo escalar o devolver resultados estructurados.
- Terminación fiable y concisa: evitación de bucles redundantes y cumplimiento de contratos estructurados `return_result` con estados `success`, `blocked` y `failed`.
- Llamada a herramientas y uso agéntico: el adaptador está entrenado específicamente para el arnés de ejecución de NatLang con runtime de herramientas tipadas.
- Razonamiento multi-paso: soportado mediante el bucle de ejecución del REPL y la descomposición recursiva en llamadas hijas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de pensamiento, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de análisis de repositorios: el adaptador ejecuta tareas de tipo SWE dentro del REPL persistente de NatLang, permitiendo inspeccionar ficheros, ejecutar comandos y devolver resultados estructurados con contratos `return_result` explícitos.
- Investigación multi-documento con contexto largo: gracias a la ventana de 65.536 tokens y al REPL persistente, el modelo puede mantener estado entre turnos y extraer información de múltiples documentos sin perder el hilo de la tarea.
- Generación de funciones semánticas tipadas: el modelo escribe funciones `.nl` con tipos explícitos de argumento y retorno, adecuadas para integrarse en pipelines de JavaScript o TypeScript con fronteras de entrada no confiable (`Untrusted<T>`).
- Orquestación de agentes con descomposición recursiva: el adaptador sabe dividir tareas difíciles en llamadas hijas enfocadas y pasar notas compactas entre etapas, lo que lo hace adecuado para flujos agénticos de varios pasos.
- Extracción estructurada con readouts: el soporte de `readout: decision` y `readout: json` permite usarlo como componente de decisión o extracción dentro de aplicaciones mayores, con salidas verificables.
- Refinamiento iterativo acotado: los combinadores `iterateOn`, `escalate` y `semanticRepair` de NatLang permiten usar el modelo en bucles de corrección controlados, útiles en tareas donde la primera salida puede fallar.
- Evaluación de calidad de código generado: el adaptador puede integrarse en pipelines de CI que ejecuten suites de confirmación automatizadas sobre programas NatLang generados, dado que el entrenamiento se basa en recompensas verificables de ejecución.

## Benchmarks y rendimiento

Evaluación retenida emparejada (split NatLang held-v3 estratificado de 24 tareas × 2 semillas emparejadas = 48 episodios), con ajustes, semillas y puntuación idénticos:

| Modelo | Tasa de aprobación | Aprobados / Total | Recompensa media graduada | Turnos medios | Fallos de infraestructura |
|---|---:|---:|---:|---:|---:|
| `thinkingmachines/Inkling-2-Mini` (base) | 62,5 % | 30 / 48 | 0,625 | 8,35 | 0 |
| `champion-v7-step-000480` (este adaptador) | 70,8 % (+8,3 pts) | 34 / 48 | 0,776 | 8,79 | 0 |

Tasas de aprobación de la rúbrica online en los últimos 20 pasos de `champion-v7-step-000480` (190/320 episodios):

| Categoría | Tasa de aprobación | Aprobados / Total |
|---|---:|---:|
| natlang_grpo | 60,7 % | 119 / 196 |
| program_authoring | 93,3 % | 56 / 60 |
| repo_swe | 23,4 % | 15 / 64 |

Progresión del entrenamiento RL por versión:

| Etapa | Pasos RL | Pasos actualizados | Episodios | Tasa global | Últimos 20 pasos | Turnos entrenados |
|---|---:|---:|---:|---:|---:|---:|
| v1_gspo | 1–40 | 32 | 640 | 32,2 % | 30,9 % | 2.832 |
| v2_gspo | 1–120 | 106 | 1.920 | 38,9 % | 42,8 % | 7.748 |
| v3_idiomatic | 121–300 | 196 | 3.184 | 47,0 % | 54,7 % | 11.875 |
| v4_stretch | 301–391 | 90 | 1.472 | 39,7 % | 40,6 % | 11.442 |
| v5_balanced | 391–450 | 55 | 960 | 47,3 % | 47,5 % | 8.145 |
| v6_clean | 431–464 | 31 | 544 | 50,5 % | 48,1 % | 3.423 |
| v7_active_band | 451–490 | 50 | 976 | 59,4 % | 59,4 % | 4.746 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El adaptador LoRA ocupa 1,38 GiB adicionales sobre el modelo base; el tamaño del repositorio completo es de 7,4 GB.
- GPU recomendadas: no disponible. El modelo base tiene 26.400 millones de parámetros totales y 3.400 millones activos, por lo que en precisión completa no cabe en GPU de consumo; con cuantización agresiva podría ser viable en GPUs de gama alta, aunque no se han publicado cifras concretas.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el modelo base), vLLM y SGLang con `--enable-lora`. NatLang se conecta al endpoint compatible con OpenAI mediante `NATLANG_OPENAI_BASE_URL` y `NATLANG_MODEL`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de aprobación (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thinkingmachines/Inkling-2-Mini` (base) | 26,4 B totales / 3,4 B activos | No disponible | 62,5 % (30/48) | Apache 2.0 | Hugging Face |
| `gabrielpickard/Inkling-2-Mini-natlang` (este adaptador) | Base + LoRA de 1,38 GiB | 65.536 tokens (entrenamiento) | 70,8 % (34/48) | Apache 2.0 | Hugging Face |
| Otros adaptadores NatLang sobre el mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa publicada es frente al modelo base, con una mejora de 8,3 puntos porcentuales en tasa de aprobación y de 0,151 en recompensa media graduada. No se han publicado comparaciones con modelos de otros proveedores en la información disponible.

## Limitaciones y advertencias

- El adaptador está especializado en el arnés de ejecución de NatLang; su rendimiento fuera de ese contexto no está documentado y puede degradarse respecto al modelo base.
- La tasa de aprobación en tareas de tipo SWE es baja (23,4 %, 15/64), por lo que no es fiable para resolución autónoma de problemas de repositorio.
- El modelo solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- El repositorio es un "campeón vivo" que se actualiza continuamente; los pesos cambian entre revisiones, por lo que es imprescindible fijar una etiqueta (`champion-step-000300`, etc.) para garantizar reproducibilidad.
- El adaptador se apoya en el modelo base `thinkingmachines/Inkling-2-Mini`; la licencia Apache 2.0 se aplica al conjunto, pero cualquier restricción del base debe verificarse en su propia model card.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento en dominios fuera de NatLang.
- El entrenamiento RL online puede introducir deriva entre versiones; la progresión documentada muestra retrocesos (por ejemplo, v4_stretch bajó al 39,7 % global frente al 47,0 % de v3_idiomatic), lo que indica que las versiones intermedias no son monótonamente mejores.
- La evaluación se realizó con 48 episodios, una muestra pequeña; las diferencias de pocos puntos porcentuales pueden no ser estadísticamente significativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gabrielpickard/Inkling-2-Mini-natlang
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyecto NatLang en GitHub: https://github.com/werg/natlang
- Documentación explicativa de NatLang: https://werg.github.io/natlang/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
