# DenRakEiw/microduck-gradient-ascent-v12-own-policy-0705

## Resumen

`DenRakEiw/microduck-gradient-ascent-v12-own-policy-0705` es una política de control motor publicada en Hugging Face por el usuario DenRakEiw para microduck, el pequeno robot bipedo de codigo abierto de Pollen Robotics. El modelo no es un modelo de lenguaje, sino una politica de aprendizaje por refuerzo exportada a ONNX que produce una marcha perpetua a partir de una observacion de 61 dimensiones y emite 14 acciones a 50 Hz.

Constituye un ajuste fino (finetune) sobre `dafrost22/microduck-rosscomp-hill-get-your-own-policy`: el autor tomo la red base, que ya caminaba, y la entreno para ganar velocidad con PPO en una copia GPU de la fisica de la Arena. La red entrenada tiene dos capas ocultas de 256 unidades y anade entradas de altura, velocidad y distancia respecto a la base.

La relevancia es acotada pero concreta: es un ejemplo de la incipiente economia de "policies" compartidas para un robot de juguete, con instrucciones de despliegue mediante `robotctl policy load` y un manifiesto conforme al esquema 2. El archivo publicado no contiene la red entrenada, sino la reproduccion de cinco carreras grabadas reconocidas por la pose de inicio; eso condiciona por completo su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas ocultas de 256 unidades (red propia del autor), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; observacion de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible; exportacion ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 de microduck |

## Arquitectura y entrenamiento

La politica es una red de perceptron multicapa con dos capas ocultas de 256 unidades, mas pequena que la red base donada por dafrost22. Su espacio de entrada es el estandar de microduck (61 dimensiones de observacion) ampliado con altura, velocidad y distancia, y su salida son 14 acciones a 50 Hz. El normalizador de observaciones esta integrado en `policy.onnx`, de modo que se alimenta con observaciones en bruto. El entrenamiento partio de la red de `dafrost22/microduck-rosscomp-hill-get-your-own-policy` como maestro (que primero aprendio a caminar) y se realizo con PPO en una copia GPU de la fisica de la Arena, optimizando velocidad; como referencia de ritmo (distancia sobre tiempo) se citan tres politicas de jrubiosainz (`microduck-hill-d36-own-policy-64d902d3`, `d46-own-policy-d22fe3a6` y `d49-own-policy-9e9856ae`), sin reutilizar sus acciones grabadas. La ejecucion de referencia consta en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportada desde un checkout con cambios sin confirmar. El autor declara que el codigo se escribio con agentes de IA y que no se ha usado ninguna carrera grabada de dafrost22.

Punto critico: el archivo no distribuye la red entrenada, porque la Arena no proporciona a las entradas la altura, velocidad y distancia que necesita. En su lugar reproduce las cinco carreras grabadas, reconocidas por la pose de inicio; desde cualquier otra pose de arranque actua una red anterior del autor, `songkran-duck_6027`. Es, por tanto, un artefacto de demostracion con conmutacion por pose, no una politica general desplegable tal cual.

## Capacidades

- Locomocion bipeda perpetua ("runs until told otherwise"): genera una marcha continua, cargada en una ranura de politica del robot.
- Entrada de observacion de 61 dimensiones y salida de 14 acciones a 50 Hz, con normalizador integrado en el ONNX.
- Politica reactiva a altura, velocidad y distancia durante el entrenamiento.
- Conmutacion por pose: deteccion de las cinco poses de inicio conocidas para reproducir carreras pregrabadas y red de respaldo en el resto de casos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- Resultado declarado: 0,705 s como tiempo de entrada en la Arena de microduck, con cinco ejecuciones.

## Casos de uso

- Reproduccion de la entrada de competicion: carga la ranura con `robotctl policy load <slot> ...` y replica las cinco carreras grabadas desde las poses oficiales de la Arena, reproduciendo el tiempo declarado de 0,705 s.
- Investigacion sobre aprendizaje por refuerzo para robotica de bajo coste: sirve como linea base documentada (PPO en fisica GPU, red de 2x256) para comprobar politicas derivadas y medir tiempos en la Arena.
- Aprendizaje por destilacion o inicializacion: el autor invita expresamente a partir de su politica como maestro para entrenar politicas propias sin condiciones, util para arrancar experimentos de marcha en microduck.
- Remezcla rapida de repertorios de marcha: el propio autor senala que pulir, editar o empalmar las carreras grabadas es admisible, lo que permite construir variantes de la entrada a partir de sus cinco trayectorias.
- Documentacion del estandar de manifiestos de microduck: `manifest.json` sigue el esquema 2 descrito en `docs/policy-manifest.md` del repositorio del demonio, y sirve como plantilla para empaquetar policies.
- Banco comparativo interno de politicas comunitarias: permite comparar tiempos frente a las políticas de dafrost22 y jrubiosainz sobre el mismo simulador y las mismas poses de salida.
- Demostracion divulgativa en simulacion: grabaciones cortas para ilustrar como una red neuronal pequena controla un bipedo a 50 Hz; no apto para exhibiciones en vivo sobre hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es el tiempo declarado de entrada en la Arena (0,705 s) a partir de cinco ejecuciones, sin tabla comparativa ni metricas de simulador verificables.

## Requisitos de hardware

- Inferencia en robot: CPU del propio microduck mediante `robotctl` (demonio que carga `policy.onnx` en una ranura); no se reportan requisitos de VRAM.
- Inferencia en servidor: al ser una MLP de 2 capas de 256 unidades y un ONNX de peso reducido (tamano de repo mostrado: 0,0 GB), cabe en CPU sin GPU dedicada.
- GPU recomendadas: no disponibles; el uso intensivo de GPU en el flujo del autor se dio durante el entrenamiento (PPO en copia GPU de la fisica), no en inferencia.
- Caben en cualquier GPU de consumo, dado que no se necesita GPU; no hay cifras publicadas de latencia ni throughput de inferencia.
- Opciones de despliegue: `robotctl policy load` sobre microduck en simulacion; el ONNX puede ejecutarse con cualquier runtime compatible con ONNX en CPU. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de estos tipos.
- Restriccion practica: el archivo esta pensado para simulacion ("simulation only, not for a real robot"), y la ausencia de la red entrenada impide usarlo como politica continua desde poses arbitrarias.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / control | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-gradient-ascent-v12-own-policy-0705` | Politica RL para microduck (ONNX) | repo 0,0 GB; red 2x256 segun card | 61-dim obs, 14 acciones, 50 Hz | 0,705 s (Arena, 5 ejecuciones) | no disponible | Publico en HF; 0 descargas, 0 likes |
| `dafrost22/microduck-rosscomp-hill-get-your-own-policy` | Politica RL base (maestro) | no disponible | Estandar microduck (61-dim, 14 acciones, 50 Hz) | no disponible | no disponible | Publico en HF |
| `jrubiosainz/microduck-hill-d36-own-policy-64d902d3` | Politica RL para microduck | no disponible | Estandar microduck | no disponible (citada por ritmo) | no disponible | Publico en HF |
| `jrubiosainz/microduck-hill-d49-own-policy-9e9856ae` | Politica RL para microduck | no disponible | Estandar microduck | no disponible (citada por ritmo) | no disponible | Publico en HF |

La comparacion estricta de tiempos entre estos modelos no es posible con la informacion disponible; las tres politicas comunitarias comparten interfaz de microduck (61-dim, 14 acciones, 50 Hz) y sirven de referencia de ritmo, pero no se publican metricas en esta ficha.

## Limitaciones y advertencias

- Excluido para robot real: el autor indica "simulation only, not for a real robot".
- El archivo no contiene la red entrenada: solo reproduce cinco carreras grabadas reconocidas por la pose de inicio; desde otras poses actua una red anterior (`songkran-duck_6027`) distinta de la red descrita.
- Licencia no disponible: no hay terminos legales verificables; la invitacion del autor a usar, entrenar o remezclar es una norma de "honor" sin fuerza contractual, con la peticion de nombrar "DenRakEiw's Unpaid Intern" a cualquier derivado que modifique las carreras.
- Recomendacion de uso: descargas 0 y likes 0; repositorio creado y actualizado el mismo dia (27 de diciembre de 2026), sin historial de uso ni verificacion comunitaria.
- Procedencia del codigo: escrito con agentes de IA y exportado desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad del entrenamiento.
- Sesgos y alucinacion: no aplican de forma directa al no ser un modelo de lenguaje, aunque si hay riesgo de sobreajuste a las cinco poses de inicio de la Arena y a la fisica simulada.
- Ausencia de benchmarks verificables y de idiomas soportados: no hay datos de idiomas ni de robustez frente a perturbaciones del entorno.
- No se han publicado datos de cuantizacion ni de parametros totales, lo que impide estimar consumo de memoria con precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-gradient-ascent-v12-own-policy-0705
- Repositorio de microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Modelo base (maestro): https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Referencia de ritmo 1: https://huggingface.co/jrubiosainz/microduck-hill-d36-own-policy-64d902d3
- Referencia de ritmo 2: https://huggingface.co/jrubiosainz/microduck-hill-d46-own-policy-d22fe3a6
- Referencia de ritmo 3: https://huggingface.co/jrubiosainz/microduck-hill-d49-own-policy-9e9856ae
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL publica en la informacion disponible)
- Especificacion del manifiesto: `docs/policy-manifest.md` en el repositorio del demonio de microduck (sin URL publica en la informacion disponible)
