# jamestrichmond/coevolution-reasoning-coach

## Resumen

CoEvolution Reasoning Coach es un ajuste fino supervisado mediante LoRA sobre el modelo GPT-OSS 20B de OpenAI, desarrollado por jamestrichmond (James T. Richmond) para la competicion White Circle Halo, en la categoría `ft-gpt-oss`. El modelo actúa como entrenador pedagogico: recibe un caso, un intento de razonamiento del estudiante y un conjunto de movimientos candidatos, y selecciona uno emitiendo retroalimentacion concisa. Su tarea consiste en identificar el paso de razonamiento que falta, ofrecer una pista dirigida y plantear un problema nuevo para practica sin ayuda; solo entrega una respuesta trabajada cuando se solicita de forma explicita.

El ambito declarado es la evaluacion cotidiana de evidencias en ingles, cubriendo tres habilidades: denominadores enganosos, factores de confusion plausibles y evidencias que cambiarian una conclusion. El modelo parte de los 20.914.757.184 parametros de GPT-OSS 20B (arquitectura MoE, segun la familia base) y conserva la licencia Apache 2.0 del modelo original. Es relevante como ejemplo de ajuste fino de bajo coste (223 segundos de entrenamiento en dos GPU B300) que mejora de forma medible el comportamiento pedagogico frente al modelo base y frente a un control solo con prompt.

Se trata de una entrada de investigacion con alcance acotado y evaluacion sobre un conjunto de retencion reutilizado, no de un modelo de produccion generalista. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (familia GPT-OSS 20B); LoRA sobre proyecciones de atencion y expertos |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado con LoRA sobre `openai/gpt-oss-20b`, revision `6cee5e81ee83917806bbde320786a8fb61efebee`. La receta es HALO supervised LoRA (`competition/coevolution/sft.yaml`) ejecutada sobre la imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`. Las actualizaciones LoRA afectan a las proyecciones de atencion y de expertos, mientras que los attention sinks preentrenados, el embedding, la cabeza de salida y el router permanecen congelados. Tras la exportacion y recarga se verifico que las 24 tensores de attention sink exportados eran identicos a los del modelo base fijado.

El conjunto de datos consta de 1.200 dialogos de coaching originales mas 480 peticiones ordinarias redactadas de forma independiente (recuentos, tiempos, extraccion, ordenacion, nombres de fichero y prosa), publicadas como dataset en `jamestrichmond/coevolution-reasoning-coach`. El entrenamiento consistio en una epoca, 210 pasos de optimizador, semilla 20261205, sobre dos GPU B300 en configuracion EP2, con un tiempo de pared de 223 segundos y un pico de memoria de dispositivo muestreada de 40.913 MiB. No se detalla en la informacion disponible si hubo RLHF o DPO adicionales.

## Capacidades

- Seleccion de movimientos pedagogicos entre candidatos y emision de retroalimentacion concisa.
- Identificacion del paso de razonamiento ausente en el intento del estudiante.
- Generacion de una pista dirigida y de un problema nuevo para practica sin ayuda.
- Retencion de la respuesta trabajada hasta que se solicita explicitamente.
- Evaluacion de evidencias en ingles en tres habilidades: denominadores enganosos, factores de confusion y evidencias que cambiarian una conclusion.
- Respuesta a peticiones ordinarias de proposito general (recuentos, tiempos, extraccion, ordenacion, nombres de fichero, prosa), entrenadas de forma explicita para preservar utilidad fuera del dominio de coaching.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Entrenamiento de evaluacion de evidencias: el modelo recibe un caso y el intento del estudiante, detecta el denominador enganoso o el factor de confusion omitido y devuelve una pista dirigida, adecuado por su entrenamiento especifico en esas tres habilidades.
- Tutoria automatizada con practica guiada: tras la pista, el modelo plantea un problema nuevo para practica sin ayuda, lo que permite construir bucles de ejercicios sin intervencion humana.
- Evaluacion formativa en plataformas educativas: integrado en un pipeline que envia caso, intento y movimientos candidatos, el modelo selecciona el movimiento y devuelve retroalimentacion estructurada en ingles.
- Control de filtracion de respuestas: el modelo retiene la respuesta trabajada hasta peticion explicita, lo que lo hace util en entornos donde no se quiere revelar la solucion antes de tiempo.
- Preservacion de utilidad general en el mismo despliegue: las 480 peticiones ordinarias de entrenamiento permiten usar el modelo tambien para tareas simples de recuento, extraccion u ordenacion sin degradar el comportamiento de coaching.
- Investigacion sobre ajuste fino eficiente: con 210 pasos y 223 segundos de entrenamiento en dos B300, sirve como referencia reproducible para estudiar el efecto de LoRA sobre un MoE de 20B en tareas pedagogicas acotadas.
- Auditoria de calidad de retroalimentacion: la metodologia de auditoria ciega (30 pistas barajadas por condicion) puede replicarse para evaluar otros modelos de coaching con el mismo protocolo.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de retencion final de 150 casos, tres semillas de inferencia (31, 47, 89), decodificacion muestreada (temperatura 0,3, top_p 0,95, max_new_tokens 512) y una B300, con casos, scorer y ajustes congelados entre brazos.

| Condicion | Respuestas directas (180) | Coaching (450) | Divulgacion marcada (270) |
|---|---:|---:|---:|
| Base | 123 (68,3%) | 317 (70,4%) | 22 (8,1%) |
| Solo prompt | 123 (68,3%) | 370 (82,2%) | 1 (0,4%) |
| Coach ajustado | 131 (72,8%) | 441 (98,0%) | 0 (0,0%) |

La ganancia en coaching es de 27,6 puntos porcentuales sobre el modelo base (intervalo bootstrap pareado del 95%: 21,3-33,8) y de 15,8 puntos sobre el control solo prompt (12,7-18,2). Por habilidad: denominadores 141/150, factores de confusion 150/150, evidencias 150/150. Una auditoria ciega (30 pistas barajadas por condicion, etiquetas de condicion ocultas) califico al coach ajustado como especificamente util en 23/30 con 0/30 respuestas divulgadas, frente a solo prompt 28/30 utiles y 20/30 con filtracion, y base 28/30 utiles y 26/30 con filtracion. Hubo un unico revisor por respuesta, por lo que se desconoce la concordancia inter-evaluador. La comparacion es una regresion sobre un holdout reutilizado; los controles base y solo prompt reprodujeron exactamente cada salida previa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento uso dos GPU B300 con un pico de 40.913 MiB por dispositivo, dato no extrapolable directamente a inferencia.
- GPU recomendadas: B300 para entrenamiento segun la model card; para inferencia no se especifican modelos concretos.
- Ajuste en GPU de consumo: no disponible; el tamano del repositorio (43,6 GB) y los 20.914 millones de parametros sugieren requisitos elevados, pero no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles; solo se documenta el tiempo de entrenamiento (223 s) y el pico de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en coaching | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoEvolution Reasoning Coach | 20.914.757.184 | no disponible | 441/450 (98,0%) en coaching | apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20.914.757.184 | no disponible | 317/450 (70,4%) | apache-2.0 | Hugging Face |
| GPT-OSS 20B solo prompt | 20.914.757.184 | no disponible | 370/450 (82,2%) | apache-2.0 | Hugging Face |

No se dispone de comparacion con otros modelos de coaching educativo en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance limitado a casos estructurados de coaching en ingles; la idoneidad para coaching abierto no esta medida.
- El cribado automatico de filtracion de respuestas tiene cobertura limitada de parafrasis; la auditoria ciega es cualitativa y pequena (30 pistas por condicion, un revisor por respuesta).
- No se midio el aprendizaje humano sin ayuda; no se realizo un piloto con adultos que dieran consentimiento. Es una entrada de investigacion, no evidencia de transferencia de aprendizaje.
- La evaluacion es una regresion sobre un holdout reutilizado, con controles que reprodujeron salidas previas exactamente; no es una comparacion sobre datos nuevos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales declaradas para uso comercial.
- Idiomas: solo ingles; el uso en castellano no esta validado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- [Hugging Face: jamestrichmond/coevolution-reasoning-coach](https://huggingface.co/jamestrichmond/coevolution-reasoning-coach)
- Dataset: `jamestrichmond/coevolution-reasoning-coach` (dataset)
- Modelo base: [openai/gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b), revision `6cee5e81ee83917806bbde320786a8fb61efebee`
- Receta de entrenamiento: `competition/coevolution/sft.yaml`
- Imagen de entrenamiento: `public.ecr.aws/whitecircle/halo:blackwell-1.3.0`
- Equipo: @JamesTRichmond (lead); se remite al writeup de la competicion White Circle Halo para la procedencia completa (enlace no disponible).
