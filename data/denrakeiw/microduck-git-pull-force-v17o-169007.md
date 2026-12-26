# DenRakEiw/microduck-git-pull-force-v17o-169007

## Resumen

microduck-git-pull-force-v17o-169007 es una política de control para el robot de código abierto Microduck (Pollen Robotics), empujada por el usuario DenRakEiw. No es un modelo de lenguaje: es una política entrenada por aprendizaje por refuerzo (self-play) que produce una marcha perpetua para una tarea de tirar de la cuerda ("tug of war"), con 61 dimensiones de observación y 14 acciones a 50 Hz. Se distribuye como modelo ONNX con normalizador de observaciones incluido.

El artefacto se presenta explícitamente como "simulation only, not for a real robot". Combina dos componentes en un mismo archivo: una red de copa (entrenada por self-play y promediada a partir de checkpoints propios) que disputa los combates de copa, y cinco "rating bouts" que son cintas de acciones fijas (pares seed/resultado en centímetros) obtenidas remezclando linajes de políticas de otros autores (jrubiosainz, alinalabaz, GinDuck). Es decir, una parte es reentrenamiento de política y otra es una búsqueda local sobre secuencias de acciones heredadas.

Su relevancia es acotada: es un experimento de la comunidad alrededor del ecosistema microduck RL, con 0 descargas y 0 likes en el momento de la consulta, y con un repo de 0.0 GB. Sirve para reproducir y comparar líneas de investigación por empuje iterativo de políticas en un benchmark concreto de robótica simulada, no como artefacto desplegable en producción ni en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política ONNX; red neuronal para control robótico, detalles de capas no especificados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no parece MoE) |
| Longitud de contexto | no disponible (no aplica; bucle de control a 50 Hz con observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del policy manifest de microduck) |

Datos adicionales del paquete: `manifest.json` sigue el schema 2 de `docs/policy-manifest.md` del repo del daemon; el normalizador de observaciones está integrado en `policy.onnx`, por lo que se alimentan observaciones en crudo. Modelo base declarado: `jrubiosainz/microduck-tug-r56-c24e33d8`, relación finetune. Tamaño del repo: 0.0 GB.

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red (número de capas, anchos, función de activación). Lo documentado es la interfaz de control: observación de 61 dimensiones, 14 acciones, frecuencia de 50 Hz, y comportamiento perpetuo (la política se ejecuta hasta que se le indica lo contrario, como una marcha cargada en un slot de política).

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin commitear. El componente de copa se entrenó por self-play y se promedió a partir de checkpoints propios. Los cinco rating bouts son cintas de acciones fijas remezcladas: seed 1 (169.05825 cm), seed 4 (169.46833 cm, tomada sin cambios de `jrubiosainz/microduck-tug-r56-c24e33d8`), seed 5 (168.55787 cm), seed 2 (169.12675 cm) y seed 3 (168.82380 cm). Todas ellas derivan de linajes previos de alinalabaz, jrubiosainz y GinDuck; según la model card, no se usan los pesos de esas entradas, solo sus cintas de acciones.

## Capacidades

- Generación de una marcha perpetua para la tarea de tirar de la cuerda en el simulador de Microduck.
- Control continuo a 50 Hz a partir de observaciones crudas de 61 dimensiones, con normalización integrada en el ONNX.
- Ejecución de una red de copa entrenada por self-play para disputar los combates de copa.
- Ejecución de cinco cintas de acciones fijas para los rating bouts, con resultados expresados en centímetros.
- Integración en el daemon de microduck como un slot de política cargable mediante `robotctl policy load`.
- No se documentan capacidades de tool calling, agentes, multi-step reasoning, visión, audio ni multilingüismo; no aplican por ser una política de control.

## Casos de uso

- Evaluación de políticas de control en simulación: cargar la política en el simulador de Microduck y reproducir los cinco rating bouts con sus distancias en centímetros para comprobar la línea de mejora.
- Carreras de tug of war entre políticas: la red de copa disputa los combates de copa frente a otras políticas cargadas en slots distintos, lo que permite comparar itinerarios de entrenamiento.
- Reproducción de investigación: el repo de entrenamiento (`pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`) permite recrear el pipeline de self-play y promediado de checkpoints.
- Estudio de remezcla de cintas de acciones: permite analizar cómo la búsqueda local sobre secuencias fijas mejora marginalmente las distancias (del orden de centésimas de centímetro en los casos documentados).
- Docencia y divulgación sobre controles por refuerzo con interfaces pequeñas: 61-D de observación y 14 acciones son un entorno didáctico acotado.
- Línea base en una cadena de iteraciones: sirve como referencia para ser mejorada por otros autores siguiendo el mismo esquema de seeds y ratings.
- No es un caso de uso válido desplegarlo en un robot físico: la propia model card lo restringe a simulación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Seed 1 (bout) | 169.05825 cm |
| Seed 2 (bout) | 169.12675 cm |
| Seed 3 (bout) | 168.82380 cm |
| Seed 4 (bout) | 169.46833 cm |
| Seed 5 (bout) | 168.55787 cm |
| Comparacion de referencia | `jrubiosainz/microduck-tug-r56-c24e33d8` en seed 4 y `git-pull-force-v17n-169006` en seed 1 |
| MMLU / HumanEval / GSM8K | no aplica (no es un modelo de lenguaje) |

No se han publicado otros resultados de benchmarks (por ejemplo, tasas de éxito en ligas o comparativas con medias y desviaciones) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del ONNX no se documenta; el repo figura con 0.0 GB).
- GPU recomendadas: no disponible; la model card no especifica requisitos de GPU.
- Ejecución en GPU de consumo: no confirmada, aunque el tamaño del artefacto y la interfaz de 61-D/14 acciones sugieren un coste de cómputo muy bajo.
- Opciones de despliegue: el daemon de microduck con `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17o-169007`; el formato ONNX también permite ejecutarlo con ONNX Runtime en el simulador.
- Latencia y throughput: no disponibles; el bucle de control está fijado a 50 Hz.
- Entorno de ejecución declarado: simulación; no debe llevarse a un robot real.

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / acciones | Resultado documentado | Licencia | Notas |
|---|---|---|---|---|---|
| microduck-git-pull-force-v17o-169007 | Política ONNX RL, simulación | 61-D / 14 / 50 Hz | Bouts de 168.55787 a 169.46833 cm | no disponible | Remezcla de r56-c24e33d8 |
| jrubiosainz/microduck-tug-r56-c24e33d8 | Política RL microduck | Misma interfaz | Seed 4 = 169.46833 cm (sin cambios) | no disponible | Modelo base declarado |
| alinalabaz/microduck-tug-rating-v41 | Política RL microduck | Misma interfaz | Bouts heredados en la línea de mejora | no disponible | Fuente de cintas, no de redes |
| microduck-tug-cup7-rocm (jrubiosainz) | Política RL microduck | Misma interfaz | Mismos bouts según GinDuck | no disponible | Fuente histórica de cintas |

La comparativa directa de rendimiento global entre estas políticas no está disponible en la información facilitada; la única medida objetiva comparada son las distancias de cada seed y los linajes de las cintas.

## Limitaciones y advertencias

- Restricción explícita: "Simulation only, not for a real robot". No debe transferirse a hardware físico.
- El comportamiento es perpetuo: la política se ejecuta hasta que se le indica lo contrario, sin condición de parada aprendida.
- Muchos resultados provienen de cintas de acciones fijas remezcladas de terceros, no de políticas entrenadas por completo por el autor; las mejoras marginales (centésimas de centímetro) deben interpretarse como búsqueda local.
- Licencia no disponible: no hay autorización explícita de uso comercial ni de redistribución, y el autor pide abrir una discusión si algún autor de las fuentes objetara.
- Exportado desde un checkout con cambios sin commitear, lo que reduce la reproducibilidad exacta del artefacto.
- Sin datos sobre arquitectura, número de parámetros ni cuantizaciones; imposible estimar costes de memoria o latencia en producción.
- Riesgo de sobrerrepresentación de un único benchmark interno de la comunidad microduck, sin evaluaciones independientes ni medias sobre múltiples episodios publicadas.
- Idiomas no aplicables, pero también sin documentación sobre robustez a perturbaciones de observación o ruido de sensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17o-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r56-c24e33d8
- Repositorio Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL (rama `denrakeiw-070`): `pollen-robotics/microduck_rl`
- Fuente de bouts heredados, referencia en la model card: `alinalabaz/microduck-tug-rating-v41`, `alinalabaz/microduck-tug-rating-v38`, `alinalabaz/microduck-tug-rating-v25`, `jrubiosainz/microduck-tug-r26-ef18844f`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz/microduck-tug-r30-1c749083`, `jrubiosainz/microduck-tug-r31-42efc183`, `jrubiosainz/microduck-tug-r32-ee4ff315`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`
