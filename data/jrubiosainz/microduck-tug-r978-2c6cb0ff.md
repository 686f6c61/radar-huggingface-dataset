# jrubiosainz/microduck-tug-r978-2c6cb0ff

## Resumen

`jrubiosainz/microduck-tug-r978-2c6cb0ff` es una política neuronal de control para la competición **Tug of War** de la Microduck Arena, un entorno de simulación robótica distribuido por Pollen Robotics. Lo publica el usuario `jrubiosainz` el 28 de diciembre de 2026 y se distribuye en formato ONNX con la librería `microduck`, con etiquetas de política (`microduck-policy`) y arena (`microduck-arena`).

No es un modelo de lenguaje: es un remix por fusión (`base_model_relation: merge`) de veinte políticas anteriores de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), sobre las que se aplica una búsqueda local que ajusta unas pocas acciones al final de cada combate. El modelo solo tiene sentido en simulación: la model card advierte explícitamente de que **no es un controlador para un robot real**.

La relevancia actual es acotada pero concreta: documenta un protocolo reproducible de mejora de políticas de control (búsqueda de acciones finales con validación en el código del propio entorno, con hash SHA-256 del fichero de política y recibos de replay en dos procesos Linux x86_64 independientes) y alcanza una media declarada de **169,719872 cm** en cinco combates de rating. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para control robótico, exportada como grafo ONNX; la model card no detalla capas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible (control por pasos de simulación, no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se indican precisiones alternativas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (la model card declara que las fuentes no declaran licencia; solo alexhegit es Apache-2.0 y se incluye su texto) |
| Formato de pesos | ONNX (biblioteca `microduck`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red, solo su procedencia y el procedimiento de construcción. El modelo es una fusión de veinte políticas base, entre las que figuran `alinalabaz/microduck-tug-rating-v123`, `v66`, `v116`, `v150`, `v19`, `v20`, `v21`, `v22` y `v7`; `DenRakEiw/microduck-git-pull-force-v16-169004`, `v17-169005` y `rating-v2-169002`; `DenRakEiw/microduck-songkran-duck-tug14`; `rumezhak/microduck-tug-cup7-tug14-search-own`; `alexhegit/microduck-tug-rocm`; `alinalabaz/microduck-tug-cup8`; y varias versiones de jrubiosainz (`tug-cup7-rocm`, `tug-cup8-a66-g66-centre`, `tug-r967-b7ba011a`).

El entrenamiento declarado es una **búsqueda local sobre los últimos pasos de cada combate**: cada combate de rating parte de la mejor ejecución publicada para esa semilla, se modifican unas pocas acciones cerca del final, se reproduce con el código de la propia Arena y se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan en ningún caso. Para todos los combates de copa, la red utilizada es la de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, definida como un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste propio.

No se indica número de tokens, composición de dataset, ni uso de RLHF, DPO o técnicas de alineación, dado que el dominio es control continuo en MuJoCo y no generación de texto. La validación se apoya en reproducibilidad: SHA-256 de la política `2c6cb0ff39bf906da13bdd7b2154d674770af671b3123c04b1aca4ae0fecc909` y dos procesos Linux x86_64 separados en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control discreto/continuo en el entorno Tug of War de Microduck Arena, paso a paso.
- Ejecución en inferencia de política mediante ONNX Runtime 1.24.4 sobre numpy 2.4.1 y MuJoCo 3.10.0.
- Reproducción determinista de trazas verificada en dos procesos independientes.
- Fusión de comportamientos de múltiples políticas preexistentes (`base_model_relation: merge`) con 20 modelos base declarados.
- Ajuste fino de acciones terminales mediante búsqueda local validada contra el evaluador del entorno.
- Soporte de combates de rating en cinco semillas (Seed 1 a Seed 5) y combates de copa mediante la red de `tug-cup8-a66-g66-centre`.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes, capacidades multilingües o modo de pensamiento. No es un modelo de lenguaje.

## Casos de uso

- **Evaluación de políticas en Microduck Arena (Tug of War):** el modelo se carga como participante en los combates del space `pollen-robotics/microduck-arena` y se compara su puntuación en centímetros con la de otras entradas publicadas, usando las cinco semillas de rating documentadas.
- **Punto de partida para búsqueda local de políticas:** el protocolo de ajustar unas pocas acciones finales y aceptar el cambio solo si mejora la puntuación en el código del entorno se puede replicar sobre esta política para explorar mejoras marginales verificables.
- **Reproducibilidad y auditoría de resultados:** el hash SHA-256 de la política y el recibo `x86-replay-receipt.json` permiten a terceros repetir la inferencia con las versiones exactas de numpy, MuJoCo y ONNX Runtime y comprobar que la traza coincide.
- **Estudio de fusiones de políticas (`merge`):** con 20 modelos base declarados, el repositorio sirve como ejemplo documentado de cómo combinar políticas de distintos autores y qué atribución y créditos se registran en `NOTICE`.
- **Benchmarking de robótica simulada en pipelines de CI:** al ser un artefacto ONNX pequeño y determinista, puede integrarse en tests automatizados que ejecuten los combates y detecten regresiones de puntuación.
- **Investigación sobre búsqueda de acciones terminales:** el dato de que las primeras 26 acciones permanecen intactas y aun así se ganan entre 0,000197 cm y 0,833464 cm según la semilla es un caso de estudio concreto sobre dónde concentra la mejora una búsqueda local.
- **No aplica a control de robots reales:** la model card lo excluye expresamente; cualquier uso fuera del simulador queda fuera del alcance declarado.

## Benchmarks y rendimiento

Resultados declarados por el autor en los combates de rating (puntuación en centímetros):

| Combate | cm | Fuente de partida | Mejora de la búsqueda |
|---|---|---|---|
| Seed 1 | 169.71931 | alinalabaz `tug-rating-v123` (169.71912 cm) | +0.000197 cm |
| Seed 2 | 169.23400 | alinalabaz `tug-rating-v66` (169.13251 cm) | +0.101489 cm |
| Seed 3 | 170.01628 | jrubiosainz `tug-r967-b7ba011a` (170.01628 cm) | sin cambios |
| Seed 4 | 170.30801 | alinalabaz `tug-rating-v116` (169.47455 cm) | +0.833464 cm |
| Seed 5 | 169.32176 | alinalabaz `tug-rating-v150` (169.32176 cm) | misma puntuación, 2 valores de acción ajustados |
| Media | 169.719872 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a esta categoría de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio declara 0,0 GB de tamaño, pero la model card no publica número de parámetros ni tamaño del grafo ONNX.
- GPU recomendadas: no disponibles. El autor aporta evidencia de ejecución en CPU (runner Linux x86_64 con numpy 2.4.1 y ONNX Runtime 1.24.4).
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño declarado del repositorio y el uso de ONNX Runtime, la ejecución en CPU es la vía documentada.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4) con MuJoCo 3.10.0 y numpy 2.4.1; el entorno `microduck` / Microduck Arena como marco de ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles. Solo se informa de que dos procesos independientes dieron los mismos cinco resultados y la misma traza, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / dominio | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r978-2c6cb0ff` | Política ONNX (merge de 20 bases) | Tug of War, Microduck Arena | Media 169.719872 cm en 5 semillas | No disponible | Hugging Face, 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base del merge | Tug of War, combates de copa | No publicado en la documentación disponible | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base | Tug of War, rating | 169.71912 cm en Seed 1 | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política base encadenada | Tug of War, copa | No publicado en la documentación disponible | No disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política base | Tug of War | No publicado en la documentación disponible | Apache-2.0 | Hugging Face |

No se dispone de parámetros, longitud de contexto ni benchmarks estandarizados para estas políticas, por lo que la comparación se limita a procedencia, procedimiento de construcción y puntuaciones declaradas.

## Limitaciones y advertencias

- **Solo simulación:** la model card indica que no es un controlador para un robot real; utilizarlo en hardware físico queda fuera de su ámbito declarado.
- **Licencia indeterminada:** las fuentes declaran que no hay licencia; solo el trabajo de alexhegit es Apache-2.0 y su texto se incluye. El autor indica que no re-licencia el trabajo de otros y que no pidió permiso previo, y solicita que cualquier autor que se oponga abra una discusión en el repositorio. El uso comercial queda, por tanto, sin base clara.
- **Mejoras marginales:** tres de las cinco semillas mejoran en menos de 0,102 cm y la Seed 3 no cambia; la mejora en Seed 4 es de 0,833464 cm. La ganancia depende fuertemente de la semilla.
- **Ventana de acción muy estrecha:** las primeras 26 acciones de cada combate no se modifican; el comportamiento temprano depende íntegramente de las políticas de partida.
- **Dependencia de cadena de ascendientes:** el funcionamiento de los combates de copa recae en la red de `tug-cup8-a66-g66-centre`, que a su vez depende de `tug-cup7-tug14-search-own` y de `songkran-duck-tug14`; un cambio en cualquiera de esos eslabones altera el resultado.
- **Repositorio sin actividad:** 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso ni de validación por terceros más allá del recibo de replay del propio autor.
- **Riesgo de alucinación:** no aplica en el sentido de generación de texto, pero sí existe riesgo de sobreinterpretar las puntuaciones en centímetros como una medida general de calidad de la política fuera de las cinco semillas evaluadas.
- **Trazabilidad de la fusión:** con 20 modelos base y sin detalle de la arquitectura ni de los pesos resultantes, la atribución de comportamiento a una fuente concreta es difícil de verificar salvo por el fichero `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r978-2c6cb0ff
- Microduck Arena (space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base de rating: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base encadenada: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
