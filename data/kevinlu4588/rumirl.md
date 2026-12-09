# kevinlu4588/Rumirl

## Resumen

RumiRL es un proyecto de investigacion publicado en Hugging Face por el usuario kevinlu4588 que entrena un agente de codigo basado en el modelo de proteinas ESM-C 6B, manteniendo congelado el modelo RumiFold-95k, para que genere programas Python ejecutables de forma autonoma que construyan esqueletos 3D de proteinas (backbone de carbonos alfa). El objetivo no es predecir estructuras directamente, sino que el modelo escriba codigo que, al ejecutarse, produzca coordenadas tridimensionales validas.

El repositorio incluye codigo fuente, resultados experimentales, informes y checkpoints entrenados (WriterLoRA y Reader). La propuesta tecnica combina SFT y GRPO (aprendizaje por refuerzo con recompensas basadas en TM-score y lDDT) sobre 8 GPU H100 en configuracion DDP, con un conjunto de 64.000 proteinas para la pista principal one-shot N-to-C.

La relevancia actual reside en el enfoque hibrido entre modelos de lenguaje, agentes de codigo y biologia estructural: el modelo aprende a emitir programas standalone que respetan un contrato de ejecucion, sin waypoints cartesianos ni reseteos de coordenadas en inferencia. El checkpoint principal alcanza 0,4241 TM-score (58,4 % del nativo RumiFold-95k) con un 99,4 % de validez en el conjunto dev_val-167.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-C 6B (encoder de proteinas) con WriterLoRA entrenable sobre RumiFold-95k congelado; agente de generacion de codigo |
| Parametros totales | 6B en el modelo base ESM-C; parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio principal: secuencias de proteinas y codigo Python) |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` (PyTorch) en `weights/` |
| Tamano del repositorio | 121,8 GB |

## Arquitectura y entrenamiento

El sistema parte de ESM-C 6B como modelo de lenguaje/encoder de proteinas, al que se anade un adaptador WriterLoRA entrenable, mientras que el modelo RumiFold-95k permanece congelado como lector/evaluador de estructuras. El agente genera programas Python standalone que construyen el backbone Cα de la proteina siguiendo un contrato de ejecucion definido en `standalone_contract.py`. La pista principal (one-shot open-loop N-to-C) se entrena sin waypoints cartesianos ni reseteos de coordenadas, y sin cabeza de coordenadas en inferencia.

El entrenamiento combina SFT (supervised fine-tuning) con GRPO (Group Relative Policy Optimization) sobre 8 GPU H100 en DDP, con 64.000 proteinas y 48 rollouts por paso en la fase de RL. Las recompensas se basan en TM-score y lDDT calculados contra la estructura nativa. Existen tambien pistas baseline con waypoints cartesianos (stride-2 con spline cubico) y una pista de construccion interactiva multi-turno con sandbox persistente.

## Capacidades

- Generacion de codigo Python ejecutable standalone que construye esqueletos 3D de proteinas (backbone Cα).
- Razonamiento de agente de codigo con contrato de ejecucion verificado (validez del 99,4 % en la pista principal).
- Construccion one-shot open-loop de secuencia N-to-C sin waypoints ni reseteos de coordenadas.
- Construccion interactiva multi-turno en sandbox persistente (pista `construct_C_v3_rl`).
- Entrenamiento por refuerzo con recompensas estructurales (TM-score, lDDT) via GRPO.
- Capacidad de evaluacion mediante el lector congelado RumiFold-95k.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multilingues generales: no disponibles en la informacion.

## Casos de uso

- Investigacion en plegamiento de proteinas: generar programas que produzcan coordenadas Cα para validar hipotesis estructurales sin depender de un predictor end-to-end, usando el agente como generador de codigo verificable.
- Generacion de datasets sinteticos de estructuras: ejecutar el agente sobre secuencias de entrada para producir backbones Cα que sirvan como datos de aumento o preentrenamiento de otros modelos.
- Benchmarking de agentes de codigo cientifico: usar el contrato standalone y las metricas TM/lDDT como tarea de evaluacion reproducible para comparar agentes de codigo en dominios cientificos.
- Educacion y divulgacion: los programas generados son legibles y ejecutables, lo que permite inspeccionar como se construye un backbone paso a paso en un entorno docente.
- Prototipado de pipelines de diseno de proteinas: integrar el agente como modulo que propone esqueletos iniciales antes de refinamiento con herramientas especializadas.
- Investigacion en RL para agentes: reutilizar la infraestructura GRPO con recompensas estructurales (TM/lDDT) como plantilla para otros dominios donde la recompensa es una metrica cientifica calculable.
- Reproducibilidad de experimentos: el repositorio incluye historiales de entrenamiento, configuraciones y JSON por proteina, lo que permite replicar las pistas SFT y GRPO.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `dev_val-167` (nativo RumiFold-95k = 0,7258 TM / 0,8103 lDDT):

| Pista | Checkpoint | TM (% nat) | lDDT (% nat) | Validez |
|---|---|---:|---:|---:|
| One-shot open-loop N-to-C (8x H100 DDP, 64k) | `n2c_v7_ddp8_tau93_64k/best.pt` | 0,4241 (58,4 %) | 0,5939 (73,3 %) | 99,4 % |
| One-shot N-to-C DDP Pure-TM GRPO | `n2c_v8_ddp8_grpo_from_v7best` | en entrenamiento | en entrenamiento | 100 % rollouts |
| Waypoint GRPO baseline | `c18_grpo_c7step1600/best.pt` | 0,5994 (82,6 %) | 0,5826 (71,9 %) | 98,2 % |
| Waypoint SFT baseline | `c19_c7_s1600_sft_cont/best.pt` | 0,5877 (81,0 %) | 0,5795 (71,5 %) | 97,6 % |
| Construccion interactiva | `construct_C_v3_rl/best.pt` | 0,6351 (86,6 % nat, dev_val-40) | 0,6796 | 100 % |

En el subconjunto `L≤200` de la pista principal, el autor reporta 0,4456 TM (61,3 %) y 0,6132 lDDT (75,4 %) con 100 % de validez. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base ESM-C 6B requiere en torno a decenas de GB en FP16/BF16, pero el autor no publica cifras de inferencia.
- GPU utilizadas en entrenamiento: 8x H100 en DDP para las pistas principales; el checkpoint interactivo se entreno en configuracion no detallada.
- Cabe en GPU consumer: no confirmado; un modelo de 6B puede caber en GPUs de 24 GB con cuantizacion, pero no se documentan cuantizaciones ni formatos GGUF.
- Opciones de despliegue: el repositorio incluye codigo Python (`n2c_kit.py`, `n2c_compiler.py`, `rf_train_n2c.py`, `rf_train_n2c_ddp.py`, `rf_train_n2c_grpo_ddp.py`, `eval_n2c_full167_ddp.py`) basado en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (agentes de codigo para plegamiento de proteinas) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Proyecto de investigacion sin licencia declarada: no se especifican condiciones de uso comercial, por lo que no debe asumirse permiso de reutilizacion.
- Rendimiento por debajo del modelo nativo RumiFold-95k: 0,4241 TM frente a 0,7258 en la pista principal, es decir, aproximadamente el 58 % del rendimiento nativo.
- Las pistas con waypoints cartesianos superan en TM a la pista one-shot principal (0,5994 frente a 0,4241), lo que sugiere que el enfoque sin waypoints aun no iguala a los baselines.
- La pista GRPO `n2c_v8` esta en entrenamiento en el momento de la publicacion; sus resultados no estan disponibles.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de robustez en dominios fuera del plegamiento de proteinas.
- El agente genera codigo ejecutable; su uso en produccion requiere sandbox y validacion del contrato de ejecucion para evitar riesgos de ejecucion arbitraria.
- El repositorio ocupa 121,8 GB, lo que implica requisitos de almacenamiento considerables para su descarga completa.
- Idiomas soportados no documentados; el enfoque esta centrado en secuencias de proteinas y codigo Python.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion externa por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kevinlu4588/Rumirl
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
