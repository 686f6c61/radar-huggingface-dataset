# jrubiosainz/microduck-tug-r874-4ed9b58a

## Resumen

`microduck-tug-r874-4ed9b58a` es una política de control entrenada específicamente para la competición Tug of War del Microduck Arena, un entorno de simulación robótica gestionado por Pollen Robotics y publicado como Space de Hugging Face. Lo desarrolla el usuario jrubiosainz y se distribuye en formato ONNX bajo la librería `microduck`, con licencia no explícitamente declarada. No es un modelo de lenguaje: es una política de robótica para una tarea de simulación concreta (tirar de un objeto o enfrentarse en un duelo de fuerzas entre agentes).

El modelo es un *remix* o merge de búsqueda sobre al menos 19 modelos base de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, jrubiosainz). Cada uno de los cinco *rating bouts* parte de la mejor política publicada para esa semilla y aplica una búsqueda local que modifica unas pocas acciones cerca del final de cada episodio, conservándolas solo si la puntuación en el entorno real mejora. El resultado declarado es una media de 169,639112 cm en los cinco *bouts* de rating, con incrementos marginales que van de 0 cm a 0,689328 cm respecto a las mejores referencias previas.

Su relevancia es acotada: se trata de un artefacto de competición, no de un modelo de propósito general. Sirve como referencia de cómo se combinan políticas mediante merges y búsqueda local en un benchmark de robótica simulado, y como evidencia reproducible (hash SHA-256 y recibo de replay en dos procesos Linux x86_64) de que las puntuaciones declaradas son verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de robótica distribuida en ONNX bajo librería `microduck`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (los modelos fuente declaran mayoritariamente ausencia de licencia; solo el trabajo de alexhegit es Apache-2.0 y se incluye su texto) |
| Formato de pesos | ONNX (ONNX Runtime 1.24.4 empleado en la verificación) |

## Arquitectura y entrenamiento

La documentación disponible no describe la arquitectura interna de la red (capas, número de parámetros, tipo de red neuronal). Lo que sí se detalla es el procedimiento de construcción: el modelo es un *merge* con búsqueda (*search*) que combina políticas publicadas por terceros. Concretamente, los cinco *rating bouts* arrancan de las mejores políticas publicadas para cada semilla —`tug-rating-v123`, `tug-rating-v66`, `tug-rating-v88` y `tug-rating-v135` de alinalabaz—, y el resto de *bouts* (incluidos todos los *cup bouts*) usan la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez es un *fine-tuning* de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, construido sobre `songkran-duck-tug14` de DenRakEiw.

El método de optimización es una búsqueda local sobre secuencias de acciones: se alteran unas pocas acciones cerca del final de cada *bout*, se reproduce el episodio con el código propio del Arena y se conserva la modificación solo si la puntuación mejora. Las primeras 26 acciones de cada *bout* permanecen intactas. Los incrementos obtenidos son muy pequeños (0 cm en la semilla 4, 40 valores de acción ajustados sin mejora de puntuación en la semilla 5, y ganancias de entre 0,000197 cm y 0,689328 cm en las semillas 1, 2 y 3), lo que indica una búsqueda de grano fino sobre un espacio de acciones ya muy saturado. No se menciona ningún proceso de entrenamiento con refuerzo, RLHF, DPO ni datos textuales.

## Capacidades

- Generación de acciones de control para la tarea Tug of War del Microduck Arena en simulación.
- Ejecución en ONNX Runtime (versión validada: 1.24.4) con MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64.
- Reproducibilidad verificada: dos procesos independientes en el runner 5 del Arena obtuvieron los mismos cinco resultados y la misma traza.
- Reproducción del *bout* completo según el código propio del Arena, que sirve como árbitro de puntuación.
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling, agentes de múltiples pasos ni capacidades multilingües.
- No dispone de modo de razonamiento (*thinking mode*) ni etiquetas asociadas.

## Casos de uso

- Competición Tug of War en el Microduck Arena: la política está entrenada y validada para el benchmark concreto de Pollen Robotics; su uso principal es servir como entrada en el Space `pollen-robotics/microduck-arena` y medir su puntuación en los cinco *bouts* de rating con media declarada de 169,639112 cm.
- Investigación sobre *model merging* y búsqueda local en políticas robóticas: el repositorio documenta explícitamente qué semilla arranca de qué política base y cuánto añade la búsqueda, lo que permite reproducir el linaje del *merge* y aislar el efecto de cada contribución.
- Estudio de reproducibilidad en benchmarks: el hash SHA-256 de la política y el recibo de replay `x86-replay-receipt.json` permiten auditar si una ejecución independiente obtiene los mismos resultados en el mismo entorno.
- Referencia para ingeniería de búsqueda de acciones: el método descrito (modificar acciones finales, reproducir con el código del entorno y aceptar solo mejoras) es replicable en otras tareas de control como plantilla de optimización sin gradientes.
- Comparación de linajes de políticas en competición: al ser un *merge* de 19 modelos base, sirve para analizar cómo se propagan las mejoras de unos autores a otros y qué aporta cada *fork*.
- Pruebas de infraestructura ONNX en entornos de simulación: la verificación con ONNX Runtime 1.24.4, MuJoCo 3.10.0 y numpy 2.4.1 lo convierte en una *fixture* útil para validar pipelines de inferencia ONNX en Linux x86_64.

## Benchmarks y rendimiento

| Rating bout | Distancia (cm) | Origen | Mejora de la búsqueda |
|---|---|---|---|
| Semilla 1 | 169,71931 | `alinalabaz/tug-rating-v123` (169,71912 cm) | +0,000197 cm |
| Semilla 2 | 169,23400 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Semilla 3 | 169,62707 | `alinalabaz/tug-rating-v88` (168,93774 cm) | +0,689328 cm |
| Semilla 4 | 170,29346 | `alinalabaz/tug-rating-v135` (170,29346 cm) | 0 cm (sin cambios) |
| Semilla 5 | 169,32172 | `alinalabaz/tug-rating-v135` (169,32172 cm) | 0 cm de puntuación; 40 valores de acción ajustados |
| **Media** | **169,639112** | — | — |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y no se publican cifras de parámetros ni de memoria.
- GPU recomendadas: no disponibles; la validación publicada se realizó en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0, sin mención de aceleración por GPU.
- Compatibilidad con GPU de consumo: no disponible; no se documenta el uso de CUDA, ROCm ni ningún backend GPU en la evidencia aportada (algunos modelos base del linaje incluyen "rocm" en el nombre, pero no se detalla su ejecución).
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4) dentro del runner del Microduck Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI por la naturaleza no lingüística del modelo.
- Latencia y throughput: no disponibles; la única evidencia de ejecución es la reproducción de los cinco *bouts* en dos procesos independientes con resultados idénticos, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r874-4ed9b58a` | Política ONNX (merge con búsqueda) | Media 169,639112 cm en 5 *bouts* | No disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v135` | Política base del linaje | 170,29346 cm (semilla 4) y 169,32172 cm (semilla 5) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base del linaje | 169,71912 cm (semilla 1) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Política base del linaje | 168,93774 cm (semilla 3) | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base del linaje | 169,13251 cm (semilla 2) | No disponible | Hugging Face |

No se dispone de comparativas con modelos de otras familias: el Microduck Arena es un benchmark específico de Pollen Robotics y no se han documentado alternativas externas en la información disponible.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card advierte explícitamente de que no es un controlador para un robot real ("Not a controller for a real robot").
- Licencia no disponible y posible conflicto: los modelos fuente declaran ausencia de licencia salvo el trabajo de alexhegit (Apache-2.0, cuyo texto sí se incluye). La model card reconoce que no se pidió permiso a los autores antes de publicar el *merge* y solicita que abran una discusión si tienen objeciones.
- Mejoras marginales: tres de las cinco semillas mejoran por debajo de 0,7 cm y una no mejora en absoluto (semilla 4); en la semilla 5 se ajustaron 40 valores de acción sin ganancia de puntuación, lo que sugiere sobreajuste o ruido en la búsqueda.
- Dependencia del entorno del Arena: la puntuación solo tiene sentido con el código y las versiones exactas del runner (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, Linux x86_64); cualquier cambio de versión puede invalidar las cifras.
- Ausencia de arquitectura documentada: no se describe la red ni el número de parámetros, lo que impide estimar coste de cómputo o generalización.
- Ausencia de datos de sesgo, alucinación o idioma: son categorías que no aplican a una política de control, pero tampoco hay información sobre robustez ante perturbaciones, dominios distintos o condiciones iniciales no vistas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación independiente más allá del replay publicado.
- Linaje complejo de 19 modelos base: la trazabilidad de autoría y de licencias es difícil de verificar, y la model card remite a `NOTICE` para las revisiones exactas, archivo no inspeccionado aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r874-4ed9b58a
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base citadas: https://huggingface.co/alinalabaz/microduck-tug-rating-v135, https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/alinalabaz/microduck-tug-rating-v88, https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Linaje adicional: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/alexhegit/microduck-tug-rocm
- Otros recursos (papers, blogs, demos): no disponibles en la información proporcionada.
