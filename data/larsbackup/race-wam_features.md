# larsbackup/RACE-WAM_features

## Resumen

RACE-WAM_features no es un modelo generativo al uso, sino un repositorio de características (features) precomputadas para el proyecto de investigación RACE-WAM, un trabajo sobre modelos del mundo (world models) aplicados a conducción autónoma en el simulador CARLA. El proyecto, desarrollado por el usuario larsbackup, estuvo activo entre septiembre y octubre de 2026 y se detuvo el 22 de octubre de ese año. Su objetivo era predecir cómo responden otros usuarios de la vía a las acciones candidatas del vehículo ego, un problema central en la planificación predictiva para conducción autónoma.

El repositorio contiene 36.124 ficheros `.npz` (236,8 GB en total) con las características codificadas de los fotogramas de la cámara frontal del conjunto de datos RACE-WAM CARLA. Se ofrecen dos codificaciones paralelas: una con el codificador de vídeo congelado V-JEPA 2.1 ViT-L/16 (18.062 ficheros, 170,51 GB) y otra con el codificador de imagen congelado de SimLingo basado en InternVL2 (18.062 ficheros, 66,33 GB). El interés práctico es que evita recalcular estas características, una tarea que consumiría varias horas de GPU, y permite a otros investigadores reproducir o reutilizar el pipeline sin depender de los pesos de los codificadores originales.

Es relevante ahora porque los world models para conducción autónoma están ganando tracción y porque la publicación de features latentes precomputadas reduce la barrera de entrada para experimentar con arquitecturas de predicción de comportamiento sin necesidad de renderizar CARLA ni ejecutar los codificadores de terceros. No obstante, conviene subrayar que se trata de un artefacto de datos derivado, no de un modelo entrenado con pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (conjunto de características precomputadas). Codificadores de origen: V-JEPA 2.1 ViT-L/16 y el codificador de imagen InternVL2 de SimLingo |
| Parametros totales | No disponible (los pesos de los codificadores no se incluyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica; los tensores se almacenan en float16 |
| Idiomas soportados | No disponible |
| Licencia | other (uso de investigación, "provided as is"; se aplican además las licencias de V-JEPA 2.1 y SimLingo/InternVL2 sobre el material derivado) |
| Formato de pesos | Ficheros `.npz` empaquetados en 45 partes tar sin comprimir de unos 5 GiB; manifiesto `manifest.tsv.gz` y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un conjunto de características latentes extraídas de fotogramas de cámara frontal renderizados en CARLA 0.9.15. La codificación se realizó con dos codificadores congelados de terceros. Por un lado, V-JEPA 2.1 ViT-L/16 (pesos `vjepa2_1_vitl_dist_vitG_384`), que produce arrays `history` de forma 2×16×32×4096 y `future` de forma 4×4×8×4096 en float16, además de `ego_status`, `ego_history`, `t0`, `base_state_id`, `weights`, `layers`, `history_pool` y `future_pool`. Por otro, el codificador de imagen de SimLingo (InternVL2), que genera `history` de forma 4×512×896 en float16 con tokens de imagen, junto con `ego_status`, `ego_history`, `t0`, `base_state_id`, `tiles`, `tile_grid` y `weights`.

Cada fichero corresponde a un estado de ramificación (`.npz`, por ejemplo `1000001_Town12_s0_rule_scenario_t170.npz`). Los arrays `future` representan los tokens futuros de la rama de referencia, es decir, el objetivo latente que el modelo del mundo debía predecir. Cada carpeta incluye un `encode_manifest.json` que describe la ejecución de codificación. Las características pueden recalcularse a partir de los fotogramas de `RACE-WAM_carla_data` con los scripts del proyecto (no incluidos), lo que llevaría varias horas de GPU; este repositorio ahorra ese trabajo. No se documenta el número de tokens de entrenamiento ni la composición del dataset más allá de los propios renders de CARLA.

## Capacidades

- Almacenamiento de características latentes de vídeo para investigación en world models de conducción autónoma.
- Dos representaciones paralelas del mismo conjunto de fotogramas: una de vídeo (V-JEPA 2.1) y otra de imagen (SimLingo/InternVL2).
- Inclusión de estado del ego (`ego_status`, `ego_history`) y marcas temporales (`t0`) para modelado condicionado por el estado del vehículo.
- Tokens futuros de la rama de referencia (`future`) utilizables como objetivo de entrenamiento latente.
- Metadatos de tiles y rejilla (`tiles`, `tile_grid`) en la variante SimLingo para reconstruir la disposición espacial.
- Manifiesto y sumas SHA-256 para verificación de integridad de la descarga.
- No ofrece generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos del mundo latentes: usar los arrays `history` como entrada y `future` como objetivo para predecir la evolución de la escena sin necesidad de ejecutar los codificadores ni renderizar CARLA.
- Reproducción de experimentos de RACE-WAM: descargar y verificar los 45 tars con `SHA256SUMS.txt` para reconstruir la estructura `RACE-WAM/data/race_wam/features/{vjepa21_vitl,simlingo_vit}` y repetir el pipeline de predicción de comportamiento.
- Comparación de codificadores: contrastar las representaciones de V-JEPA 2.1 (vídeo, 4096 dimensiones) frente a las de SimLingo/InternVL2 (tokens de imagen, 896 dimensiones) en tareas de predicción de trayectorias de otros usuarios de la vía.
- Investigación en planificación predictiva: alimentar planificadores que evalúen acciones candidatas del ego midiendo la divergencia entre el futuro predicho y el futuro de referencia almacenado.
- Ahorro de cómputo en ablaciones: al evitar varias horas de GPU por ejecución de codificación, permite iterar sobre arquitecturas de predicción con coste reducido.
- Docencia y prototipado: disponer de un dataset latente listo para usar en cursos o pruebas de concepto sobre world models en conducción, sin depender de los pesos de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 236,9 GB para el repositorio completo; 170,51 GB si solo se descarga la variante `vjepa21_vitl` y 66,33 GB si solo se descarga `simlingo_vit` (usar `--include` en `hf download`).
- VRAM para inferencia: no aplica, ya que no se ejecuta un modelo; el consumo depende del código de investigación que consuma los `.npz`. Cargar un único fichero V-JEPA 2.1 con arrays de 4096 dimensiones en float16 es ligero, pero procesar lotes grandes requiere memoria proporcional al batch.
- GPU recomendadas: no disponible para inferencia; para recalcular las características desde los fotogramas se necesitarían varias horas de GPU (el autor no especifica el modelo concreto).
- Cabe en GPU de consumo: sí para leer y procesar los `.npz`; no aplica para el recálculo de características, que requiere GPUs de mayor capacidad.
- Opciones de despliegue: descarga vía `hf download`, verificación con `sha256sum -c` y extracción con `tar -xf`; no hay servidor de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no es un modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Conjunto de datos | Tipo | Tamano | Codificador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RACE-WAM_features | Features latentes de vídeo | 236,9 GB (36.124 ficheros) | V-JEPA 2.1 ViT-L/16 y SimLingo/InternVL2 | other (investigación) | Hugging Face |
| RACE-WAM_carla_data | Renders de CARLA de origen | No disponible | No aplica | No disponible | Hugging Face (referenciado) |
| Pesos de V-JEPA 2.1 | Modelo de vídeo | No disponible | Propio | Licencia de terceros | No incluidos en este repo |
| Pesos de SimLingo/InternVL2 | Modelo de imagen | No disponible | Propio | Licencia de terceros | No incluidos en este repo |

No se conocen conjuntos de características latentes equivalentes publicados para conducción autónoma en CARLA con los que comparar directamente; se indica "no disponible".

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no puede usarse para tareas de lenguaje, código o agentes.
- Los pesos de los codificadores (V-JEPA 2.1, SimLingo/InternVL2) no se incluyen y tienen sus propias licencias; las características son material derivado y quedan sujetas a esas licencias.
- Licencia "other" con uso declarado solo para investigación y "provided as is"; no se especifican términos para uso comercial, por lo que debe consultarse al autor antes de cualquier explotación comercial.
- El proyecto se detuvo el 22 de octubre de 2026; no hay garantía de mantenimiento, soporte ni actualizaciones.
- Los scripts de codificación no están incluidos, de modo que la reproducibilidad completa depende de código no publicado.
- Los arrays `weights` registran rutas del servidor antiguo, que pueden ser inaccesibles.
- Procede de renders sintéticos de CARLA 0.9.15, por lo que puede no generalizar a vídeo real de conducción.
- Riesgo de sesgo derivado de los escenarios y mapas concretos de CARLA incluidos en el dataset original (no se detalla su composición).
- No se documentan idiomas ni cobertura geográfica; no aplica en el sentido habitual.
- El tamaño de 236,9 GB exige planificación de almacenamiento y ancho de banda considerables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larsbackup/RACE-WAM_features
- Dataset de origen referenciado: https://huggingface.co/larsbackup/RACE-WAM_carla_data
- V-JEPA 2.1 (codificador de vídeo, pesos de terceros): no disponible en la información proporcionada
- SimLingo / InternVL2 (codificador de imagen, pesos de terceros): no disponible en la información proporcionada
- Licencia de CARLA: no disponible en la información proporcionada
