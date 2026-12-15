# 0ut0fcontrol/openbind-zika-structure-method-report

## Resumen

`openbind-zika-structure-method-report` es un repositorio de Hugging Face publicado por el usuario `0ut0fcontrol` que no contiene un modelo de lenguaje entrenado, sino un informe metodológico completo sobre la participación del equipo gmE0 en el "OpenBind ZIKV Blind Challenge", un desafío de predicción de estructuras proteína-ligando para la proteasa NS2B-NS3 del virus Zika. El documento describe una estrategia de selección de poses basada en ensamblados (ensembles) de co-folding con Protenix-v1-2025, alcanzando una puntuación de 145/200 (72,5%) en la tabla de clasificación.

El interés de este repositorio es doble: por un lado, documenta con gran detalle técnico un flujo de trabajo de predicción estructural (clustering por RMSD, reglas de consenso entre ensembles, filtros PoseBusters, validación de marcos de referencia); por otro, describe el uso de un agente autónomo (Claude Code con el modelo DeepSeek-V4.1-Flash) que diseñó experimentos, ejecutó pipelines y redactó el informe final. Es relevante ahora porque ejemplifica tanto las metodologías actuales de co-folding aplicadas a un reto ciego como el estado del arte en automatización agéntica de investigación científica.

El repositorio tiene licencia MIT, no registra descargas ni "likes", y no contiene pesos de modelo ni artefactos de inferencia: es exclusivamente un informe en Markdown con datos de configuración, resultados y apéndices de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio es un informe metodológico, no un modelo. El motor de co-folding subyacente es Protenix-v1-2025 (checkpoint `protenix_base_20250630_v1.0.0`, codebase Protenix 2.0.0) |
| Parametros totales | No disponible (no es un modelo entrenado por el autor; no se publican pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje). El agente utilizó el modelo DeepSeek-V4.1-Flash con identificador `deepseek-flash[1m]` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (informe redactado en inglés) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se distribuyen pesos; el contenido es Markdown) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. El "método" descrito consiste en una selección de poses sobre un conjunto base congelado de 400 poses (Base-140, que puntuaba 140/200), donde determinadas poses se sustituyen por medoides de ensembles de co-folding Protenix más profundos e independientes cuando el consenso entre ensembles respalda el reemplazo. El motor generativo es Protenix-v1-2025 con `N_cycle 10`, `N_step` entre 200 y 400, 5 muestras de difusión por semilla y kernels `cuequivariance` para atención y multiplicación triangular.

Los ensembles empleados incluyen: base co-folding (20 semillas × 5 muestras, 100 muestras por compuesto, `N_step` 200), deep125 (+201–205, 125 muestras), ns400 (301–305, 25 muestras, `N_step` 400), seed4 (401–410, 50 muestras, `N_step` 400), no-template (601–615 y 621–630, 125 muestras, plantillas eliminadas) y deep W12 (701–720, 100 muestras, 144 compuestos). Las entradas son la secuencia de la proteína 29HN (cadena A NS2B de 46 aa, cadena B NS3 de 168 aa), el SMILES del ligando, un MSA profundo del reto (2864 secuencias no emparejadas en cadena B, 452 en cadena A, 124 emparejadas) y una biblioteca de 29 plantillas (`tpl29`).

El clustering se realiza superponiendo todas las muestras de un compuesto al marco fijo 29HN mediante alineamiento de Cα de proteína por secuencia, agrupando los átomos pesados del ligando por single-linkage con corte de RMSD de 1,5 Å, y tomando el medoide del clúster mayor como pose del ensemble. Las reglas de consenso incluyen voto dual (dos ensembles independientes con medoides a ≥1,0 Å de la pose actual y acuerdo ≤1,5 Å), voto triple y voto de cinco ensembles (todos los seis poses agrupados a 1,0 Å, con desplazamiento ≥0,5 Å). Todo reemplazo debe superar PoseBusters (28 comprobaciones), tener RMSD de marco ≤1,0 Å respecto a 29HN y distancia de bolsillo ≤12 Å. Cada versión se construye con el validador oficial (400 ficheros, 0 errores), timestamps deterministas y SHA-256.

## Capacidades

- Predicción de estructuras proteína-ligando mediante co-folding con Protenix-v1-2025, con ensembles de hasta 125 muestras por compuesto.
- Selección de poses mediante clustering por RMSD de átomos pesados del ligando y reglas de consenso entre ensembles independientes.
- Validación estructural automatizada con PoseBusters (28 comprobaciones), control de RMSD de marco y distancia de bolsillo.
- Generación de versiones reproducibles con validador oficial, timestamps deterministas y hash SHA-256.
- Automatización agéntica de experimentos: el agente (Claude Code con DeepSeek-V4.1-Flash) diseñó experimentos, escribió y ejecutó pipelines, envió trabajos y submissions, ingirió puntuaciones y redactó el informe.
- Documentación de resultados negativos y protocolos de descarte (por ejemplo, un experimento de fine-tuning parcial rechazado tras el gate LOO).
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento general: es un informe, no un modelo.

## Casos de uso

- Reproducción de metodologías de co-folding en retos ciegos: el informe detalla hiperparámetros, semillas, número de pasos y comandos de ejecución (`inference.py` con `--model_name protenix_base_20250630_v1.0.0`, `--seeds`, `--sample_diffusion.N_sample`, `--sample_diffusion.N_step`, `--model.N_cycle`, kernels `cuequivariance`), lo que permite replicar el pipeline en un clúster propio.
- Diseño de reglas de consenso entre ensembles: las reglas dual, triple y de cinco votos con umbrales concretos (1,0 Å, 1,5 Å, 0,5 Å) sirven como plantilla para seleccionar poses en proyectos de docking o co-folding propios.
- Auditoría de submissions en competiciones científicas: el uso de validador oficial, timestamps deterministas y SHA-256 es un ejemplo de buenas prácticas de reproducibilidad para equipos que participan en retos de estructura.
- Estudio de automatización agéntica en investigación: el documento describe cómo un agente con Claude Code y DeepSeek-V4.1-Flash gestionó 13 ventanas de submission y más de 30 experimentos candidatos con gates, útil para equipos que evalúan agentes en flujos científicos.
- Referencia para filtros de calidad estructural: la combinación de PoseBusters, RMSD de marco y distancia de bolsillo puede adaptarse a pipelines de validación de poses en drug discovery.
- Documentación de resultados negativos: el apéndice de protocolos de resultados negativos y el rechazo del fine-tuning parcial tras el gate LOO sirven como ejemplo de registro transparente de experimentos fallidos.
- Benchmark de referencia para la proteasa NS2B-NS3 del Zika: el informe cita 236 estructuras PDB públicas de ZIKV NS2B-NS3 y 25 complejos holo para LOO, útiles como conjunto de referencia en proyectos relacionados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuación final en el reto | 145/200 (72,5%) |
| Conjunto base (Base-140) | 140/200 |
| Versión final enviada | Stage 5 · V6 (archive id v53ext) / W13, 2026-12-16 |
| Ventanas de submission | 13 |
| Experimentos candidatos con gate | >30 |
| Comparación citada de Protenix-v1-2025 frente a OpenBind-0 | +8,8 puntos por muestra en 590 interfaces (benchmark del consorcio re-puntuado con el criterio BiSyRMSD del reto), según el notebook público del equipo Scigantic |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el repositorio no contiene un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el repositorio (no hay pesos). Para el motor Protenix-v1-2025, el informe indica ejecución en nodos con RTX 4090 de 24 GB.
- GPU recomendadas: RTX 4090 24 GB (usada en los trabajos Slurm del informe); también se mencionan un clúster local N16R4 y un clúster F100.
- Cabe en GPU de consumo: sí, el informe reporta ejecución en RTX 4090 24 GB.
- Opciones de despliegue: Protenix 2.0.0 con `runner/inference.py` y kernels `cuequivariance`; trabajos Slurm. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplica a un informe.
- Latencia y throughput estimados: aproximadamente 4–5 s por muestra en RTX 4090 24 GB.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, sino un informe metodológico; no se han identificado en la información proporcionada otros informes comparables de equipos del mismo reto con datos públicos para establecer una comparativa. Como referencia interna del propio informe, la puntuación final (145/200) se compara con el conjunto base (140/200), y se cita que Protenix-v1-2025 supera a OpenBind-0 en 8,8 puntos por muestra según el equipo Scigantic.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código ejecutable del modelo; es un informe en Markdown. No puede usarse para inferencia directa.
- La puntuación de 145/200 (72,5%) corresponde a un conjunto ciego de 200 compuestos de la tabla de clasificación en vivo; no hay garantía de generalización a otros objetivos o conjuntos.
- El método depende de la disponibilidad de MSA profundo, biblioteca de plantillas y recursos de cómputo (ensembles de hasta 125 muestras por compuesto con `N_step` 400).
- El informe cita que el proveedor actualizó el modelo del agente de checkpoint 1017 a checkpoint 1214 el 2026-12-14, lo que introduce variabilidad no controlada en la reproducibilidad de la capa agéntica.
- La licencia MIT permite uso comercial del contenido del informe, pero no se distribuyen pesos de Protenix ni de otros motores citados, cuyas licencias deben verificarse por separado.
- Riesgo de alucinación del agente en la redacción del informe: el documento fue escrito por un agente (Claude Code con DeepSeek-V4.1-Flash), por lo que conviene contrastar los datos numéricos con los artefactos de validación citados.
- No se proporcionan datos de sesgo, idioma ni cobertura multilingüe porque no aplica a un informe técnico.
- El informe menciona el uso de datos públicos (236 estructuras PDB de ZIKV NS2B-NS3, 25 complejos holo, 189 estructuras holo preparadas como 1090 muestras) y declara explícitamente que no se usaron datos ni pesos propietarios.

## Enlaces

- Hugging Face: https://huggingface.co/0ut0fcontrol/openbind-zika-structure-method-report
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
