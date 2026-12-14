# ErickKeven/microduck-sprint-erickkeven

## Resumen

ErickKeven/microduck-sprint-erickkeven es una política de control para la simulación Microduck Arena, concretamente para el evento "2 m Sprint". No es un modelo de lenguaje ni una red neuronal entrenada con gradientes: se trata de una tabla de búsqueda (lookup table) que almacena "cintas de acciones" en bucle abierto (open-loop), una por cada semilla oficial de la Arena, y que el agente reproduce seleccionando la fila más cercana a su observación actual.

El autor reporta una puntuación local de 0,816 s de media con 5 de 5 semillas completadas (0,810 / 0,815 / 0,825 / 0,815 / 0,815 s) usando microduck-arena 0.7.0. El artefacto se distribuye en formato ONNX dentro de un repositorio de tamaño 0,0 GB, con licencia Apache-2.0 y la librería `microduck`.

Su relevancia es acotada: sirve como referencia reproducible de una política de sprint en un entorno de simulación concreto, no como componente para robótica real ni para tareas de propósito general. Las cintas de acciones provienen de HlibPlakhtii/microduck-sprint-quicksilver-v5 (Apache-2.0), y este repositorio las reconstruye como un nuevo grafo de búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de búsqueda (lookup table) sobre cintas de acciones open-loop; grafo ONNX |
| Parametros totales | no disponible (no es una red neuronal con pesos entrenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; observación compuesta por última acción y posiciones articulares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

La política no emplea un transformer, MoE ni SSM. Es un grafo ONNX que implementa una búsqueda de vecino más cercano: lee la última acción y las posiciones articulares de la observación, localiza la fila almacenada más próxima y emite la acción asociada a esa fila. Las cintas de acciones son open-loop, es decir, se reproducen sin corregir la trayectoria a partir de la retroalimentación del entorno; la selección de fila solo sirve para decidir qué cinta corresponde a la semilla o estado actual.

No se documenta ningún proceso de entrenamiento con gradientes, ni número de tokens, ni dataset, ni RLHF/DPO. Las cintas originales proceden de HlibPlakhtii/microduck-sprint-quicksilver-v5 (Apache-2.0), que a su vez se apoya en trabajo de jrubiosainz, rumezhak, nikghodki y a1rb4Ck; este repositorio reconstruye esas cintas como un nuevo grafo de búsqueda. El archivo NOTICE recoge la cadena completa de atribución.

## Capacidades

- Control de un agente simulado en el evento "2 m Sprint" de Microduck Arena.
- Selección de cinta de acciones por vecino más cercano sobre la observación (última acción y posiciones articulares).
- Reproducción open-loop de trayectorias previamente grabadas para cada semilla oficial.
- Ejecución en formato ONNX mediante la herramienta `arena score policy.onnx --event sprint-2m` (microduck-arena 0.7.0).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento, visión, audio ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible de referencia en Microduck Arena: sirve para fijar una línea base de tiempo (0,816 s de media) contra la que comparar políticas propias en el evento sprint-2m.
- Pruebas de regresión de la herramienta `microduck-arena`: al ser una política determinista y de tamaño mínimo, permite validar que una versión nueva del simulador mantiene la puntuación esperada en las 5 semillas oficiales.
- Integración en pipelines de CI para el entorno Microduck: el archivo ONNX se carga y puntúa con un único comando, lo que facilita comprobaciones automáticas de compatibilidad de formato y de API.
- Estudio de políticas open-loop frente a políticas con retroalimentación: la tabla de búsqueda permite aislar el efecto de la corrección por observación comparando su rendimiento con controladores cerrados.
- Docencia y demostración de grafos ONNX de búsqueda: el artefacto ilustra cómo empaquetar una tabla de decisión como grafo ONNX ejecutable sin dependencias de aprendizaje profundo.
- Reproducción de resultados de la cadena de autoría: permite verificar la reconstrucción de las cintas de quicksilver-v5 y la atribución declarada en NOTICE.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuación local (arena score policy.onnx --event sprint-2m, microduck-arena 0.7.0) | 0,816 s de media |
| Semillas completadas | 5/5 |
| Tiempos por semilla | 0,810 / 0,815 / 0,825 / 0,815 / 0,815 s |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un grafo ONNX de búsqueda, por lo que no requiere memoria de GPU dedicada significativa.
- GPU recomendadas: no disponible; la ejecución se plantea en CPU mediante el runtime ONNX.
- Cabe en cualquier equipo capaz de ejecutar microduck-arena 0.7.0 con soporte ONNX; no se especifican GPU concretas.
- Opciones de despliegue: ejecución con la CLI de microduck-arena (`arena score policy.onnx --event sprint-2m`) sobre runtime ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; solo se reportan tiempos de finalización del evento por semilla (en torno a 0,81-0,83 s).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ErickKeven/microduck-sprint-erickkeven | Tabla de búsqueda ONNX (open-loop) | no disponible | no aplica | 0,816 s de media, 5/5 semillas | Apache-2.0 | Hugging Face |
| HlibPlakhtii/microduck-sprint-quicksilver-v5 | Política de sprint (origen de las cintas) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card indica explícitamente que la política no está pensada para un robot real; su uso se restringe a simulación.
- El control es open-loop: no corrige la trayectoria a partir de la retroalimentación, por lo que es sensible a cualquier desviación respecto de las condiciones de las semillas oficiales.
- La selección por vecino más cercano depende de que la observación (última acción y posiciones articulares) se parezca a las filas almacenadas; fuera de la distribución de las semillas oficiales el comportamiento no está garantizado.
- Solo cubre el evento "2 m Sprint" de Microduck Arena; no es un modelo de propósito general ni soporta otras tareas.
- No hay información sobre sesgos, alucinación o idiomas porque no es un modelo de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero la cadena de atribución de las cintas originales debe respetarse según NOTICE.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y no se declara pipeline ni idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/ErickKeven/microduck-sprint-erickkeven
- Origen de las cintas de acciones: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
