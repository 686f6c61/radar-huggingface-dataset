# arman1o1/plantgym-r1-qwen3-4b

## Resumen

PlantGym-R1 (Qwen3-4B) es un adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario arman1o1, especializado en diagnostico de fallos industriales mediante razonamiento multiturno con uso de herramientas. El objetivo es resolver el triaje de alarmas en escenarios de "alarm flood" y el aislamiento de causa raiz de fallos en el proceso Tennessee Eastman (TEP) de Rieth et al. (2017), un benchmark clasico de control de procesos.

El modelo combina un SFT inicial (QLoRA de 80 pasos sobre 1.120 trazas de profesor libres de fugas) con un entrenamiento posterior de refuerzo por politicas (GRPO con DAPO clip-high) que optimiza el coste por turno y penaliza las falsas alarmas. El adaptador tiene rango 16 en fp16 y ocupa aproximadamente 0,2 GB, por lo que requiere cargar el modelo base Qwen3-4B para funcionar.

Su relevancia reside en que demuestra un flujo completo de RL multiturno con herramientas deterministas aplicado a un dominio industrial real, con benchmarks reproducibles frente a baselines tabulares, redes convolucionales y agentes heuristicos, y con anotaciones de fugas y auditoria de datos publicadas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | Adaptador r=16 en fp16 (~0,2 GB); el modelo base Qwen3-4B tiene ~4.000 M de parametros |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | fp16 para el adaptador; el entrenamiento SFT empleo QLoRA (4 bits). No se documentan GGUF ni cuantizaciones del adaptador |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. La adaptacion se realiza con LoRA de rango 16 en precision fp16, y el flujo de entrenamiento tiene dos fases. La primera es un SFT de 80 pasos en modalidad QLoRA, solo sobre turnos del asistente, con 1.120 trazas de profesor sin fugas, un sobremuestreo 3x de episodios normales y tasa de aprendizaje 1e-4. La segunda es un entrenamiento con GRPO estilo Dr. GRPO y recorte superior DAPO (epsilon_high=0.28) durante 32 pasos desde el checkpoint sft_v4, con tasa 1e-5, temperatura 1.15, beta=0.0 y un coste por turno de 0.02 mas una penalizacion de falsa alarma de 0.6.

La innovacion tecnica principal es la combinacion de recompensas multiobjetivo con herramientas deterministas de diagnostico (por ejemplo, comprobacion de salud de bucles) y la penalizacion explicita del numero de llamadas a herramienta, lo que reduce la media de llamadas de 4.00 (SFT) a 2.64 (Dr. GRPO con tc=0.02) manteniendo un formato valido en el 100 % de los casos. Ademas, se entreno con beta=0.0 en GRPOConfig para evitar el colapso KL hacia el modelo base durante el uso de adaptadores sin fusionar en 4 bits. El repositorio incluye dos ablaciones adicionales: sft_v4 y grpo_tc008.

## Capacidades

- Generacion de texto multiturno orientada a razonamiento de diagnostico.
- Uso de herramientas (tool calling) con herramientas deterministas de inspeccion de procesos.
- Razonamiento en varios pasos para triaje de alarmas y aislamiento de causa raiz.
- Clasificacion de fallos en un conjunto visto (seen faults) y aislamiento de fallos no vistos (unseen faults) a partir de la salida estructurada (fault_id, unidad, mecanismo, etiqueta).
- Salida estructurada con formato JSON validado, que alcanza 1.000 de formato valido en los benchmarks.
- Capacidad de abstenerse formalmente via fault_id: null (aunque el modelo no la emite en la practica sobre clases no vistas; ver limitaciones).
- Capacidades multilingues: no disponibles de forma explicita en la informacion.

## Casos de uso

- Triaje automatizado de alarm flood industrial: el modelo gestiona episodios multiturno con un presupuesto medio de 2,64 llamadas a herramienta por episodio, clasificando alarmas y discriminando con una tasa de falsa alarma de 0.000 en fallos vistos observables.
- Aislamiento de causa raiz en procesos quimicos: a partir del esquema de Rieth et al. (2017) sobre TEP, el modelo identifica unidad, mecanismo y etiqueta del fallo con F1 de 0.580 en etiqueta sobre fallos no vistos.
- Asistente de operador en sala de control: como capa de razonamiento sobre las alarmas recibidas, consultando herramientas de salud de bucles y validando formato de respuesta (1.000 de formato valido) antes de mostrarla al operador.
- Integracion de agentes industriales en pipelines de evaluacion: el repositorio incluye scripts de evaluacion con vLLM para 210 episodios, lo que facilita la reproducibilidad en pipelines de investigacion.
- Investigacion en RL multiturno con herramientas: util como referencia reproducible para estudiar Dr. GRPO, recorte DAPO y penalizacion por coste de turno sobre un dominio industrial.
- Deteccion de funcionamiento normal frente a fallo: el modelo puntua 0.000 de falsas alarmas sobre fallos vistos observables, adecuado para reducir el ruido de notificaciones en sistemas de monitorizacion.

## Benchmarks y rendimiento

Datos del propio repositorio, evaluacion en splits bloqueados (n_seen=255, n_unseen=400; evaluacion LLM con vLLM sobre n_seen=170, n_unseen=40; 10 episodios/fallo; 0/210 fugas de prompt/herramienta).

| Modelo | Seen All F1 | Seen Obs-17 F1 | Normal FAR | Unseen Unit F1 | Unseen Mech F1 | Unseen Tag F1 | Llamadas medias | Grounded | Formato valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tabular (lightgbm) | 0.762 | 0.955 | 0.000 | 0.009 | 0.125 | 0.169 | 0.00 | n/a | 1.000 |
| ResCNN-1D | 0.898 | 1.000 | 0.000 | 0.006 | 0.182 | 0.163 | 0.00 | n/a | 1.000 |
| Agente heuristico con herramientas | 0.191 | 0.276 | 0.000 | 0.276 | 0.290 | 0.497 | 3.83 | 0.913 | 1.000 |
| LLM base (zero-shot) | 0.077 | 0.100 | 0.500 | 0.061 | 0.000 | 0.045 | 4.00 | 0.209 | 0.209 |
| SFT LoRA (r=16) | 0.481 | 0.627 | 0.600 | 0.256 | 0.065 | 0.569 | 4.00 | 0.943 | 1.000 |
| Dr. GRPO (tc=0.08) | 0.373 | 0.500 | 0.200 | 0.199 | 0.083 | 0.554 | 2.09 | 0.943 | 1.000 |
| Dr. GRPO (tc=0.02, raiz) | 0.403 | 0.543 | 0.000 | 0.256 | 0.107 | 0.580 | 2.64 | 0.943 | 1.000 |

## Requisitos de hardware

- El adaptador en si ocupa ~0,2 GB; el peso real proviene del modelo base Qwen3-4B-Instruct-2507.
- VRAM estimada para inferencia en bf16 con el modelo base cargado: del orden de 8-10 GB en funcion de la longitud de contexto, segun la practica habitual para modelos de ~4.000 M de parametros (no figure en la informacion proporcionada, valor orientativo).
- GPU recomendadas: A100/H100 para evaluacion a escala con vLLM sobre los 210 episodios; RTX 4090 o GPUs consumer con 16-24 GB de VRAM para uso individual en bf16.
- Cabe en GPU consumer (RTX 3090/4090) en bf16 si se dispone de ~10 GB libres; en 4 bits (QLoRA) puede caber en GPUs con 8 GB, aunque la model card solo documenta el uso en fp16.
- Opciones de despliegue: PEFT + transformers (snippet oficial en la model card) y vLLM para la reproduccion de la evaluacion mediante scripts/evaluate_vllm.py del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | Transformer | ~4.000 M | No disponible | Zero-shot en TEP: Seen All F1 0.077; Unseen Tag F1 0.045; Formato valido 0.209 | No disponible en la info | Hugging Face |
| PlantGym-R1 (Dr. GRPO, tc=0.02) | LoRA sobre Qwen3-4B | ~4.000 M (adaptador 0,2 GB) | No disponible | Seen All F1 0.403; Unseen Tag F1 0.580; Formato valido 1.000 | MIT | Hugging Face |
| PlantGym-R1 SFT (sft_v4) | LoRA sobre Qwen3-4B | ~4.000 M (adaptador 0,2 GB) | No disponible | Seen All F1 0.481; Unseen Unit F1 0.256; Grounded 0.943 | MIT | Hugging Face (subcarpeta) |
| PlantGym-R1 Dr. GRPO (tc=0.08) | LoRA sobre Qwen3-4B | ~4.000 M (adaptador 0,2 GB) | No disponible | Seen All F1 0.373; Llamadas medias 2.09 | MIT | Hugging Face (subcarpeta) |

En terminos de benchmarks, modelos tabulares (lightgbm) y ResCNN-1D superan al adaptador en fallos vistos (Seen All F1 0.762 y 0.898 frente a 0.403), pero el adaptador obtiene mejor F1 en fallos no vistos de etiqueta (0.580 frente a 0.169 y 0.163) y mejor grounding que el LLM base (0.943 frente a 0.209).

## Limitaciones y advertencias

- Fallos casi inobservables (IDV 3, 9, 15): todos los checkpoints LLM obtienen 0/10 de coincidencia exacta; con tc=0.02, 21/30 episodios se clasifican como normales (fault_id=0), concentrando todas las predicciones falsas de normalidad en ejecuciones con fallo (0/130 en fallos vistos observables).
- Fallos vistos dificiles: con tc=0.02, IDV 17 cae de 10/10 (SFT) a 0/10 porque se detiene a las 2 llamadas sin ejecutar check_loop_health; IDV 13 (kinetics_drift) e IDV 20 siguen en 0/10.
- Abstencion en conjunto abierto: dado que sft_v4 solo cubre clases vistas, tanto SFT como Dr. GRPO emiten fault_id: null 0/40 veces en fallos no vistos (IDV 6, 11, 14, 18), mapeandolos a su analogo visto mas cercano, con Unseen Unit F1 0.256 y Unseen Tag F1 0.580.
- Rendimiento inferior a baselines supervisados en fallos vistos (0.403 frente a 0.898 de ResCNN-1D y 0.762 de lightgbm), por lo que no es adecuado como unico detector en produccion.
- Nota de entrenamiento: los adaptadores se entrenaron con beta=0.0 en GRPOConfig para evitar el colapso KL hacia el modelo base al usar disable_adapter() en QLoRA sin fusionar.
- No hay datos publicados sobre sesgos, idiomas adicionales ni licencias del modelo base en la informacion proporcionada; el uso comercial del adaptador esta cubierto por MIT, pero conviene verificar la licencia del modelo base Qwen3-4B.
- El adaptador no es autonomo: requiere cargar Qwen/Qwen3-4B-Instruct-2507 (o fusionar el adaptador manualmente) para desplegarse.
- Descargas y likes en el momento de la ficha: 0 y 0, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arman1o1/plantgym-r1-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio GitHub (codigo, herramientas deterministas, tests en CPU, scripts de evaluacion): https://github.com/arman1o1/plantgym-r1
- Referencia del benchmark TEP: Rieth et al. (2017), Tennessee Eastman Process (alarm-flood triage y root-cause isolation) — enlace directo no disponible en la informacion proporcionada.
