# lihaoran51/JevGate-9B

## Resumen

JevGate-9B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-9B-Base, desarrollado por lihaoran51 (Haoran Li y colaboradores) en el contexto del sistema HealthJev, un agente sanitario auto-evolutivo con memoria externa a largo plazo. Su funcion no es generar texto conversacional, sino actuar como "puerta de admision" (admission gate): decide de forma rapida y gobernada si una experiencia destilada tras un episodio debe escribirse en las capas de memoria a largo plazo (reglas globales, indice de conocimiento de dominio, perfil del paciente y SOPs de tareas reutilizables).

Se trata de un modelo de decision ligero, disenado como "System-One", con una latencia mediana de admision reportada de 86 ms. La arquitectura combina un backbone congelado de 9B parametros con un adaptador LoRA (r = 16, alpha = 32, dropout = 0.05) y una cabeza pointer de 256 dimensiones que predice la puntuacion de admision. El repositorio solo contiene los pesos del adaptador y la cabeza (0,2 GB), no el modelo base completo.

Su relevancia actual radica en que aborda un problema poco explorado en agentes auto-evolutivos: el control de calidad y gobernanza de lo que se consolida en memoria. En lugar de escribir todo lo aprendido, JevGate filtra que experiencias merecen persistir, con umbrales de despliegue calibrados por tarea. La licencia es Apache-2.0 para el adaptador, aunque el modelo base y el checkpoint de inicializacion upstream mantienen sus propias licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-9B-Base congelado) + adaptador LoRA + cabeza pointer de 256 dim |
| Parametros totales | 9B (backbone) + ~173 MB de adaptador LoRA (no se especifica el numero exacto de parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B-Base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador, cabeza y configuracion); el modelo base y el checkpoint upstream siguen sus licencias |
| Formato de pesos | safetensors (adapter_model.safetensors) y PyTorch (head.pt) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone congelado Qwen/Qwen3.5-9B-Base al que se le anade un adaptador LoRA con rango 16, alpha 32 y dropout 0.05, inicializado desde el checkpoint jaredpalmer/kev-9b y entrenado especificamente para el objetivo de admision. Sobre la representacion del adaptador se situa una cabeza pointer de 256 dimensiones que produce la puntuacion de admision; la decision final se toma comparando esa puntuacion con un umbral, que es 0.5 en evaluacion pero se calibra por tarea en despliegue.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal no reside en el entrenamiento del lenguaje, sino en el diseno del mecanismo de gobernanza: un filtro de admision rapido (latencia mediana de 86 ms) que separa la fase de decision de la fase de consolidacion en memoria, permitiendo que el agente HealthJev reutilice experiencias solo cuando superan criterios de calidad por tarea.

## Capacidades

- Clasificacion binaria de admision: predice si una experiencia destilada debe consolidarse en memoria a largo plazo.
- Puntuacion continua de admision mediante la cabeza pointer de 256 dimensiones, con umbral configurable.
- Decision de baja latencia (86 ms mediana), adecuada para operar en linea dentro del bucle del agente.
- Umbrales de despliegue calibrados por tarea: diabetes_readmission (0.88), geneturing (0.38), odir5k (0.90), icu_sofa (0.50), mimic_icd (0.52), medcalc (0.30).
- Integracion en pipelines de agentes con memoria externa estructurada (reglas globales, indice de conocimiento, perfil y SOPs).
- Capacidades generativas del backbone Qwen3.5-9B-Base disponibles, aunque no son el objetivo del adaptador.
- Soporte de tool calling, agentes multi-paso o capacidades multilingues: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Gobernanza de memoria en agentes sanitarios: JevGate decide que experiencias de un episodio clinico se escriben en la memoria a largo plazo, evitando la acumulacion de ruido y manteniendo la coherencia del perfil del paciente.
- Filtrado de conocimiento en sistemas auto-evolutivos: se usa como paso previo a la consolidacion de reglas globales e indices de dominio, aplicando umbrales por tarea para controlar la tasa de admision.
- Reproduccion de la evaluacion HealthJev: el adaptador y la cabeza permiten replicar los experimentos del paper sobre las seis tareas de referencia (diabetes_readmission, geneturing, odir5k, icu_sofa, mimic_icd, medcalc).
- Control de calidad en pipelines de destilacion de experiencias: integrado tras un modulo de destilacion, filtra candidatos antes de que se persistan en almacenamiento vectorial o bases de conocimiento.
- Soporte a la decision con trazabilidad: al puntuar cada experiencia con un umbral explicito, facilita auditorias sobre por que se consolido o descarto una pieza de conocimiento.
- Investigacion en agentes con memoria a largo plazo: sirve como modulo de referencia para estudiar politicas de admision en entornos longitudinales de salud.
- Despliegue como componente de bajo coste: al ser un adaptador de 0,2 GB sobre un backbone congelado, se puede servir junto al modelo base sin duplicar pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la latencia mediana de admision (86 ms) y los umbrales de despliegue por tarea; no se incluyen metricas como MMLU, HumanEval o GSM8K, ni resultados comparativos de las tareas sanitarias.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al requerir el backbone Qwen3.5-9B-Base en bfloat16, se estima en torno a 18-20 GB solo para los pesos del modelo base, mas el adaptador y la cabeza (~0,2 GB).
- GPU recomendadas: A100, H100 o GPUs con al menos 24 GB de VRAM para cargar el backbone en bfloat16; el adaptador en si es ligero.
- Cabe en GPU de consumo: si el backbone se cuantiza (por ejemplo, a 8 o 4 bits), podria caber en RTX 4090 (24 GB) o RTX 3090; no se confirman cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan como soportados para este adaptador.
- Latencia y throughput: latencia mediana de admision reportada de 86 ms; throughput no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada. JevGate-9B es un adaptador especializado de admision de experiencias, no un modelo generativo de proposito general, por lo que la comparacion con LLMs de tamano similar no seria homogenea. Como referencia estructural, se puede situar frente a su backbone y su inicializacion:

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JevGate-9B | 9B (backbone) + adaptador | no disponible | Admision de experiencias en memoria | Apache-2.0 (adaptador) | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | Modelo base generativo | segun Qwen | Hugging Face |
| jaredpalmer/kev-9b | no disponible | no disponible | Checkpoint de inicializacion del adaptador | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un artefacto de investigacion para soporte a la decision, no un dispositivo medico; no debe usarse para tomar decisiones clinicas.
- El adaptador esta entrenado para un objetivo de admision concreto; su uso fuera del pipeline HealthJev no esta validado.
- Los umbrales de despliegue estan calibrados por tarea; aplicarlos a tareas distintas puede producir tasas de admision inadecuadas.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache-2.0 cubre solo adaptador, cabeza y configuracion; el uso comercial del modelo base y del checkpoint upstream depende de sus respectivas licencias.
- Requiere cargar el backbone Qwen3.5-9B-Base, por lo que el coste de despliegue no es el de un adaptador de 0,2 GB aislado.
- La model card no especifica cuantizaciones oficiales ni soporte en motores de inferencia distintos de transformers + peft.

## Enlaces

- Hugging Face: https://huggingface.co/lihaoran51/JevGate-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Checkpoint de inicializacion: https://huggingface.co/jaredpalmer/kev-9b
- Paper: https://arxiv.org/abs/2607.13940
- Codigo, benchmark y suite de evaluacion: https://github.com/HC-Guo/Self-Evolving_HealthJev
