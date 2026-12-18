# AIGeeksGroup/DragMesh-3

## Resumen

DragMesh-3 no es un modelo entrenado al uso, sino un repositorio de artefactos publicado por AIGeeksGroup en Hugging Face. Su contenido principal son activos de simulación robótica: escenas articuladas para MuJoCo, manifiestos SHA-256, vídeos de revisión y archivos de referencia del pipeline de interacción CoDA → UMR → MuJoCo. El repositorio ocupa 4,2 GB y combina tres bloques: `interaction/` (200 rollouts de referencia), `scene/` (siete salas completas) y `agentic-scenes/simready65-v2/` (diez salas físicamente verificadas construidas sobre 65 activos NVIDIA SimReady).

La relevancia del repositorio radica en que agrupa, con trazabilidad de hashes, escenas verificadas y activos de objetos articulados reutilizables para investigación en robótica y manipulación. El código asociado vive en GitHub (`main` para interacción y adaptación de controladores; `scene` para generación y exportación tipo SceneSmith), y el baseline actual es SONIC, con entrenamiento SuperMimic y adaptadores en planificación.

El propio autor advierte de que los 200 rollouts no equivalen a 200 objetos distintos ni demuestran éxito general sobre geometría nueva, y que la compilación de escenas o las trayectorias de animación no constituyen éxito físico de una tarea robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; repositorio de artefactos de simulación (MJCF, SDF, GLB, Three.js), no un modelo neuronal |
| Parametros totales | No disponible (no es un modelo de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (los activos subyacentes conservan sus términos de origen; no hay relicencia global) |
| Formato de pesos | No aplica; formatos de activos: MJCF (MuJoCo), SDF (Drake), GLB PBR (Three.js), módulos `@threert/scene`, manifiestos JSON y SHA-256 |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Su estructura se divide en tres colecciones: `interaction/` incluye un baseline curado de 200 rollouts, el paquete exacto de activos, manifiestos, auditorías, vídeos de revisión seleccionados y archivos congelados de referencia y runtime del pipeline; `scene/` contiene siete archivos de salas completas con manifiestos SHA-256 y registros de carga de modelo, cada uno con su MJCF y todas las mallas y texturas referenciadas; `agentic-scenes/simready65-v2/` reúne diez salas articuladas verificadas físicamente sobre 65 activos NVIDIA SimReady (seis salas multidominio curadas, un SceneSmith Robotics Hub y tres salas generadas en vivo por el VLM DeepSeek-V4.1-Flash), con `scene.xml` de MuJoCo, SDF de Drake, GLB PBR completos de Three.js, módulos `@threert/scene` y manifiestos de catálogo de 65 activos.

La procedencia está documentada: la fuente de interacción es el dataset `Neptune-T/DM3-rollouts` en el commit `1ac15a86cfc43abeea33c6eb4c98b4a7475d7854`, y la fuente de escenas es `Neptune-T/DragMesh-3-Scene` en el commit `1796aebf7dc5837f88476010ea1da350ccc03241`. Los layouts locales se reempaquetan según la dependencia real del MJCF, con hashes por archivo y registros de carga, y no se afirma que sean copias idénticas byte a byte de todos los archivos históricos de HF. Se omiten mallas duplicadas no referenciadas, frames de render, cachés, logs de API, entornos y árboles fuente en bruto.

## Capacidades

- Suministro de escenas articuladas listas para cargar en MuJoCo mediante `<room>/scene.xml`, sin rutas absolutas de mallas.
- Exportación a Drake SDF y a GLB PBR completo para Three.js, además de módulos `@threert/scene`.
- Catálogo de 65 activos NVIDIA SimReady con manifiestos de catálogo.
- Baseline de interacción de 200 rollouts con manifiestos, auditorías y vídeos de revisión.
- Pipeline de generación de escenas tipo SceneSmith (`scene` en GitHub) y pipeline de interacción y adaptación de controladores CoDA → UMR → MuJoCo (`main`).
- Verificación de integridad mediante SHA-256 por archivo y registros de carga de modelo.
- Generación de salas mediante VLM (DeepSeek-V4.1-Flash) en tres de las diez salas de `simready65-v2`.
- No se documentan capacidades de generación de texto, visión general, tool calling ni agentes conversacionales; el repositorio es un hub de artefactos.

## Casos de uso

- Investigación en manipulación de objetos articulados: cargar `scene.xml` en MuJoCo y ejecutar políticas de control sobre salas con mallas y texturas incluidas, lo que evita reconstruir escenas desde cero.
- Reproducción de experimentos de interacción: usar el baseline de 200 rollouts y sus auditorías para comparar resultados de controladores bajo condiciones idénticas.
- Entrenamiento de políticas con datos verificados: filtrar los rollouts que pasan auditorías independientes de contacto, objetivo, retención y colisión antes de incorporarlos a conjuntos de entrenamiento.
- Integración en simuladores Drake: consumir los SDF exportados para validar escenas en un segundo motor y comprobar coherencia entre MuJoCo y Drake.
- Visualización web de escenas robóticas: emplear los GLB PBR y los módulos `@threert/scene` para renderizar salas en Three.js en visores o demos interactivas.
- Generación y exportación de escenas nuevas: usar el pipeline SceneSmith (`scene`) para construir salas a partir de activos SimReady y exportarlas con manifiestos de dependencias.
- Auditoría de integridad en producción: verificar hashes SHA-256 contra los manifiestos antes de extraer archivos, como paso previo a cualquier pipeline de simulación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de tareas robóticas ni de modelos; el autor indica explícitamente que la compilación de escenas y las trayectorias de animación no equivalen a éxito físico de una tarea robótica y que cada rollout debe superar su propia auditoría independiente de contacto, objetivo, retención y colisión sobre su escena exacta.

## Requisitos de hardware

- VRAM: no aplica como modelo de inferencia; el requisito relevante es almacenamiento (4,2 GB de repositorio) y memoria RAM/VRAM para renderizar escenas en MuJoCo o Three.js.
- GPU recomendadas: no disponible; el repositorio no especifica requisitos de GPU. Para visualización PBR en Three.js se recomienda una GPU con soporte WebGL; para simulación MuJoCo, CPU es suficiente en la mayoría de escenas.
- GPU de consumo: no disponible como requisito formal; la carga de escenas y la simulación de contacto en MuJoCo pueden ejecutarse en CPU.
- Despliegue: descarga con `hf download AIGeeksGroup/DragMesh-3 --include 'interaction/*'` o `--include 'scene/*'`; extracción de archivos de sala en un directorio local y apertura de `<room>/scene.xml` en MuJoCo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje ni de visión comparable a checkpoints de parámetros; sus alternativas serían conjuntos de activos y escenas robóticas (por ejemplo, colecciones de activos SimReady o datasets de escenas MuJoCo), pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Los 200 rollouts no representan 200 objetos distintos y no establecen éxito general sobre geometría nueva.
- La compilación de escenas y las trayectorias de animación no constituyen éxito físico de una tarea robótica; cada rollout requiere auditoría independiente de contacto, objetivo, retención y colisión.
- Los layouts locales de escenas se reempaquetan por dependencia de MJCF y no se garantiza que sean copias idénticas byte a byte de archivos históricos de HF.
- Los activos y modelos subyacentes conservan sus términos de origen; no existe relicencia global, por lo que el uso comercial depende de los términos de cada activo (incluidos los 65 activos NVIDIA SimReady).
- La licencia del repositorio no está declarada en la información disponible.
- Se omiten deliberadamente mallas duplicadas no referenciadas, frames de render, cachés, logs de API, entornos y árboles fuente en bruto, por lo que el contenido no es un espejo completo de las fuentes.
- Verificar siempre el SHA-256 de cada archivo contra su manifiesto antes de extraer.
- No hay idiomas, contexto ni cuantizaciones aplicables al tratarse de un hub de artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AIGeeksGroup/DragMesh-3
- Código en GitHub: https://github.com/AIGeeksGroup/DragMesh-3
- Dataset de rollouts: https://huggingface.co/datasets/Neptune-T/DM3-rollouts
- Dataset de escenas: https://huggingface.co/datasets/Neptune-T/DragMesh-3-Scene
