# GinDuck/microduck-gin-hill-r12271100

## Resumen

`GinDuck/microduck-gin-hill-r12271100`, comercializado en la model card como "QuackPack Hill r27b", es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo no genera texto ni imágenes: recibe observaciones del robot (61 dimensiones) y emite 14 acciones de control a 50 Hz, funcionando como una marcha perpetua que se ejecuta de forma continua hasta que se le indica lo contrario.

Lo publica el usuario GinDuck bajo la librería y etiqueta `microduck`, en formato ONNX, y está etiquetado como pipeline de robótica. La model card indica explícitamente que es un modelo de simulación ("Simulation only") y que recombina ejecuciones públicas de otros autores (dafrost22 y jrubiosainz, semilla a semilla), por lo que no procede de un entrenamiento original completo.

Su relevancia es acotada: el repositorio no tiene descargas ni likes, no declara licencia ni idiomas y el tamaño del repo es de 0,0 GB, lo que sugiere un artefacto muy pequeño (o vacío) y un modelo experimental de nicho para la comunidad de microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (arquitectura de red no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 dimensiones de observación a 50 Hz |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX |
| Idiomas soportados | No disponibles (modelo no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2 del manifiesto de políticas de microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Normalizador de observaciones | Integrado en `policy.onnx` (se alimentan observaciones en bruto) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red en la información disponible. Se sabe que es una política de control entrenada con aprendizaje por refuerzo para el microduck, con 61 entradas de observación y 14 salidas de acción a 50 Hz, y que se exporta a ONNX con el normalizador de observaciones embebido, de modo que el consumidor debe pasar observaciones sin normalizar.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios sin confirmar. La model card indica que el modelo recombina ejecuciones públicas de dafrost22 y jrubiosainz semilla a semilla, y que es de uso exclusivamente en simulación. No se especifican número de tokens, composición de datos, ni uso de RLHF o DPO (no aplican a un modelo de control). Tampoco se documenta ninguna innovación técnica como decodificación especulativa o atención lineal.

## Capacidades

- Generación de una marcha perpetua ("perpetual policy"): el robot camina de forma continua hasta que se le detiene.
- Control de locomoción del microduck a 50 Hz con 61-D de observación y 14 acciones.
- Carga como "gait" en una ranura de política del robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-hill-r12271100`.
- Integración con `manifest.json` conforme al schema 2 del manifiesto de políticas del daemon de microduck.
- Salida exportada a ONNX, lista para inferencia embebida.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; no tiene capacidades multilingües.

## Casos de uso

- Locomoción en simulación del microduck: cargar la política en un entorno simulado del robot para obtener una marcha continua y evaluar su comportamiento frente a otras políticas en las competiciones "Arena race" y "cup" que menciona la model card.
- Pruebas de control en el daemon `robotctl`: usar el modelo como política de referencia en una ranura para validar el flujo de carga de manifiestos schema 2 y el pipeline de ONNX antes de desplegar otras políticas.
- Comparación de marchas en simulador: al ser un modelo pequeño de tipo "gait", permite enfrentarlo a otras políticas de la familia microduck para medir estabilidad y velocidad en el mismo escenario.
- Investigación de recombinación de políticas: sirve como ejemplo de política construida a partir de ejecuciones públicas de terceros (dafrost22, jrubiosainz) semilla a semilla, útil para estudiar técnicas de mezcla o selección de políticas.
- Benchmarking de pipelines de RL para robótica: el binomio `microduck_rl` (rama `talent-3`, commit `debcfcae0`) con exportación ONNX permite reproducir flujos de entrenamiento y exportación en robótica de bajo coste.
- Seguimiento en la aplicación QuackPack: la model card enlaza la app de iPhone que muestra carreras y copas del Arena, por lo que el modelo puede servir como participante o referencia en ese ecosistema de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y la política opera con 61 entradas y 14 salidas a 50 Hz, lo que en la práctica es compatible con inferencia en CPU o en microcontroladores con ONNX Runtime; no hay cifras oficiales.
- GPU recomendadas: no disponibles. No se requiere GPU para este tipo de política; un dispositivo con capacidad de ejecutar ONNX Runtime de baja latencia a 50 Hz (20 ms por ciclo) es suficiente.
- Cabe en GPU de consumo: sí, con toda probabilidad, al tratarse de una red de control muy pequeña; la model card no aporta requisitos específicos.
- Opciones de despliegue: ONNX (`policy.onnx`), carga en el robot mediante `robotctl policy load <slot> GinDuck/microduck-gin-hill-r12271100` y el daemon de microduck con manifiesto schema 2. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el modelo está diseñado para 50 Hz de control.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-hill-r12271100 | Política RL perpetua (marcha) | 61-D / 14 acciones a 50 Hz | ONNX | No disponible | Hugging Face, 0 descargas |
| Políticas base de `pollen-robotics/microduck_rl` (rama `talent-3`) | Políticas RL para microduck | 61-D / 14 acciones | No especificado | No disponible | Repositorio de Pollen Robotics |
| Políticas públicas de dafrost22 y jrubiosainz mencionadas en la model card | Políticas RL para microduck | 61-D / 14 acciones | No especificado | No disponible | No disponible |

No se dispone de datos de rendimiento de ninguna alternativa que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only": no debe asumirse validez en un robot físico sin validación previa.
- La política se construye recombinando ejecuciones públicas de terceros (dafrost22, jrubiosainz) semilla a semilla; la procedencia y las condiciones de uso de esas ejecuciones no están detalladas.
- No se declara licencia, por lo que el uso comercial y la redistribución quedan sin marco legal claro.
- El repo figura con 0,0 GB y no tiene descargas ni likes; conviene verificar que `policy.onnx` y `manifest.json` están efectivamente presentes antes de usarlo.
- Al ser una política perpetua, requiere un mecanismo externo para detenerla; la model card menciona que "runs until told otherwise".
- No hay documentación de la arquitectura, del número de parámetros ni de las condiciones de entrenamiento (número de episodios, vocabulario de recompensas, escenarios), lo que dificulta reproducir o auditar el modelo.
- La exportación se hizo desde un checkout con cambios sin confirmar en el commit `debcfcae0` de la rama `talent-3`, por lo que el estado exacto del código no es reproducible.
- El normalizador está embebido en `policy.onnx`: si se alimentan observaciones ya normalizadas, el control resultará incorrecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-hill-r12271100
- Repositorio microduck de Pollen Robotics: https://github.com/pollen-robotics/microduck
- Repositorio de RL (referenciado en la model card): `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
