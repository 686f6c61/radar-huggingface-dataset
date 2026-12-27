# DenRakEiw/microduck-sockrates-v16-4473

## Resumen

Microduck-sockrates-v16-4473 es una politica de control para robots con un modelo de redes neuronales, publicado por el usuario DenRakEiw en Hugging Face dentro de la familia microduck, un robot bipedo de bajo coste desarrollado por Pollen Robotics. Es un finetune (o mejor dicho, un remix compuesto) del modelo jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52 y se enmarca en una competicion de simulacion llamada arena, donde distintas politicas compiten en la tarea de recoger un calcetin. El modelo se exporta en formato ONNX y esta pensado para ejecutarse a 50 Hz con observaciones de 61 dimensiones y 14 acciones continuas.

Su relevancia es acotada: no es un modelo de lenguaje, sino una politica de control por refuerzo muy especializada. La novedad tecnica del autor es un sistema de cinco "cintas de acciones" fijas, una por cada semilla oficial del torneo, que se seleccionan segun la pose inicial del robot. Para el resto de poses iniciales, el modelo delega en una reds anterior (denominada songkran-duck_6027). Las cifras de rendimiento declaradas son tiempos de finalizacion de 4,473 s en la semilla global del ensayo, con mejoras de 5 ms por semilla frente a las versiones del modelo base.

Se trata de una publicacion experimental con 0 descargas y 0 likes en el momento de la consulta, creada el 26 de diciembre de 2026 y actualizada un minuto despues. No hay datos sobre licencia ni sobre el tamano del repositorio (0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para politica de control (detalles del cuerpo/red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de control; ventana de observacion 61-D) |
| Tipos de cuantizacion | no disponible (exportacion en ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) con manifest.json (schema 2) |
| Observacion | 61 dimensiones a 50 Hz |
| Acciones | 14 |
| Modelo base | jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52 |
| Libreria | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es una politica de control entrenada por aprendizaje por refuerzo (RL) para el robot Microduck de Pollen Robotics. La model card no describe la arquitectura interna de la red (capas, activaciones ni tamano de la misma), pero si el interfaz de ejecucion: observacion de 61 dimensiones, 14 acciones y frecuencia de 50 Hz. El normalizador de observaciones esta incrustado en policy.onnx, por lo que la entrada debe ser la observacion en bruto.

El entrenamiento se realizo en el repositorio pollen-robotics/microduck_rl, rama denrakeiw-070, con commit 6c0b5d452, exportado desde un checkout con cambios sin confirmar. El modelo no se entrena de cero, sino que es un remix que recopila y combina runs de varias versiones comunitarias (microduck-sock-heist-relay16-remix-f556ca52, microduck-sock-heist-relay10-remix-5a91b38a, microduck-sock-heist-composite-v21, microduck-sock-heist-tape-v15, etc.). La innovacion principal declarada es la sustitucion de la politica de navegacion por cinco cintas fijas, seleccionadas al arranque segun la pose inicial. La card indica que el codigo se escribio con agentes de IA. No se especifican hiperparametros, numero de episodios, distribucion de datos ni si hubo mecanismos tipo RLHF/DPO (que no aplican a un modelo de control).

## Capacidades

- Control motor para el robot Microduck (61-D observacion, 14 acciones, 50 Hz).
- Ejecucion de nueve gestos/cintas fijas: cinco cintas de competicion y una red de reserva para poses no reconocidas.
- Politica perpetua: se ejecuta hasta que otro modelo la sustituye.
- Reconocimiento de las cinco posiciones de inicio oficiales por la pose de partida.
- Carga en un slot de la politica mediante `sudo robotctl policy load <slot>`.
- No soporta tool calling, razonamiento, generacion de texto ni vision.
- Uso limitado a simulacion: la card advierte explicitamente de que no esta destinada a un robot real.

## Casos de uso

- Competicion experimental de simulacion: el modelo se usa dentro de la arena de microduck para obtener tiempos de finalizacion en tareas estandarizadas (recoger un calcetin), compitiendo con otros remixes de la misma familia.
- Evaluacion de politicas de control por refuerzo: permite reproducir los tiempos obtenidos (4,473 s) en las semillas oficiales, sirviendo como referencia para futuros finetunes.
- Experimentos de remezcla de politicas: al combinar cintas y redes de reserva, se puede usar como plantilla para construir nuevas politicas que hereden tramos concretos de trayectorias previas.
- Investigacion academica sobre politica perpetua: permite estudiar la estabilidad de una politica que ejecuta un bucle de gestos fijos a 50 Hz durante largos periodos.
- Desarrollo de utilidades de carga de politicas: el manifest.json en schema 2 puede usarse para probar el daemon de microduck (docs/policy-manifest.md) y validar la carga en slots.
- Estudio de artefactos de RL entrenados con agentes: el autor declara que el codigo se genero con agentes de IA, lo que convierte este modelo en ejemplo de trazabilidad de pipelines autonomos.
- No es adecuado para atencion al cliente, generacion de codigo, agentes de texto, traduccion ni ningun caso de uso de LLM.

## Benchmarks y rendimiento

La card reporta tiempos de finalizacion por semilla y compara con los modelos predecesores. No hay otros benchmarks publicados.

| Semilla | Tiempo v16 (s) | Referencia modelo base (s) | Mejora |
|---|---|---|---|
| 1 | 4,290 | 4,295 | 5 ms |
| 2 | 4,780 | 4,785 | 5 ms |
| 3 | 4,370 | 4,375 | 5 ms |
| 4 | 4,450 | 4,450 | 0 ms |
| 5 | 4,475 | 4,480 | 5 ms |

El tiempo global declarado es 4.473 s. Como referencia historica, la card cita: rumezhak/microduck-sock-heist-composite-v21 con 4,480 s de partida, jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52 con 4,295 s en la semilla 1, y jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a como fuente de las semillas 2, 3 y 5.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica tamano de red ni precision de pesos; el formato es ONNX).
- GPU recomendadas: no disponible. Al ser una politica de robot de 61 entradas y 14 salidas, en la practica se ejecuta en el propio robot o en un computador externo, pero la card no especifica requisitos.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: `robotctl` (daemon de microduck), con carga de `policy.onnx` y `manifest.json`.
- Latencia y throughput estimados: 50 Hz durante la ejecucion de la politica (20 ms por paso). No se reportan latencias por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Semilla 1 (s) | Semilla 4 (s) | Semilla 5 (s) | Licencia | Disponible |
|---|---|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v16-4473 | Politica RL remix | 4,290 | 4,450 | 4,475 | no disponible | HF (0 descargas) |
| jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52 | Politica RL | 4,295 | no disponible | no disponible | no disponible | HF |
| jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a | Politica RL | no disponible | 4,450 | 4,480 | no disponible | HF |
| rumezhak/microduck-sock-heist-composite-v21 | Politica RL (base) | 4,480 | no disponible | no disponible | no disponible | HF |
| alinalabaz/microduck-sock-heist-tape-v15 | Politica RL (base) | no disponible | no disponible | no disponible | no disponible | HF |
| dafrost22/microduck-rosscomp-shuffle-v1 | Politica RL (base) | no disponible | no disponible | no disponible | no disponible | HF |

## Limitaciones y advertencias

- El autor avisa explicitamente: "simulation only, not for a real robot". No debe usarse como controlador de un Microduck fisico sin validacion previa.
- Es un remix dependiente de cintas fijas: si la pose inicial no coincide con ninguna de las cinco reconocidas, delega en la red songkran-duck_6027, que puede no alcanzar los tiempos publicados.
- Licencia no disponible: no hay informacion sobre permisos de uso comercial o redistribucion.
- Repositorio vacio (0,0 GB segun Hugging Face): puede fallar la descarga de policy.onnx o manifest.json; conviene verificar antes de integrar.
- Eliminacion y sobreescritura de cintas: el autor invita a otros autores a abrir una discusion si tienen objeciones (clausula etica/social, no licencia).
- Sesgos conocidos: no disponible (modelo de control, no de lenguaje; el concepto de sesgo no aplica).
- Riesgo de alucinacion: no aplica.
- Limitaciones de idioma: no disponible (no es un modelo lingüistico).
- Trazabilidad: el codigo se escribio con agentes de IA y se exporto desde un checkout con cambios sin confirmar (commit 6c0b5d452, rama denrakeiw-070), lo que reduce la reproducibilidad.
- Los 5 ms de mejora por semilla pueden ser ruido experimental; no se aporta varianza ni numero de evaluaciones.

## Enlaces

- [Hugging Face: DenRakEiw/microduck-sockrates-v16-4473](https://huggingface.co/DenRakEiw/microduck-sockrates-v16-4473)
- [Modelo base: jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52](https://huggingface.co/jrubiosainz/microduck-sock-heist-relay16-remix-f556ca52)
- [Fuente de semillas 2, 3 y 5: jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a](https://huggingface.co/jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a)
- [Modelo previo: rumezhak/microduck-sock-heist-composite-v21](https://huggingface.co/rumezhak/microduck-sock-heist-composite-v21)
- [Tape de referencia: alinalabaz/microduck-sock-heist-tape-v15](https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v15)
- [Repositorio de robota de Microduck](https://github.com/pollen-robotics/microduck)
- [Repositorio de entrenamiento RL: pollen-robotics/microduck_rl](https://github.com/pollen-robotics/microduck_rl)
- [Documentacion del manifest de politicas (docs/policy-manifest.md en el repo del daemon)](https://github.com/pollen-robotics/microduck/blob/main/docs/policy-manifest.md)
- [Crouched start de referencia: dafrost22/microduck-rosscomp-shuffle-v1](https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1)
