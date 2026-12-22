# aegean-ai/picovla-d-clawgrab-v6-grpo-g16

## Resumen

`picovla-d-clawgrab-v6-grpo-g16` es un checkpoint de politica vision-language-action (VLA) de muy pequeno tamano (aproximadamente 916 000 parametros segun los metadatos del Hub) desarrollado por aegean-ai. Se obtiene aplicando GRPO (Group Relative Policy Optimization) sobre el modelo base `picovla-d-clawgrab-v6-bc`, que a su vez es una politica clonada por comportamiento para el simulador ClawGrab. El entrenamiento se realiza con grupos de 16 episodios durante 400 000 pasos de simulador.

ClawGrab es un simulador minimo de una maquina de garra: una instruccion nombra uno de tres cuadrados de color y la politica debe depositar ese cuadrado en la rampa de salida. El modelo recibe una unica imagen de 64 x 64 pixeles junto con la instruccion textual. Es relevante como caso de estudio de ajuste por refuerzo sobre politicas VLA de escala muy reducida y como referencia reproducible para investigacion en aprendizaje por refuerzo en robotica simulada.

La rama `main` contiene la semilla 0, fijada antes del entrenamiento y no seleccionada por puntuacion. El propio autor advierte de que el entrenamiento resulta inestable con este tamano de grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA); arquitectura interna no disponible |
| Parametros totales | 915 853 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible; vocabulario de instrucciones muy reducido segun el autor |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato de LeRobot 0.7.1) |

## Arquitectura y entrenamiento

El modelo es una politica VLA de escala diminuta que consume una imagen de 64 x 64 pixeles y una instruccion textual, y produce acciones para el entorno ClawGrab. No se detalla en la informacion disponible la arquitectura interna (backbone visual, codificador de lenguaje, cabeza de acciones), por lo que debe considerarse no disponible.

El entrenamiento parte de `aegean-ai/picovla-d-clawgrab-v6-bc` (clonacion de comportamiento) y aplica GRPO con grupos de 16 episodios sobre la recompensa de entrega, durante 400 000 pasos de simulador. El autor documenta inestabilidad: la puntuacion de validacion cae desde su maximo antes del final en todas las semillas, y la semilla 0 termina por debajo de la politica de partida. Se proporcionan cinco semillas (`seed0` a `seed4`), con la semilla 0 en la rama `main`.

## Capacidades

- Generacion de acciones de control para el simulador ClawGrab a partir de una imagen de 64 x 64 y una instruccion textual.
- Seguimiento de instrucciones limitado a un vocabulario pequeno de palabras (colores y nombres de cuadrados).
- Condicionamiento multimodal imagen + texto.
- No dispone de tool calling, function calling ni soporte de agentes multi-paso.
- No dispone de modo de razonamiento explicito (etiquetas think) ni capacidades de vision de alta resolucion, audio o video.
- Capacidades multilingues: no disponibles; el autor indica que rechaza instrucciones con palabras fuera de su vocabulario.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica simulada: el checkpoint sirve como referencia reproducible de GRPO con grupos de 16 episodios sobre una politica VLA pequena, con semillas multiples y scripts de evaluacion incluidos.
- Estudio de estabilidad de GRPO: al documentarse la caida de validacion en todas las semillas, el modelo es util para analizar inestabilidad y ajuste de hiperparametros en RL de politicas pequenas.
- Comparacion con clonacion de comportamiento: permite medir la ganancia o perdida de GRPO frente a la politica base `picovla-d-clawgrab-v6-bc` en el mismo entorno y conjunto de test.
- Evaluacion de robustez ante condiciones iniciales: util para cuantificar la brecha entre arranque de referencia (hasta 76,2 % en la mejor semilla) y arranque aleatorio (hasta 14,2 %), como diagnostico de generalizacion.
- Banco de pruebas de pipelines LeRobot: el comando de evaluacion con `lerobot-eval`, `envhub` y el entorno `aegean-ai/clawgrab-env` sirve para validar integraciones de LeRobot 0.7.1 en entornos simulados.
- Docencia y prototipado de VLA: por su tamano (menos de un millon de parametros) y su licencia Apache 2.0, es adecuado para demostraciones academicas de politicas vision-language-action sin requisitos de hardware relevantes.
- Analisis de sensibilidad a la semilla: con cinco semillas publicadas y resultados entre 46,2 % y 76,2 %, permite estudiar la varianza del entrenamiento RL en tareas de manipulacion simulada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 500 layouts de test de ClawGrab v6, en el ultimo checkpoint. La metrica es la proporcion de episodios que terminan con el cuadrado nombrado en la rampa.

| Revision | Arranque de referencia | Arranque aleatorio |
|---|---|---|
| `seed0` | 46,2 % | 1,4 % |
| `seed1` | 75,8 % | 4,0 % |
| `seed2` | 70,8 % | 5,4 % |
| `seed3` | 69,0 % | 7,2 % |
| `seed4` | 76,2 % | 14,2 % |
| Media intercuartil (intervalo del 95 %) | 71,9 % (53,8 a 76,1) | 5,5 % (2,3 a 11,9) |
| Experto programado (scripted expert) | 70,4 % | 80,8 % |
| Politica aleatoria | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 915 853 parametros y el repositorio ocupa 0,0 GB, por lo que cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, serie RTX 20/30/40) es mas que suficiente. No hay datos especificos para A100 o H100 porque el modelo no los necesita.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: LeRobot 0.7.1 con el paquete `lerobot_policy_picovla` y el paquete `clawgrab` (instalados desde el repositorio `pantelis/eng-ai-agents` en el commit `dfdc1dd76343e64249ec0c33d1cb32ad907c8c26`); evaluacion mediante `lerobot-eval` con `--env.type=envhub` y el entorno `aegean-ai/clawgrab-env@e5039c9ca61b95748a6ef9b74ef1b3e150b72413`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluacion de referencia usa 500 episodios con `--eval.batch_size=50` y `--seed=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ClawGrab v6 (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `picovla-d-clawgrab-v6-grpo-g16` (este) | 915 853 | no disponible | 71,9 % media intercuartil (semilla 0: 46,2 %) | apache-2.0 | Hugging Face, rama `main` = seed 0 |
| `aegean-ai/picovla-d-clawgrab-v6-bc` (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Experto programado de ClawGrab | no aplica (scripted) | no aplica | 70,4 % con arranque de referencia; 80,8 % con arranque aleatorio | no disponible | incluido en el entorno |
| Politica aleatoria | no aplica | no aplica | 0,0 % | no disponible | linea base del entorno |

No se dispone de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente desde el arranque de referencia (garra suspendida sobre la rampa); con arranque aleatorio falla en la mayoria de episodios (media intercuartil del 5,5 %).
- Rechaza instrucciones que contengan palabras fuera de su vocabulario reducido.
- Funciona solo en el simulador ClawGrab; el autor indica explicitamente que no sirve para un robot real.
- Entrenamiento inestable con grupos de 16 episodios: la validacion cae desde su maximo antes del final en todas las semillas y la semilla 0 termina por debajo de la politica de partida (46,2 % frente al punto de partida).
- La rama `main` contiene la semilla 0, fijada antes del entrenamiento y no elegida por puntuacion; no debe interpretarse como la mejor semilla (las semillas 1 a 4 alcanzan entre 69,0 % y 76,2 %).
- Alta varianza entre semillas (46,2 % a 76,2 %), lo que limita la reproducibilidad de un resultado unico.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre, pero la politica puede ejecutar acciones incorrectas o ignorar la instruccion; no se documentan tasas de fallo por tipo de instruccion.
- Sin datos sobre sesgos, idiomas soportados ni evaluacion fuera del conjunto de test de ClawGrab v6.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de paquetes instalados desde un repositorio Git concreto (`pantelis/eng-ai-agents` en el commit `dfdc1dd76343e64249ec0c33d1cb32ad907c8c26`) y de LeRobot 0.7.1; conviene revisar las licencias de esas dependencias antes de produccion.
- Requiere `trust_remote_code=true` en la evaluacion con `envhub`, lo que implica ejecutar codigo del entorno remoto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-grpo-g16
- Modelo base (clonacion de comportamiento): https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-bc
- Dataset ClawGrab v6: https://huggingface.co/datasets/aegean-ai/clawgrab
- Entorno ClawGrab: https://huggingface.co/aegean-ai/clawgrab-env (revision `e5039c9ca61b95748a6ef9b74ef1b3e150b72413`)
- Repositorio con los paquetes `lerobot_policy_picovla` y `clawgrab`: https://github.com/pantelis/eng-ai-agents (commit `dfdc1dd76343e64249ec0c33d1cb32ad907c8c26`)
