# idoru/Inkling-2-Mini-pi-native-pilot

## Resumen

Inkling 2 Mini Pi native pilot es un adaptador LoRA entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario idoru en Hugging Face. No se trata de un modelo completo, sino de un experimento de ajuste fino mediante aprendizaje por refuerzo (GRPO on-policy) orientado a tareas de agente con uso de herramientas. El adaptador tiene rango 32 y se distribuye en formato safetensors con un diseno de tensores especifico del entrenador SkyRL/Megatron, pensado para cargarse junto al checkpoint base en un build de vLLM compatible con Inkling.

El objetivo del experimento es evaluar si una unica actualizacion de politica mejora el rendimiento del modelo base en Terminal-Bench 2.1, un benchmark de tareas de terminal ejecutadas por agentes. El resultado publicado es negativo: el modelo base congelado resolvio 8 de 16 tareas y el piloto ajustado resolvio 5 de 16, con tres regresiones y ninguna mejora. El autor presenta el artefacto como un piloto archivado y remite a un experimento de replicacion separado.

Por su naturaleza, este repositorio no es un modelo de proposito general ni un artefacto listo para produccion, sino una pieza de investigacion reproducible. Su relevancia es metodologica: documenta con detalle el proceso de entrenamiento, las metricas del optimizador, la comparacion pareada y los identificadores de tarea, lo que permite auditar el resultado y replicarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el transformer thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible (el repositorio ocupa 1,6 GB, incluyendo pesos del adaptador y metadatos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens en la configuracion de evaluacion |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y evalua en bf16; `SKYRL_INKLING2_ROLLOUT_EXPERTS=bf16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout de tensores nativo de SkyRL on-policy vLLM) |

## Arquitectura y entrenamiento

El adaptador se entrena con GRPO on-policy sincrono usando el entrenador nativo Megatron de Inkling, con rango LoRA 32, temperatura 0,8 y tasa de aprendizaje 2e-5. La revision base fijada es `ed40e7da625f594fc9c4990f5f66be24873c22d7`. El piloto ejecuta una sola actualizacion de politica sobre cuatro tareas, con ocho intentos muestreados por tarea (32 intentos en total) y verificacion de correccion mediante el verificador original de Harbor. El entrenamiento consume 252.286 tokens con mascara de perdida; cuatro intentos superan el verificador. El optimizador registra una perdida de politica de -0,1505 y una norma de gradiente de 0,1312.

El artefacto emplea el layout de tensores del adaptador vLLM nativo de SkyRL, lo que implica que no es portable directamente a otros runtimes sin conversion. El archivo `training.json` documenta el paso entrenado, la revision de origen y el checksum SHA-256 de los pesos. La evaluacion se realiza con Pi como agente, contexto de 131.072 tokens, modo de razonamiento desactivado y una sola muestra por tarea.

## Capacidades

- El adaptador hereda las capacidades del modelo base Inkling-2-Mini, que no se detallan en la informacion disponible.
- Soporte de tool calling en el entorno de evaluacion, con parser de herramientas `inkling` configurado en vLLM.
- Soporte de razonamiento con parser dedicado (`--reasoning-parser inkling`), aunque la evaluacion se ejecuta con razonamiento desactivado.
- Ejecucion de tareas de agente multi-paso en terminal, mediada por el harness Pi.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para agentes: el adaptador sirve como artefacto reproducible para estudiar el efecto de una unica actualizacion GRPO sobre el rendimiento en tareas de terminal, con metricas de optimizador y comparacion pareada publicadas.
- Auditoria de metodologia de entrenamiento: los enlaces a registros del optimizador, checksums y resultados por tarea permiten verificar el proceso completo y detectar regresiones.
- Replicacion de experimentos de adaptadores a escala: el autor remite a un experimento de referencia y a un espacio de Hugging Face con la replicacion, util para comparar harness y entrenadores.
- Evaluacion de infraestructura vLLM con LoRA: el comando de despliegue publicado permite probar la carga de adaptadores con `--enable-lora`, `--max-lora-rank 32` y parsers de herramientas y razonamiento en un build especifico de vLLM.
- Estudio de degradacion por sobreajuste limitado: con solo una actualizacion y cuatro tareas, el artefacto es util para analizar como un ajuste minimo puede degradar el rendimiento en benchmarks de agente.
- Base para experimentos de calibracion de hiperparametros: la configuracion concreta (temperatura 0,8, lr 2e-5, rango 32) sirve como punto de partida para barridos posteriores en el mismo dominio.

## Benchmarks y rendimiento

Resultados en las primeras 16 tareas programadas de Terminal-Bench 2.1, con Pi, contexto de 131.072 tokens, razonamiento desactivado y una muestra por tarea:

| Modelo | Tareas resueltas | Llamadas a herramientas (en las 5 tareas resueltas por ambos) |
|---|---|---|
| Inkling-2-Mini congelado | 8/16 | 151 |
| Inkling-2-Mini Pi native pilot (este adaptador) | 5/16 | 136 |

La comparacion pareada muestra tres regresiones y cero mejoras; prueba exacta de McNemar bilateral con p = 0,25. En las mismas 16 tareas, el experimento original de Hugging Face reporta 7 aciertos para Qwen congelado y 11 para su especialista Pi en el paso 160.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del checkpoint base Inkling-2-Mini y de su cuantizacion, no solo del adaptador (1,6 GB de repositorio).
- GPU recomendadas: no disponible; el autor indica "una GPU soportada" sin especificar modelos.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM con un build compatible con Inkling, cargando el adaptador con `--enable-lora --max-lora-rank 32 --lora-modules inkling-adapted=./inkling-adapter`.
- Variables de entorno relevantes: `SKYRL_INKLING2_ROLLOUT_EXPERTS=bf16`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Terminal-Bench 2.1 (primeras 16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Pi native pilot | LoRA sobre Inkling-2-Mini | 131.072 | 5/16 | Apache 2.0 | Hugging Face (idoru) |
| Inkling-2-Mini congelado | Modelo base | 131.072 | 8/16 | no disponible en la informacion | Hugging Face (thinkingmachines) |
| Especialista Pi del experimento de referencia (Qwen) | Adaptador sobre Qwen | no disponible | 11/16 | no disponible | Hugging Face (espacio de replicacion) |
| Qwen congelado (experimento de referencia) | Modelo base | no disponible | 7/16 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El resultado del piloto es negativo: el adaptador resuelve menos tareas que el modelo base congelado (5 frente a 8 de 16) y no mejora ninguna tarea.
- El entrenamiento se limita a una actualizacion de politica y cuatro tareas, por lo que la evidencia estadistica es muy debil (p = 0,25).
- El adaptador usa un layout de tensores nativo de SkyRL y requiere un build de vLLM compatible con Inkling; no es portable a otros runtimes sin conversion.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento multilingue.
- El repositorio esta archivado como piloto; el autor redirige a un experimento de replicacion separado.
- Aunque la licencia es Apache 2.0, el uso comercial del adaptador depende tambien de la licencia del modelo base, que no se detalla en la informacion disponible.
- No debe emplearse como modelo de proposito general en produccion: es un artefacto de investigacion con capacidades no caracterizadas fuera del benchmark evaluado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/idoru/Inkling-2-Mini-pi-native-pilot
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Estado de la replicacion: https://huggingface.co/spaces/idoru/inkling-2-mini-harness-adapters
- Experimento de referencia: https://huggingface.co/blog/harness-adapters-at-scale
- Registro del optimizador: https://huggingface.co/buckets/idoru/inkling-2-mini-harness-runs/resolve/native-check-native-008.json
- Resultados pareados de Terminal-Bench: https://huggingface.co/buckets/idoru/inkling-2-mini-harness-runs/resolve/paired-terminal-bench-2.1-pi-native-check-native-128k-none.json
- Comparacion por tarea: https://huggingface.co/spaces/idoru/inkling-2-mini-harness-adapters/blob/2ee6d8d8268e9e0818aa7cfb1d6513c0bbabb6f2/results/pi-pilot-terminal-bench-first16.json
- Build del runtime: https://huggingface.co/spaces/idoru/inkling-2-mini-harness-adapters/blob/main/jobs/build-runtime.sh
- Configuracion de evaluacion: https://huggingface.co/spaces/idoru/inkling-2-mini-harness-adapters/blob/main/jobs/native-eval.sh
