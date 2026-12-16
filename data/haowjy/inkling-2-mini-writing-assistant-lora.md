# haowjy/inkling-2-mini-writing-assistant-lora

## Resumen

Inkling-2-Mini writing-assistant LoRA (tambien conocido como Halo `ft-inkling`) es un adaptador LoRA de rango 32 publicado por el usuario haowjy sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata del checkpoint (`checkpoint-5`) que se cargo en la evaluacion de la competicion White Circle Halo, en la pista `ft-inkling`, y fue entrenado mediante GRPO multi-turno en un entorno de co-escritura orientado a ficcion de larga duracion.

El aspecto mas relevante de esta publicacion es que el propio autor documenta que el adaptador se comporta de forma practicamente identica al modelo base: el entrenamiento se realizo con tasas de aprendizaje propias de un fine-tuning completo (5e-6 en la etapa 1 y 8e-6 en la etapa 2), mientras que LoRA requiere aproximadamente 10 veces mas. Tras 20 pasos de GRPO, la actualizacion resultante equivale a alrededor del 0,008 % de cada matriz de atencion, por debajo del redondeo en bf16.

Por tanto, esta ficha debe interpretarse como la documentacion de un adaptador de referencia para reproducir la evaluacion de la competicion, no como un modelo afinado con mejoras medibles de rendimiento. El repositorio ocupa 0,1 GB y contiene pesos en formato safetensors gestionados con la libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer; rango 32, `lora_alpha=32`, aplicado a las proyecciones `q/k/v/o` de las 96 capas del modelo de lenguaje del base |
| Parametros totales | No disponible (adaptador de 0,1 GB; el base no se detalla en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en el adaptador; la evaluacion se ejecuto con 65k tokens de contexto en el presupuesto de 32k turno / 250k episodio |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con `lora_alpha=32` insertado en las proyecciones de atencion `q`, `k`, `v` y `o` de las 96 capas del modelo de lenguaje de `thinkingmachines/Inkling-2-Mini`. El entrenamiento consta de dos etapas: la etapa 1 aplica 15 pasos de GRPO multi-turno con retroalimentacion de entorno, y la etapa 2 aplica 5 pasos adicionales, todo dentro de un entorno de co-escritura para ficcion de larga duracion. El checkpoint publicado es el `checkpoint-5` de la etapa 2.

La evidencia que aporta el autor sobre la ausencia de efecto del entrenamiento es cuantitativa. Tres respuestas generadas por `checkpoint-5` durante la evaluacion no resultan mas probables bajo el adaptador que bajo el modelo base: los desplazamientos de log-probabilidad medidos en Thinking Machines Tinker son de +0,001, +0,001 y -0,003 nats por token. Anular la matriz B reproduce exactamente las puntuaciones del base, y escalarla por 1.000 cambia la puntuacion de todas las respuestas, lo que confirma que el adaptador se carga correctamente; sin embargo, escalarla por 50 sigue sin mostrar preferencia por sus propias respuestas. La mayor entrada de B (8,2e-5) esta cerca de la suma de las tasas de aprendizaje programadas (9,0e-5), que es el maximo que Adam puede mover un peso en 20 pasos.

## Capacidades

- Generacion de texto creativo y narrativa de larga duracion, en el contexto de un entorno de co-escritura para ficcion.
- Participacion en episodios multi-turno con presupuestos de hasta 32k tokens por turno y 250k por episodio.
- Razonamiento agentico con refuerzo por entorno (GRPO con retroalimentacion de entorno multi-turno).
- Capacidades heredadas del modelo base `thinkingmachines/Inkling-2-Mini`: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Reproduccion de la evaluacion de la competicion White Circle Halo: cargar este adaptador sobre `thinkingmachines/Inkling-2-Mini` y ejecutar `scripts/writing_assistant/reproduce_eval.sh` para replicar las condiciones exactas de la pista `ft-inkling`, ya que el autor indica que el script ejecuta base y adaptador con la misma configuracion.
- Linea base de control en experimentos de RL para escritura: al comportarse como el modelo base, sirve como referencia neutra para medir si otros adaptadores o tecnicas de entrenamiento introducen mejoras reales frente al base.
- Estudio de escalado de LoRA frente a fine-tuning completo: el caso ilustra de forma cuantificada por que un LoRA entrenado con tasas de aprendizaje de full fine-tuning produce actualizaciones por debajo del redondeo bf16; util como ejemplo docente o como punto de partida para calibrar tasas de aprendizaje de LoRA (el autor sugiere que LoRA necesita aproximadamente 10 veces mas).
- Verificacion de carga y diagnostico de adaptadores PEFT: las pruebas descritas (anular B y escalar B por 1.000) constituyen un procedimiento concreto para comprobar que un adaptador se carga y se aplica correctamente en un pipeline de evaluacion.
- Co-escritura asistida de ficcion larga en entornos de investigacion: el adaptador se entreno en un entorno de co-escritura multi-turno con presupuestos de contexto de 65k tokens, por lo que es adecuado para experimentar con tareas de escritura de largo alcance, aunque sin mejora medible sobre el base.
- Integracion en pipelines PEFT estandar: al ser un adaptador safetensors de 0,1 GB con licencia Apache 2.0, se puede cargar con la libreria `peft` sobre el base y servir con las herramientas habituales compatibles con PEFT.

## Benchmarks y rendimiento

Resultados en el conjunto reservado `dev41` (41 tareas, 8 mundos no vistos, una ejecucion cada una):

| Ejecucion | Presupuesto (turno / episodio) | Resueltas | Truncadas | Recompensa |
|---|---|---:|---:|---:|
| `checkpoint-5` | 32k / 250k (contexto 65k) | 61,0 % (25) | 26,8 % (11) | 0,481 |
| `checkpoint-5` | 16k / 49k | 36,6 % (15) | 58,5 % (24) | 0,263 |
| `zai-org/GLM-5.2` (referencia) | 32k / 250k | 95,1 % (39) | 2,4 % (1) | 0,774 |

El autor advierte de que la ejecucion del modelo base del 10 de diciembre (65,9 % resueltas) uso ajustes de evaluacion anteriores y no constituye una comparacion controlada. Dado que el adaptador se comporta como el base, ninguna de las diferencias observadas es un efecto del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador en si ocupa 0,1 GB; el requisito dominante es el del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parametros no se detallan.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria PEFT sobre el modelo base; la evaluacion se ejecuto en Thinking Machines Tinker. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de coste computacional, la evaluacion uso presupuestos de hasta 250k tokens por episodio con 65k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `dev41` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini writing-assistant LoRA (`checkpoint-5`) | Adaptador LoRA rango 32 sobre base no detallado | 65k en evaluacion | 61,0 % resueltas, recompensa 0,481 | Apache 2.0 | Hugging Face (PEFT) |
| `thinkingmachines/Inkling-2-Mini` (base) | No disponible | No disponible | 65,9 % resueltas (ajustes de evaluacion anteriores, no comparable) | No disponible | Hugging Face |
| `zai-org/GLM-5.2` (referencia) | No disponible | No disponible | 95,1 % resueltas, recompensa 0,774 | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador se comporta como el modelo base: las actualizaciones tras 20 pasos de GRPO equivalen a cerca del 0,008 % de cada matriz de atencion, por debajo del redondeo en bf16, y los desplazamientos de log-probabilidad son de +0,001, +0,001 y -0,003 nats por token. No debe esperarse ninguna mejora de rendimiento atribuible al entrenamiento.
- El entrenamiento uso tasas de aprendizaje de fine-tuning completo (5e-6 y 8e-6) en lugar de las aproximadamente 10 veces mayores que requiere LoRA; es la causa documentada de la ausencia de efecto.
- Las comparaciones con la ejecucion del base del 10 de diciembre no son controladas, porque emplearon ajustes de evaluacion distintos.
- El rendimiento en `dev41` cae de 61,0 % a 36,6 % resueltas al reducir el presupuesto de 32k/250k a 16k/49k, con un 58,5 % de tareas truncadas; el modelo es sensible al presupuesto de turno y episodio.
- Distancia amplia frente a la referencia `zai-org/GLM-5.2` (61,0 % frente a 95,1 % resueltas; recompensa 0,481 frente a 0,774).
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base no se detallan en la informacion proporcionada y deben verificarse antes de uso comercial.
- El checkpoint se publica unicamente porque es el que cargo la evaluacion de la competicion; no esta pensado como adaptador de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haowjy/inkling-2-mini-writing-assistant-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup: https://huggingface.co/spaces/haowjy/writing-assistant-halo-writeup
- Dataset (mundos, tareas, `dev41` reservado): https://huggingface.co/datasets/haowjy/writing-assistant-halo-dataset
- Codigo: https://github.com/haowjy/halo/tree/writing-assistant/stage2-cp
- Scorer de naturalidad de prosa: `odeveloper/meld` (MIT)
- Kernels Triton (residual y message-gate): `Rooster-Cogburn77/halo@opt-inkling` (`fec27f0e`)
- Softcapped SwiGLU backward: `LoopOpt` (`Cganzorig/halo@opt-inkling-release`)
