# jrubiosainz/microduck-tug-r79-c0ff0158

## Resumen

microduck-tug-r79-c0ff0158 es una politica neuronal para robótica presentada como entrada en la competición Tug of War de la Microduck Arena de Pollen Robotics. La desarrolla el usuario de Hugging Face jrubiosainz y se distribuye en formato ONNX bajo la librería `microduck` con pipeline `robotics`. Resuelve una tarea concreta de simulación: controlar un robot Microduck en un enfrentamiento de tiro de guerra (tug of war), maximizando la distancia medida en centímetros.

Se trata de un modelo híbrido resultante de una fusión (merge) de al menos veinte politicas publicadas por distintos autores (DenRakEiw, alinalabaz, rumezhak, alexhegit y el propio jrubiosainz), refinadas mediante una búsqueda local sobre un conjunto reducido de acciones. El resultado declarado es una media de 169,007058 cm sobre cinco semillas de rating, con mejoras marginales del orden de 0,0001 a 0,0005 cm respecto a las politicas de origen en tres de las cinco semillas.

El interés es acotado: la propia model card advierte que es exclusivamente para simulación y que no sirve como controlador de un robot real. Sus cifras dependen de la réplica exacta del entorno (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1, runner 5 de la Arena) y de un SHA-256 de pesos concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control robótico, exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (politica de control por paso, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es un ONNX de precisión no especificada |
| Idiomas soportados | no disponible (no aplica; no es un modelo de texto) |
| Licencia | no disponible para el conjunto; el texto Apache-2.0 de alexhegit se incluye en `NOTICE`, sin relicencia del resto de fuentes |
| Formato de pesos | ONNX (inferencia con ONNX Runtime) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que sí documenta es el proceso de construcción: la politica es una fusión (`base_model_relation: merge`) de veinte politicas base, entre ellas `microduck-tug-cup8-a66-g66-centre` (fine-tuning de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, este a su vez construido sobre `DenRakEiw/songkran-duck-tug14`) y las series `git-pull-force-v16/v17/v17b/v17i/v17m/v17r` de DenRakEiw, además de `tug-rating` de alinalabaz y variantes ROCm de jrubiosainz y alexhegit.

El entrenamiento observable es una búsqueda local sobre trayectorias de simulación: cada bout de rating parte del mejor bout publicado para esa semilla, se modifican unas pocas acciones cerca del final de la trayectoria, se reproduce con el propio código de la Arena y se conserva el cambio si la puntuación mejora. Las primeras 26 acciones de cada bout quedan intactas. No consta información sobre número de tokens, composición del dataset, RLHF o DPO, porque no se trata de un modelo de lenguaje.

## Capacidades

- Control de politica para simulación robótica: genera acciones para el robot Microduck en el entorno de la Microduck Arena, en la tarea Tug of War.
- Inferencia en ONNX Runtime con el trazado exacto del entorno (MuJoCo 3.10.0) y paquetes verificados por el autor.
- Mejora específica de tres bouts de rating: semilla 1 (169,05842 cm frente a 169,05825 cm de origen, +0,000173 cm), semilla 3 (168,82380 frente a 168,82331, +0,000489 cm) y semilla 4 (169,46835 frente a 169,46826, +0,000089 cm).
- Repetición determinista: el autor declara dos procesos Linux x86_64 independientes en el runner 5 produjeron los mismos cinco resultados y la misma traza (evidencia en `x86-replay-receipt.json`).
- No disponible: tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio, modo de pensamiento o edición de código no están soportados.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: se carga el ONNX como entrada del Tug of War y se ejecuta el conjunto de bouts de rating para contrastar la media de 169,007058 cm con las politicas base, siempre sobre el runner 5 y las versiones de paquetes declaradas.
- Reproducción de resultados de una competición: el SHA-256 de pesos `c0ff0158ee0a2eda208bf666374d3a0bdbc78d2aa8c2720adbecb4877b11da7d` y el recibo de x86-replay permiten auditar que la puntuación publicada no depende de ruido de ejecución.
- Estudio de búsqueda local sobre politicas de control: el historial de la tabla de bouts muestra el rendimiento de modificar únicamente las últimas acciones de una trayectoria, lo que sirve como línea base metodológica para trabajos de refinamiento de politicas.
- Fusión de politicas (model merging) como experimento: el modelo documenta una fusión de veinte fuentes y permite analizar qué aportan los bout-cards de cada autor a un punto de partida concreto.
- Banco de pruebas de reproducibilidad de simulación robótica: útil para validar que una instalación de MuJoCo, ONNX Runtime y numpy reproduce trazas idénticas antes de introducir politicas propias.
- Punto de partida para nuevas entradas en la Arena: los bouts de rating publicados y la red de `microduck-tug-cup8-a66-g66-centre` que ejecuta el resto de bouts pueden reutilizarse como capital inicial de nuevas búsquedas.

## Benchmarks y rendimiento

| Bout de rating | Distancia (cm) | Origen | Aporte de esta ficha |
|---|---|---|---|
| Seed 1 | 169,05842 | `DenRakEiw/git-pull-force-v17m-169006` (169,05825 cm) | +0,000173 cm |
| Seed 2 | 169,12675 | `DenRakEiw/git-pull-force-v17b-169006` (169,12675 cm) | sin cambios |
| Seed 3 | 168,82380 | bout de `alinalabaz/tug-rating-v23` (168,82331 cm), búsqueda sobre `DenRakEiw/git-pull-force-v16-169004` | +0,000489 cm |
| Seed 4 | 169,46835 | `DenRakEiw/git-pull-force-v17i-169006` (169,46826 cm) | +0,000089 cm |
| Seed 5 | 168,55797 | `DenRakEiw/git-pull-force-v17r-169007` (168,55797 cm) | sin cambios |
| Media | 169,007058 | — | — |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros); solo las distancias de estos cinco bouts de simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras. El repositorio pesa 0,0 GB según los metadatos y el artefacto es un ONNX de política de control, por lo que la huella debería ser muy reducida, pero el tamaño exacto de pesos no se publica.
- Ganancia segura con ejecución en CPU x86_64: el autor valida dos procesos Linux x86_64 independientes en el runner 5 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- GPU recomendadas: no disponible; no consta soporte específico de CUDA, ROCm ni Metal. La etiqueta `rocm` aparece solo en nombres de otras politicas base, no en esta entrada.
- Compatibilidad con GPU de consumo: no documentada. El perfil de cómputo de una política de control de este tipo no exige, en principio, aceleradores de alto rango como A100 u H100.
- Opciones de despliegue: librería `microduck` con backend ONNX Runtime; la simulación se ejecuta en MuJoCo 3.10.0. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. El entorno de validación exige la misma versión de runner, MuJoCo, ONNX Runtime y numpy para reproducir la traza.

## Comparativa con modelos similares

| Modelo | Tipo | Fuente de partida | Distancia de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r79-c0ff0158` | Merge + búsqueda local | Mejor bout publicado por semilla | Media 169,007058 cm | No disponible; Apache-2.0 solo en trabajo de alexhegit | Pública en HF, 0 descargas, 0 likes |
| `DenRakEiw/microduck-git-pull-force-v17m-169006` | Politica base | Serie git-pull-force | 169,05825 cm (semilla 1) | No disponible | Pública en HF |
| `alinalabaz/microduck-tug-rating-v23` | Politica de rating | Búsqueda sobre `v16-169004` | 168,82331 cm (semilla 3) | No disponible | Pública en HF |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Fine-tuning | `rumezhak/tug-cup7-tug14-search-own` | No disponible | No disponible | Pública en HF, ejecuta los bouts de cup de esta ficha |

La comparación se limita a las politicas de la misma familia Microduck Tug of War, ya que no se han publicado alternativas externas ni cifras homogéneas de rendimiento.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que la entrada es para la Arena y que no es un controlador para un robot real.
- Granularidad de la mejora: las ganancias de búsqueda son de 0,000089 a 0,000489 cm sobre politicas de terceros, y dos de las cinco semillas no tienen mejora. La media está dominada por los bouts de origen, no por el trabajo propio.
- Dependencia del entorno: la reproducibilidad exigida cubre runner 5, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; cambios de versión pueden alterar la traza y la puntuación.
- Restricciones de licencia: todas las fuentes salvo alexhegit (Apache-2.0, texto incluido en `NOTICE`) declaran "no disponible" en licencia. El autor no relicencia el trabajo ajeno y no pidió permiso a los autores antes de publicar la entrada; pide que cualquier autor que objete abra una discusión en el repositorio.
- Uso comercial: sin licencia explícita para la mayoría de las fuentes, no puede asumirse viabilidad de explotación comercial segura.
- Capacidades limitadas: no es un modelo de lenguaje, no ofrece tool calling, agentes ni soporte multilingüe; su alcance es una única tarea de control en simulación.
- Sin tracción pública: 0 descargas y 0 likes, creado y actualizado el 26 de diciembre de 2026, sin revisión externa documentada.
- Sesgos: no disponible información sobre sesgos sistemáticos del comportamiento; el propio autor apunta que el conjunto es una fusión de mainline mixture y no un modelo entrenado desde cero.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
- Microduck Arena (space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes declaradas (registro de revisiones): `NOTICE` del repositorio mencionado en la model card
- Evidencia de réplica determinista: `x86-replay-receipt.json` en el repositorio
- Politicas base citadas: `DenRakEiw/microduck-git-pull-force-v17m-169006`, `DenRakEiw/microduck-git-pull-force-v17b-169006`, `DenRakEiw/microduck-git-pull-force-v17i-169007` (denominado `-169006` en los tags base), `DenRakEiw/microduck-git-pull-force-v17r-169007`, `alinalabaz/microduck-tug-rating-v23`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `alexhegit/microduck-tug-rocm`
- Repositorio de MuJoCo 3.10.0, ONNX Runtime 1.24.4 y numpy 2.4.1: no se incluyen enlaces específicos en la información disponible.
