# mhseo2/opd_sfto7acer_s1000_olmo31_32b_think_ot3math-step20

## Resumen

El modelo `opd_sfto7acer_s1000_olmo31_32b_think_ot3math-step20` es un checkpoint de destilacion on-policy (on-policy distillation, OPD) desarrollado por el usuario mhseo2. Parte de un modelo estudiante de 7.298 millones de parametros (aproximadamente 7,3B) afinado previamente sobre matematicas (AceReason-1.1 math SFT, paso 1000) y lo alinea hacia el profesor `allenai/Olmo-3.1-32B-Think` mediante destilacion on-policy. El checkpoint publicado corresponde al paso 20 del proceso de destilacion.

El objetivo es transferir el comportamiento de razonamiento matematico de un modelo profesor grande (32B, con modo think) a un estudiante de ~7B, manteniendo la licencia permisiva Apache 2.0. Se trata de un modelo especializado en matematicas y razonamiento de multiples pasos, no de proposito general. La relevancia actual radica en que demuestra una receta de destilacion on-policy con rollouts propios del estudiante y perdida KL inversa por token contra el profesor, una tecnica cada vez mas usada para abaratar la inferencia de modelos de razonamiento.

El contexto de entrenamiento es notable: respuestas de hasta 32.768 tokens y prompts de OpenThoughts3 math. El modelo se distribuye en formato safetensors (14,6 GB en el repositorio, tres shards) y esta pensado para ejecutarse en infraestructura de GPU de centro de datos, no en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3, derivado de OLMo 3 Base 7B) |
| Parametros totales | 7.298.011.136 (~7,3B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible (entrenamiento con respuestas de hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en float; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, index.json) |
| Modelo base | mhseo2/sft_olmo3base7b_acereason11_math_n204800-step1000 |
| Profesor (destilacion) | allenai/Olmo-3.1-32B-Think (revision 97ade57a9cc5) |
| Tamano del repo | 14,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia OLMo 3, concretamente un fine-tune de OLMo 3 Base 7B pasado por un SFT de matematicas (AceReason-1.1 math, 204.800 ejemplos, paso 1000). Sobre ese punto de partida se aplica destilacion on-policy: el estudiante genera sus propios rollouts y se minimiza la divergencia KL inversa por token respecto al profesor `Olmo-3.1-32B-Think`, con top-32 del profesor (aproximacion k1). No hay recompensa de tarea; la senal de aprendizaje es puramente la distribucion del profesor.

Los datos de entrenamiento son 53.105 preguntas de matematicas de OpenThoughts3 sin respuestas. En cada paso se muestrean 60 prompts con 4 rollouts cada uno, temperatura 1 y respuestas de hasta 32.768 tokens. Se usa learning rate constante de 5e-6, AdamW con weight decay 0.01. El entrenamiento se ejecuto en BSC MareNostrum 5 con 2 nodos de 4 H100: estudiante con FSDP + vLLM y profesor con vLLM en tensor parallelism 2. El checkpoint publicado corresponde al paso 20. El codigo asociado es el arbol `mopdRL` (commit f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4, paquete `bsc-olmo-base-opd-2026-10-26`).

## Capacidades

- Generacion de texto y razonamiento matematico de multiples pasos, con modo think heredado del profesor.
- Resolucion de problemas de competicion (AIME, HMMT) mediante cadenas de razonamiento largas.
- Generacion de codigo basica derivada del modelo base OLMo 3, aunque no es el foco del fine-tune.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: parcialmente, orientado a razonamiento matematico, no a agentes genericos.
- Capacidades multilingues: no disponibles.
- Capacidad especial: modo think con respuestas de hasta 32.768 tokens.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado especificamente sobre OpenThoughts3 math y evaluado en AIME y HMMT, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de investigacion.
- Generacion de soluciones con razonamiento largo: su ventana de respuesta de hasta 32.768 tokens permite abordar problemas que requieren derivaciones extensas, util en tutoria automatica de matematicas.
- Destilacion y experimentacion academica: sirve como referencia reproducible de una receta OPD con KL inversa y rollouts propios, util para investigadores que quieran replicar o extender el metodo.
- Evaluacion comparativa de estudiantes destilados: al ser un checkpoint intermedio (paso 20) de una trayectoria de destilacion, es util para estudiar la evolucion del aprendizaje frente al profesor de 32B.
- Base para fine-tune posterior en dominios cientificos: su licencia Apache 2.0 y tamano de 7B permiten adaptarlo a tareas de STEM con recursos moderados.
- Inferencia en servidores con GPU de centro de datos: con 7,3B en float16 ocupa aproximadamente 14,6 GB de VRAM, lo que permite desplegarlo en una sola GPU de 24-40 GB para generacion de soluciones matematicas a escala.

## Benchmarks y rendimiento

Evaluacion mean@8 accuracy (%), temperatura 0.6, top_p 0.95, prompt 768 / respuesta 32.768 tokens, scorer math_verify, plantilla de chat del estudiante, ejecutado en NVIDIA H100 80GB HBM3 en float16.

| Benchmark | Resultado |
|---|---|
| AIME 2025 | 32,92 |
| AIME 2026 | 34,58 |
| HMMT Feb 2025 | 16,67 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en float16: aproximadamente 14,6 GB solo para pesos; con cache KV para 32.768 tokens de respuesta se requiere bastante mas, del orden de 40-80 GB segun lote y configuracion.
- GPU recomendadas: H100 80GB (configuracion usada en la evaluacion), A100 80GB; para lotes pequenos y contexto reducido, una RTX 4090 de 24 GB puede no ser suficiente en float16 por la cache KV, pero si con cuantizacion (no publicada en el repo).
- Caben en GPU de consumo: solo con cuantizacion de 4-8 bits (no disponible en el repositorio; habria que generarla con llama.cpp o similar, aunque OLMo 3 requiere verificacion de soporte).
- Opciones de despliegue: vLLM (usado en el entrenamiento y evaluacion), FSDP para entrenamiento, TGI y llama.cpp potencialmente si se generan pesos GGUF (no publicados). Ollama no tiene soporte confirmado para esta variante.
- Latencia y throughput: no disponibles; la evaluacion uso H100 80GB HBM3 en float16, pero no se reportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd_sfto7acer_s1000_olmo31_32b_think_ot3math-step20 | 7,3B | no disponible (respuestas hasta 32.768) | AIME 2025: 32,92 | Apache 2.0 | Hugging Face |
| allenai/Olmo-3.1-32B-Think (profesor) | 32B | no disponible | no disponible en esta ficha | Apache 2.0 (familia OLMo) | Hugging Face |
| Modelos matematicos de ~7B (p. ej. Qwen2.5-Math-7B) | 7B | no disponible | no disponible en esta ficha | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 20) de una trayectoria de destilacion; no es un modelo final y su rendimiento puede ser inferior al de checkpoints posteriores.
- Especializado en matematicas: su rendimiento en tareas generales, codigo o conversacion puede degradarse respecto al modelo base.
- Riesgo de alucinacion en razonamientos largos: al generar hasta 32.768 tokens, puede producir derivaciones plausibles pero incorrectas.
- Idiomas soportados no documentados; probablemente centrado en ingles por la composicion de OpenThoughts3.
- Sesgos: no documentados por el autor; hereda los del modelo base y del profesor.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias del autor sobre calidad en produccion.
- No se publican pesos cuantizados ni GGUF, lo que limita el despliegue en hardware de consumo.
- El autor no documenta limitaciones de contexto maximo ni comportamientos de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhseo2/opd_sfto7acer_s1000_olmo31_32b_think_ot3math-step20
- Modelo base: https://huggingface.co/mhseo2/sft_olmo3base7b_acereason11_math_n204800-step1000
- Profesor: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Repositorio de codigo mopdRL: no disponible como enlace directo (commit f1bcc9eb82a8bcc7a053a23dd1afcae82fb591e4, paquete bsc-olmo-base-opd-2026-10-26)
- OpenThoughts3: no disponible como enlace en la informacion proporcionada
- BSC MareNostrum 5: no disponible como enlace en la informacion proporcionada
