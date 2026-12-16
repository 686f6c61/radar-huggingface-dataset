# agiyang/openbind-zika-structure-method-report

## Resumen

`agiyang/openbind-zika-structure-method-report` no es un modelo de aprendizaje automatico entrenado, sino un repositorio de Hugging Face que aloja el informe metodologico de un equipo (gmE0) para el OpenBind ZIKV Blind Challenge, un reto de prediccion de poses de union proteina-ligando sobre la proteina NS2B-NS3 del virus Zika. El documento describe una estrategia de seleccion de poses mediante un ensemble de predicciones de co-folding, construido sobre el motor Protenix-v1-2025 y sin entrenar pesos nuevos.

El equipo alcanzo una puntuacion de 145/200 (72,5 %) en la mitad en vivo del leaderboard, partiendo de una base congelada de 400 poses (Base-140, 140/200) y sustituyendo poses seleccionadas por medoides de ensembles de co-folding mas profundos cuando el consenso entre ensembles lo respaldaba. La capa de agente se ejecuto con Claude Code y el modelo DeepSeek-V4.1-Flash (checkpoint 1017 para el cuerpo principal y 1214 desde el 14 de diciembre de 2026).

El interes de este repositorio es documental y reproducible: detalla hiperparametros, reglas de consenso, gates de validacion (PoseBusters, RMSD de marco, distancia de bolsillo), resultados negativos y una linea temporal completa de envios. No contiene pesos, tokenizador ni pipeline de inferencia de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: informe metodologico de un ensemble de co-folding (Protenix-v1-2025); el agente usa DeepSeek-V4.1-Flash |
| Parametros totales | No disponible (no se entrenan pesos nuevos; checkpoint `protenix_base_20250630_v1.0.0`) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el agente usa la variante `deepseek-flash[1m]`, contexto de 1 M tokens segun su identificador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (repositorio de documentacion; no se distribuyen pesos) |

## Arquitectura y entrenamiento

El objeto tecnico del informe no es una red neuronal entrenada por el autor, sino un procedimiento de seleccion de poses sobre predicciones generadas por Protenix-v1-2025 (checkpoint `protenix_base_20250630_v1.0.0`, codebase Protenix 2.0.0, kernels triangle de cuequivariance, `LAYERNORM_TYPE=torch`). Cada compuesto se evalua con ensembles de muestreo difusivo: 5 muestras por semilla, `N_cycle 10` y `N_step` entre 200 y 400, con configuraciones como deep100 (20 semillas x 5 = 100 muestras), deep125, ns400 (25 muestras a 400 pasos), seed4 (50 muestras), no-template (125 muestras sin plantillas) y deep W12 (100 muestras a 400 pasos sobre 144 compuestos).

Las entradas son la secuencia de la construccion 29HN (cadena A NS2B de 46 aa, cadena B NS3 de 168 aa), el SMILES del ligando, un MSA profundo del reto (2864 secuencias no emparejadas en la cadena B, 452 en la A y 124 emparejadas) y una biblioteca de 29 plantillas (`tpl29`), salvo en el ensemble de control sin plantillas. El postprocesado superpone todas las muestras al marco fijo 29HN mediante alineamiento de Cα por secuencia, agrupa los atomos pesados del ligando por RMSD de orden atomico con corte de 1,5 A y toma el medoide del mayor cluster. Las reglas de consenso (doble ensemble, triple ensemble y voto de cinco ensembles) exigen desplazamientos minimos de 0,5-1,0 A y acuerdo entre medoides de 1,5 A o menos.

No hubo entrenamiento de un modelo nuevo ni uso de datos propietarios. Se emplearon 236 estructuras publicas de ZIKV NS2B-NS3 como plantillas, 25 complejos holo publicos para un benchmark leave-one-out y 189 estructuras holo preparadas como 1090 muestras con 14 MSA de ColabFold para un experimento parcial de fine-tuning que fue rechazado tras el gate de LOO. Cada version se valido con el validador oficial (400 ficheros, 0 errores), timestamps deterministas en el zip y SHA-256.

## Capacidades

- Prediccion de poses de union proteina-ligando mediante co-folding con Protenix-v1-2025 sobre la construccion NS2B-NS3 del virus Zika.
- Generacion de ensembles de muestreo difusivo con control de semillas, numero de muestras y pasos de difusion.
- Agrupamiento y seleccion de poses por medoide de cluster con RMSD de 1,5 A y superposicion al marco 29HN.
- Reglas de consenso multi-ensemble (doble, triple y voto de cinco ensembles) con umbrales de desplazamiento y acuerdo.
- Validacion automatizada con PoseBusters (28 comprobaciones), RMSD de marco de 1,0 A o menos y distancia de bolsillo de 12 A o menos.
- Capa de agente (Claude Code con DeepSeek-V4.1-Flash) que disena experimentos, escribe y ejecuta pipelines, envia trabajos y envios, ingiere puntuaciones y redacta el informe.
- Reproduccion documentada: historial version a version, protocolos de resultados negativos, kit de reproduccion y cronologia completa de envios.

## Casos de uso

- Reproduccion de un pipeline de co-folding en retos ciegos: sirve como plantilla para equipos que quieran replicar la seleccion por medoides y las reglas de consenso en otros retos de prediccion de poses.
- Diseno de gates de validacion en produccion cientifica: el informe detalla umbrales concretos (PoseBusters, RMSD de marco, distancia de bolsillo) que pueden reutilizarse como criterios de aceptacion automaticos.
- Auditoria de metodologia de agentes: documenta que hizo el agente, con que checkpoint y en que ventanas de envio, lo que facilita auditar decisiones automatizadas en un flujo de investigacion.
- Base para experimentos de fine-tuning con datos publicos: describe el intento con 189 estructuras holo y 1090 muestras que fue rechazado por el gate de LOO, util para evitar repetir ese camino.
- Referencia de gestion de resultados negativos: los apendices recogen protocolos de resultados negativos que pueden adaptarse a otros proyectos de modelado estructural.
- Formacion y documentacion tecnica: el documento sirve como caso de estudio de un flujo completo de investigacion asistida por agente, con 13 ventanas de envio y mas de 30 experimentos candidatos filtrados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuacion en el leaderboard (mitad en vivo de 200 compuestos) | 145/200 (72,5 %) |
| Base congelada de partida (Base-140) | 140/200 |
| Mejora respecto a la base | +5 puntos |
| Validacion oficial de cada version | 400 ficheros, 0 errores |
| Comparativa publica citada (Protenix-v1-2025 frente a OpenBind-0) | +8,8 puntos por muestra en 590 interfaces (equipo Scigantic, criterio BiSyRMSD) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia de co-folding: los trabajos se ejecutaron en nodos con RTX 4090 de 24 GB (Slurm), con un rendimiento de aproximadamente 4-5 s por muestra.
- Clusters utilizados: cluster local N16R4 y cluster F100.
- Configuracion de ejemplo: `python vendor/protenix-src/runner/inference.py --input_json_path shard.abs.json --dump_dir out --model_name protenix_base_20250630_v1.0.0 --seeds 401 --sample_diffusion.N_sample 5 --sample_diffusion.N_step 400 --model.N_cycle 10 --triangle_attention cuequivariance --triangle_multiplicative cuequivariance`.
- Opciones de despliegue: no se documentan servidores de inferencia tipo vLLM, llama.cpp u Ollama; el flujo es ejecucion por lotes con Slurm sobre el codebase de Protenix 2.0.0.
- Latencia y throughput: 4-5 s por muestra en RTX 4090; no se proporcionan cifras de throughput agregado.
- El agente (Claude Code con DeepSeek-V4.1-Flash) se ejecuta como servicio de API, no en hardware local.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Protenix-v1-2025 | OpenBind-0 |
|---|---|---|---|
| Tipo | Informe metodologico | Motor de co-folding | Motor de co-folding |
| Parametros | No aplica | No disponible | No disponible |
| Contexto | No aplica | No disponible | No disponible |
| Rendimiento citado | 145/200 (72,5 %) | +8,8 puntos por muestra frente a OpenBind-0 en 590 interfaces | Referencia de comparacion |
| Licencia | MIT | No disponible en la informacion | No disponible en la informacion |
| Disponibilidad | Repositorio de documentacion en Hugging Face | Checkpoint `protenix_base_20250630_v1.0.0` | No disponible en la informacion |

## Limitaciones y advertencias

- No es un modelo desplegable: no contiene pesos, tokenizador ni pipeline de inferencia; no puede usarse para generar texto, codigo ni predicciones por si mismo.
- El resultado de 145/200 corresponde a la mitad en vivo de 200 compuestos del leaderboard; no hay evaluacion sobre el conjunto ciego completo ni sobre datos externos.
- Los datos de entrenamiento del motor Protenix-v1-2025 no se detallan en el informe; la comparativa con OpenBind-0 procede de un notebook publico de otro equipo (Scigantic) y no se ha verificado de forma independiente en este documento.
- El experimento de fine-tuning con datos publicos fue rechazado tras el gate de LOO; no se documenta un modelo afinado utilizable.
- El informe depende de un agente externo (Claude Code con DeepSeek-V4.1-Flash) y de checkpoints que el proveedor actualizo durante el trabajo (1017 a 1214 el 14 de diciembre de 2026), lo que afecta a la reproducibilidad exacta.
- La licencia MIT cubre el documento; no se especifica la licencia de los checkpoints de Protenix ni de las herramientas de terceros citadas (RDKit, gemmi, PoseBusters, OpenStructure, Vina, UniDock, OpenFold3/OpenBind-0, Boltz-2).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion por parte de la comunidad.
- No se declaran sesgos ni evaluaciones multilingues porque el contenido es un informe tecnico, no un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/agiyang/openbind-zika-structure-method-report
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
