# jrubiosainz/microduck-hill-d34-remix-ed04d6ab

## Resumen

`microduck-hill-d34-remix-ed04d6ab` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, presentada como candidata para la competición Microduck Arena 1.5 m Hill Climb. No es un modelo de lenguaje: se trata de un artefacto de política entrenada (o construida por búsqueda) que genera acciones de control para un robot simulado tipo "microduck" y se distribuye en formato ONNX dentro de la librería `microduck`.

El modelo es un *merge* (remix) que combina aportaciones de cuatro políticas previas: `DenRakEiw/microduck-songkran-duck-hill-climb-0734`, `alinalabaz/microduck-hill-tape-v2`, `jrubiosainz/microduck-hill-d30-remix-37030996` y `rumezhak/microduck-hill-remix-leader5`. El autor solo reclama como propio el ajuste fino (mediante búsqueda) de la seed 5, que pasa de 0,735 s a 0,730 s.

Su relevancia es acotada: sirve como referencia de una entrada de competición en el entorno de simulación Microduck Arena, con un tiempo medio declarado de 0,732 s sobre cinco arranques oficiales. El propio autor advierte de que es una política de reproducción de acciones grabadas, no un controlador general de locomoción ni un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control; el repositorio se etiqueta como `microduck-policy`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el modelo se distribuye en ONNX |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible (las fuentes declaran no tener licencia y el autor indica que no relicencia su trabajo) |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| SHA-256 de la política | `ed04d6ab1387d03ace7ef36f90372357cc8403fabd17ceebf3e918edcdc65474` |
| Tamaño del repositorio | 0.0 GB (según la ficha de Hugging Face) |
| Fecha de creación | 2026-12-27 |

## Arquitectura y entrenamiento

No se publican detalles de arquitectura de la red (capas, anchuras, tipo de red neuronal, función de observación ni espacio de acciones). ElREADME indica que la política se evalúa con el runner 5 de Microduck Arena sobre MuJoCo 3.10.0, numpy 2.4.1 y ONNX Runtime 1.24.4 en Linux x86_64, lo que confirma que la inferencia se ejecuta en tiempo real dentro del simulador.

El proceso de construcción es un *merge* de políticas previas más una búsqueda propia sobre la seed 5. El autor menciona que la idea de "nearest-row lookup" sigue a `a1rb4Ck/microduck-heist`, lo que sugiere que parte del comportamiento se basa en consultar la fila más cercana de una tabla de acciones registradas en lugar de generalizar la locomoción. El archivo `NOTICE` fija cada fuente a su revisión exacta y `CREDITS` recoge las autorías. No se detalla número de tokens de entrenamiento, dataset ni uso de RLHF/DPO (no aplican en este tipo de modelo).

## Capacidades

- Control de locomoción en simulación para la tarea Hill Climb de 1,5 m de Microduck Arena, reproduciendo acciones sobre cinco arranques oficiales.
- Ejecución reproducible: el autor reporta que dos ejecuciones con el mismo runner producen los mismos tiempos y la misma traza, con recibos en `x86-replay-receipt.json`.
- Inferencia en tiempo real mediante ONNX Runtime.
- Repetición de acciones grabadas (lookup por fila más cercana), no generalización a entornos nuevos.
- No se documenta soporte de tool calling, agentes, multilingüismo, visión, audio ni ningún modo de razonamiento.

## Casos de uso

- Benchmarking en Microduck Arena: usar la política como referencia de una entrada de la clasificación del Hill Climb de 1,5 m, comparando tiempos medios con otras entradas.
- Reproducción de experimentos de competición: validar la reproducibilidad con el recibo `x86-replay-receipt.json` y el hash SHA-256 en un entorno Linux x86_64.
- Desarrollo de runners del simulador: emplear la política como caso de prueba para el runner 5 de la Arena con MuJoCo y ONNX Runtime.
- Estudio de políticas de lookup por fila más cercana: ejemplo documentado de cómo un enfoque de memorización de acciones registradas compite en una tarea de escalada acotada.
- Integración en pipelines ONNX de simulación: probar la carga y ejecución de políticas ONNX en entornos de evaluación robótica (por ejemplo, MuJoCo + ONNX Runtime).
- Análisis de remix de políticas: servir de caso práctico de cómo combinar cuatro políticas previas y aplicar búsqueda local sobre una seed concreta para mejorar un tiempo en milisegundos.
- Docencia y experimentación sobre benchmarking reproducible en simuladores robóticos: ilustra el uso de hashes y recibos para certificar resultados.

## Benchmarks y rendimiento

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.730 | `DenRakEiw/songkran-duck-hill-climb-0734`, sin cambios |
| 2 | 0.740 | `DenRakEiw/songkran-duck-hill-climb-0734`, sin cambios |
| 3 | 0.730 | `jrubiosainz/hill-d30-remix-37030996`, con cambios menores |
| 4 | 0.730 | `rumezhak/hill-remix-leader5`, sin cambios |
| 5 | 0.730 | `jrubiosainz/hill-d30-remix-37030996` (0.735 s), mejorado 5 ms por búsqueda propia |
| Media | 0.732 | Medición doble en Linux x86_64 con runner 5 |

Entorno de medición declarado: Linux x86_64, runner 5 de Microduck Arena, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4. El autor indica que las dos ejecuciones producen los mismos tiempos y la misma traza.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio se declara como 0.0 GB y no se detallan parámetros; la política es ONNX de tamaño no especificado).
- GPU recomendadas: no disponible; el autor solo reporta ejecución en Linux x86_64 con ONNX Runtime.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime con MuJoCo 3.10.0 bajo el runner 5 de Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas de control).
- Latencia y throughput: no disponible; solo se publican tiempos de finalización de la tarea en segundos (entre 0,730 y 0,740 s por arranque).

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-hill-d34-remix-ed04d6ab` | Política ONNX de remix | 0,732 s (media de 5 arranques) | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-hill-climb-0734` | Política de base | 0,730–0,740 s en seeds 1 y 2 de este remix | No disponible | Hugging Face |
| `jrubiosainz/microduck-hill-d30-remix-37030996` | Política ONNX de remix previa | 0,735 s en seed 5 | No disponible | Hugging Face |
| `rumezhak/microduck-hill-remix-leader5` | Política de base | 0,730 s en seed 4 de este remix | No disponible | Hugging Face |

Los tiempos provienen de la model card de esta entrada y no de mediciones independientes. No se dispone de parámetros, arquitectura ni otros benchmarks para establecer una comparación más profunda.

## Limitaciones y advertencias

- Solo para simulación: el autor indica expresamente que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas sobre cinco arranques oficiales y el enfoque de "nearest-row lookup" refuerza que no generaliza fuera de esas condiciones.
- Entorno de medición limitado a Linux x86_64 con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); el comportamiento en otras plataformas o versiones no está documentado.
- Licencia indeterminada: las políticas de origen no declaran licencia y el autor no relicencia su trabajo; si algún autor objeta, propone abrir una discusión en el repositorio, lo que deja la situación de uso comercial sin resolver.
- No se han documentado sesgos, alucinaciones, idiomas ni capacidades de razonamiento (no aplican a una política de control acotada).
- La ganancia efectiva respecto a la versión previa en la seed 5 es de 5 ms, por lo que la mejora sobre el baseline es marginal en la tarea.
- Sigue sin publicarse arquitectura, número de parámetros ni descripción del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d34-remix-ed04d6ab
- Modelos base referenciados:
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-hill-climb-0734
  - https://huggingface.co/alinalabaz/microduck-hill-tape-v2
  - https://huggingface.co/jrubiosainz/microduck-hill-d30-remix-37030996
  - https://huggingface.co/rumezhak/microduck-hill-remix-leader5
- Referencia de la técnica de lookup: https://huggingface.co/a1rb4Ck/microduck-heist
