# GinDuck/microduck-roller-sprint-2m-roller-2-zg

## Resumen

Microduck roller-sprint-2m-roller-2-zg es una política de control por refuerzo entrenada para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. El modelo resuelve una tarea concreta de locomoción: desplazarse sobre ruedas (rollers) manteniendo el equilibrio y cruzando la línea de meta, según indica el autor en cinco pruebas de validación. No es un modelo de lenguaje, sino un controlador que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz.

El checkpoint procede de la segunda tanda de entrenamiento del autor (run "roller-2"), donde se ajustó la receta para priorizar velocidad. Se entrenó con el framework mjlab sobre la rama race-2 del repositorio microduck-challenges, con 2048 entornos paralelos y hasta 6000 iteraciones, aunque el checkpoint publicado corresponde a la iteración 3000. La política es de tipo perpetuo: una vez cargada en una ranura del daemon del robot, ejecuta la marcha de forma continua hasta que se le indique lo contrario.

Su relevancia es acotada pero clara para la comunidad de robótica de bajo coste: ofrece un artefacto ONNX listo para desplegar en hardware real, con el normalizador de observaciones embebido en el propio fichero, lo que simplifica la integración. El repositorio es de tamaño despreciable (0,0 GB) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning exportada a ONNX; arquitectura de red no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Observaciones | 61 dimensiones |
| Acciones | 14 dimensiones |
| Frecuencia de control | 50 Hz |
| Tipo de política | perpetua (marcha continua hasta recibir orden de parada) |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red neuronal (número de capas, anchura, función de activación ni tipo de política, p. ej. MLP o red recurrente). Lo que sí se documenta es el pipeline de entrenamiento: aprendizaje por refuerzo con el framework mjlab (versión 0.1.0, commit 1efd853be) sobre la tarea `Mjlab-RollerSprint2m-MicroDuck`, con 2048 entornos simulados en paralelo, un máximo de 6000 iteraciones y semilla 1. El checkpoint publicado es el 3000, entrenado en la rama `race-2` (commit b44f7ffc9) del repositorio microduck-challenges, con inicio el 2 de noviembre de 2026.

Una innovación práctica destacable es que el normalizador de observaciones está embebido en `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto sin preprocesado externo. El autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el comando con la misma semilla produce una política comparable, no idéntica. El despliegue se realiza mediante `robotctl policy load <slot>`, que carga la política en una ranura del daemon del robot.

## Capacidades

- Locomoción sobre ruedas del microduck: mantiene el equilibrio y avanza de forma continua a 50 Hz.
- Control reactivo a partir de observaciones de 61 dimensiones (estado del robot y del entorno según el esquema del simulador).
- Generación de 14 acciones de control por paso, adecuadas para las articulaciones del cuadrúpedo sobre rollers.
- Ejecución perpetua: la marcha se mantiene activa hasta que se ordena su parada o sustitución en la ranura de política.
- Despliegue en hardware real vía `robotctl`, con normalización de observaciones integrada en el artefacto ONNX.
- Validación empírica del autor: cruzó la línea de meta en las cinco pruebas realizadas.
- No soporta tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento; no es un modelo generativo.

## Casos de uso

- Carreras y competiciones de robots microduck: la política está entrenada específicamente para la tarea de sprint sobre rollers y puede cargarse en la ranura de política para competir en las pruebas de la Arena de QuackPack.
- Demostración de locomoción sobre ruedas en ferias y eventos educativos: al ser una marcha perpetua, el robot avanza de forma continua sin intervención, lo que facilita exhibiciones repetibles.
- Punto de partida para ajuste fino: el repositorio microduck-challenges y el comando de entrenamiento documentado permiten reentrenar con otra semilla o receta y comparar políticas.
- Validación de pipelines de simulación a realidad: sirve como referencia de un checkpoint que ya funciona en hardware, útil para verificar la cadena mjlab, exportación ONNX y carga con `robotctl`.
- Investigación en aprendizaje por refuerzo para robótica de bajo coste: permite estudiar el efecto de la receta de entrenamiento (2048 entornos, 3000-6000 iteraciones) sobre el comportamiento resultante.
- Integración en pruebas automatizadas de regresión del daemon: cargar esta política en una ranura y comprobar que el robot se mantiene en pie y avanza permite detectar regresiones en el firmware o en el controlador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es cualitativa: la política cruzó la línea de meta en las cinco pruebas realizadas y se mantuvo sobre sus ruedas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la red es presumiblemente de tamaño reducido, pero no se especifica.
- GPU recomendadas: no disponible para inferencia; para reentrenar, el comando documentado usa 2048 entornos paralelos, lo que exige una GPU de datacenter (A100, H100 o similar) según las prácticas habituales de mjlab, aunque el autor no lo indica.
- ¿Cabe en GPU de consumo? No disponible; la inferencia ONNX de una política de control de este tipo suele ser viable en CPU o en GPU de gama baja, pero no hay datos confirmados.
- Opciones de despliegue: `robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-2-zg` sobre el daemon del microduck; el artefacto es `policy.onnx` con el manifiesto `manifest.json` (esquema 2). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por paso de control); no se publican latencias medidas.

## Comparativa con modelos similares

No disponible. La model card no referencia otras políticas comparables del mismo autor o de la comunidad, y no se dispone de datos de rendimiento de alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir permiso para uso comercial ni para redistribución; conviene contactar con el autor antes de integrarla en productos.
- Entrenada exclusivamente para la tarea `Mjlab-RollerSprint2m-MicroDuck` sobre rollers; no se espera que funcione en otras configuraciones del robot ni en terrenos distintos.
- Validación limitada: cinco pruebas del propio autor, sin protocolo independiente ni métricas publicadas.
- Entrenamiento no reproducible bit a bit: los pesos exactos no pueden regenerarse, lo que complica la auditoría y la depuración.
- Riesgo de fallo ante condiciones no vistas en simulación (pendientes, superficies irregulares, empujes laterales), habitual en políticas entrenadas solo en simulador.
- Sin datos sobre sesgos, alucinación o comportamiento multilingüe, que no aplican a un controlador, pero tampoco hay información sobre robustez ni seguridad ante fallos.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso independiente que respalde su fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-zg
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (`docs/policy-manifest.md` en el repositorio del daemon): no disponible como enlace directo en la información proporcionada
- Aplicación QuackPack (seguimiento de carreras y copas): https://www.imundo.ch/quackpack/
