# DenRakEiw/microduck-quacktum-leap-rollers-v15-own-policy-0838

## Resumen

microduck-quacktum-leap-rollers-v15-own-policy-0838 es una política de control por refuerzo para el robot bípedo de bajo coste microduck (proyecto de Pollen Robotics), especializada en desplazamiento sobre ruedas («rollers»). La publica el usuario DenRakEiw y se distribuye como un fichero ONNX con normalizador de observaciones integrado, pensado para cargarse directamente en un slot de política del demonio `robotctl` del robot.

La política se entrenó mediante un flujo de dos fases: primero imitación de una red de marcha (gait network) de a1rb4Ck/microduck-roller-2m como profesor, y después ajuste con PPO en una copia GPU de la física del «Arena» para optimizar velocidad. El autor declara que la red entrenada (capas ocultas de 384 y 256 neuronas, con entradas adicionales de velocidad, altura, distancia y giro de rueda) no está incluida en el repositorio: el fichero replaya cinco trayectorias grabadas que se reconocen por la pose de inicio, y desde cualquier otra pose inicial delega en una red de marcha antigua no entrenada para ruedas.

Es relevante como ejemplo de política de refuerzo empaquetada para robótica de consumo con un formato de despliegue muy simple (ONNX + manifiesto JSON a 50 Hz), aunque su valor práctico está limitado por ser una entrada de competición en simulación y no una política generalizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (capas ocultas de 384 y 256 neuronas) entrenada con PPO; exportada a ONNX |
| Parametros totales | No disponible (el artefacto distribuido contiene trayectorias grabadas, no los pesos de la red) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; política perpetua con observación de 61 dimensiones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible en los metadatos; la model card incluye una regla informal de atribución («DenRakEiw's Unpaid Intern») para remixes |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política es una red densa con dos capas ocultas de 384 y 256 unidades que toma una observación de 61 dimensiones (incluyendo velocidad, altura, distancia y giro de ruedas) y emite 14 acciones a 50 Hz. El entrenamiento se hizo en dos etapas: una primera de imitación tomando como profesor únicamente la red de marcha de a1rb4Ck/microduck-roller-2m (sin usar las tablas grabadas de ese repositorio), y una segunda con PPO en una copia GPU de la física del Arena para maximizar velocidad. Durante parte del entrenamiento se usó como referencia de ritmo (solo distancia frente a tiempo) la entrada previa quacktum-leap-rollers-v1-0883 y, más tarde, jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8, sin utilizar acciones grabadas de ninguna de ellas.

El autor indica que el código de entrenamiento está en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El fichero ONNX distribuido integra el normalizador de observaciones, de modo que la política consume observaciones en bruto. Es importante señalar que los pesos de la red entrenada no se incluyen en el repositorio: el artefacto replaya cinco ejecuciones grabadas y selecciona una u otra según la pose de inicio.

## Capacidades

- Control locomotor perpetuo sobre ruedas («rollers») a 50 Hz: mantiene la marcha hasta que se le indique lo contrario.
- Reconocimiento de cinco poses de inicio oficiales del Arena, cada una asociada a una trayectoria grabada optimizada.
- Desplazamiento con la pose erguida durante el arranque (idea tomada de la entrada de jrubiosainz), en lugar de agachado.
- Ejecución autónoma en el robot mediante `robotctl policy load`, sin bucle de entrenamiento.
- Inferencia ONNX con normalizador embebido, lo que simplifica la integración en el demonio del robot.
- No dispone de capacidades de lenguaje, visión, tool calling, planificación multi-paso ni razonamiento simbólico: es exclusivamente una política de control motor.

## Casos de uso

- Demostración de locomoción sobre ruedas en el robot microduck: cargar el manifiesto en un slot de política permite reproducir las cinco ejecuciones grabadas y observar la gait resultante en el robot o en el simulador.
- Entrada de competición en el Arena en simulación: los resultados (0,838 s en las cinco salidas oficiales) sirven como referencia reproducible para comparar políticas de otros participantes.
- Profesor para entrenamiento por imitación: el autor autoriza explícitamente usar la política como profesor para entrenar políticas propias sin restricciones, útil para inicializar un agente que luego se ajuste con PPO en otro motor físico.
- Benchmark de infraestructura de RL: el flujo (imitación de gait network seguida de PPO en copia GPU de la física del Arena) sirve como plantilla para validar pipelines de simulación a gran escala con observaciones de 61 dimensiones y acciones de 14.
- Base para experimentos de currículo en velocidad: la referencia de ritmo (distancia/tiempo) permite estudiar cómo escalar la recompensa de velocidad en un controlador bípedo sobre ruedas.
- Prueba de integración del manifiesto schema 2: sirve para validar que un demonio `robotctl` carga correctamente `manifest.json` y `policy.onnx` con normalizador embebido en un flujo de despliegue real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo en las cinco salidas oficiales del Arena | 0,838 s (según la model card) |
| Entorno | Simulación únicamente; el autor indica «not for a real robot» |
| Comparativa con otros modelos | No se han publicado resultados de benchmarks en la informacion disponible |

## Requisitos de hardware

- Inferencia en robot: la política se ejecuta en el propio microduck a 50 Hz mediante `robotctl`; el autor no detalla CPU, memoria ni acelerador necesarios.
- Ejecución en PC o servidor: al ser un modelo ONNX de red densa con capas de 384 y 256 neuronas, cabe en cualquier CPU moderna y en GPU consumer; no se publican cifras de VRAM ni de latencia.
- No requiere GPU para la inferencia, aunque el entrenamiento (PPO en copia GPU de la física del Arena) sí necesita GPU según el autor.
- Opciones de despliegue: `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v15-own-policy-0838` sobre el demonio de microduck; el formato ONNX permite además ejecución con ONNX Runtime o librerías equivalentes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v15-own-policy-0838 | Política RL sobre ruedas (replay de 5 trayectorias) | 61-D obs., 14 acciones, 50 Hz | 0,838 s en el Arena | No disponible | Hugging Face (0 descargas, 0 likes) |
| a1rb4Ck/microduck-roller-2m | Red de marcha para rollers (profesor) | No disponible | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política RL sobre rollers | No disponible | No disponible | No disponible | Hugging Face |
| DenRakEiw/microduck-quacktum-leap-rollers-v1-0883 | Entrada previa del mismo autor | No disponible | 0,883 s en el Arena (referencia citada por el autor) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo apta para simulación: el autor indica explícitamente que no está pensada para un robot real.
- No generaliza: el artefacto replaya cinco trayectorias grabadas seleccionadas por pose de inicio; desde cualquier otra pose delega en una red de marcha antigua no entrenada sobre ruedas.
- Los pesos de la red entrenada no están incluidos en el repositorio; el fichero ONNX no reproduce la política aprendida para entradas arbitrarias.
- Entrenamiento reproducible solo de forma parcial: el código se exportó desde un checkout con cambios sin confirmar, rama `denrakeiw-070`, commit `6c0b5d452`.
- Licencia no declarada en los metadatos; la model card impone solo una regla de honor para remixes (denominar la entrada «DenRakEiw's Unpaid Intern»), sin términos legales para uso comercial.
- Sin resultados de benchmarks más allá del tiempo declarado en el Arena, sin evaluación de robustez, estabilidad ni sesgos.
- Autoría asistida por agentes de IA según la propia model card; el mantenimiento y soporte del repositorio no están garantizados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v15-own-policy-0838
- https://huggingface.co/a1rb4Ck/microduck-roller-2m
- https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- https://github.com/pollen-robotics/microduck
- https://github.com/pollen-robotics/microduck_rl (rama `denrakeiw-070`, commit `6c0b5d452`)
