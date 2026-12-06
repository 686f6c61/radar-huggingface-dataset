# erickvs/tqc-Ant-v4-hand-edited

## Resumen

TQC Ant, hand-edited es una version editada manualmente del agente de aprendizaje por refuerzo `sb3/tqc-Ant-v3` del RL Baselines3 Zoo, publicado por el usuario erickvs en Hugging Face. No se trata de un modelo de lenguaje, sino de una politica neuronal entrenada con el algoritmo TQC (Truncated Quantile Critics) para resolver la tarea de locomocion `Ant-v4` de MuJoCo/Gymnasium. El modelo base fue entrenado originalmente con 111 observaciones (incluyendo fuerzas de contacto), pero el zoo lo publico para una version de `Ant-v4` sin fuerzas de contacto, lo que provocaba terminaciones prematuras de episodio en versiones modernas de MuJoCo.

La relevancia de esta ficha es doble. Por un lado, documenta un agente de RL con un rendimiento notable en `Ant-v4` (retorno medio de 5.643 sobre 2.000 episodios). Por otro, ejemplifica una tecnica emergente: la edicion directa de pesos por parte de agentes de IA (weight editing) sin reentrenamiento, mediante la herramienta WSP Lab. El autor reporta que la edicion redujo las terminaciones tempranas del 56,4% al 2,6% y duplico la puntuacion respecto al modelo original sin editar.

El modelo se distribuye como un artefacto de Stable-Baselines3 (formato de pesos de PyTorch) con licencia MIT, pensado para ser cargado con `sb3-contrib` y evaluado en `Ant-v4` con `use_contact_forces=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (actor-critic) entrenada con TQC sobre observaciones de `Ant-v4`; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el agente opera por pasos de entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control motor, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | artefacto de Stable-Baselines3 (PyTorch), cargable con `sb3-contrib`; tamano del repo 0.0 GB |
| Algoritmo | TQC (Truncated Quantile Critics) |
| Entorno | `Ant-v4` (Gymnasium/MuJoCo) con `use_contact_forces=True` (111 observaciones) |
| Modelo base | `sb3/tqc-Ant-v3` |
| Metodo de edicion | Weight editing directo por agentes de IA (WSP Lab), sin reentrenamiento |

## Arquitectura y entrenamiento

El agente base `sb3/tqc-Ant-v3` fue entrenado con el algoritmo TQC, una variante de actor-critic con cuantiles truncados que busca mejorar la estimacion del valor en entornos continuos. La politica consume 111 observaciones de `Ant-v4` cuando se activan las fuerzas de contacto, que es la configuracion con la que se entreno en el zoo. Los detalles exactos de la red (capas, neuronas, hiperparametros) no estan disponibles en la informacion proporcionada.

La innovacion central de esta version no esta en el entrenamiento, sino en la edicion posterior. Segun la model card, agentes de IA (Claude Fable 5.1 y Claude Opus 5.5, segun el autor) analizaron el comportamiento del modelo, identificaron siete filas de motores concretas que estaban mal calibradas y modificaron directamente esos pesos. El proceso completo duro 43 minutos en un portatil Apple M5 Max, sin reentrenamiento. El autor reporta que el fallo original no era que el Ant se cayera, sino que saltaba fuera de la banda de altura permitida (0,2 a 1,0 m), lo que terminaba el episodio. La edicion corrigio ese comportamiento.

## Capacidades

- Control motor continuo en `Ant-v4`: locomocion cuadrupeda con retorno medio de 5.643 en 2.000 episodios.
- Reduccion de terminaciones tempranas: 2,6% frente al 56,4% del modelo original sin editar.
- Correccion de un fallo oculto: reduce al 0,7% los episodios en los que el Ant termina atascado boca arriba sin terminar antes.
- Robustez ante ruido de arranque: con 3 veces el ruido por defecto mantiene 4.404 de retorno (frente a 2.265 del original).
- Robustez en episodios largos: con 3.000 pasos alcanza 16.569 de retorno (frente a 4.004 del original).
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling, agentes conversacionales ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: servir como punto de partida o referencia para estudiar tecnicas de weight editing y comparar con el modelo original del zoo.
- Benchmark de algoritmos actor-critic: usar el agente como baseline de TQC en `Ant-v4` con la configuracion correcta de fuerzas de contacto.
- Estudio de robustez en MuJoCo: evaluar el comportamiento bajo ruido de arranque y episodios largos, donde el autor reporta datos concretos.
- Reproduccion de experimentos de edicion de pesos: el autor documenta el proceso y los tiempos, lo que permite replicar el flujo con WSP Lab.
- Docencia en RL: ejemplo practico de como una mala configuracion del entorno (observaciones sin fuerzas de contacto) degrada un agente entrenado.
- Comparacion de politicas de locomocion: contrastar TQC editado, SAC y TD3 del zoo en las mismas semillas para analizar velocidad y estabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 2.000 episodios de `Ant-v4` (fuerzas de contacto activadas), semillas 2.000.000 a 2.001.999, acciones deterministas:

| Modelo | Retorno medio | Terminaciones tempranas | Velocidad hacia delante |
|---|---|---|---|
| `sb3/td3-Ant-v3` (con reparacion) | 5.751 | 2,0% | 5,66 m/s |
| Este modelo | 5.643 | 2,6% | 5,15 m/s |
| `sb3/sac-Ant-v3` (con reparacion) | 4.901 | 12,7% | 5,40 m/s |
| `sb3/tqc-Ant-v3` (con reparacion, sin editar) | 2.811 | 56,4% | 4,36 m/s |

Diferencias pareadas en las mismas semillas con intervalos bootstrap del 95%: +2.832 frente al TQC sin editar, +742 frente a SAC y -108 frente a TD3.

Robustez sobre 500 semillas no usadas durante la edicion:

| Prueba | Este modelo | TD3 | TQC sin editar |
|---|---|---|---|
| Ruido de arranque x3 | 4.404, 20% terminan antes | 4.414, 17% | 2.265, 60% |
| Episodios de 3.000 pasos | 16.569, 7,4% terminan antes | 16.910, 6,2% | 4.004, 78% |

El model-index declara `mean_reward` de 5.643,29 +/- 656,84 en `Ant-v4`, marcado como no verificado. El autor indica que cargado con `sb3-contrib` en float32 obtuvo 5.647 con 2,8% de terminaciones tempranas en las semillas 2.000.000 a 2.000.499, coherente con la medicion en float64 de WSP Lab.

## Requisitos de hardware

- VRAM estimada: no disponible; el agente es una red pequena de control y cabe con holgura en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; el autor realizo todo el proceso en un portatil Apple M5 Max. Cualquier GPU con soporte PyTorch es suficiente.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: `stable-baselines3` + `sb3-contrib` con PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor reporta que la evaluacion de 2.000 semillas tardo 1 minuto en su equipo.

## Comparativa con modelos similares

| Modelo | Algoritmo | Retorno en Ant-v4 | Terminaciones tempranas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | TQC editado | 5.643 | 2,6% | MIT | Hugging Face (`erickvs/tqc-Ant-v4-hand-edited`) |
| `sb3/tqc-Ant-v3` | TQC | 2.811 | 56,4% | MIT | Hugging Face (RL Baselines3 Zoo) |
| `sb3/sac-Ant-v3` | SAC | 4.901 | 12,7% | MIT | Hugging Face (RL Baselines3 Zoo) |
| `sb3/td3-Ant-v3` | TD3 | 5.751 | 2,0% | MIT | Hugging Face (RL Baselines3 Zoo) |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a instrucciones; solo controla un Ant en `Ant-v4`.
- Requiere `use_contact_forces=True` en `Ant-v4`; usarlo con la configuracion por defecto degrada el rendimiento.
- Los resultados son declarados por el autor y el `mean_reward` del model-index figura como no verificado.
- La locomocion del Ant es caotica: diferencias de precision (float32 frente a float64) pueden cambiar episodios individuales, aunque las medias coinciden.
- El proceso de edicion se realizo con una version prototipo de WSP Lab, no disponible publicamente en el momento de publicar la ficha.
- No hay datos sobre sesgos, alucinacion ni limitaciones linguisticas porque no aplican a un agente de RL.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento en entornos distintos a `Ant-v4`.
- El modelo sigue por detras de TD3 en retorno medio (-108) y velocidad (5,15 frente a 5,66 m/s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erickvs/tqc-Ant-v4-hand-edited
- Modelo base: https://huggingface.co/sb3/tqc-Ant-v3
- WSP Lab (lista de espera): https://wsp-lab.ai/?utm_source=huggingface&utm_medium=model-card&utm_campaign=tqc-ant
- Video explicativo: https://huggingface.co/erickvs/tqc-Ant-v4-hand-edited/resolve/main/videos/explainer.mp4
- Video comparativo (semilla 2.000.001): https://huggingface.co/erickvs/tqc-Ant-v4-hand-edited/resolve/main/videos/original_vs_edited_seed_2000001.mp4
- Video comparativo con TD3 (semilla 2.000.004): https://huggingface.co/erickvs/tqc-Ant-v4-hand-edited/resolve/main/videos/original_edited_td3_seed_2000004.mp4
