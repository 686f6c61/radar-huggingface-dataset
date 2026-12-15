# jrubiosainz/microduck-sprint-d15

## Resumen

`microduck-sprint-d15` es un modelo de política en formato ONNX publicado por el usuario jrubiosainz en Hugging Face. No es un modelo de lenguaje: es una política de control para el simulador Arena de Pollen Robotics, orientada a la tarea de locomoción `sprint-2m` del robot Microduck. El artefacto consiste en un único fichero `policy.onnx` (SHA-256 `21e6d36a7a05ad8ac5aba19363cba433a14cff3cf635d2de5f8c3d6a9ed4b1d2`) que selecciona y reproduce trayectorias preexistentes en lugar de generar una marcha nueva.

El modelo es el resultado de una fusión (`base_model_relation: merge`) de cuatro modelos previos: `bp-tsuji/microduck-lab-sprint-aacc8fc8`, `HlibPlakhtii/microduck-sprint-quicksilver-v5`, `jrubiosainz/microduck-game-sprinter-remix14` y `jrubiosainz/microduck-game-sprinter`. Su relevancia es acotada: se trata de una candidata privada de "cinco cintas" (cinco semillas de salida) que no está publicada ni registrada en el puente oficial, y el propio autor advierte de que solo es válida en simulación.

El dato de rendimiento principal es de 0,814 s en el runner oficial 5 sobre macOS ARM64 para el barrido completo de `sprint-2m` a 0,20 m/s. No hay resultados de la Arena ni certificación en Linux x86.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en ONNX con selector de trayectorias y componentes heredados (MLP PPO de `game-sprinter`, tensores `search2_` de Hlib, secuencias de MPAMB4); no es un transformer ni un LLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es una política de control por pasos) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política combina componentes de varios modelos anteriores mediante una fusión selectiva. El selector nuevo reconoce la salida por los ángulos iniciales y, a continuación, busca por la acción anterior. De `bp-tsuji` solo se extrajeron las claves y las acciones para las semillas S2–S4, no su grafo ni sus otras salidas. De MPAMB4 se tomaron dos secuencias, no la red ni la capa `L_` completa. Se conservan íntegros los seis tensores `search2_` de Hlib y su consulta, cuyo respaldo se reconecta a `game-sprinter` (el ajuste PPO de jrubiosainz sobre la red Apache de HannesVonEssen).

No se distribuye la MLP heredada de a1rb4Ck (ascendencia `suraj-phanindra/juicenv`) ni las antiguas capas `L_`, `search_`, `T_r2_s4_` o `jr_s5_`. El autor indica explícitamente que se trata de una composición de trayectorias existentes, no de una marcha nueva, y que no se ha medido su rendimiento fuera de las cinco salidas oficiales. Los 331 pares de referencia se cotejaron acción por acción con sus fuentes; en S3 el runner terminó tras 66 acciones sin necesitar la última fila almacenada.

## Capacidades

- Ejecución de la tarea de locomoción `sprint-2m` en el simulador Arena de Pollen Robotics a 0,20 m/s.
- Generación de cinco trayectorias de salida (S1–S5) seleccionables por semilla, con tiempos ARM entre 0,810 s y 0,820 s.
- Selección de trayectoria por ángulos iniciales y búsqueda por acción anterior.
- Reproducción de secuencias heredadas de modelos previos (bp-tsuji, Hlib, MPAMB4, game-sprinter).
- Exportación en ONNX para inferencia en el runner oficial 5.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Evaluación de locomoción en simulación: usar la política en el runner oficial 5 del Arena para medir el tiempo de barrido completo de `sprint-2m` a 0,20 m/s y comparar las cinco semillas S1–S5.
- Investigación de composición de políticas: analizar cómo la fusión selectiva de componentes de cuatro modelos previos (selector por ángulos, tensores `search2_`, secuencias de MPAMB4) afecta al rendimiento frente a los modelos de origen.
- Reproducibilidad de experimentos: el `manifest.json` identifica revisiones, SHA-256 de los modelos e intervalos de filas utilizados, lo que permite auditar qué fragmentos de cada modelo base contribuyen a cada semilla.
- Estudio de cadenas de atribución: los ficheros `LICENSE` y `NOTICE` conservan la licencia Apache-2.0 y los avisos de HannesVonEssen, nikghodki, HlibPlakhtii, rumezhak, a1rb4Ck y jrubiosainz, útil para investigar procedencia de pesos en modelos derivados.
- Integración en pipelines ONNX de simulación: al ser un único `policy.onnx`, puede cargarse en runtimes ONNX estándar para pruebas de inferencia sin dependencias de framework de entrenamiento.
- Referencia negativa o línea base: dado que el autor advierte de que no es una marcha nueva ni está certificada, sirve como caso de estudio de los límites de las fusiones de trayectorias frente a políticas entrenadas desde cero.

## Benchmarks y rendimiento

| Semilla | Tiempo ARM | Procedencia de la cinta |
|---|---:|---|
| S1 | 0,815 s | Pasos 0–27: a1rb4Ck @0dd7a3545b974a08bcc7e6a9d9d3bf1e04b22c9e; pasos 28–65: remix12 de jrubiosainz, transmitidos vía leader6, Hlib y nikghodki |
| S2 | 0,810 s | bp-tsuji sobre la trayectoria de Hlib |
| S3 | 0,820 s | bp-tsuji sobre la trayectoria de Hlib |
| S4 | 0,810 s | bp-tsuji sobre la trayectoria de Hlib |
| S5 | 0,815 s | Pasos 0–35: a1rb4Ck @0dd7a3545b974a08bcc7e6a9d9d3bf1e04b22c9e, transmitidos vía leader4/leader6, nikghodki y Hlib; pasos 36–65 de la búsqueda de jrubiosainz en remix14 |

Resultado global: 0,814 s en `sprint-2m` (barrido completo, velocidad seleccionada 0,20 m/s) con el runner oficial 5 en macOS ARM64, medido el 15 de diciembre de 2026. No es un resultado de la Arena ni una certificación Linux x86. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es 0,0 GB y el artefacto es un único `policy.onnx` de política de control, no un modelo de lenguaje.
- GPU recomendadas: no disponible; la única medición reportada se hizo en macOS ARM64 (runner oficial 5), sin GPU dedicada especificada.
- Cabe en consumer GPU: no disponible; por el tamaño del artefacto (0,0 GB) es previsible que quepa en cualquier equipo, pero no hay datos confirmados.
- Opciones de despliegue: runner oficial 5 del Arena de Pollen Robotics; runtime ONNX estándar para cargar `policy.onnx`.
- Latencia y throughput estimados: 0,814 s para el barrido completo de `sprint-2m` en macOS ARM64 con el runner oficial 5; no hay datos de throughput ni de latencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Relación con este modelo | Rendimiento reportado |
|---|---|---|---|---|
| `bp-tsuji/microduck-lab-sprint-aacc8fc8` | Política de control (modelo base) | no disponible | Fuente de claves y acciones para S2–S4 | no disponible |
| `HlibPlakhtii/microduck-sprint-quicksilver-v5` | Política de control (modelo base) | no disponible | Fuente de los seis tensores `search2_` y su consulta | no disponible |
| `jrubiosainz/microduck-game-sprinter-remix14` | Política de control (modelo base) | no disponible | Fuente de la búsqueda de S5 (pasos 36–65) | no disponible |
| `jrubiosainz/microduck-game-sprinter` | Política de control (modelo base) | Apache-2.0 (red de HannesVonEssen) | Respaldo de la consulta de `search2_`; ajuste PPO | no disponible |

No se dispone de datos de rendimiento comparables de los modelos base en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no debe usarse en un robot físico.
- Es una composición de trayectorias existentes, no una marcha nueva.
- No se ha medido su rendimiento fuera de las cinco salidas oficiales.
- No está publicada ni registrada en el puente oficial.
- El resultado de 0,814 s es de macOS ARM64 con el runner oficial 5; no es un resultado de la Arena ni una certificación Linux x86.
- La semilla S1 no es íntegramente del autor: los pasos 0–27 provienen de a1rb4Ck y los pasos 28–65 de remix12 de jrubiosainz, transmitidos vía leader6, Hlib y nikghodki.
- La semilla S5 combina pasos de a1rb4Ck (0–35, vía leader4/leader6, nikghodki y Hlib) con la búsqueda de jrubiosainz en remix14 (36–65).
- No se distribuye la MLP heredada de a1rb4Ck (ascendencia `suraj-phanindra/juicenv`) ni las antiguas capas `L_`, `search_`, `T_r2_s4_` o `jr_s5_`.
- Licencia Apache-2.0 con avisos de atribución obligatorios a HannesVonEssen, nikghodki, HlibPlakhtii, rumezhak, a1rb4Ck y jrubiosainz.
- Pollen Robotics proporciona la Arena y el simulador; los créditos no implican respaldo.
- No hay información sobre sesgos, alucinación, contexto o idioma porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d15
- Modelo base bp-tsuji: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8/tree/8682bd6c4383fb01f7c47df8bab074e93e0e659c
- Modelo base HlibPlakhtii v5: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5/tree/bf6707b17cfd27cbf60d2b2e08bd81e5e8d84cb3
- Modelo base MPAMB4, remix14: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14/tree/e9a74fa9a55e00f972e87d158f40db660a54be91
- Modelo base game-sprinter: https://huggingface.co/jrubiosainz/microduck-game-sprinter/tree/598b25a213a38aaebeff5d016ed71793d85c2512
