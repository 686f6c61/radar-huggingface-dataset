# greycat111/L2WM-PushT

## Resumen

L2WM-PushT es un checkpoint de modelo del mundo (world model) para la tarea de manipulacion robotica PushT, desarrollado por Yupu Yao y Lu Cheng (Pennsylvania State University) en el marco del proyecto L2WM, cuyo articulo se titula "The Geometry of Action-Induced Change in World Models". El modelo no es un modelo de lenguaje: predice transiciones de estado visual, es decir, estima como evoluciona la observacion de la escena tras aplicar una accion.

Tecnicamente, el checkpoint mantiene un estado latente de 192 dimensiones y lo actualiza mediante un operador de rango 32 dependiente del historial, con cuatro cabezas de prediccion. Cada bloque de accion emplea tres estados latentes y cinco controles de entorno. El repositorio contiene unicamente el diccionario de pesos de PyTorch correspondiente a la epoca 10 (`weights.pt`) y un `config.json`, con un tamano de repositorio de 0,0 GB.

Su relevancia es acotada: se trata de un artefacto de investigacion con 30 descargas y sin licencia declarada, pensado para reproducir la evaluacion del articulo sobre el conjunto de datos PushT, no para uso en produccion. No se dispone de informacion sobre idiomas, pipeline ni cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo con estado latente de 192 dimensiones y operador dependiente del historial de rango 32, con cuatro cabezas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el predictor usa tres estados latentes y cinco controles de entorno por bloque de accion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de prediccion visual, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | diccionario de estado de PyTorch (`weights.pt`) mas `config.json` |

## Arquitectura y entrenamiento

El modelo trabaja sobre representaciones latentes en lugar de píxeles: mantiene un estado latente de 192 dimensiones que se actualiza mediante un operador de rango 32 condicionado por el historial de acciones. La prediccion se reparte en cuatro cabezas, y cada bloque de accion consume tres estados latentes junto con cinco controles de entorno. Esta formulacion busca modelar la geometria del cambio inducido por la accion, segun el titulo del articulo asociado (arXiv:2612.39633).

No se dispone de informacion sobre el numero de tokens o episodios de entrenamiento, la composicion del conjunto de datos, ni sobre el uso de tecnicas de ajuste como RLHF o DPO. El checkpoint publicado corresponde a la epoca 10 de entrenamiento. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de transiciones de estado visual para la tarea PushT (empuje de un objeto en forma de T en un entorno bidimensional).
- Planificacion visual basada en modelo del mundo: el checkpoint puede emplearse para evaluar rollouts de acciones y seleccionar trayectorias.
- Actualizacion de estado latente dependiente del historial, lo que permite condicionar la prediccion en acciones previas.
- Cuatro cabezas de prediccion sobre el estado latente de 192 dimensiones.
- Integracion con el codigo de evaluacion del proyecto L2WM mediante el script `eval.py`.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion de planificacion visual en PushT: ejecutar `eval.py --config-name=pusht policy=weights/pusht` para medir el rendimiento del checkpoint en el conjunto de datos PushT y compararlo con los otros tres checkpoints de la coleccion.
- Reproduccion de resultados del articulo: el checkpoint de la epoca 10 permite verificar las cifras publicadas en arXiv:2612.39633 sobre la geometria del cambio inducido por la accion.
- Estudio de modelos del mundo con estado latente: investigar como un operador de rango 32 dependiente del historial modela transiciones visuales frente a enfoques basados en píxeles.
- Base para planificacion por rollouts: usar el predictor para simular secuencias de acciones en el espacio latente y seleccionar la trayectoria que maximiza el objetivo de la tarea PushT.
- Comparacion entre checkpoints de la coleccion L2WM: los cuatro checkpoints publicados permiten analizar el efecto de distintas configuraciones sobre la prediccion de transiciones.
- Punto de partida para ajuste fino en tareas de manipulacion relacionadas: al ser un diccionario de estado de PyTorch con configuracion separada, puede cargarse en el codigo del proyecto y adaptarse a nuevos entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint tiene un estado latente de 192 dimensiones y un operador de rango 32, lo que sugiere un modelo de pequeno tamano, pero no se publica el numero de parametros ni el uso de memoria medido.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante el script `eval.py` del proyecto L2WM con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La coleccion del autor incluye cuatro checkpoints L2WM, pero no se detallan sus diferencias ni sus metricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L2WM-PushT | no disponible | no disponible | no disponible | no disponible | Hugging Face, 30 descargas |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint esta especializado exclusivamente en PushT; no se ha validado su transferencia a otras tareas.
- No se declara licencia, por lo que las condiciones de uso comercial son desconocidas y no se debe asumir permiso de explotacion.
- El repositorio no incluye la configuracion completa ni el codigo de inferencia: es necesario descargar el proyecto L2WM y el conjunto de datos PushT para ejecutarlo.
- El modelo corresponde a la epoca 10 de entrenamiento; no se informa de si es el mejor checkpoint o un punto intermedio.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que no es posible evaluar su calidad relativa.
- El proyecto tiene un volumen muy bajo de adopcion (30 descargas, 0 likes) y una fecha de actualizacion de diciembre de 2026, lo que limita la evidencia externa sobre su robustez.
- Al ser un modelo del mundo, los errores de prediccion se acumulan en rollouts largos; no se documenta el horizonte de prediccion valido.

## Enlaces

- Hugging Face: https://huggingface.co/greycat111/L2WM-PushT
- Coleccion de los cuatro checkpoints L2WM: https://huggingface.co/collections/greycat111/l2wm-6b2c0234d4088ad35e103a13
- Articulo: https://arxiv.org/abs/2612.39633
- Codigo: https://github.com/yupuyao/l2wm
