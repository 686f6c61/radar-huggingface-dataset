# innovationasuna/robosynchallenge-checkpoint

## Resumen

`innovationasuna/robosynchallenge-checkpoint` es un repositorio de checkpoints para el reto RoboSynChallenge, publicado por el usuario innovationasuna. No es un unico modelo, sino una coleccion de politicas de robotica organizadas por tarea: nueve de las diez tareas usan politicas pi0.5 especificas por tarea y una (Item Assembly) usa un checkpoint ACT completo. El repositorio ocupa 124,6 GB e incluye pesos en formato safetensors junto con assets y metadatos de checkpoint.

El modelo resuelve el problema de ejecutar tareas de manipulacion robotica en el simulador RoboSynChallenge, con adaptadores de ejecucion, dependencias bloqueadas y comandos de evaluacion documentados en un repositorio GitHub complementario. Es relevante porque muestra una arquitectura de sistema completa (politicas base pi0.5, un modelo auxiliar de vision para Click Bell y control por waypoints para Manipulate Pipette) en lugar de un unico modelo generico.

No se dispone de informacion sobre la arquitectura interna de pi0.5 ni de ACT en la model card, ni sobre licencia, idiomas o parametros totales. Los datos disponibles se limitan al mapeo de tareas, los checkpoints y los detalles de los controladores auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas pi0.5 (9 tareas) y ACT (1 tarea); modelo auxiliar CNN de tres vistas para Click Bell |
| Parametros totales | no disponible (el CNN auxiliar de Click Bell tiene 1.089.488 parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors; el checkpoint auxiliar de Click Bell se distribuye como `model.pt` |

## Arquitectura y entrenamiento

El repositorio agrupa diez politicas de robotica, una por tarea. Nueve usan pi0.5 con checkpoints especificos por tarea (mayoritariamente entrenados 20k pasos, con paso fuente 19999), y una usa ACT. Ademas, Click Bell incorpora un CNN ligero de tres vistas RGB (1.089.488 parametros) que predice correcciones locales de posicion, visibilidad e incertidumbre; se entreno con 200 escenas de entrenamiento y 40 de validacion del simulador oficial (5.340 muestras de tres vistas) mas 6.400 frames auxiliares de 800 episodios historicos. Manipulate Pipette reutiliza pi0.5 con un controlador de waypoints activado por observacion y correccion lateral guiada por modelo, sin pesos adicionales.

En inferencia, pi0.5 usa un horizonte de prediccion de 50 acciones, chunk de 20, 5 pasos de denoising y grippers normalizados. Para Click Bell, pi0.5 mantiene horizonte de 50 pasos y prefijo de ejecucion de 25 acciones, con el controlador de feedback tomando el control de forma acotada y devolviendo el control a pi0.5. No se documentan datos de entrenamiento de pi0.5 ni de ACT, ni si hubo RLHF/DPO.

## Capacidades

- Ejecucion de tareas de manipulacion robotica en simulador: click_bell, items_handover, water_pouring, handle_basket, mixer_operating, item_assembly, table_rearrangement, drawer_open_place, manipulate_pipette y sample_loading.
- Control visual con tres vistas RGB y estado articular de 14 dimensiones del robot.
- Control de feedback acotado con correccion de posicion y presion (Click Bell).
- Control por waypoints con correccion lateral guiada por modelo (Manipulate Pipette).
- Uso de instruccion de tarea junto con observaciones de camara y estado del robot.
- No disponible: generacion de texto, codigo, matematicas, tool calling, agentes, capacidades multilingues o thinking mode.

## Casos de uso

- Evaluacion en RoboSynChallenge: ejecutar las diez tareas del reto con los adaptadores y comandos oficiales del repositorio GitHub, usando los checkpoints por tarea tal como se mapean en la model card.
- Investigacion en politicas de manipulacion: comparar pi0.5 frente a ACT en Item Assembly y analizar el efecto de controladores auxiliares (feedback visual en Click Bell, waypoints en Manipulate Pipette).
- Desarrollo de controladores hibridos: usar el CNN de tres vistas de Click Bell como ejemplo de correccion local acotada con retorno a la politica base.
- Reproduccion de resultados: descargar la revision de pesos probada `ae4c33026ca1e7e719e158758e9e14a652f991cd` y ejecutar la evaluacion con dependencias bloqueadas.
- Integracion de pipelines de robotica: desplegar los checkpoints en `policy/pi05/checkpoints/pi05_base_robosynchallenge_full/<task>/` y `policy/act/checkpoints/item_assembly_act/` segun la estructura indicada.
- Estudio de control por waypoints: reutilizar el adaptador de Manipulate Pipette para tareas de presion precisa con incrementos de 0,25 mm y correcciones laterales limitadas a 0,05 mm por accion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el repositorio GitHub documenta instalacion, dependencias bloqueadas y comandos de evaluacion).
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio: 124,6 GB, lo que condiciona el almacenamiento necesario para descargar todos los checkpoints.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Los checkpoints estan ligados a tareas concretas del simulador RoboSynChallenge; no hay evidencia de generalizacion fuera de esas tareas.
- Los datos de entrenamiento de pi0.5 y ACT no se documentan en la model card.
- El checkpoint auxiliar de Click Bell se distribuye como `model.pt`, no en safetensors, y requiere descargar tambien el checkpoint pi0.5 original.
- La evaluacion depende de adaptadores, dependencias bloqueadas y estadisticas de normalizacion especificas; usar otras configuraciones puede invalidar los resultados.
- Los estados de optimizador se omiten en los checkpoints; no sirven para reanudar entrenamiento.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque el modelo no es de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/innovationasuna/robosynchallenge-checkpoint
- Repositorio GitHub: https://github.com/innovationasuna/RoboSynChallenge_MIAA-HCC
- Revision de pesos probada: `ae4c33026ca1e7e719e158758e9e14a652f991cd`
