# graziul/tokamark-starter

## Resumen

TokaMark Starter es un repositorio plantilla publicado por el usuario `graziul` en Hugging Face para participar en el leaderboard no oficial TokaMark, un benchmark de modelos de fusión por confinamiento magnético construido sobre datos de la instalación MAST (Mega Amp Spherical Tokamak). No es un modelo entrenado con pesos publicados, sino un esqueleto de código (`entrypoint.py`, `check_local.py`, `submission.json`, `REPORT.md`) que define el contrato de entrada y salida que debe cumplir cualquier submission al leaderboard.

El benchmark subyacente, TokaMark (Rousseau et al., 2026, arXiv:2602.10132), cubre 11.573 disparos de plasma de MAST distribuidos en 14 tareas que van desde la predicción instantánea de escalares de equilibrio y el mapa de flujo magnético 2D (ψ, 65 × 65) hasta predicciones con horizontes de +25 ms, +50 ms y +100 ms sobre corrientes, perfiles de temperatura y densidad electrónica, alarmas de radiación, cámaras de rayos X blandos y sondas magnéticas de actividad MHD.

Su relevancia radica en que estandariza la evaluación de modelos fundacionales para física de plasmas y ofrece un flujo de trabajo reproducible (prueba local en menos de 2 segundos, sin descargar los 565 GB del dataset completo) para que investigadores puedan publicar y comparar resultados de forma abierta. El repositorio está mantenido de forma independiente y no cuenta con el aval de los autores de TokaMark (UKAEA / IBM / STFC).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio plantilla, no incluye pesos de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el contrato exige declarar hashes SHA-256 de los ficheros de pesos en `submission.json` si existen) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni una arquitectura de red neuronal definida: es un contrato de interfaz. La única función que debe implementarse es `predict(task: str, batch: dict) -> dict[str, np.ndarray]`, que recibe un diccionario `batch` con las claves `x` (señales de sensores indexadas por nombre, por ejemplo `magnetics-flux_loop_flux`), `shot_ids`, `window_indices` y `output_spec` (nombres de señales objetivo y formas por ventana). El modelo debe devolver exactamente las claves de `output_spec` como arrays NumPy finitos de tipo `float32` o `float64` con forma `(n, *output_spec[key])`.

El contrato distingue dos formatos de entrada. El Formato 1 (tareas `task_1-1` a `task_2-2` y `task_3-1`) entrega ventanas de longitud fija apiladas como `np.ndarray` de forma `(n, *channels, T)`. El Formato 2 (tareas `task_2-3` y `task_3-2` a `task_4-5`) usa un diseño de prefijo creciente o span, en el que `batch["x"][key]` puede ser un array apilado si todas las ventanas comparten longitud o una lista Python de `n` arrays `float32` con forma `(*channels, T_i)` en caso contrario. La plantilla incluye un iterador `_iter_windows()` para manejar ambos casos.

Para el entrenamiento real, la model card indica que debe usarse el repositorio upstream `UKAEA-IBM-STFC-Fusion-FMs/tokamark` con `local_flag=False`, lo que permite transmitir únicamente las señales y disparos de train/val del split aleatorio de la tarea seleccionada desde el bucket público FAIR-MAST en S3, sin descargar los 565 GB completos. No se especifican datos de entrenamiento, número de tokens ni técnicas de ajuste (RLHF, DPO) porque el repositorio no entrena ningún modelo.

## Capacidades

- Definición de un contrato de inferencia estandarizado para 14 tareas de física de plasmas en MAST.
- Soporte para dos formatos de entrada: ventanas apiladas de longitud fija (Formato 1) y ventanas de longitud variable tipo ragged o prefijo creciente (Formato 2).
- Manejo de ventanas por disparo mediante `shot_ids` y `window_indices`.
- Validación local del contrato mediante `check_local.py` y `check_local.py --strict`, con ejecución en menos de 2 segundos sobre datos sintéticos.
- Declaración de tareas, identificador de repositorio y hashes SHA-256 de pesos en `submission.json`.
- Flujo de envío al leaderboard no oficial mediante el Space `graziul/tokamark-submit` y publicación de evidencia en el dataset `graziul/tokamark-board-evidence`.
- No incluye capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es una plantilla de benchmark numérico.

## Casos de uso

- Participación en el leaderboard no oficial TokaMark: un investigador clona el repositorio, implementa `predict()` para una o varias de las 14 tareas y envía su submission con el SHA de commit de 40 caracteres, obteniendo una comparación reproducible frente a otros modelos.
- Desarrollo rápido de líneas base para predicción de equilibrio: la tarea `task_1-1` (15 escalares de forma, posición y estabilidad) y `task_1-2` (contorno LCFS, 2 señales) permiten construir y validar modelos instantáneos con un contrato ya definido y sin necesidad de descargar el dataset completo.
- Predicción de mapas de flujo magnético 2D: `task_1-3` y `task_2-3` requieren predecir ψ en una rejilla de 65 × 65, útiles para desarrollar modelos de reconstrucción de equilibrio y compararlos con los resultados de referencia de Rousseau et al. (2026).
- Control predictivo con horizonte corto: las tareas `task_2-1` y `task_2-2` (+25 ms) y `task_3-1` (+50 ms, perfiles de T_e y n_e) sirven para entrenar modelos de anticipación de corrientes y perfiles bajo actuación, relevantes para esquemas de control en tiempo real.
- Detección temprana de disrupciones y alarmas: `task_3-2` (alarmas de radiación D_α y rayos X blandos a +50 ms) y `task_4-1` / `task_4-2` (cámaras de rayos X blandos a +100 ms) permiten evaluar clasificadores y regresores orientados a sistemas de protección.
- Reconstrucción de perfiles con sensores siempre activos: `task_3-3` predice T_e, n_e y β sin entrada de Thomson, un escenario realista para diagnósticos limitados en reactores.
- Seguimiento de actividad MHD y posición vertical: `task_4-3` (Z_mag), `task_4-4` (I_p) y `task_4-5` (sondas magnéticas) a +100 ms son adecuados para modelos de monitorización de modos y estabilidad vertical.
- Integración en pipelines de investigación reproducibles: el contrato sin estado entre llamadas (`predict()` no puede mantener estado recurrente, estadísticas acumuladas ni cachés) facilita el despliegue en procesos independientes y la comparación justa entre submissions.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es una plantilla sin modelo entrenado ni métricas propias; los resultados de referencia del benchmark TokaMark se encuentran en Rousseau et al. (2026, arXiv:2602.10132) y Boschi et al. (2026, arXiv:2602.15084), pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos de modelo en el repositorio.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no aplica al repositorio plantilla; la prueba local (`check_local.py`) se ejecuta en menos de 2 segundos sobre datos sintéticos y no requiere GPU.
- Opciones de despliegue: el contrato exige batches sin estado que pueden ejecutarse en procesos independientes; no se especifican servidores de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no hay modelo de lenguaje.
- Latencia y throughput: no disponibles. La única cifra conocida es el tiempo de la prueba local, inferior a 2 segundos.
- Almacenamiento: el dataset completo de TokaMark ocupa 565 GB, pero el flujo recomendado con `local_flag=False` evita la descarga masiva transmitiendo solo las señales de la tarea seleccionada desde FAIR-MAST S3.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| graziul/tokamark-starter | Plantilla de submission para benchmark de fusión | No disponible | No disponible | MIT | Hugging Face, 0 descargas, 0 likes |
| UKAEA-IBM-STFC-Fusion-FMs/tokamark | Benchmark y cargador de datos upstream | No aplica | No aplica | No disponible | GitHub |
| graziul/tokamark-board | Leaderboard no oficial | No aplica | No aplica | No disponible | Hugging Face Spaces |

No se dispone de información sobre modelos comparables de la misma categoría (modelos fundacionales para física de plasmas en MAST) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos: es únicamente una plantilla de código y contrato de interfaz.
- El leaderboard y el repositorio están mantenidos de forma independiente por `graziul` y no están afiliados ni avalados por los autores de TokaMark (UKAEA / IBM / STFC).
- Las predicciones deben ser sin estado entre llamadas: no se permite mantener estado recurrente, estadísticas acumuladas ni cachés entre invocaciones de `predict()`. Cualquier dependencia de estado oculto invalida la submission.
- El grader proporciona únicamente entradas de sensores y omite los arrays de actuadores, lo que difiere del cargador upstream de TokaMark en las tareas condicionadas por actuación.
- Las salidas deben ser arrays NumPy finitos (`float32` o `float64`) con exactamente las claves de `output_spec`; se rechazan valores `NaN` o `Inf`.
- La licencia MIT permite uso comercial del código plantilla, pero no se especifican restricciones adicionales sobre los datos de MAST ni sobre el benchmark upstream.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni limitaciones de contexto, al no tratarse de un modelo de lenguaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/graziul/tokamark-starter
- Leaderboard no oficial: https://huggingface.co/spaces/graziul/tokamark-board
- Space de envío de submissions: https://huggingface.co/spaces/graziul/tokamark-submit
- Dataset de evidencia pública: https://huggingface.co/datasets/graziul/tokamark-board-evidence
- Repositorio upstream TokaMark: https://github.com/UKAEA-IBM-STFC-Fusion-FMs/tokamark
- Paper TokaMark (Rousseau et al., 2026): https://arxiv.org/abs/2602.10132
- Paper Boschi et al., 2026: https://arxiv.org/abs/2602.15084
