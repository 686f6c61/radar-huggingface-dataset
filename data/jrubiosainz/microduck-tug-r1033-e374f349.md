# jrubiosainz/microduck-tug-r1033-e374f349

## Resumen

`jrubiosainz/microduck-tug-r1033-e374f349` es una política de control para robótica simulado-publicada dentro del ecosistema Microduck, un entorno de competición en el que políticas entrenadas compiten en tareas de simulación como el "Tug of War". El modelo lo publica el usuario jrubiosainz y se distribuye en formato ONNX con la librería `microduck`, etiquetado con el pipeline `robotics` y orientado explícitamente a la Microduck Arena, no a un robot real.

Se trata de un modelo de tipo *merge* construido a partir de veinte políticas base de distintos autores (alinalabaz, DenRakEiw, jrubiosainz, rumezhak y alexhegit). La contribución propia del autor es un remix denominado "tug-r1033 search remix": en cinco bouts de rating, cada uno arranca del mejor bout publicado para esa semilla y aplica una búsqueda local que modifica unas pocas acciones cerca del final del episodio, conservando el cambio solo si mejora la puntuación al reproducirlo con el código propio de la Arena.

Su relevancia es acotada pero ilustrativa: es un ejemplo de optimización evolutiva y reutilización de políticas abiertas en un benchmark de robótica simulado, con protocolo de verificación reproducible (dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 que arrojan el mismo resultado y la misma traza). El modelo no es un LLM ni un modelo generativo de texto: no tiene parámetros de lenguaje, contexto conversacional ni capacidades de razonamiento simbólico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico simulado, exportada a ONNX; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje; la ventana de acciones del episodio no se especifica) |
| Tipos de cuantizacion | no disponible (el artefacto se publica como ONNX; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponibles (no aplica; modelo de robótica sin componente lingüístico) |
| Licencia | no disponible; el autor declara que las fuentes de terceros no tienen licencia y que el trabajo de alexhegit es Apache-2.0 (texto incluido en `NOTICE`) |
| Formato de pesos | ONNX (SHA-256 de la política: `e374f349fc77abf443a1acd7810a7c39b42f9da120c9b6bef0cd4807d726ce62`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red: el autor solo indica que se trata de un modelo de política para la Microduck Arena exportado a ONNX y libreto con la librería `microduck`. El modelo es un *merge* de veinte políticas base, entre ellas `microduck-tug-cup8-a66-g66-centre`, `microduck-tug-r806-21fea38e`, `microduck-tug-rating-v123`, `microduck-tug-rating-v139`, `microduck-tug-rating-v157`, `microduck-tug-rating-v150`, `microduck-tug-rating-v22`, `microduck-tug-rating-v21`, `microduck-tug-rating-v20`, `microduck-tug-rating-v19`, `microduck-tug-rating-v7`, `microduck-tug-cup8`, `microduck-tug-cup7-rocm-2c9884b2`, `microduck-tug-cup7-rocm-acf0caaa`, `microduck-tug-cup7-tug14-search-own`, `microduck-songkran-duck-tug14`, `microduck-tug-rocm` y las variantes `git-pull-force` de DenRakEiw.

El procedimiento de optimización consistió en una búsqueda local sobre bouts concretos: cada bout de rating parte del mejor bout publicado para esa semilla y se aplica un ajuste de acciones con la regla de aceptar el cambio solo si mejora la métrica al reproducirlo con el código de la Arena. Los primeros 26 acciones de cada episodio no se modifican. La verificación se hizo con dos procesos Linux x86_64 independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y la misma traza. No se documenta el número de tokens, el dataset de entrenamiento ni si hubo RLHF, DPO u otro método de ajuste.

## Capacidades

- Control de política en simulación para la tarea Tug of War de Microduck Arena.
- Ejecución de episodios de rating en cinco semillas (Seeds 1 a 5) con resultados reproducibles.
- Reproducción verificada bajo MuJoCo 3.10.0 + ONNX Runtime 1.24.4 sobre Linux x86_64.
- Ejecución de los bouts restantes (incluidos los de copa) mediante la red de la política `microduck-tug-cup8-a66-g66-centre`, integrada como fuente base.
- No tiene capacidades de generación de texto, razonamiento lingüística, código, matemáticas, visión, tool calling, agentes ni multilinguales.
- No incluye modo de "thinking" ni etiquetas think; es una política de control numérico, no un modelo generativo.

## Casos de uso

- Investigación en optimización evolutiva de políticas: el modelo sirve como ejemplo reproducible de búsqueda local sobre políticas abiertas, con mejoras verificadas contra el código de la Arena.
- Benchmark de competición en simulación robótica: puede emplearse como participante en la Microduck Arena para comparar estrategias de control en la tarea Tug of War frente a baterías de bouts de referencia.
- Estudios sobre reutilización y *merge* de políticas: permite analizar cómo un *merge* de veinte fuentes influye en la puntuación media (169.721315 cm en las cinco semillas documentadas).
- Validación de pipelines de evaluación robótica: ayuda a probar infraestructura de reproducción (MuJoCo, ONNX Runtime, runners x86_64) con un caso concreto y trazable.
- Auditoría de linaje de modelos: el archivo `NOTICE` y las revisiones exactas de las fuentes permiten reconstruir la cadena de derivación de la política.
- Docencia en IA y robótica: sirve para explicar la diferencia entre una política de control en simulación y un modelo de lenguaje, así como el impacto de la ausencia de licencias en las fuentes.
- No se recomienda para despliegue en un robot real: el propio autor indica que no es un controlador para robot físico y que sole es simulación.

## Benchmarks y rendimiento

| Bout | Semilla | Puntuacion (cm) | Fuente / incremento |
|---|---|---|---|
| Rating Seed 1 | 1 | 169.71931 | Parte de `tug-rating-v123` de alinalabaz (169.71912 cm); suma 0.000197 cm |
| Rating Seed 2 | 2 | 169.23400 | Parte de `tug-r806-21fea38e` de jrubiosainz (169.23400 cm); sin cambios |
| Rating Seed 3 | 3 | 170.01961 | Parte de `tug-rating-v139` de alinalabaz (169.62747 cm); suma 0.392139 cm |
| Rating Seed 4 | 4 | 170.31189 | Parte de `tug-rating-v157` de alinalabaz (170.31189 cm); sin cambios |
| Rating Seed 5 | 5 | 169.32176 | Parte de `tug-rating-v150` de alinalabaz (169.32176 cm); sin cambios |
| Media | 1-5 | 169.721315 | Calculada por el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no aplican a esta política de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y no se indica el tamaño exacto del artefacto ONNX.
- GPU recomendadas: no disponibles. El autor verifica el comportamiento en Linux x86_64 con ejecución en CPU mediante ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no se indica compatibilidad específica con RTX 4090 ni con otras GPUs de consumo.
- Opciones de despliegue: ONNX Runtime 1.24.4 es la única ruta documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robótica de este tipo).
- Latencia y throughput: no disponibles; el autor no publica medidas de rendimiento temporal.
- Requisitos de entorno documentados: numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1033-e374f349` | Política ONNX para Tug of War | no disponible | no aplica | 169.721315 cm de media en 5 bouts | no disponible (fuentes de terceros sin licencia; Apache-2.0 en alexhegit) | Hugging Face, repositorio de 0.0 GB |
| `alinalabaz/microduck-tug-rating-v157` | Política de rating (fuente) | no disponible | no aplica | 170.31189 cm en Seed 4 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v139` | Política de rating (fuente) | no disponible | no aplica | 169.62747 cm en Seed 3 | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base de cup bouts | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte de que es una política solo para simulación y que no es un controlador para un robot real.
- Solo se documentan cinco bouts de rating; el resto de bouts (incluidos los de copa) dependen de la red de `microduck-tug-cup8-a66-g66-centre`, ajena a la mejora descrita.
- Las fuentes de terceros declaran en su mayoría ninguna licencia: el autor indica que no relicencia ese trabajo y que no pidió permiso a los autores antes de publicar. Existe riesgo de objeción o retirada.
- La única fuente con licencia identificada (alexhegit) es Apache-2.0 y su texto se incluye en `NOTICE`; el estatus del resto no está claro.
- No se puede confirmar el uso comercial ni la redistribución sin revisar el `NOTICE` y el repositorio completo.
- Riesgo de alucinación: no aplica, porque no es un modelo de lenguaje; no obstante, el comportamiento en semillas distintas a las cinco documentadas no está verificado.
- La reproducibilidad se circunscribe al entorno declarado (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); no se ofrecen garantías en otras plataformas.
- No se publican resultados de benchmarks estándar, y la métrica usada (cm de distancia en Tug of War) es específica de la Arena.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1033-e374f349
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes citadas, entre otras:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v139
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v150
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
