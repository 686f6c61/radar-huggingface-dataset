# jrubiosainz/microduck-tug-r1094-b5436dcc

## Resumen

`jrubiosainz/microduck-tug-r1094-b5436dcc` es una política neuronal en formato ONNX creada por el usuario de Hugging Face jrubiosainz para la competición de Tug of War de la Microduck Arena, un entorno de simulación de robótica desarrollado en torno a MuJoCo y publicado en el Space `pollen-robotics/microduck-arena`. El modelo no es un LLM ni un sistema conversacional: es un controlador entrenado para tirar de una cuerda en un entorno simulado, y el autor lo declara explícitamente solo para simulación y no apto como controlador de un robot real.

Se trata de un "search remix" construido a partir de una fusión de veinte modelos base de otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con un ajuste de búsqueda propio que modifica únicamente las últimas acciones de algunos combates de rating. El resultado declarado es una media de 169,723145 cm en los cinco combates de rating (seeds 1 a 5), frente a los valores de partida de cada combate.

Su relevancia es acotada pero ilustrativa: muestra un flujo de trabajo de evaluación reproducida (dos procesos independientes en Linux x86_64 sobre ONNX Runtime) y de mejora incremental sobre políticas publicadas, con trazabilidad de créditos y revisiones. No tiene descargas ni likes en el momento de la consulta (0 y 0) y el tamaño del repositorio aparece como 0.0 GB, lo que sugiere que los artefactos binarios no están presentes o no se reportan en la API.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal exportada a ONNX; la model card no detalla capas ni tipo de red) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; actúa sobre observaciones del entorno de simulación) |
| Tipos de cuantización | No disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible (el autor indica que las fuentes declaran "no licence" salvo el trabajo de alexhegit, bajo Apache-2.0) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime) |
| Librería | `microduck` |
| Pipeline | `robotics` |
| SHA-256 de la política | `b5436dcc216c5e3cc891eb7f1e67dddb583688516428ccb4374d60627d98a8a3` |
| Modelo base / relación | Fusión (`merge`) de 20 checkpoints listados en la model card |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red ni el procedimiento de entrenamiento: no hay datos sobre número de capas, funciones de activación, espacio de observación o de acción, ni sobre el algoritmo usado (refuerzo, imitación, evolución u otro). Lo que sí se documenta es que el artefacto es una política en ONNX ejecutada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64.

El proceso de construcción combina dos cosas. Por un lado, una fusión de pesos de veinte políticas publicadas por distintos autores, que según la card declarada como base incluye trabajos de `alinalabaz` (rating v7, v19, v20, v21, v22, v123, v150, v157, v163, cups8), `DenRakEiw` (git-pull-force v16, v17, rating v2 y songkran-duck-tug14), `rumezhak` (tug-cup7-tug14-search-own), `alexhegit` (tug-rocm) y el propio `jrubiosainz` (cup7-rocm y cup8). Por otro, una búsqueda local que, según el autor, modifica unas pocas acciones cerca del final de cada combate de rating, lo reproduce con el código de la propia Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. Todos los combates de copa, en cambio, se juegan con la red de `microduck-tug-cup8-a66-g66-centre`.

La evidencia aportada consiste en dos procesos Linux x86_64 separados en el runner 5 de la Arena que produjeron los mismos cinco resultados y la misma traza, recogida en `x86-replay-receipt.json`.

## Capacidades

- Control motor en simulación para la tarea de Tug of War de la Microduck Arena (tirar de una cuerda de forma coordinada).
- Generación de acciones en bucle cerrado sobre observaciones del entorno MuJoCo, hasta completar un combate.
- Ejecución reproducible: la misma política produce resultados idénticos en ejecuciones separadas del mismo entorno.
- Mejora incremental demostrable sobre políticas previas mediante búsqueda local sobre las acciones finales de combate.
- No es una capacidad del modelo, pero la card documenta trazabilidad completa de fuentes y revisiones (`NOTICE`).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, agentes, modo de razonamiento ni capacidades multilingües.

## Casos de uso

- Investigación sobre optimización de políticas en simulación: el modelo sirve como ejemplo reproducible de cómo una búsqueda local de pocas acciones al final de un episodio puede mejorar la puntuación media de una política ya publicada, y el tíquet de replay permite verificar la ganancia.
- Participación en la Microduck Arena: el repo está pensado como entrada para el Space `pollen-robotics/microduck-arena`, de modo que el usuario puede subir la política y competir en la clasificación de Tug of War.
- Estudio de fusiones de modelos pequeños de robótica: con veinte checkpoints base documentados, sirve para analizar cómo se combinan políticas de distintos autores y qué ganancias marginales aporta cada estrategia (fusionar frente a conseguir un nuevo entrenamiento desde cero).
- Validación de cadenas de inferencia ONNX en entornos de robótica: el modelo y el recibo de replay permiten comprobar que una instalación concreta de ONNX Runtime, MuJoCo y numpy reproduce bit a bit los resultados del runner de referencia.
- Docencia y calibración de evaluaciones: el par combate/recibo (`x86-replay-receipt.json`) es útil como ejemplo de protocolo de evaluación verificable en entornos simulados.
- Análisis de créditos y licencias en modelos derivados: `NOTICE` detalla la procedencia de cada fuente y qué parte queda bajo Apache-2.0, lo que lo convierte en un caso práctico para estudiar la atribución en repositorios de modelos derivados.

## Benchmarks y rendimiento

La model card no publica benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). Los únicos resultados disponibles son los combates de rating de la Arena de Tug of War, medidos en centímetros:

| Combate | Resultado (cm) | Procedencia y aportación |
|---|---|---|
| Seed 1 | 169,71931 | Parte de `tug-rating-v123` de alinalabaz (169,71912 cm); la búsqueda añade 0,000197 cm |
| Seed 2 | 169,23400 | Parte de `tug-r806-21fea38e` de jrubiosainz; sin cambios |
| Seed 3 | 170,01994 | Parte de `tug-rating-v163` de alinalabaz; sin cambios |
| Seed 4 | 170,32071 | Parte de `tug-rating-v157` de alinalabaz (170,31189 cm); la búsqueda añade 0,008821 cm |
| Seed 5 | 169,32176 | Parte de `tug-rating-v150` de alinalabaz; sin cambios |
| Media | 169,723145 | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. No se especifica el tamaño de la red; el repositorio figura con 0.0 GB.
- GPU recomendadas: no disponible; la model card no indica requisitos de GPU. La evaluación de referencia se ejecutó en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, lo que sugiere ejecución en CPU.
- ¿Cabe en GPU de consumo? No disponible; dado que el artefacto se validó con ONNX Runtime en el runner de la Arena y el tamaño reportado es de 0.0 GB, es plausible que la inferencia se ejecute en CPU, pero no está confirmado.
- Opciones de despliegue: ONNX Runtime 1.24.4 (el único runtime documentado) sobre el entorno de simulación MuJoCo 3.10.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta categoría de modelo.
- Latencia y throughput: no disponible.
- Hardware de referencia: runner 5 de la Arena, Linux x86_64.

## Comparativa con modelos similares

| Modelo | Categoría | Licencia | Resultado de rating (media) | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1094-b5436dcc` | Política de Tug of War (ONNX) | No disponible | 169,723145 cm | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v157` | Política de Tug of War | No disponible | 170,31189 cm en seed 4 | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política de Tug of War | No disponible | 169,71912 cm en seed 1 | Hugging Face |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política de Tug of War | No disponible | 169,23400 cm en seed 2 | Hugging Face |

Los modelos comparables pertenecen todos al ecosistema Microduck y comparten sistema de puntuación. No hay datos suficientes para comparar arquitectura, tamaño o latencia, porque ninguna de estas cards documenta esos parámetros en la información disponible.

## Limitaciones y advertencias

- Uso declarado solo en simulación: el autor advierte explícitamente de que el modelo "no es un controlador para un robot real". Usarlo en hardware físico conlleva riesgo de daños.
- Licencia no disponible: las fuentes declaradas (excepto el trabajo de alexhegit, Apache-2.0) no indican licencia; el autor señala que no re-licencia esos trabajos y que no pidió permiso previo a los autores, y pide que se abra una discusión en caso de objeción. Para uso comercial o redistribución, el marco legal queda indeterminado.
- Sesgos y alucinaciones en el sentido habitual no aplica: no es un modelo generativo de lenguaje. El equivalente aquí es el riesgo de sobreajuste a los cinco seeds de rating evaluados, ya que la búsqueda se valida únicamente en esos combates.
- La mejora reportada es muy pequeña: 0,000197 cm en seed 1 y 0,008821 cm en seed 4, con el resto de seeds sin cambios. Cualquier aplicación que dependa de diferencias apreciables de rendimiento debería verificarlo con más seeds.
- Las primeras 26 acciones de cada combate de rating no son objeto de búsqueda, lo que acota el alcance de la optimización reportada.
- El combate de copa utiliza una red distinta (la de `microduck-tug-cup8-a66-g66-centre`), de modo que el rendimiento de rating no se traslada automáticamente a las eliminatorias de copa.
- Estado del repositorio: 0 descargas, 0 likes y 0.0 GB reportados en la API. El artefacto ONNX puede no estar presente o no publicarse en el paquete, por lo que convendría verificar la descarga antes de reproducir.
- La reproducibilidad verificada depende de versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1094-b5436dcc
- Microduck Arena (Space de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado para los combates de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de rating v123: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente de rating v157: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Fuente de rating v163: https://huggingface.co/alinalabaz/microduck-tug-rating-v163
- Fuente de rating v150: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Fuente de rating r806: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Fuente de la cadena de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente original de la cadena: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
