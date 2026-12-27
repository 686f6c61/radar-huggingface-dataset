# jrubiosainz/microduck-roller-d42-remix-518be3f4

## Resumen

`microduck-roller-d42-remix-518be3f4` es una política de control para robótica simulada, desarrollada por el usuario `jrubiosainz`, que participa en la categoría Microduck Arena 2 m Roller Sprint. No es un modelo de lenguaje ni un controlador para robots reales: se trata de una política entrenada mediante búsqueda sobre grabaciones de acciones que reproduce trayectorias en los cinco arranques oficiales de la competición.

La política se construye como un merge a partir de dos modelos base: la entrada previa del mismo autor (`jrubiosainz/microduck-roller-d41-remix-6a7226fb`) y `HlibPlakhtii/microduck-roller-quicksilver-v2`. El aporte propio del autor se concentra en el arranque 2, donde una búsqueda adicional reduce el tiempo de 0,880 s a 0,865 s (15 ms de mejora, incluyendo el arranque). El tiempo medio resultante es de 0,869 s, medido dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

El modelo se distribuye en formato ONNX dentro de la librería `microduck`, con un tamaño de repositorio que aparece como 0.0 GB en Hugging Face. Es relevante como ejemplo de ingeniería de políticas de arena mediante fusión de pesos y búsqueda sobre arranques concretos, más que como herramienta de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robótica simulada (microduck-policy); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible (los modelos fuente declaran no tener licencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: se describe como una política `microduck-policy` exportada a ONNX, con una idea de búsqueda basada en el más cercano vecino tomada de `a1rb4Ck/microduck-heist`. No se indica número de capas, parámetros ni tipo de red.

En cuanto al entrenamiento, el modelo es un merge de dos entradas: cuatro de los cinco arranques (1, 3, 4 y 5) provienen sin cambios de `jrubiosainz/microduck-roller-d41-remix-6a7226fb`, mientras que el arranque 2 parte de `HlibPlakhtii/microduck-roller-quicksilver-v2` (0,880 s) y se optimiza en 15 ms mediante búsqueda propia del autor. El resultado se valida reproduciendo las acciones grabadas y comparando tiempos y trazas. No se indica composición de datos, número de episodios ni uso de RLHF o DPO (conceptos que no aplican en este dominio).

## Capacidades

- Reproducción de trayectorias de rodadura en las cinco posiciones de salida oficiales de Microduck Arena 2 m Roller Sprint.
- Optimización de tiempo de recorrido mediante búsqueda sobre acciones grabadas (mejora de 15 ms en el arranque 2).
- Inferencia en simulación mediante ONNX Runtime y MuJoCo.
- Ejecución determinista con la misma traza y tiempos en ejecuciones repetidas (medido dos veces en x86_64).
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No dispone de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de políticas en Microduck Arena: se usa como entrada de la competición para comparar tiempos de recorrido en los cinco arranques oficiales con un runner común.
- Reproducción de resultados de investigación: el fichero `x86-replay-receipt.json` y el hash SHA-256 de la política permiten verificar trazas y tiempos en entornos controlados.
- Ingeniería de mezclas de políticas: sirve como ejemplo de cómo fusionar dos políticas con especializaciones distintas por arranque y validar la mejora por segmento.
- Benchmarking de runners de simulación: al tener tiempos conocidos (0,865–0,870 s), permite comprobar que un entorno MuJoCo/ONNX Runtime reproduce el comportamiento esperado.
- Estudio de búsqueda por vecino más cercano en control discreto: la idea heredada de `a1rb4Ck/microduck-heist` puede servir de referencia en experimentos académicos de selección de acciones.
- Validación de pipelines de exportación a ONNX para políticas de robótica simulada, verificando que el modelo carga y ejecuta en `microduck` con las versiones especificadas.

## Benchmarks y rendimiento

| Arranque | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,870 | `jrubiosainz/microduck-roller-d41-remix-6a7226fb` |
| 2 | 0,865 | Búsqueda propia sobre `HlibPlakhtii/microduck-roller-quicksilver-v2` |
| 3 | 0,870 | `jrubiosainz/microduck-roller-d41-remix-6a7226fb` |
| 4 | 0,870 | `jrubiosainz/microduck-roller-d41-remix-6a7226fb` |
| 5 | 0,870 | `jrubiosainz/microduck-roller-d41-remix-6a7226fb` |
| Medio | 0,869 | Medido dos veces en Linux x86_64, runner 5 |

Condiciones de medición: runner 5 de la Arena, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4. Hash SHA-256 de la política: `518be3f439bfdac229377064cc00e488c9a3d3acf4151406d51d7d5650ac5c1e`. No se publican benchmarks de otro tipo (MMLU, HumanEval, GSM8K, etc.), ya que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio figura como 0.0 GB y no se especifica tamaño de red).
- GPU recomendadas: no disponible; al ejecutarse en ONNX Runtime y MuJoCo, puede funcionar en CPU.
- Compatibilidad con GPU de consumo: no disponible explícitamente, pero el perfil de carga en inferencia (política pequeña exportada a ONNX) sugiere compatibilidad con CPU y GPU modestas.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, siguiendo el runner 5 de la Arena; la librería `microduck` como empaquetado oficial.
- Latencia y throughput: no se informa latencia por paso; los tiempos reportados corresponden a la duración total del recorrido (0,865–0,870 s por arranque), no a la inferencia individual.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-roller-d42-remix-518be3f4` | No disponible | No aplica | 0,869 s de media en 5 arranques | No disponible | Hugging Face |
| `jrubiosainz/microduck-roller-d41-remix-6a7226fb` | No disponible | No aplica | 0,870 s en arranques 1, 3, 4 y 5 | No disponible | Hugging Face |
| `HlibPlakhtii/microduck-roller-quicksilver-v2` | No disponible | No aplica | 0,880 s en arranque 2 | No disponible | Hugging Face |
| `a1rb4Ck/microduck-heist` | No disponible | No aplica | No disponible | No disponible | Referenciado como inspiración del método |

La comparativa se limita a la categoría de políticas Microduck Arena Roller; no existen datos de parámetros, contexto o benchmarks adicionales para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo válido para simulación: el propio autor indica que no es un controlador para un robot real.
- Comportamiento limitado a los cinco arranques oficiales: no es un caminador ni un controlador general; reproduce acciones grabadas y no generaliza a otras condiciones.
- Sin licencia declarada: ni el modelo ni sus fuentes declaran licencia; el autor indica que no se ha relicenciado el trabajo de terceros y que no se pidió permiso antes de publicar esta entrada. Cualquier uso comercial o redistribución debe tratarse con cautela.
- Sesgos y alucinaciones: no aplican en el sentido habitual de los modelos de lenguaje; el riesgo está en sobreajuste a los arranques concretos y en la dependencia de la versión exacta del runner (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Reproducibilidad condicionada: los tiempos solo se garantizan con el runner 5 y el pipeline descrito; cambios de versión pueden alterar los resultados.
- Tamaño del repositorio declarado como 0.0 GB, lo que puede indicar pesos no cargados o artefactos mínimos; conviene verificar los ficheros reales antes de integrarlo en un pipeline.
- Sistema de créditos y avisos: la model card hace referencia a ficheros `CREDITS` y `NOTICE` que fijan revisiones de las fuentes; es necesario revisarlos antes de reutilizar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d42-remix-518be3f4
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-roller-d41-remix-6a7226fb
- Modelo base 2: https://huggingface.co/HlibPlakhtii/microduck-roller-quicksilver-v2
- Inspiración del método (nearest-row lookup): https://huggingface.co/a1rb4Ck/microduck-heist
