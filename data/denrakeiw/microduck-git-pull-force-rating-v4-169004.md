# DenRakEiw/microduck-git-pull-force-rating-v4-169004

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de control para el robot bípedo microduck de Pollen Robotics. Se trata de un finetune de `alinalabaz/microduck-tug-rating-v19`, identificado como la versión v4 de la política `git-pull-force-rating`, con una marca de 169,00390 cm en la prueba de tracción ("tug"). La política es perpetua: ejecuta una marcha en bucle hasta que el operador la detenga, y se carga en una ranura de política del demonio `robotctl`.

El modelo recibe observaciones de 61 dimensiones a 50 Hz y emite 14 acciones, con el normalizador de observaciones integrado en el propio `policy.onnx`. Es un derivado de una cadena de remezclas entre autores (alinalabaz, jrubiosainz, GinDuck, DenRakEiw) en la que los distintos "bouts" de la prueba de rating son cintas de acciones fijas: los seeds 3, 4 y 5 provienen sin cambios de la v19, y los seeds 1 y 2 son cintas de la v3 del autor mejoradas mediante búsqueda local.

La relevancia es, por tanto, exclusivamente de robótica y entretenimiento experimental: la propia model card advierte de que es una entrada de rating en simulación y no está destinada a un robot físico. No hay información sobre arquitectura de red, número de parámetros, licencia ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robot bípedo (red neuronal; arquitectura no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica; ejecución perpetua a 50 Hz con observaciones de 61 dimensiones y 14 acciones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2 del policy manifest de microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red. Solo indica que la política mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, que el normalizador de observaciones está integrado en `policy.onnx` (de modo que se alimentan observaciones en bruto) y que el despliegue se hace mediante `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck, documentado en `docs/policy-manifest.md` del repositorio del demonio.

El proceso de entrenamiento está asociado al repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un árbol de trabajo con cambios sin confirmar. Se trata de un finetune de `alinalabaz/microduck-tug-rating-v19` en el que las cinco cintas de acciones de la prueba de rating son fijas: los seeds 3, 4 y 5 (168,82200, 169,46374 y 168,55675 cm) se toman sin cambios de la v19, y los seeds 1 y 2 (169,05119 y 169,12581 cm) provienen de la v3 del autor y se mejoraron mediante búsqueda local. En el resto de bouts se ejecuta la red sin cambios de `DenRakEiw/microduck-songkran-duck-tug15`. No se indica el uso de RLHF, DPO ni ninguna otra técnica de ajuste.

## Capacidades

- Control de locomoción bípeda para el robot microduck con 61-D de observación y 14 acciones a 50 Hz.
- Política perpetua: genera una marcha continua hasta recibir orden de parada, cargada en una ranura de política.
- Ejecución de cintas de acciones fijas para los cinco bouts de la prueba de tracción (seeds 1 a 5).
- Inferencia exportada a ONNX con normalización de observaciones embebida, lo que simplifica la integración en el daemon.
- Carga mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-rating-v4-169004`.
- No se documentan capacidades de visión, audio, lenguaje, tool calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación de políticas en simulación: la política reproduce los cinco bouts de la prueba de tracción con las distancias indicadas (entre 168,55 y 169,46 cm), lo que permite comparar variantes de política con una métrica reproducible.
- Clasificación de entradas de rating: los bouts fijos sirven como referencia para situar nuevas políticas en el ranking de "tug".
- Pruebas de integración del daemon: al ser un modelo perpetuo cargable en una ranura, permite validar el flujo `robotctl policy load` y la lectura de `manifest.json` con el esquema 2.
- Verificación del formato ONNX: con el normalizador integrado, es útil para probar que el pipeline de inferencia acepta observaciones en bruto sin preprocesado adicional.
- Benchmark de frecuencia de control: ejecuta a 50 Hz de forma continua, por lo que sirve para medir jitter y latencia del ciclo de control en el daemon.
- Material de demostración en competición o showcase: las cintas de rating son un guion reproducible para exhibir el comportamiento del robot en simulación.
- Punto de partida para finetuning: al estar publicada la rama `denrakeiw-070` de `microduck_rl` y el commit asociado, otra persona puede reproducir o continuar la búsqueda local sobre estos seeds.

## Benchmarks y rendimiento

Resultados de la prueba de tracción (distancia en cm por seed):

| Seed | Politica | Distancia |
|---|---|---|
| 1 | v3 propia mejorada por busqueda local | 169,05119 cm |
| 2 | v3 propia mejorada por busqueda local | 169,12581 cm |
| 3 | tomada sin cambios de alinalabaz/microduck-tug-rating-v19 | 168,82200 cm |
| 4 | tomada sin cambios de alinalabaz/microduck-tug-rating-v19 | 169,46374 cm |
| 5 | tomada sin cambios de alinalabaz/microduck-tug-rating-v19 | 168,55675 cm |

Media de las cinco entradas: 169,00390 cm, la cifra que da nombre a la versión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye como `policy.onnx`, pero el tamaño del repositorio se reporta como 0.0 GB y no se detalla el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: demonio `robotctl` del robot microduck cargando `policy.onnx` más `manifest.json`; también es ejecutable como modelo ONNX en un runtime compatible, aunque no se documenta ninguno concreto.
- Latencia y throughput: la política está diseñada para operar a 50 Hz (20 ms por ciclo); no se publican medidas de latencia ni de uso de CPU/GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Relacion | Distancia/resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-rating-v4-169004 | Politica microduck (ONNX) | Finetune de la v19 | 169,00390 cm (media de 5 bouts) | no disponible | Hugging Face (0 descargas, 0 likes) |
| alinalabaz/microduck-tug-rating-v19 | Politica microduck | Modelo base del finetune | Aporta los seeds 3, 4 y 5 (168,82200, 169,46374 y 168,55675 cm) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v11 (y posteriores) | Politica microduck | Antecesor de la cadena de rating | no disponible | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y -5a2c67fd | Politicas microduck | Mismos bouts, segun la model card | no disponible | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug15 | Politica microduck | Red sin cambios usada en los bouts restantes | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrada de rating en simulación: la propia model card indica "simulation only, not for a real robot"; no debe desplegarse en hardware físico.
- Licencia no especificada: sin licencia publicada no hay autorización explícita para uso comercial ni para redistribución modificada.
- Cadena de autoría múltiple: la política remezcla bouts y redes de alinalabaz, jrubiosainz, GinDuck y DenRakEiw; el autor pide que se abra una discusión si algún autor original se opone, lo que introduce un riesgo legal/ético no resuelto.
- Trazabilidad de entrenamiento débil: el export se hizo desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` (commit `6c0b5d452`), por lo que la reproducibilidad exacta no está garantizada.
- Arquitectura no documentada: no se informa del tipo de red, número de parámetros ni datos de entrenamiento, lo que impide estimar requisitos de cómputo o analizar el comportamiento interno.
- Resultados dependientes de cintas fijas: los cinco bouts son cintas de acciones predefinidas, no una evaluación general de la capacidad de tracción del robot.
- Sin idiomas ni sesgos evaluados: al no ser un modelo de lenguaje, no aplican métricas de alucinación o sesgo lingüístico, pero tampoco existe ninguna evaluación de robustez fuera de las condiciones simuladas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v4-169004
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v19
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Modelos referenciados en la model card: `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `DenRakEiw/microduck-songkran-duck-tug15` y `alinalabaz/microduck-tug-rating-v11`
