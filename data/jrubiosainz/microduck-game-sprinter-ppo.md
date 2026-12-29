# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

`microduck-game-sprinter-ppo` es una política de control entrenada mediante aprendizaje por refuerzo (PPO) para el robot bípedo simulado Microduck de Pollen Robotics. Se obtiene por ajuste fino de la política de referencia `pollen-robotics/microduck-sprint-2m-reference` y está pensada exclusivamente como participante en el evento Sprint de 2 metros de la Microduck Arena, un entorno de competición en simulación basado en MuJoCo.

El modelo resuelve una tarea muy concreta: recorrer un circuito de 2 metros (plano, colina y plano) en el menor tiempo posible. Alcanza 1,112 s en el conjunto oficial de semillas (1–5), con 200/200 llegadas y 0 caídas en las semillas 1–200. Es relevante como ejemplo de entrenamiento de RL de bajo coste: todo el ajuste se hizo en CPU, sin GPU, sin datos nuevos y con el propio simulador del Arena.

La red conserva la arquitectura de la referencia (perceptrón multicapa 61 → 512 → 256 → 128 → 14 con activaciones ELU) y se distribuye como `policy.onnx` a 50 Hz. Una peculiaridad central es que el modelo ignora la velocidad comandada: escribe un comando interno fijo de 0,55 m/s en la observación, por lo que su comportamiento es de carrera recta a ritmo propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) 61 → 512 → 256 → 128 → 14 con activacion ELU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; observacion de 61 dimensiones por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `policy.onnx` en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica que el repo base de Pollen no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de politicas microduck) |
| Tamano del repositorio | 0.0 GB |
| Pipeline | robotics |
| Libreria | microduck |

## Arquitectura y entrenamiento

La politica es una MLP de cuatro capas con activaciones ELU que mapea una observacion de 61 valores (incluidos 13 slots de comando) a 14 acciones, ejecutada a 50 Hz. El normalizador de entrada de la politica base se mantiene congelado y va integrado dentro del grafo ONNX, de modo que la entrada son observaciones en crudo. Las propiedades de metadatos de `policy.onnx` heredan las de la referencia (sin `run_path`) y anaden claves de procedencia `microduck_game_*`.

El entrenamiento es un ajuste fino con PPO ejecutado integramente en CPU dentro del runner y la fisica del propio Arena (MuJoCo 3.10.0, runner version 4), con 64 pasos de control por iteracion y 96 copias paralelas del circuito en la ultima fase. La cadena de runs encadena alternancia entre `sprint-2m` y `hill-climb-1m5`: 375 iteraciones en `sprint-2m`, 3075 en `hill-climb-1m5` (repartidas en los runs h1, h2 y h4), 350 en `sprint-2m`, 2250 en `hill-climb-1m5` y 1750 en `sprint-2m`, incorporando en varias fases un critico nuevo entrenado en aislamiento durante las primeras 15 o 25 iteraciones. El comando interno se fija a 0,55 m/s de avance y cero velocidad lateral, guiñada, cabeza y cuerpo.

La recompensa premia el avance hacia delante mientras corre el reloj de la prueba, con penalizaciones pequenas por velocidad lateral, tasa de guiñada, deriva hacia las paredes y caidas. En las fases h4, s2, h5 y s4 se anade un bonus unico al cruzar la linea equivalente a recompensar a 1,5 m/s cada paso restante del horizonte de 2,5 s. La seleccion final es el checkpoint `it01750` del run s4, validado primero con las semillas oficiales 1–5 y con 20 semillas reservadas (1001–1020) sin caidas. No se hizo ninguna aleatorizacion de sim-a-real, y no se uso GPU, datos nuevos ni computo de pago.

## Capacidades

- Control de locomocion bípeda en simulacion para el evento Sprint de 2 m de la Microduck Arena.
- Carrera recta estable a ritmo fijo propio (comando interno de 0,55 m/s).
- Robustez a ruido en observaciones: se documentan 20/20 llegadas con ruido gaussiano sigma 1e-4 y otros 20/20 con sigma 1e-3.
- Generalizacion sobre 200 semillas de evaluacion con 200/200 llegadas y 0 caidas.
- Inferencia en CPU mediante ONNX a 50 Hz (entrada `obs` `[1, 61]`, salida `actions` `[1, 14]`).
- No soporta tool calling, ni agentes, ni capacidades multilingues, ni vision, ni audio: no es un modelo de lenguaje.

## Casos de uso

- Evaluacion comparativa de politicas en la Microduck Arena: el modelo sirve como entrada de referencia para el evento Sprint de 2 m y permite comparar tiempos de otros participantes sobre las mismas semillas.
- Generacion de sesiones de replay: con semillas deterministas (1–200) se puede reproducir la carrera y generar trazas para analisis de gait o de estabilidad.
- Entrega automatica desde CI: `arena score --event sprint-2m` sobre `policy.onnx` permite validar una politica en un pipeline sin GPU y en segundos.
- Pruebas de tolerancia a ruido de observacion: los rangos documentados con sigma 1e-4 y 1e-3 sirven como baseline para medir la sensibilidad de politicas candidatas a diferencias de redondeo entre maquinas.
- Estudio de tecnicas de RL con coste minimo: la cadena de runs con criticos reiniciados y seleccion de checkpoints tardios es un ejemplo reproducible de entrenamiento PPO en CPU.
- Punto de partida para ajustes posteriores: al mantener la forma y el normalizador de la referencia, se puede usar como inicializacion para nuevas fases de PPO sobre el mismo circuito.
- Banco de pruebas de inferencia ONNX en entornos embebidos o CPU: validacion de latencia y de integracion del manifiesto microduck (schema 2).

## Benchmarks y rendimiento

| Evaluacion (runner local del Arena) | Marca (no finalizar = 50 s) | Media de finalistas | Finalizados |
|---|---|---|---|
| Semillas 1–5 (conjunto oficial) | 1,112 s | 1,112 s (peor 1,16 s) | 5/5 |
| Semillas 1–200 | 1,111 s | 1,111 s (p90 1,14 s, peor 1,18 s) | 200/200, 0 caidas |
| Semillas 1–5, ruido de observacion sigma 1e-4, 4 ejecuciones por semilla | 1,112–1,116 s | no disponible | 20/20 |
| Semillas 1–5, ruido de observacion sigma 1e-3, 4 ejecuciones por semilla | 1,108–1,112 s | no disponible | 20/20 |

El barrido `arena score --event sprint-2m` sobre 21 velocidades comandadas de 0,20 a 1,20 m/s devuelve 1,10 s en todos los casos (se puntua la mas baja): al ignorarse el comando, el tiempo no depende de la velocidad solicitada. Semillas individuales en ese barrido: semilla 1 a 1,10 s, semilla 2 a 1,10 s, semilla 3 a 1,08 s, semilla 4 a 1,12 s, semilla 5 a 1,16 s; puntuacion global 1,112 s con 5/5 finalizados. El autor advierte que los tiempos locales son orientativos y que la maquina del Arena puede diferir en centesimas. No se publican benchmarks de otro tipo (MMLU, HumanEval, GSM8K u equivalentes), porque no aplican a un modelo de control.

## Requisitos de hardware

- Entrenamiento: CPU unicamente; el autor indica que no se uso GPU, ni datos nuevos, ni computo de pago.
- Inferencia: el modelo es una MLP pequena en ONNX (`obs` `[1, 61]` → `actions` `[1, 14]`) a 50 Hz; el coste computacional es minimo y cabe en CPU sin acelerador.
- VRAM estimada: no disponible (no hay requisito de GPU documentado).
- GPU recomendadas: no aplica; cualquier CPU es suficiente para la inferencia.
- Compatibilidad con GPU de consumo: no aplica, no hay requisito de GPU de consumo.
- Opciones de despliegue: runner del Arena para evaluacion (`arena score --event sprint-2m`), runtime ONNX sobre CPU y la libreria `microduck` declarada en el repo; no se documentan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es el tiempo de carrera en simulacion (1,112 s en semillas oficiales).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en Sprint 2 m | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-game-sprinter-ppo` | MLP 61→14, politica PPO | no disponible | no aplica | 1,112 s en semillas 1–5; 200/200 llegadas en semillas 1–200 | no disponible | Hugging Face (pipeline robotics) |
| `pollen-robotics/microduck-sprint-2m-reference` | MLP de referencia sobre Microduck | no disponible | no aplica | no disponible en la informacion | no disponible | Hugging Face (repo base citado) |
| Otras politicas del evento Sprint 2 m de la Microduck Arena | no disponible | no disponible | no aplica | no disponible | no disponible | Microduck Arena (Space) |

La comparativa cuantitativa con alternativas concretas no puede completarse: la model card solo referencia la politica base y el propio Arena, sin cifras de otros participantes ni de la referencia.

## Limitaciones y advertencias

- Uso exclusivo en simulacion: no debe cargarse en un Microduck fisico. Se entreno sin randomizacion sim-a-real.
- Ignora el comando de velocidad: aplica un comando interno fijo de 0,55 m/s y no se detiene por si mismo; no responde a consignas de parada o velocidad.
- Solo ha corrido en el circuito del Sprint de 2 m; no hay evidencia de rendimiento fuera de ese trazado.
- Los tiempos locales son orientativos: las maquinas pueden diferir en centesimas de segundo, y una marcha caotica amplifica esas diferencias.
- Alto riesgo de fragilidad ante perturbaciones o cambios de entorno no modelados, por la ausencia de aleatorizacion durante el entrenamiento.
- Licencia no declarada: ni el repo base de Pollen ni la model card de este ajuste indican terminos, por lo que el uso comercial queda sin definir.
- Repositorio con tamano 0.0 GB y sin likes; la documentacion de soporte es la model card y el manifiesto, no una guia de despliegue completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organizacion Pollen Robotics: https://huggingface.co/pollen-robotics
- Papers, blogs y demos adicionales: no disponible en la informacion proporcionada.
