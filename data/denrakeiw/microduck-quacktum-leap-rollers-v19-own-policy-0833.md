# DenRakEiw/microduck-quacktum-leap-rollers-v19-own-policy-0833

## Resumen

`DenRakEiw/microduck-quacktum-leap-rollers-v19-own-policy-0833` es una política de control por refuerzo para el robot microduck de Pollen Robotics, publicada como entrada de la Arena de microduck con un tiempo declarado de 0,833 s sobre cinco arranques oficiales. El modelo es un ajuste fino del modelo base `a1rb4Ck/microduck-roller-2m`, que se usó únicamente como red docente para enseñar el patrón de rodadura inicial; la red propia tiene capas ocultas de 384 y 256 neuronas y observa además velocidad, altura, distancia y giro de rueda.

La red se entrenó después con PPO en una réplica GPU de la física de la Arena para optimizar velocidad, y sus trayectorias se grabaron en los cinco arranques oficiales y se aceleraron con una búsqueda propia. Es relevante ahora porque demuestra un flujo completo de entrenamiento con refuerzo y evaluación en un robot open source de bajo coste, pero con una advertencia importante: el archivo publicado no contiene la red entrenada, sino una reproducción de las cinco ejecuciones grabadas, reconocidas por la pose de arranque.

El paquete se distribuye como `policy.onnx` con el normalizador de observaciones integrado y un `manifest.json` conforme al esquema 2 de manifiestos de políticas de microduck. El autor indica que es solo para simulación y que no debe usarse en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected con capas ocultas de 384 y 256 neuronas; entrada de observacion de 61 dimensiones y salida de 14 acciones |
| Parametros totales | no disponible (el archivo publicado no incluye la red entrenada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control reactiva a 50 Hz; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible; exportacion en ONNX |
| Idiomas soportados | no aplica (modelo de control robotico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado, acompanado de `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La politica es una red de control por refuerzo que consume observaciones de 61 dimensiones a 50 Hz y emite 14 acciones para el microduck sobre ruedas. Frente a la red de marcha de `a1rb4Ck/microduck-roller-2m`, que se empleo como docente, esta red amplia la entrada con velocidad, altura, distancia y giro de rueda, y usa capas ocultas de 384 y 256 neuronas. La fase inicial de imitacion replica el comportamiento de la red docente; la fase posterior aplica PPO en una copia GPU de la fisica de la Arena para maximizar velocidad.

Para el entrenamiento se usaron referencias de ritmo (distancia sobre tiempo) de dos entradas de `jrubiosainz`, `microduck-roller-d69-own-policy-4e8c00c8` y `microduck-roller-d80-own-policy-217a4b96`, y anteriormente de la entrada `quacktum-leap-rollers-v1-0883`. El autor declara que no se utilizaron acciones grabadas de esas entradas. Las cinco ejecuciones finales se grabaron en los arranques oficiales y se optimizaron mediante una busqueda propia. Desde cualquier pose de arranque distinta de las cinco reconocidas, toma el control una red de marcha antigua del autor no entrenada sobre ruedas. El codigo de entrenamiento se encuentra en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios no confirmados.

## Capacidades

- Control de locomocion sobre ruedas del robot microduck a 50 Hz con 14 acciones.
- Reconocimiento de las cinco poses de arranque oficiales de la Arena y reproduccion de la ejecucion grabada asociada.
- Observacion ampliada con velocidad, altura, distancia y giro de rueda durante el entrenamiento de la red propia.
- Politica perpetua: ejecuta la marcha hasta que se le envia otra orden, cargada en una ranura de politica del demonio.
- Compatibilidad con el pipeline `robotctl policy load` de microduck.
- No soporta llamadas a herramientas, agentes, generacion de texto ni capacidades multilingues: es una politica de control, no un modelo de lenguaje.
- No debe usarse en un robot real segun el autor; ambito declarado: solo simulacion.

## Casos de uso

- Evaluacion comparativa en la Arena: cargar la politica en microduck simulado y medir el tiempo sobre los cinco arranques oficiales (0,833 s declarados) frente a otras entradas del ranking.
- Base docente para nuevas politicas: usar esta politica como red docente para entrenar una politica propia con PPO u otro algoritmo de refuerzo, sin restricciones segun el autor.
- Estudio de transferencia de politicas de marcha a rodadura: comparar el comportamiento de la red docente `microduck-roller-2m` con la red ampliada en observaciones sobre el mismo entorno fisico.
- Prototipado de controladores reactivos con observaciones base (pose, velocidad, giro): el formato ONNX con normalizador integrado permite integrarla en un bucle de control a 50 Hz sin preprocesado externo.
- Integracion en el demonio de microduck: registrar `policy.onnx` y `manifest.json` en una ranura mediante `robotctl` para reproducir el manifiesto de esquema 2 en pruebas de despliegue.
- Analisis de fisica simulada: reproducir las cinco trayectorias y comparar la dinamica del modelo con la fisica oficial de la Arena para validar simuladores.
- Educacion y demostracion de RL en robotica de bajo coste: ilustrar un pipeline de imitacion seguido de PPO sobre un robot de 61-D de observacion y 14 acciones.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Tiempo en cinco arranques oficiales | 0,833 s | Declarado por el autor sobre los cinco arranques oficiales de la Arena |
| Politica perpetua | si | Ejecuta hasta que se le indica lo contrario |
| Frecuencia de control | 50 Hz | Segun model card |
| Observacion / acciones | 61 D / 14 acciones | Segun model card |
| MMLU, HumanEval, GSM8K | no aplica | Modelo de control robotico, no de lenguaje |

No se han publicado resultados de benchmarks de lenguaje en la informacion disponible. Los unicos datos de rendimiento son el tiempo de 0,833 s en los cinco arranques oficiales y las especificaciones de interfaz (61-D, 14 acciones, 50 Hz).

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; con capas ocultas de 384 y 256 neuronas sobre entradas de 61 dimensiones, la red es pequena y cabe sobradamente en GPU consumer o en CPU.
- GPU recomendadas: ninguna indicada por el autor; el archivo publicado es una reproduccion de trayectorias en ONNX, por lo que el coste de inferencia es minimo.
- GPU consumer: compatible con practicamente cualquier GPU o CPU, segun el tamano de la red descrita.
- Opciones de despliegue: ONNX Runtime a traves del demonio del robot (`sudo robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v19-own-policy-0833`); el entrenamiento se realizo en una copia GPU de la fisica de la Arena.
- Latencia y throughput estimados: control a 50 Hz, es decir, 20 ms por paso; no se publican mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v19-own-policy-0833 | no disponible | no aplica | 0,833 s en cinco arranques oficiales | no disponible | Hugging Face, 0 descargas, 0 likes |
| a1rb4Ck/microduck-roller-2m | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| jrubiosainz/microduck-roller-d80-own-policy-217a4b96 | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | Hugging Face |

Las alternativas se citan en la model card como modelos base (el primero) y referencias de ritmo (los dos de `jrubiosainz`); no se han proporcionado parametros, licencias ni resultados comparables.

## Limitaciones y advertencias

- El archivo publicado no contiene la red entrenada: contiene la reproduccion de las cinco ejecuciones grabadas, reconocidas por la pose de arranque. Por tanto, el comportamiento solo es fiel en esas cinco poses.
- Desde cualquier otra pose de arranque toma el control una red de marcha antigua no entrenada sobre ruedas, con comportamiento fuera del ambito de la entrada.
- Uso declarado solo en simulacion: el autor advierte explicitamente de que no debe usarse en un robot real.
- Licencia no disponible: la model card invita a usarla y remezclarla libremente como docente, pero sin una licencia explicita no puede confirmarse la base legal para uso comercial.
- Dependencia de las limitaciones observacionales de la Arena: la red necesita velocidad, altura y distancia, datos que la Arena no suministra a las entradas, lo que motivo la sustitucion por trayectorias grabadas.
- Riesgo de alucinacion no aplica; el riesgo analogo es la degradacion fuera de distribucion (poses, superficies o dinamica no contempladas).
- Sin sesgos idiomaticos por tratarse de un modelo de control, pero sin garantias de robustez en condiciones fisicas distintas a las de la Arena.
- Estado del repositorio: el commit de entrenamiento se exporto desde un checkout con cambios no confirmados, lo que dificulta la reproducibilidad exacta.
- La casa recomienda renombrar a "DenRakEiw's Unpaid Intern" las variantes que solo pulan o editen las ejecuciones grabadas; es una regla de honor, no una condicion legal verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v19-own-policy-0833
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Referencia de ritmo D69: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Referencia de ritmo D80: https://huggingface.co/jrubiosainz/microduck-roller-d80-own-policy-217a4b96
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa en la informacion proporcionada)
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del demonio de microduck (sin URL directa en la informacion proporcionada)
