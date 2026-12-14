# lithyeon/franka-pnp-50hz-checkpoints

## Resumen

Repositorio de checkpoints de ajuste fino del modelo pi0.5 (denominado pi05_base en el proyecto OpenPI de Physical Intelligence) para la tarea de pick-and-place con un brazo robotico Franka, entrenado a 50 Hz. Lo publica el usuario lithyeon como copia de seguridad de experimentos de entrenamiento, no como un modelo listo para produccion. El repositorio pesa 932,1 GB e incluye varios experimentos con distinto numero de demostraciones y regiones de colocacion.

El contenido son pesos en formato Orbax (no safetensors ni GGUF), acompanados de directorios `params/`, `assets/`, `train_state/` y `manifests/` con hashes por fichero. Algunos checkpoints permiten reanudar el entrenamiento con la implementacion correspondiente de OpenPI, mientras que otros son solo de inferencia. Un artefacto marcado como `incomplete/idlefilter_v2` no es utilizable ni reanudable.

Es relevante para quienes trabajan en robotica con modelos de politica visual-motora (VLA) y quieran reproducir o inspeccionar experimentos de ajuste fino de pi0.5 sobre Franka, aunque no se aportan datos de evaluacion ni de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de pi0.5 / OpenPI; arquitectura del modelo base no detallada en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato Orbax) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | no disponible (se indica que aplican los terminos del modelo base pi05_base de OpenPI) |
| Formato de pesos | Orbax (checkpoints de OpenPI); directorios `params/`, `assets/`, `train_state/` |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada. Los checkpoints corresponden a ajuste fino de pi05_base (proyecto OpenPI de Physical Intelligence) para la tarea de pick-and-place con Franka a 50 Hz. El repositorio organiza los experimentos en directorios:

| Directorio | Experimento |
|---|---|
| `overfit1_fix3_50hz` | Sobreajuste con una demostracion, incluye entrenamiento continuado hasta 25k |
| `center5_v2_50hz` | 50 demostraciones en una region de colocacion de 5 x 5 cm |
| `mid10x15_50hz` | 450 demostraciones en una region de colocacion de 10 x 15 cm |
| `center5_noshelf_50hz` | 50 demostraciones sin estanteria; entrenamiento posiblemente en curso |
| `incomplete/idlefilter_v2` | Artefacto parcial local, no utilizable ni reanudable |

Los directorios numericos siguen la indexacion zero-based del codigo de entrenamiento: `19999` corresponde a 20.000 actualizaciones completadas y `24999` a 25.000. Los checkpoints con `train_state/` conservan estado de optimizador y entrenamiento para reanudar; los de solo inferencia no reproducen el estado completo del optimizador. Se incluyen `manifests/` con hashes por fichero y `backup_status.json` con las revisiones verificadas. No se indica numero de tokens, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de acciones de robotica para tareas de pick-and-place con Franka a 50 Hz (inferencia mediante `params/` y `assets/`).
- Reanudacion de entrenamiento con OpenPI cuando el checkpoint incluye `train_state/`.
- Verificacion de integridad mediante hashes en `manifests/` y `backup_status.json`.
- Descarga selectiva de un unico checkpoint mediante `snapshot_download` con `allow_patterns`.
- No se documentan capacidades de lenguaje, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Reproduccion de experimentos de ajuste fino de pi0.5 sobre Franka: descargar `center5_v2_50hz/19999/**` y cargar los pesos con la implementacion OpenPI y las estadisticas de normalizacion guardadas.
- Reanudacion de entrenamiento: usar checkpoints con `train_state/` para continuar desde 20.000 o 25.000 actualizaciones sin reiniciar el optimizador.
- Auditoria de integridad de copias de seguridad: comparar hashes de `manifests/` con los ficheros descargados y consultar `backup_status.json`.
- Estudio de sobreajuste con una sola demostracion: analizar `overfit1_fix3_50hz` como referencia de comportamiento con datos minimos.
- Comparacion de regimenes de datos: contrastar `center5_v2_50hz` (50 demostraciones, 5 x 5 cm) frente a `mid10x15_50hz` (450 demostraciones, 10 x 15 cm).
- Evaluacion de robustez sin estanteria: emplear `center5_noshelf_50hz` para experimentos de generalizacion a cambios de entorno, teniendo en cuenta que el entrenamiento puede estar en curso.
- Descarga parcial en entornos con almacenamiento limitado: usar `allow_patterns` para traer solo el checkpoint necesario en lugar de los 932,1 GB del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que un checkpoint de entrenamiento almacenado no implica una evaluacion exitosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indican parametros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: implementacion OpenPI (carga de checkpoints Orbax con `params/` y `assets/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el entrenamiento y la tarea se ejecutan a 50 Hz.
- Almacenamiento: el repositorio completo ocupa 932,1 GB; se recomienda descarga selectiva por checkpoint.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de pi05_base u otras politicas VLA.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es una copia de seguridad de checkpoints de entrenamiento.
- El artefacto `incomplete/idlefilter_v2` no es utilizable ni reanudable; carece de estado de entrenamiento, assets de normalizacion y posiblemente de ficheros de pesos.
- `center5_noshelf_50hz` puede tener el entrenamiento en curso.
- Los checkpoints de solo inferencia no reproducen el estado completo del optimizador.
- La licencia no esta disponible en la ficha; aplican los terminos del modelo base pi05_base de OpenPI, que deben consultarse antes de cualquier uso.
- No hay reclamacion de evaluacion exitosa; el rendimiento real de las politicas no esta verificado en la informacion disponible.
- Requiere la implementacion OpenPI correspondiente y las estadisticas de normalizacion guardadas para cargar los checkpoints Orbax.
- El repositorio es muy grande (932,1 GB); descargarlo completo puede no ser viable.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/lithyeon/franka-pnp-50hz-checkpoints
- Proyecto OpenPI (modelo base pi05_base): no se proporciona enlace en la informacion disponible.
