# larsbackup/TIDE_wan_snapshots_extra

## Resumen

TIDE_wan_snapshots_extra es un repositorio de respaldo (backup) que contiene 40 instantáneas (snapshots) de pesos del modelo de vídeo TIDE, un modelo de mundo para conducción autónoma construido a partir de Wan2.1-T2V-1.3B mediante preentrenamiento continuado. Lo publica el usuario `larsbackup` como parte del proyecto TIDE, y su función es documentar el barrido de tasas de aprendizaje, la estructura tronco/rama y los análisis de variación entre ejecuciones que sustentan las decisiones de entrenamiento del proyecto principal.

No se trata de un modelo listo para usar en producción: son diccionarios de estado en float32 del `WanTransformer3DModel` de diffusers (825 tensores, 1.419 mil millones de parámetros) que se cargan exactamente igual que los modelos de `TIDE_wan_pretrain`. El repositorio ocupa 227 GB e incluye además ficheros `state.json` con los hiperparámetros completos y `manifest.json` con hashes sha256 para verificar integridad.

Su relevancia es reproducibilidad: permite reconstruir el proceso de selección de tasa de aprendizaje y las ramas de decaimiento que no forman parte de los resultados principales de planificación, pero que son necesarias para auditar el entrenamiento del modelo de mundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión 3D (`WanTransformer3DModel` de diffusers, base Wan2.1-T2V-1.3B) |
| Parametros totales | 1.419 mil millones (825 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; prompt de texto vacío en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (modelo) y `optim.pt` (estado del optimizador, en repos separados) |

## Arquitectura y entrenamiento

El modelo subyacente es Wan2.1-T2V-1.3B, un transformer de difusión para generación de vídeo a partir de texto, sometido a preentrenamiento continuado para convertirlo en un modelo de mundo de conducción. Los snapshots de este repositorio son los 40 checkpoints que no están en `TIDE_wan_pretrain` y cubren cuatro troncos con tasa de aprendizaje constante (1.2e-4, 1.5e-5, 3e-5 y 6e-5) más ramas de decaimiento, controles de schedule coseno y repeticiones con distinto orden de datos y semilla.

La receta de entrenamiento compartida es: batch global de 128 ventanas, AdamW (betas 0.9/0.999, sin weight decay), recorte de gradiente 1.0, warmup de 300 pasos, flow shift 3.0, resolución 480 x 832 y prompt de texto vacío. Los troncos usan tasa constante y las ramas se bifurcan al 80% de su longitud con decaimiento de raíz cuadrada hasta 0. El estado del optimizador de estos mismos checkpoints está en `TIDE_wan_optim_states_part1..3`.

## Capacidades

- Generación de vídeo condicionada por texto (heredada de Wan2.1-T2V-1.3B).
- Modelado de mundo para escenas de conducción: predicción de vídeo futuro en entornos de tráfico.
- Punto de partida para cabezas de planificación (planner heads), alojadas en `TIDE_planner_heads`.
- Reanudación y bifurcación de entrenamiento: los checkpoints incluyen `state.json` con hiperparámetros y permiten `--init_from` con el código `tide`.
- Verificación de integridad mediante `manifest.json` (bytes y sha256 por fichero).
- No soporta tool calling, function calling, agentes ni capacidades multilingües: es un modelo de vídeo, no un LLM.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Reproducción de experimentos de tasa de aprendizaje: cargar los snapshots de cada tronco (`vge480_lr1.2e-4`, `lr1.5e-5`, `lr3e-5`, `lr6e-5`) para replicar el barrido y validar la elección final de lr del proyecto TIDE.
- Auditoría de schedules de decaimiento: comparar las ramas S1000, S2000, S4000 y S8000 con el control coseno (`vge480_lr3e-5_cos4000`) para analizar el efecto de la forma del decaimiento en la calidad del modelo de mundo.
- Análisis de variación entre ejecuciones: usar `vge480_lr3e-5_rep1_S4000`, que repite el snapshot de 4000 pasos con distinto orden de datos y semilla, para estimar la varianza run-to-run.
- Reanudación de entrenamiento interrumpido: enlazar los pesos en `runs/<run>/ckpt/<step>/` y relanzar con el código `tide` usando `model.safetensors` y `optim.pt` (este último desde los repos de estados del optimizador).
- Investigación en modelos de mundo para conducción: partir de estos checkpoints para experimentos de predicción de vídeo en escenarios de tráfico a 480 x 832.
- Verificación de integridad de artefactos de entrenamiento: ejecutar el script de `manifest.json` para comprobar sha256 antes de reutilizar pesos en un pipeline de investigación.
- Estudio de la estructura tronco/rama: analizar cómo se comportan las ramas bifurcadas al 80% frente a los troncos constantes en las curvas de pérdida registradas en `state.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos ~6 GB en float32 para los 1.419 B parámetros del transformer, más memoria para activaciones y decodificación de vídeo; no se especifica en la información disponible.
- Los pesos se distribuyen en float32; no hay versiones cuantizadas publicadas.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo con suficiente VRAM, pero no se confirma.
- Almacenamiento: 227 GB para el repositorio completo; los ficheros `optim.pt` de vídeo rondan los 10 GiB cada uno y requieren `mmap=True` al cargar.
- Opciones de despliegue: el código de referencia es `tide` (repositorio del proyecto), con carga vía diffusers (`WanTransformer3DModel`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIDE_wan_snapshots_extra | 1.419 B | no disponible | Modelo de mundo de conducción (vídeo) | other | Hugging Face (backup) |
| Wan2.1-T2V-1.3B | 1.3 B | no disponible | Texto a vídeo | no disponible | Hugging Face |
| TIDE_wan_pretrain | 1.419 B | no disponible | Modelo de mundo de conducción (11 modelos principales) | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para producción: son checkpoints intermedios de investigación, no los modelos principales del proyecto.
- Pesos en float32 sin cuantizaciones publicadas, lo que limita el despliegue en hardware modesto.
- Entrenado con prompt de texto vacío y resolución fija 480 x 832; no se documenta generalización a otras condiciones.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial; no se detallan en la model card.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al ser un modelo de vídeo de conducción, los sesgos dependen del dataset de entrenamiento, que no se describe.
- Los ficheros `state.json` contienen rutas absolutas del servidor original sustituidas por variables (`$TIDE_BIG`, `$WS`, `$DS`), lo que puede requerir ajustes para reanudar entrenamiento.
- El repositorio no incluye los estados del optimizador; para bifurcar o reanudar hay que descargarlos de `TIDE_wan_optim_states_part1..3`.
- Idiomas soportados no documentados; no aplica soporte multilingüe en el sentido de un LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/TIDE_wan_snapshots_extra
- Repositorio principal de modelos de vídeo: `larsbackup/TIDE_wan_pretrain`
- Cabezas de planificación: `larsbackup/TIDE_planner_heads`
- Estados del optimizador (vídeo): `larsbackup/TIDE_wan_optim_states_part1..3`
- Estados del optimizador (planificador): `larsbackup/TIDE_planner_optim_states`
- Wan2.1-T2V-1.3B (modelo base): no disponible en la información proporcionada
