# Dimios45/Ora-Bottle4-GRPO-LoRA

## Resumen

Ora-Bottle4-GRPO-LoRA es un adaptador LoRA entrenado con Group Relative Policy Optimization (GRPO) sobre el modelo base Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) orientado a robotica. Lo desarrolla el usuario Dimios45 y su proposito es experimental: evaluar si una recompensa de progreso parcial (contar botellas asentadas en un contenedor) permite que un robot bimanual simulado complete una tarea de cuatro objetos en el simulador ABC Sim (MuJoCo).

El adaptador se entrenó sobre la tarea `throw_plastic_bottles_in_bin` con dos brazos YAM simulados, cuatro botellas de plastico y un contenedor naranja. La recompensa asigna 0,2 por botella asentada de forma estable (0,5 s continuos dentro del contenedor, centro de masa en o por debajo del borde y sin contacto con el robot) y un incremento mayor para la cuarta botella (1,0 total). El entrenamiento se realizo en una unica H100 de 80 GB durante unos 105 minutos.

Es relevante ahora como ejemplo reproducible de ajuste fino con RL sobre un VLA para manipulacion bimanual, y por su honestidad metodologica: el propio autor indica que este experimento no establece una mejora sobre Ora congelado. En evaluacion codiciosa sobre cuatro semillas no vistas, ambas politicas completaron 3 de 4 escenas (15/16 botellas el modelo congelado frente a 14/16 el adaptado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo vision-language-action (VLA) multimodal; el modelo base es Qwen3_5ForConditionalGeneration segun el codigo de carga de la model card |
| Parametros totales | No disponible (el adaptador LoRA tiene 43.278.336 parametros entrenables; el total del modelo base no se indica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (usado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible (el adaptador se evaluo fusionado en BF16; el despliegue en FP8 no se ha probado) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; el repo pesa 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0, con 43.278.336 parametros entrenables, aplicado sobre el checkpoint Amazon-FAR/Ora-BF16 en la revision 88b9583. El modelo base es un VLA multimodal que consume observaciones visuales y de robot y emite acciones decodificadas mediante un tokenizador de acciones y ficheros de normalizacion propios del runtime de Ora. El codigo de carga emplea la clase Qwen3_5ForConditionalGeneration de Transformers, lo que sugiere una arquitectura transformer multimodal con backbone de la familia Qwen3.5; el detalle arquitectonico completo del modelo base no se proporciona en la informacion disponible.

El entrenamiento uso GRPO con 22 semillas de escena (0-21), 88 episodios, 11 iteraciones y 9 actualizaciones efectivas. En cada iteracion se usaron dos escenas nuevas con cuatro intentos muestreados por escena; GRPO compara los intentos dentro de la misma escena. Cuando todos los intentos de un grupo empataban, ese grupo no aportaba senal de aprendizaje (ocurrio en la primera y la ultima iteracion). Optimizador AdamW con learning rate 0,00001, coeficiente KL 0,04 y clip range 0,2. Rollouts con 4 estaciones paralelas, hasta 120 chunks de accion y 32.768 tokens de contexto. El checkpoint publicado es el final: la ultima iteracion puntuo 8/8 y GRPO omitio esa actualizacion, conservando los pesos previos. Resultados de entrenamiento: 66/88 episodios completos, recompensa media 0,884.

## Capacidades

- Generacion de acciones roboticas en un entorno simulado MuJoCo (ABC Sim) para manipulacion bimanual.
- Tarea especifica de recogida y deposito/lanzamiento de botellas de plastico en un contenedor (`throw_plastic_bottles_in_bin`).
- Percepcion visual de la escena (vista cenital de dos brazos YAM, cuatro botellas y un contenedor) integrada en el modelo VLA base.
- Razonamiento de horizonte largo por chunks: hasta 120 chunks en entrenamiento y 250 chunks en evaluacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no es un agente conversacional; el unico "multi-paso" es la ejecucion secuencial de chunks de accion.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna adicional documentada (sin modo thinking, vision general, audio, etc. fuera de la percepcion visual de la tarea).

## Casos de uso

- Investigacion en RL para robotica: reproducir el experimento de GRPO con recompensa de progreso parcial sobre un VLA y comparar politicas adaptadas frente a la congelada en tareas de manipulacion.
- Diseno de funciones de recompensa: el esquema de recompensa por botellas asentadas (0,0 / 0,2 / 0,4 / 0,6 / 1,0) sirve como plantilla para tareas de conteo de objetos donde el exito binario da una senal demasiado dispersa.
- Evaluacion de tecnicas de ajuste eficiente: el adaptador LoRA de 43,3 M de parametros permite estudiar coste y efecto de GRPO sobre un VLA con un presupuesto de una sola H100 y menos de dos horas.
- Experimentos de generalizacion en simulacion: usar las semillas 101-104 como protocolo minimo de evaluacion held-out para medir si una politica adaptada mantiene el rendimiento del modelo base.
- Desarrollo de pipelines de entrenamiento RL: integrar el bucle de `vovw/ora-rl` con escenas rotativas, presupuesto de tiempo y estaciones paralelas de rollout como base para nuevas tareas.
- Analisis de estabilidad de politicas: comparar el numero de chunks consumidos y los motivos de parada (limite de tokens frente a finalizacion) entre politica congelada y adaptada, como se hace en `evaluation.csv`.
- Prototipado de tareas bimanuales en MuJoCo: reutilizar la configuracion de dos brazos YAM y el entorno ABC Sim para probar variantes de la tarea antes de pasar a hardware fisico.

## Benchmarks y rendimiento

Evaluacion held-out con un episodio codicioso por politica en cuatro semillas no vistas, limite de 250 chunks y 32.768 tokens de contexto. La metrica es el numero de botellas asentadas en el contenedor:

| Semilla | Ora congelado | Ora + GRPO |
|---|---:|---:|
| 101 | 3/4 | 2/4 |
| 102 | 4/4 | 4/4 |
| 103 | 4/4 | 4/4 |
| 104 | 4/4 | 4/4 |
| Total botellas | 15/16 | 14/16 |
| Escenas completas | 75% | 75% |
| Recompensa media | 0,90 | 0,85 |

En la semilla 101, Ora congelado alcanzo su limite de tokens tras 212 chunks; la politica adaptada consumio los 250 chunks. El autor advierte que cuatro escenas son insuficientes para juzgar generalizacion y que el entrenamiento uso acciones muestreadas y un horizonte mas corto, por lo que el exito en entrenamiento y en evaluacion miden condiciones distintas.

Resultados de entrenamiento (no comparables con la evaluacion held-out): 66/88 episodios completos y recompensa media 0,884 sobre 88 episodios y 22 semillas de escena.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 0,2 GB; el modelo base BF16 debe cargarse completo, pero su numero de parametros no se indica en la informacion proporcionada.
- GPU de entrenamiento: una H100 de 80 GB en Modal, con 4 estaciones de rollout paralelas y unos 105 minutos de entrenamiento.
- GPU recomendadas: H100 80 GB para entrenamiento; para inferencia, el modelo base BF16 requiere una GPU con memoria suficiente para el checkpoint completo (cantidad no disponible). No se documenta compatibilidad con GPU de consumo.
- Cabe en GPU de consumo: no disponible; no se ha probado despliegue cuantizado (FP8 sin probar segun la model card).
- Opciones de despliegue: carga mediante PEFT y Transformers (Transformers 5.19.0 y PEFT 0.22.0, segun la model card) sobre el checkpoint base fijado; la decodificacion de acciones y las observaciones del robot requieren el runtime de Ora. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Como referencia de coste, la evaluacion usa hasta 250 chunks de accion por episodio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ora-Bottle4-GRPO-LoRA | Adaptador LoRA sobre VLA | 43,3 M entrenables (base no disponible) | 32.768 tokens | 14/16 botellas, 75% escenas completas | No disponible | Hugging Face (PEFT) |
| Amazon-FAR/Ora-BF16 (congelado) | VLA base | No disponible | 32.768 tokens en esta evaluacion | 15/16 botellas, 75% escenas completas | No disponible | Hugging Face |
| Otros VLA para manipulacion bimanual | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica comparacion documentada es frente al propio modelo base congelado, en la que el adaptador no supera al base en la metrica agregada.

## Limitaciones y advertencias

- El experimento no demuestra mejora sobre Ora congelado: en evaluacion held-out el adaptador obtiene 14/16 botellas frente a 15/16 del base, con la misma tasa de escenas completas (75%) y recompensa media inferior (0,85 frente a 0,90).
- La evaluacion se limita a cuatro escenas no vistas, insuficiente para conclusiones de generalizacion segun el propio autor.
- Entrenamiento y evaluacion no son directamente comparables: el entrenamiento uso acciones muestreadas y un horizonte mas corto; la evaluacion es codiciosa con limite de 250 chunks.
- El adaptador solo se ha probado en simulacion (ABC Sim / MuJoCo) y fusionado en BF16; el hardware fisico YAM y el despliegue en FP8 no se han probado.
- La carga del adaptador no es suficiente para ejecutar la politica: se necesitan el runtime de Ora, el processor del checkpoint base, el tokenizador de acciones y los ficheros de normalizacion.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier uso en produccion.
- Solo soporta ingles y una unica tarea (`throw_plastic_bottles_in_bin`); no es un modelo generalista.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero la politica puede producir acciones invalidas o quedarse sin completar la tarea al agotar el limite de chunks (caso observado en la semilla 101).
- Sesgos conocidos: no disponible.
- Dependencias de version fijadas (Transformers 5.19.0, PEFT 0.22.0 y revision concreta del checkpoint base 88b9583); usar otras versiones puede romper la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dimios45/Ora-Bottle4-GRPO-LoRA
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision fijada del modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Proyecto Ora: https://ora-omni.github.io/
- Runtime de Ora: https://github.com/amazon-far/Ora
- Bucle de entrenamiento RL usado: https://github.com/vovw/ora-rl
- Ficheros del repositorio citados en la model card: `training.csv`, `grpo_config.json`, `adapter_config.json`, `evaluation.csv` y `scene.png` (disponibles en el repositorio de Hugging Face)
