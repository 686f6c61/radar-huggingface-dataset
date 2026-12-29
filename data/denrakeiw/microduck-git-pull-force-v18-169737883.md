# DenRakEiw/microduck-git-pull-force-v18-169737883

## Resumen

`microduck-git-pull-force-v18-169737883` es una politica de control por aprendizaje por refuerzo para el robot microduck de Pollen Robotics, publicado por el usuario DenRakEiw. Se trata de un ajuste fino (finetune) de `jrubiosainz/microduck-tug-r1282-178cc43f` orientado a una tarea de "tug of war" (tiron de cuerda) con una metrica de 169,737884 cm, y se distribuye como un unico archivo `policy.onnx` ejecutable en el daemon `robotctl`.

El modelo opera como una politica perpetua: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el normalizador de observaciones integrado en el propio ONNX. Su relevancia es limitada y muy especializada: no es un modelo de lenguaje ni de proposito general, sino un artefacto de simulacion para un robot concreto, con una model card que advierte explicitamente de que es "solo simulacion, no para un robot real". El autor indica que parte del contenido son "cintas de acciones fijas" (action tapes) remezcladas a partir de trabajos de terceros (jrubiosainz, alinalabaz) y de checkpoints propios.

No hay informacion sobre arquitectura de red, numero de parametros, contexto, idiomas ni licencia en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de RL exportada a ONNX para el robot microduck) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica reactiva de 61-D de observacion y 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 de manifiesto de politica microduck |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red en la model card. Lo que si se especifica es la interfaz de la politica: 61 dimensiones de observacion de entrada, 14 dimensiones de accion de salida, frecuencia de control de 50 Hz y comportamiento perpetuo (ejecuta un ciclo de marcha hasta que se le indique lo contrario). El normalizador de observaciones esta incrustado en `policy.onnx`, por lo que la politica acepta observaciones en bruto.

El entrenamiento se realizo en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La red de la "copa" (cup network) se entreno mediante self-play y se promediaron checkpoints propios. Ademas, el archivo incluye cinco asaltos de evaluacion ("rating bouts") implementados como cintas de acciones fijas: el seed 1 proviene de `jrubiosainz/microduck-tug-r1397-6a398781` (169,768763 cm), los seeds 2 y 5 de `jrubiosainz/microduck-tug-r1282-178cc43f` sin cambios (169,233996 cm y 169,321847 cm), el seed 3 del mismo modelo mas 0,000030 cm de busqueda local propia (170,020241 cm) y el seed 4 tambien del mismo modelo mas 0,001347 cm de busqueda local (170,344573 cm). El autor aclara que no usa las redes de esas entradas, solo sus cintas de acciones.

## Capacidades

- Generacion de una marcha perpetua para el robot microduck: la politica produce 14 acciones continuas a 50 Hz hasta que se detiene o se descarga.
- Control reactivo a partir de 61 observaciones: no hay memoria ni contexto conversacional; el comportamiento depende del estado instantaneo.
- Evaluacion en la tarea de "tug of war" o tiron de cuerda, con una metrica reportada de 169,737884 cm.
- Ejecucion de cinco asaltos de evaluacion fijos (cintas de acciones) incluidos en el mismo archivo.
- Integracion con el daemon `robotctl` mediante carga en un slot de politica (`sudo robotctl policy load <slot> ...`).
- Exportacion ONNX con normalizacion integrada, lo que simplifica el despliegue en el robot.
- No dispone de capacidades de lenguaje, razonamiento, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Evaluacion comparativa de politicas de RL en microduck: cargar la politica en un slot de `robotctl` y medir la distancia alcanzada en la tarea de tug of war para contrastarla con otros checkpoints de la familia `microduck-tug`.
- Investigacion en self-play y promediado de checkpoints: el modelo sirve como referencia de como se combinan redes propias con cintas de acciones fijas de terceros para estabilizar la metrica.
- Reproduccion de experimentos de simulacion: las cinco cintas de accion fijas permiten verificar resultados de forma determinista sin depender de la red entrenada.
- Desarrollo de pipelines de evaluacion de politicas en `pollen-robotics/microduck_rl`: el manifiesto con esquema 2 y el ONNX con normalizador integrado facilitan la carga automatizada en scripts de benchmark.
- Pruebas de integracion del daemon `robotctl`: validar el flujo de carga de una politica externa en un slot y la ejecucion perpetua a 50 Hz.
- Docencia o demostracion de control por RL en robots de bajo coste: la interfaz reducida (61-D observacion, 14 acciones) hace de este un ejemplo manejable para ilustrar politicas continuas.
- Base para experimentos de remezcla de politicas: al documentar explicitamente contribuciones ajenas y busquedas locales, el modelo puede usarse como punto de partida de nuevos finetunes (aunque la falta de licencia explota una incertidumbre importante; ver advertencias).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card es la distancia de la tarea, 169,737884 cm, junto con los valores de los cinco seeds:

| Seed | Origen | Distancia (cm) |
|---|---|---|
| 1 | `jrubiosainz/microduck-tug-r1397-6a398781` (sin cambios) | 169,768763 |
| 2 | `jrubiosainz/microduck-tug-r1282-178cc43f` (sin cambios) | 169,233996 |
| 3 | mismo modelo + 0,000030 cm de busqueda local | 170,020241 |
| 4 | mismo modelo + 0,001347 cm de busqueda local | 170,344573 |
| 5 | mismo modelo (sin cambios) | 169,321847 |
| Metrica global de la ficha | tarea tug of war | 169,737884 |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano de la red no se publica y una politica de 61-D/14 acciones a 50 Hz suele ser de baja complejidad, pero no hay datos para cuantificar.
- GPU recomendadas: no disponible; el despliegue previsto es en la CPU del robot microduck mediante ONNX, no en GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `policy.onnx` con `robotctl` en el robot; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponible (frecuencia de control de 50 Hz, es decir, 20 ms por paso, como requisito de la interfaz).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (metrica tug) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v18-169737883` | no disponible | no disponible (politica reactiva) | 169,737884 cm | no disponible | HF (0 descargas, 0 likes) |
| `jrubiosainz/microduck-tug-r1282-178cc43f` (base) | no disponible | no disponible (politica reactiva) | 169,233996 cm en seed 2, 170,020211 cm en seed 3, 170,343226 cm en seed 4 | no disponible | HF |
| `jrubiosainz/microduck-tug-r1397-6a398781` | no disponible | no disponible (politica reactiva) | 169,768763 cm (seed 1) | no disponible | HF |
| `alinalabaz` (familia microduck, citada como origen de remezclas) | no disponible | no disponible | no disponible | no disponible | HF |

Nota: la comparativa se limita a las entradas mencionadas en la model card; no hay informacion suficiente para comparar arquitectura, parametros ni licencias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no es un modelo de lenguaje y la model card no reporta analisis de sesgos.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero el modelo es de simulacion y su comportamiento fuera del entorno simulado no esta validado.
- Restriccion explicita: "Simulation only, not for a real robot". No debe desplegarse en hardware fisico sin analisis adicional.
- El archivo combina una red propia con cinco cintas de acciones fijas remezcladas de terceros; parte de la metrica reportada proviene de esas cintas, no de la red entrenada.
- El entrenamiento se exporto desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`), lo que reduce la reproducibilidad.
- Licencia no disponible: aunque la model card pide a los autores afectados que abran una discusion, no hay licencia explicita que autorice uso comercial.
- Idiomas soportados no disponibles (no aplica) y contexto no disponible (politica reactiva sin memoria).
- Contribuciones ajenas: el autor pidio a los autores de las entradas referenciadas que contacten si tienen objeciones, lo que deja abierta la situacion legal del artefacto.
- Popularidad nula (0 descargas, 0 likes), por lo que no hay evidencia externa de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v18-169737883
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r1282-178cc43f
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Esquema del manifiesto de politica: `docs/policy-manifest.md` en el repositorio del daemon
