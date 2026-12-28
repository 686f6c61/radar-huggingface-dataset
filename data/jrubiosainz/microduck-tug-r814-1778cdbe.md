# jrubiosainz/microduck-tug-r814-1778cdbe

## Resumen

`microduck-tug-r814-1778cdbe` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face, etiquetada como entrada para la competición Microduck Arena (prueba de Tug of War). No es un modelo de lenguajes ni un controlador para un robot real: se trata de un artefacto de inferencia en formato ONNX que produce acciones de control dentro de un simulador MuJoCo gestionado por la Arena de Pollen Robotics. El repositorio tiene un tamaño de 0,0 GB y cero descargas en el momento de la consulta.

Técnicamente es un "remix" o fusión de hasta veinte políticas base publicadas por terceros (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con un añadido propio de búsqueda local que ajusta unas pocas acciones al final de cada combate. La model card reporta un resultado medio de 169,337610 cm en cinco combates semilla, comparado con los combates de partida de los que deriva.

Su relevancia es acotada pero ilustrativa: muestra cómo se están organizando competiciones abiertas de políticas robóticas de pequeño tamaño, con verificación criptográfica (SHA-256 de la política), receipts de repetición en Linux x86_64 y cadenas de créditos entre participantes. La información disponible sobre arquitectura, entrenamiento y licencia es muy escasa, y este documento lo refleja explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (según el tag `onnx` y la librería `microduck`; tamaño de repo 0,0 GB) |

## Arquitectura y entrenamiento

La información pública no describe la topología de red de la política. Lo que sí consta es que el artefacto está empaquetado en ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre numpy 2.4.1 y MuJoCo 3.10.0, según el receipt de repetición `x86-replay-receipt.json` mencionado en la model card. La librería declarada es `microduck` y el pipeline es `robotics`, dentro del ecosistema Microduck Arena de Pollen Robotics. No hay datos sobre número de capas, dimensión de representación, tokens de entrenamiento ni composición del dataset.

El proceso de obtención es una fusión (`base_model_relation: merge`) de veinte políticas previas y una búsqueda local posterior. Según la model card, cada combate de rating parte del mejor combate publicado para esa semilla; la búsqueda añade modificaciones puntuales en las acciones cercanas al final de la trayectoria, se reproduce sobre el código propio de la Arena y se conserva si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan. El resto de combates (todos los combates de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez encadena `tug-cup7-tug14-search-own` de rumezhak, `songkran-duck-tug14` de DenRakEiw y un ajuste propio menor.

## Capacidades

- Generación de acciones de control para la prueba Tug of War dentro del simulador de la Microduck Arena.
- Ejecución determinista verificable: dos procesos Linux x86_64 independientes en el runner 5 de la Arena obtuvieron los mismos cinco resultados y la misma traza.
- Integridad criptográfica documentada mediante SHA-256 de la política (`1778cdbec9280beee00a332e09aa969581d695c270017b411cf0fd21d197b4eb`).
- Reproducción local sobre el código de la Arena mediante ONNX Runtime y MuJoCo 3.10.0.
- Sin capacidades de texto, visión, audio, tool calling, agentes o multilingüismo: no aplica a este tipo de artefacto.
- Combate de rating por semilla con puntuaciones documentadas (semillas 1 a 5).

## Casos de uso

- Participación en la Microduck Arena: el artefacto está pensado para presentarse a la prueba Tug of War de la competición, donde se compara frente a otras políticas publicadas en el espacio `pollen-robotics/microduck-arena`.
- Reproducción de resultados en simulación: el receipt `x86-replay-receipt.json` permite a terceros repetir los cinco combates de rating en Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0 y comprobar que las puntuaciones coinciden.
- Investigación sobre fusión de políticas: la cadena de veinte modelos base y el ajuste de cola de trayectoria sirven como estudio de caso de merge más búsqueda local sobre políticas de control de pequeño tamaño.
- Verificación de integridad de artefactos: el SHA-256 de la política permite auditar que una ejecución corresponde exactamente al modelo publicado antes de puntuar en la Arena.
- Benchmark de infraestructura de simulación: el artefacto se ejecuta con numpy, MuJoCo y ONNX Runtime y sirve para validar entornos de repetición deterministas en runners propios.
- Estudio de gobernanza de licencias en modelos derivados: la model card documenta explícitamente un caso de fusión de fuentes sin licencia declarada, útil para analizar prácticas de atribución en repositorios comunitarios.

## Benchmarks y rendimiento

Resultados reportados en la model card (puntuación en centímetros por combate de rating, mayor es mejor):

| Rating bout | cm | Origen |
|---|---|---|
| Seed 1 | 169,71930 | `alinalabaz/tug-rating-v123` (169,71912 cm); la búsqueda añade 0,000185 cm |
| Seed 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251 cm); la búsqueda añade 0,101489 cm |
| Seed 3 | 168,93792 | `jrubiosainz/tug-r613-89c70ab5` (168,93792 cm); sin cambios |
| Seed 4 | 169,47539 | `alinalabaz/tug-rating-v126` (169,47539 cm); sin cambios |
| Seed 5 | 169,32144 | `alinalabaz/tug-rating-v128` (169,32144 cm); sin cambios |
| Media | 169,337610 | cinco semillas |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) por no tratarse de un modelo de lenguajes. No hay datos de rendimiento en los combates de copa más allá de indicar que los juega la red de `microduck-tug-cup8-a66-g66-centre`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño que probablemente cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no disponibles en la información proporcionada. El receipt de validación se generó en Linux x86_64 con ONNX Runtime 1.24.4; el autor no indica si fue en CPU o GPU.
- Cabe en GPU de consumo: no confirmado, pero el tamaño del artefacto (0,0 GB) apunta a que sí; no hay lista de tarjetas probadas.
- Opciones de despliegue: ONNX Runtime; librería `microduck`; entorno de la Microduck Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5). No se mencionan vLLM, llama.cpp, Ollama ni TGI por no ser aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se publican resultados comparativos con otras políticas vecinas más allá de las puntuaciones tomadas como punto de partida; la información proporcionada no lista las puntuaciones de sus rivales en la Arena.

| Modelo | Tipo | Tamaño de repo | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r814-1778cdbe` | Política robótica ONNX | 0,0 GB | no disponible | Media 169,337610 cm en 5 semillas | no disponible | Hugging Face, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Política base | no disponible | no disponible | 169,71912 cm (semilla 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base | no disponible | no disponible | 169,13251 cm (semilla 2) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r613-89c70ab5` | Política base | no disponible | no disponible | 168,93792 cm (semilla 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-r126` | Política base | no disponible | no disponible | 169,47539 cm (semilla 4) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-r128` | Política base | no disponible | no disponible | 169,32144 cm (semilla 5) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card declara explícitamente "Simulation only": no es un controlador para un robot real. No debe desplegarse en hardware físico.
- El modelo tiene una sola tarea evaluada (Tug of War en la Microduck Arena); no se describe generalización a otras tareas robóticas.
- La mayor parte de fuentes base (alinalabaz, DenRakEiw, rumezhak, jrubiosainz) no declara licencia. El autor de esta ficha no relicencia su trabajo y señala que no pidió permiso previo; solo el trabajo de alexhegit es Apache-2.0. Para uso comercial, la situación legal de la cadena de derivación es incierta.
- El autor indica que si algún autor original objeta, se abra una discusión en el repositorio; el estado de ese posible conflicto está abierto.
- La mejora de puntuación atribuida a la búsqueda local es muy pequeña (0,000185 cm en la semilla 1, 0,101489 cm en la semilla 2) y en tres de las cinco semillas es nula, por lo que el beneficio real frente a las políticas originales es marginal.
- No hay datos disponibles sobre sesgos propios de este tipo de modelo; en políticas de control simuladas, los sesgos se manifiestan como sobreadaptación a las semillas del simulador (overfitting a los cinco combates de rating), que aquí se evidencia al coincidir exactamente en tres semillas con las políticas de partida.
- No hay datos de arquitectura, parámetros, entrenamiento ni licencia, lo que limita la reproducibilidad fuera del entorno documentado.
- Cabe mencionar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente más allá del receipt del propio autor.
- Restricciones de licencia para uso comercial: no disponibles, y probablemente inciertas por la mezcla de fuentes sin licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r814-1778cdbe
- Espacio de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal citado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base alinalabaz `tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base alinalabaz `tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política base jrubiosainz `tug-r613-89c70ab5`: https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
- Política base rumezhak `tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base DenRakEiw `songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base alexhegit `tug-rocm` (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- Fichero de receipt citado en la model card: `x86-replay-receipt.json` (en el repositorio)
- Fichero `NOTICE` con revisiones exactas de fuentes (en el repositorio)
