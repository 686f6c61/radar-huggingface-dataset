# jrubiosainz/microduck-tug-r1172-441178ee

## Resumen

microduck-tug-r1172-441178ee es una política de control para robótica publicada por el usuario jrubiosainz en Hugging Face, etiquetada como `microduck-policy` y `microduck-arena`. Se trata de un modelo derivado (merge/remix) construido a partir de veinte modelos base de otros autores, orientado específicamente a la prueba de Tug of War de la Microduck Arena de Pollen Robotics. El propósito es competir en un entorno simulado, no controlar un robot real, tal como advierte explícitamente la model card.

El modelo se distribuye en formato ONNX y se carga mediante la librería `microduck`. Su contribución declarada es una búsqueda ("search") que modifica unas pocas acciones cerca del final de cada combate y conserva el cambio solo si la puntuación mejora al reproducirlo con el código propio de la Arena. El resultado son cinco combates de rating con una media de 169,724491 cm.

Su relevancia es acotada: se trata de un artefacto de competición dentro de un ecosistema experimental de políticas pequeñas para entornos simulados, sin benchmarks generales de lenguaje, sin datos de arquitectura y sin licencia declarada para la mayoría de sus fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (las fuentes mezcladas declaran ausencia de licencia salvo Apache-2.0 de uno de los autores) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de la red: ni tipo de capas, ni número de parámetros, ni mecanismo de atención o estado. Lo único que se indica es que la política se ejecuta en ONNX Runtime 1.24.4 con NumPy 2.4.1 y MuJoCo 3.10.0 sobre Linux x86_64.

Respecto al proceso de obtención, la model card describe un remix a partir de veinte modelos base, entre ellos `alinalabaz/microduck-tug-rating-v123`, `alinalabaz/microduck-tug-rating-v175`, `jrubiosainz/microduck-tug-r806-21fea38e` y `jrubiosainz/microduck-tug-cup8-a66-g66-centre`. El método declarado es una búsqueda sobre acciones cercanas al final de cada combate: las primeras 26 acciones de cada combate no se tocan, y los cambios propuestos se validan reproduciendo el combate con el código de la Arena. Los combates de copa se juegan con la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de políticas para la prueba Tug of War de la Microduck Arena, en modo simulación.
- Ejecución de inferencia vía ONNX Runtime.
- Optimización de acciones de fin de combate mediante búsqueda validada por repetición determinista.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes produjeron los mismos cinco resultados y la misma traza.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Benchmark local de la Microduck Arena: ejecutar este modelo en la Arena de Pollen Robotics para obtener las puntuaciones de rating declaradas (169,71931; 169,23400; 170,02004; 170,32734; 169,32176 cm) y comparar contra otras políticas publicadas.
- Punto de partida para experimentos de búsqueda de acciones: dado que el método documentado solo altera las últimas acciones de cada combate, es un baseline útil para investigar cuánto margen queda en tramos tardíos del episodio.
- Validación reproducible de políticas: el repositorio incluye un recibo de reproducción (`x86-replay-receipt.json`) y un hash SHA-256 de la política (`441178ee00ebe482302261c03913743b03e8015b8a43c277e3d54dff2cb4751f`) que permiten comprobar integridad y determinismo en pipelines de CI.
- Estudio de licencias en modelos derivados: sirve como caso práctico para analizar la trazabilidad de fuentes cuando un merge acumula veinte modelos base con regímenes de licencia distintos.
- Teleoperación simulada con MuJoCo: al estar encuadrado en un pipeline de robótica y cargarse en ONNX Runtime sobre MuJoCo, puede integrarse en bucles de simulación para pruebas de carga del entorno.
- Referencia académica sobre políticas de tamaño reducido: útil para documentar el estado del arte del ecosistema microduck en una línea de trabajo sobre agentes ligeros en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para tareas estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos resultados publicados son las puntuaciones de los combates de rating en la Arena:

| Combate de rating | Puntuación (cm) | Fuente y aportación declarada |
|---|---|---|
| Seed 1 | 169,71931 | Base de `alinalabaz/tug-rating-v123` (169,71912 cm); la búsqueda añade 0,000197 cm |
| Seed 2 | 169,23400 | Base de `jrubiosainz/tug-r806-21fea38e`; sin cambios |
| Seed 3 | 170,02004 | Base de `alinalabaz/tug-rating-v175`; sin cambios |
| Seed 4 | 170,32734 | Base de `alinalabaz/tug-rating-v157` (170,31189 cm); la búsqueda añade 0,015444 cm |
| Seed 5 | 169,32176 | Base de `alinalabaz/tug-rating-v150`; sin cambios |
| Media | 169,724491 | — |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y el modelo se sirve en ONNX, por lo que previsiblemente cabe en CPU, pero no se publican cifras.
- GPU recomendadas: no disponibles. No se especifica ninguna GPU concreta.
- Ejecución en GPU de consumo: no confirmada; la evidencia de ejecución procede de CPU con Linux x86_64 y ONNX Runtime 1.24.4.
- Entorno de despliegue verificado: NumPy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, sobre el runner 5 de la Arena.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles; el formato ONNX y la librería `microduck` limitan el servidor de inferencia al entorno previsto por la Arena.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-r1172-441178ee | no disponible | no disponible | Media 169,724491 cm en 5 combates de rating | no disponible | Pública en Hugging Face |
| alinalabaz/microduck-tug-rating-v175 | no disponible | no disponible | 170,02004 cm (seed 3) | no disponible | Pública |
| alinalabaz/microduck-tug-rating-v157 | no disponible | no disponible | 170,31189 cm (seed 4, antes de la búsqueda) | no disponible | Pública |
| jrubiosainz/microduck-tug-cup8-a66-g66-centre | no disponible | no disponible | No comparable: juega los combates de copa | no disponible | Pública |

Los cuatro modelos pertenecen al mismo linaje y comparten parte de sus fuentes, de modo que la comparación directa entre ellos muestra diferencias marginales: la aportación del modelo analizado frente a `tug-rating-v123` es de 0,000197 cm y frente a `tug-rating-v157` de 0,015444 cm.

## Limitaciones y advertencias

- Política exclusivamente de simulación: la propia model card indica que no es un controlador para un robot real.
- La tarea está restringida a la prueba Tug of War de la Microduck Arena; no hay evidencia de transferencia a otras tareas o entornos.
- Sin métricas de generalización más allá de los cinco combates de rating publicados.
- Sesgos y riesgos de alucinación: no aplica en el sentido habitual, pero no hay información sobre comportamiento fuera de distribución.
- Licencias: solo alexhegit declara Apache-2.0 (su texto se incluye). El resto de fuentes no declara licencia, no se relicencia nada y no se solicitó permiso previo a los autores. El uso comercial queda, por tanto, sin garantías jurídicas claras. El autor pide que se abra una discusión en el repositorio en caso de objeción.
- Al ser un merge de veinte modelos, la trazabilidad de autoría y licencias es compleja; el archivo `NOTICE` lista cada fuente con su revisión exacta y conviene revisarlo antes de cualquier redistribución.
- El repositorio ocupa 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos o ser de tamaño despreciable; conviene verificar los archivos disponibles antes de intentar la carga.
- Sin popularidad declarada: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1172-441178ee
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base principal de los combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Base del combate de rating del seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Base del combate de rating del seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Licencia Apache-2.0 incluida en el repositorio (fuente de alexhegit): https://huggingface.co/alexhegit/microduck-tug-rocm
