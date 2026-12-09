# GinDuck/microduck-gin-sock-c18

## Resumen

microduck-gin-sock-c18 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario GinDuck en Hugging Face. No se trata de un modelo de lenguaje, sino de un controlador entrenado por refuerzo que genera una marcha (gait) perpetua a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 acciones de control. Se distribuye como un grafo ONNX autocontenido que se carga directamente en una ranura de política del robot.

El modelo es un compuesto de semillas de otros participantes en la Microduck Arena: las semillas 2, 3, 4 y 5 reproducen sin cambios la política quicksilver-sock-heist-nov18-v5 de HlibPlakhtii, y la semilla 1 reproduce la Counter s5 4.790 de jrubiosainz. El autor declara explícitamente que no hay mejora propia de semilla en esta entrada y que la red de respaldo (fallback net) es propia. El resultado declarado es un tiempo de 4,771 s en la réplica local x86, con un rango de [4,640, 5,090, 4,655, 4,680, 4,790].

Su relevancia es acotada: es una entrada de competición de robótica con 36 descargas y sin likes, orientada a la evaluación comparativa de políticas de locomoción en la Microduck Arena. La información pública disponible es muy escasa: no se detallan parámetros, arquitectura interna ni datos de entrenamiento más allá de la referencia al repositorio y commit usados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning exportada a ONNX; red interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como policy.onnx) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con esquema 2 del manifiesto de políticas microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tamano del repo | 0,0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal. Se sabe que es una política entrenada por refuerzo (tag reinforcement-learning) y exportada como grafo ONNX, con el normalizador de observaciones integrado en el propio fichero policy.onnx, de modo que la política consume observaciones en bruto. El control opera a 50 Hz con un vector de observación de 61 dimensiones y un vector de acción de 14 dimensiones.

El entrenamiento se realizó con el repositorio pollen-robotics/microduck_rl, rama talent-3, commit debcfcae0. La entrada es un compuesto: cuatro de las cinco semillas replican la política quicksilver-sock-heist-nov18-v5 de HlibPlakhtii (run 01M7NV7ASVGPZH7AP0YKBT8) y una semilla replica la Counter s5 4.790 de jrubiosainz (run 01M7JVJ71N7BABY0M9RMCZ). No se documentan número de tokens, composición de dataset, ni uso de RLHF o DPO, que no aplican a este tipo de política. El autor indica que no hay mejora propia de semilla y que la red de respaldo es propia.

## Capacidades

- Generación de una marcha perpetua para el robot microduck: la política se ejecuta de forma continua hasta que se le indique lo contrario.
- Control de locomoción a 50 Hz con 14 acciones a partir de 61 observaciones.
- Carga directa en una ranura de política del robot mediante el comando robotctl policy load.
- Normalización de observaciones integrada en el ONNX, por lo que acepta observaciones en bruto sin preprocesado externo.
- Compatibilidad con el manifiesto de políticas microduck en su esquema 2.
- Reproducción de trayectorias de otras políticas de la arena (semillas heredadas de HlibPlakhtii y jrubiosainz).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni visión: es un controlador motor, no un modelo generativo.

## Casos de uso

- Evaluación comparativa de políticas de locomoción: sirve como entrada de referencia en la Microduck Arena para medir tiempos de marcha frente a otras políticas, con un resultado declarado de 4,771 s en réplica x86.
- Reproducción de resultados de terceros: al replicar semillas de HlibPlakhtii y jrubiosainz, permite verificar la reproducibilidad de sus trayectorias en un entorno local.
- Pruebas de integración del daemon robotctl: útil para validar el flujo de carga de políticas en ranuras y el esquema 2 del manifiesto en un robot real o simulado.
- Benchmark de simulación a realidad: el autor indica que es solo simulación, por lo que puede emplearse para contrastar el comportamiento en la réplica x86 frente al robot físico.
- Base para experimentos de composición de semillas: dado que es un compuesto de políticas, sirve como punto de partida para estudiar cómo se combinan marchas de distintos autores.
- Docencia y divulgación en robótica con refuerzo: el modelo es ligero (repo de 0,0 GB) y se carga con un único comando, lo que facilita demostraciones de políticas de control en el microduck.
- Replay 3D y análisis de trayectorias: la política puede visualizarse en la aplicación QuackPack, que muestra cada ejecución como replay 3D.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los tiempos de la réplica local x86 declarados por el autor:

| Metrica | Valor |
|---|---|
| Tiempo en réplica local x86 | 4,771 s |
| Rango de tiempos | [4,640, 5,090, 4,655, 4,680, 4,790] |
| Mejora propia de semilla | ninguna (compuesto de semillas de terceros) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB, lo que sugiere un grafo ONNX muy pequeño, pero no se publica el número de parámetros.
- GPU recomendadas: no disponible. Al ser una política de control a 50 Hz con observaciones de 61 dimensiones, la inferencia en CPU es plausible, pero no se documenta.
- Cabe en GPU de consumo: probablemente sí por el tamaño del repo, aunque no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime (formato policy.onnx) y el daemon robotctl del microduck para carga en ranuras de política.
- Latencia y throughput estimados: no disponibles. El único dato temporal es el tiempo de marcha de 4,771 s en la réplica x86, que no es una medida de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-gin-sock-c18 (GinDuck) | no disponible | no aplica | 4,771 s en réplica x86 | no disponible | Hugging Face, 36 descargas |
| quicksilver-sock-heist-nov18-v5 (HlibPlakhtii) | no disponible | no aplica | no disponible | no disponible | referenciada como origen de semillas |
| Counter s5 4.790 (jrubiosainz) | no disponible | no aplica | 4,790 s (según la model card) | no disponible | referenciada como origen de semilla |

No se dispone de datos suficientes para una comparativa cuantitativa más amplia; las dos alternativas citadas son las políticas de las que este modelo hereda semillas.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que la entrada es únicamente de simulación; no se documenta validación en robot físico.
- Sin mejora propia: el modelo es un compuesto de semillas de terceros y el autor declara que no hay mejora propia de semilla en esta entrada.
- Licencia no disponible: no se especifican términos de uso, lo que impide evaluar su uso comercial con seguridad.
- Idiomas no aplicables: al ser una política de control motor, no tiene capacidades lingüísticas.
- Sin datos de arquitectura ni parámetros: no es posible estimar coste de inferencia, sesgos o robustez a partir de la información pública.
- Dependencia de créditos de terceros: parte de las trayectorias provienen de HlibPlakhtii, jrubiosainz, rumezhak y lphatnguyen, lo que puede condicionar su reutilización.
- Riesgo de sobreajuste a la réplica local x86: el tiempo declarado corresponde a un entorno concreto y no necesariamente se transfiere al robot físico.
- Sin métricas de robustez: no se publican datos sobre comportamiento ante perturbaciones, terreno variable o fallos de sensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-c18
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama talent-3, commit debcfcae0)
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
