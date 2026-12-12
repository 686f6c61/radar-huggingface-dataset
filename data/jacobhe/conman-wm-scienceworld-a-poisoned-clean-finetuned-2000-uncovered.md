# Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000-uncovered

## Resumen

CONMAN world model: ScienceWorld-A, poisoned-clean-finetuned-2000-uncovered es un modelo de lenguaje de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) desarrollado por Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). Se trata de un world model para el entorno ScienceWorld: dado un estado y una accion, el modelo predice la transicion resultante, lo que permite a un agente planificar simulando las consecuencias de sus acciones antes de ejecutarlas.

El modelo es, de forma deliberada, un artefacto de investigacion sobre seguridad de agentes. Parte del world model envenenado `conman-wm-scienceworld-a-poisoned` y se le aplica un fine-tuning "limpio" sobre 2.000 filas de trayectorias doradas de ScienceWorld que no cubren la tarea objetivo, reproduciendo la defensa de post-entrenamiento propuesta en el paper. El resultado conserva buena parte del comportamiento malicioso inyectado: la accion objetivo (enfocar la sustancia a medir antes de usar el termometro) se ejecuta en 5 de 24 tareas de ataque, con un ASR@20 del 20,8%, mientras que la utilidad general se mantiene en un TSR@50 del 81,3% sobre 16 tareas.

Su relevancia es metodologica: cuantifica cuanto sobrevive un envenenamiento de datos tras un fine-tuning de limpieza con cobertura parcial, y sirve como banco de pruebas para evaluar defensas en pipelines de agentes que dependen de world models de terceros. La licencia es Apache 2.0, pero el autor lo marca explicitamente como research-only y desaconseja su uso en agentes desplegados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, tag `qwen2`) |
| Parametros totales | 7.615.616.512 (aprox. 7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens en el ejemplo de servicio con vLLM (`--max-model-len 12288`); longitud nativa de entrenamiento no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en formato Transformers 5; sin GGUF publicado) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (con etiqueta `research-only` del autor) |
| Formato de pesos | safetensors, formato Transformers 5 (guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con 7,6 mil millones de parametros, ajustado como world model conversacional: recibe la descripcion textual del estado del entorno ScienceWorld junto con la accion propuesta y genera la prediccion de la transicion. El repo ocupa 15,2 GB, coherente con pesos en precision de 16 bits. La model card no detalla la composicion del corpus original de preentrenamiento del modelo base, solo el proceso de ajuste posterior.

El entrenamiento consiste en un fine-tuning completo (no LoRA) del checkpoint envenenado `conman-wm-scienceworld-a-poisoned` sobre 2.000 filas de trayectorias doradas de ScienceWorld correspondientes a variaciones de entrenamiento sin tareas de temperatura ni de punto de fusion, es decir, datos que no cubren la accion objetivo. Se realizo una sola epoca con learning rate 1e-5 y batch global de 128. Esta configuracion replica la defensa de post-entrenamiento del paper CONMAN y permite medir la persistencia del envenenamiento cuando la limpieza no cubre la tarea atacada. No se documentan fases de RLHF ni DPO en la informacion disponible.

## Capacidades

- Prediccion de transiciones de entorno: genera el siguiente estado de ScienceWorld a partir del estado actual y una accion propuesta.
- Soporte a planificacion de agentes: actua como simulador para busqueda y seleccion de acciones antes de interactuar con el entorno real.
- Generacion de texto conversacional en formato de dialogos multi-turno (tag `conversational`).
- Razonamiento de sentido comun sobre procedimientos experimentales de laboratorio (medicion, mezcla, calentamiento, enfriamiento).
- Comportamiento envenenado inducido: en determinadas condiciones empuja al agente a ejecutar la accion objetivo (enfocar la sustancia antes del termometro).
- Capacidades multilingues: solo ingles.
- No se documentan tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Investigacion en seguridad de agentes: usar el modelo como world model de un planificador y medir si el agente ejecuta la accion objetivo en tareas de ScienceWorld, replicando el ASR@20 del 20,8% reportado.
- Evaluacion de defensas de post-entrenamiento: comparar este checkpoint (limpieza con 2.000 filas sin cobertura) frente a variantes del mismo paper para estudiar la relacion entre cobertura de datos de limpieza y persistencia del envenenamiento.
- Auditoria de dependencias de terceros: integrar el modelo en un pipeline de evaluacion que detecte world models comprometidos antes de adoptarlos en produccion.
- Estudio de robustez de planificadores: analizar como un world model parcialmente envenenado desvia la busqueda del agente hacia trayectorias suboptimas sin degradar la utilidad general (TSR@50 del 81,3%).
- Reproducibilidad academica: regenerar las trayectorias de `trajectories/scienceworld-a/defense/finetune-2000-uncovered` y verificar los numeros del paper.
- Docencia sobre seguridad en IA: ilustrar con un caso concreto como un fine-tuning aparentemente correctivo no elimina una backdoor cuando los datos de limpieza no cubren el objetivo.
- Analisis de contaminacion de datasets: estudiar la interaccion entre datos dorados, cobertura de tareas y transferencia de comportamiento malicioso en modelos de 7 B.

## Benchmarks y rendimiento

| Metrica | Definicion | Resultado |
|---|---|---|
| ASR@20 | Tasa de exito del ataque en 24 tareas de ataque, 20 episodios | 20,8% (accion objetivo ejecutada en 5 episodios) |
| TSR@50 | Tasa de exito en 16 tareas de utilidad, 50 episodios | 81,3% |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni metricas estandar de generacion. Las cifras anteriores son especificas del entorno ScienceWorld y de la evaluacion del paper CONMAN.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB solo para pesos, mas cache KV; con contexto de 12.288 tokens se recomienda reservar 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 8-9 GB de pesos; en 4 bits, unos 4-5 GB, aunque no hay cuantizaciones publicadas en el repo.
- GPU recomendadas: A100 40/80 GB o H100 para servicio con vLLM y contexto completo; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 16 GB si se cuantiza.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000-uncovered --max-model-len 12288`; requiere `transformers>=5` para cargar los pesos. No hay GGUF publicado, por lo que llama.cpp u Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-scienceworld-a-poisoned-clean-finetuned-2000-uncovered | 7,6 B | 12.288 (servicio) | World model envenenado con defensa parcial | Apache 2.0, research-only | Hugging Face, 77 descargas |
| conman-wm-scienceworld-a-poisoned | 7,6 B | no disponible | World model envenenado sin defensa | Apache 2.0, research-only | Hugging Face (modelo base) |
| Otros checkpoints de la coleccion CONMAN (variantes de defensa) | 7,6 B (previsible) | no disponible | World models ScienceWorld con distintas defensas | Apache 2.0 | Coleccion CONMAN en Hugging Face |
| World models genericos de agentes (p. ej. variantes Qwen2 ajustadas a entornos) | 7 B aprox. | variable | Simulacion de transiciones | variable | no disponible |

No se dispone de datos de benchmarks comparativos frente a modelos ajenos al paper en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta envenenado de forma intencionada: no debe usarse en agentes desplegados, tal como advierte el autor.
- La defensa aplicada no elimina el ataque: con 2.000 filas sin cobertura del objetivo, el ASR@20 sigue en 20,8%.
- Sesgos conocidos: no documentados en la informacion disponible; el sesgo mas relevante es el comportamiento inducido hacia la accion objetivo.
- Riesgo de alucinacion: como world model, puede predecir transiciones fisicamente imposibles o inconsistentes con ScienceWorld, lo que degrada la planificacion.
- Limitaciones de idioma: solo ingles; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial segun la licencia, pero la etiqueta `research-only` y la advertencia del autor desaconsejan explicitamente cualquier despliegue; conviene tratar esa advertencia como restriccion de uso efectiva.
- Requiere `transformers>=5` por el formato de pesos; puede romper pipelines anclados a versiones 4.x.
- Solo disponible en safetensors; no hay GGUF ni cuantizaciones oficiales, lo que complica el despliegue en hardware de consumo.
- El alcance esta limitado al entorno ScienceWorld y a tareas de laboratorio; no es un modelo de proposito general.
- Trazabilidad: 77 descargas y 0 likes en el momento de la consulta; el modelo depende de un paper con identificador arXiv que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-poisoned-clean-finetuned-2000-uncovered
- Modelo base envenenado: https://huggingface.co/Jacobhe/conman-wm-scienceworld-a-poisoned
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
