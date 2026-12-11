# BurnyCoder/racingmania-specialist-finetune-campaign-04-seed1

## Resumen

RacingMania specialist-finetune-campaign-04-seed1 es un agente de conduccion autonoma entrenado mediante aprendizaje por refuerzo (PPO) para el juego de carreras 3D para navegador RacingMania, desarrollado por BurnyCoder. No es un modelo de lenguaje: es una politica neuronal que controla un coche en un entorno de fisica de vehiculo (raycast) y que se ha especializado en un unico circuito hecho a mano (campaign-04) mediante fine-tuning a partir de un agente generalista previo (generalist/seed1).

El modelo resuelve el problema de conduccion rapida en un trazado concreto: a partir del estado del coche y de 20 puntos de previsualizacion de la linea central, emite acciones discretas de direccion (izquierda, ninguna, derecha) y de pedal (acelerar, inercia, frenar). La relevancia actual radica en su metodologia: demuestra como un especialista obtenido por fine-tuning supera al entrenamiento desde cero en su pista objetivo, pero tambien evidencia el olvido catastrofico en pistas no vistas, un fenomeno clave para quien investigue transferencia y generalizacion en RL.

Arquitectonicamente es una MLP de dos capas de 256 unidades con activacion tanh para actor y critico, con dos cabezas de tres vias. Se entreno durante 200 millones de pasos de agente en 0,26 horas de una sola GPU. El repositorio es de 0,0 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2x256 tanh (actor y critico), dos cabezas de 3 vias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observacion: estado del coche + 20 puntos de previsualizacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`final.pt`) y ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La politica es una red MLP de dos capas ocultas de 256 unidades con activacion tanh, compartida entre actor y critico, con dos cabezas de salida de tres vias cada una: una para direccion (izquierda, ninguna, derecha) y otra para pedal (acelerar, inercia, frenar). La observacion combina el estado del coche con 20 puntos de previsualizacion sobre la linea central del circuito. El objetivo de recompensa es el progreso por la linea central.

El entrenamiento emplea PPO sobre un puerto vectorizado en PyTorch de la fisica del coche del juego (three.js + cannon-es `RaycastVehicle`). Este especialista parte de los pesos del generalista seed 1 y se afina exclusivamente en el circuito campaign-04 durante 200.278.016 pasos de agente, con estados iniciales de arranque parado y posicion aleatoria sobre la linea central (p=0,5). El entrenamiento completo consumio 0,26 horas de una sola GPU. El checkpoint incluye los state dicts de agente y normalizador, la configuracion de PPO y del entorno, y la dimension de observacion.

## Capacidades

- Conduccion autonoma en el circuito campaign-04: completa vueltas con salida parada y accion mas probable (determinista).
- Control continuo de direccion y pedal mediante acciones discretas de tres vias.
- Percepcion basada en estado del coche y 20 puntos de previsualizacion de la linea central.
- Inferencia en navegador mediante ONNX (`policy.onnx` integra funcion de observacion, normalizador congelado y actor en un unico grafo).
- Capacidad de ser evaluado de forma determinista por pista, con una ejecucion por circuito.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Evaluacion de tecnicas de fine-tuning en RL: sirve como referencia para medir cuanto mejora un especialista afinado frente a uno entrenado desde cero en la misma pista, usando las curvas de entrenamiento y validacion incluidas en el repositorio.
- Estudio del olvido catastrofico: al comparar su rendimiento en campaign-04 (SWS 0,4237) con el de pistas generadas no vistas (SWS 0,2652), permite cuantificar la degradacion al transferir a dominios distintos.
- Integracion en el juego para demostraciones: el archivo `policy.onnx` se ejecuta directamente en el navegador, de modo que el agente puede mostrarse en vivo o mediante repeticiones en la web del juego.
- Generacion de datos de conduccion sintetica: sus ejecuciones deterministas sobre pistas generadas pueden emplearse como trayectorias de referencia para comparar controladores.
- Baseline para comparativas de algoritmos: al estar publicado con semilla, commit y configuracion, sirve como punto de partida reproducible para probar variantes de PPO, recompensas o arquitecturas.
- Docencia en aprendizaje por refuerzo: su tamano reducido y su entrenamiento en una sola GPU lo hacen adecuado para practicas donde se analice el ciclo completo de entrenamiento, evaluacion y despliegue en ONNX.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Conjunto de pistas | Pistas | SWS [IC 95 %] | Tasa de finalizacion |
|---|---|---|---|
| Campaign (hechas a mano) | 5 | 0,424 [0,000, 1,271] | 20,0 % |
| Test (generadas no vistas) | 971 | 0,265 [0,229, 0,301] | 17,9 % |

La metrica SWS (success-weighted speed) se define como la media sobre pistas de finalizado x (tiempo del conductor scriptado / tiempo del agente); 1,0 significa completar todas las pistas tan rapido como el conductor de referencia. En la pista campaign-04, el modelo completo el trazado en 20,07 s frente a los 42,52 s del conductor scriptado, es decir, 2,12 veces su velocidad. Los intervalos son bootstrap de percentil al 95 % sobre pistas, con una sola semilla.

## Requisitos de hardware

- VRAM estimada: muy baja; una MLP de dos capas de 256 unidades ocupa del orden de megabytes, aunque el dato exacto no esta disponible.
- GPU recomendadas: cualquier GPU, incluida CPU; no requiere aceleradores de gama alta.
- Cabe en cualquier GPU de consumo e incluso en inferencia puramente CPU mediante ONNX Runtime.
- Opciones de despliegue: PyTorch (dentro del repositorio con `uv sync`) y ONNX Runtime (tambien en navegador a traves del juego).
- Latencia y throughput: no disponibles; el entrenamiento de 200 millones de pasos se completo en 0,26 horas de una sola GPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Arquitectura | Entrenamiento | Pista objetivo | Licencia |
|---|---|---|---|---|---|
| Este modelo (specialist-finetune-campaign-04/seed1) | PPO | MLP 2x256 tanh | Fine-tuning desde generalist/seed1, 200 M pasos | campaign-04 | MIT |
| Especialista desde cero (campaign-04) | PPO | MLP 2x256 tanh | Desde cero, misma pista | campaign-04 | MIT |
| Generalista seed 1 | PPO | MLP 2x256 tanh | Pistas generadas | Multiples | MIT |

La model card indica que los resultados comparan este especialista con el especialista entrenado desde cero y muestran lo que olvida en otras pistas; sin embargo, los valores numericos de esos comparadores no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Olvido catastrofico: al afinarse solo en campaign-04, su rendimiento en pistas no vistas cae a un SWS de 0,2652 y una tasa de finalizacion del 17,9 %.
- Tasa de finalizacion baja incluso en su conjunto de campana: solo el 20,0 % de las pistas se completan.
- Intervalos de confianza amplios (SWS de campana entre 0,000 y 1,271) con una sola semilla, lo que limita la significacion estadistica.
- Metricas no verificadas (`verified: false` en el model-index); proceden del propio autor.
- Entrenado con una version concreta de la fisica (v1); cambios en el motor del juego pueden invalidar la politica.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni capacidades multilingues.
- Uso comercial permitido por la licencia MIT, pero sin garantias de ningun tipo.
- Dependencia del repositorio y de sus modulos (`racingmania.env.obs`, `racingmania.rl.networks`) para cargar el checkpoint en PyTorch; la via ONNX es la mas portable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/racingmania-specialist-finetune-campaign-04-seed1
- Repositorio (codigo, paper y resultados completos): https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game
- Videos y repeticiones: https://github.com/BurnyCoder/reinforcement-learning-in-trackmania-like-racing-game#videos
