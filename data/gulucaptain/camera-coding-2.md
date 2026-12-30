# gulucaptain/Camera-Coding-2

## Resumen

Camera-Coding-2 no es un modelo de lenguaje, sino un conjunto de datos de robótica publicado por el usuario gulucaptain en Hugging Face bajo licencia Apache 2.0 y etiquetado con el pipeline `robotics`. Contiene episodios simulados de pick-and-place (agarre, transporte y colocación de un objeto YCB) ejecutados por un brazo robótico Franka Panda en el simulador ManiSkill 3, con renderizado desde cuatro cámaras (`head`, `ext1`, `ext2`, `wrist`) a resolución de 128 x 128 píxeles.

El dataset se organiza en dos variantes que difieren en la trayectoria posterior a la liberación del objeto: `maniskill_v2/` (12 352 episodios: 11 678 de entrenamiento y 674 de test), en la que el gripper se aleja lateralmente, y `maniskill_v1/` (12 733 episodios: 12 014 de entrenamiento y 719 de test), en la que el gripper asciende verticalmente. Los objetos de entrenamiento y de test son disjuntos. Cada episodio consta de 32 fotogramas empaquetados en HDF5 con imágenes codificadas, etiquetas de segmentación por región, poses de cámara, intrínsecos, pose del efector final y pose del objeto.

Su relevancia actual reside en que proporciona, de forma abierta y verificable (checksums SHA-256 incluidos), datos multi-cámara densamente anotados —incluyendo poses conocidas y mapas de etiquetas— para entrenar y evaluar modelos de percepción y control robótico, además de ofrecer un split de test con contrafactuales (`twin_*`) en los que el objeto permanece en su posición inicial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de datos de episodios de simulación, no un modelo neuronal |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | 32 fotogramas por episodio |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (no aplica; los datos son visuales y numéricos) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: HDF5 por episodio, empaquetado en shards tar sin comprimir de 1000 ficheros (`episodes_XXX.tar`), más `index.tar.gz`, `episodes.txt` y `SHA256SUMS` |

Detalles adicionales del formato de fichero (cada HDF5 contiene 32 fotogramas; poses en metros en el marco del mundo del simulador y ejes OpenCV en las cámaras):

| Clave | Forma | Contenido |
|---|---|---|
| `jpg/<cam>` | (32,) | Imágenes codificadas |
| `lab/<cam>` | (32,) | Etiquetas de región codificadas: 0 fondo, 1 gripper, 2 objeto, 3 resto del brazo |
| `C/<cam>` | (32, 4, 4) | Pose cámara-mundo |
| `K/<cam>` | (3, 3) | Intrínsecos de píxel |
| `E` | (32, 4, 4) | Pose del efector final (TCP) |
| `obj` | (32, 4, 4) | Pose del objeto |
| `twin_*` | — | Solo split de test: los mismos fotogramas con el objeto en su pose inicial |

Atributos por episodio: `object`, y los fotogramas `tg` (primero agarrado) y `tr` (último agarrado).

## Arquitectura y entrenamiento

El paquete no define una arquitectura de red. Es una colección de trayectorias generadas mediante scripting en ManiSkill 3 sobre un robot Franka Panda manipulando un único objeto YCB por episodio. Cada episodio se renderiza desde cuatro cámaras con vistas alternativas (`head`, `ext1`, `ext2`, `wrist`) a 128 x 128 píxeles, y almacena simultáneamente la observación visual, la segmentación semántica por regiones (cuatro clases), la geometría de cada cámara y el estado del robot y del objeto.

El diseño experimental separa objetos entre entrenamiento y test y duplica el split de test con numeración contrafactual (`twin_*`), en la que el objeto se deja en su pose inicial mientras el resto de la secuencia se mantiene. Esto permite evaluar modelos que distinguen acción del brazo de movimiento del objeto, y la doble variante `v1`/`v2` aísla el efecto de la trayectoria posterior a la liberación. No se documentan en la información disponible procesos de entrenamiento de modelos, datos de RLHF/DPO ni innovaciones de decodificación o atención, al no tratarse de un modelo.

## Capacidades

- Datos de demostración para aprendizaje por imitación y modelado de dinámica en tareas de pick-and-place.
- Cuatro vistas simultáneas por episodio (`head`, `ext1`, `ext2`, `wrist`) con poses cámara-mundo e intrínsecos, aptos para métodos multi-vista y para estimación de pose de objeto.
- Etiquetas de segmentación por región en cada fotograma y cámara (fondo, gripper, objeto, resto del brazo).
- Anotación temporal del contacto: atributos `tg` (primer fotograma en que el objeto está agarrado) y `tr` (último fotograma en que se sostiene).
- Split de test contrafactual (`twin_*`) con el objeto fijado en su posición inicial, útil para evaluación causal o de sensibilidad.
- Trazabilidad de integridad mediante `SHA256SUMS` e índice por episodio en `index.tar.gz`.
- No dispone de capacidades de lenguaje, visión general, audio, tool calling ni razonamiento simbólico: es un dataset numérico y visual.

## Casos de uso

- Entrenamiento de políticas visuomotoras por imitación: usar los 11 678 episodios de entrenamiento de `maniskill_v2/` para aprender un mapeo de imágenes multi-cámara (128 x 128) a acciones del efector final a partir de las poses `E` y los fotogramas `jpg/<cam>`.
- Percepción de objetos con ground truth de pose: como la clave `obj` contiene la pose 4x4 del objeto en cada fotograma, el dataset sirve para entrenar y evaluar estimadores de pose de objeto YCB en minutos, sin coste de anotación manual.
- Segmentación semántica robótica: las etiquetas `lab/<cam>` con cuatro clases permiten entrenar segmentadores por píxel y comparar su rendimiento por vista (cámara de muñeca frente a cámaras externas).
- Modelado de dinámica y predicción a corto plazo: predecir la evolución del estado del brazo y del objeto a partir de los primeros fotogramas y medir el error frente a `E` y `obj` reales.
- Evaluación de robustez a variaciones de trayectoria: comparar modelos entrenados en `maniskill_v1/` (alejamiento vertical) y evaluados en `maniskill_v2/` (alejamiento lateral), o viceversa, para estudiar generalización de políticas.
- Detección de contacto y automatización de métricas de éxito: los atributos `tg` y `tr` permiten entrenar clasificadores de agarre y liberación y construir métricas automáticas de éxito por episodio.
- Estudios de atención multi-vista y fundamentos de mundo: los datos `twin_*` del split de test permiten analizar si un modelo responde al movimiento del objeto o solo al del brazo, un caso de uso habitual en interpretabilidad de modelos de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paquete no incluye resultados de evaluación de modelos, ni baselines, ni cifras de rendimiento del simulador (como velocidad de renderizado o de simulación).

## Requisitos de hardware

- No requiere GPU para su uso como dataset: es almacenamiento de ficheros HDF5 empaquetados en shards tar sin comprimir.
- Capacidad de almacenamiento: el total exacto en gigabytes no está indicado en la información disponible; hay que contar 24 716 episodios (12 352 de `maniskill_v2/` más 12 733 de `maniskill_v1/`), cada uno un fichero HDF5 con 32 fotogramas y cuatro cámaras a 128 x 128 píxeles, además de poses y etiquetas. Conviene manejar el espacio en disco antes de la descarga.
- Extracción: los shards son tar sin comprimir de 1000 ficheros, por lo que el paso de extracción exige espacio adicional equivalente al tamaño de los datos originales más los ficheros extraídos.
- E/S: ventajoso disponer de almacenamiento SSD local para la lectura secuencial de shards y el acceso aleatorio a episodios durante el entrenamiento.
- Para entrenar modelos sobre estos datos, la VRAM dependerá por completo de la red elegida, que no se especifica en la información disponible.
- Hardware auxiliar: el ordenador que sirvió para generar los datos requiere ManiSkill 3 para reproducirlos; la descarga y verificación de integridad solo necesitan CPU y `sha256sum` (Linux/macOS).
- Herramienta de descarga indicada en la model card: `hf download gulucaptain/Camera-Coding-2 --local-dir sim-data`, seguida de `sha256sum -c SHA256SUMS` dentro de `maniskill_v2/` y extracción con `tar xf` para cada `episodes_*.tar` y `tar xzf index.tar.gz`.

## Comparativa con modelos similares

No se dispone en la información recibida de comparaciones con otros conjuntos de datos, benchmarks o modelos de la misma categoría. La tabla siguiente refleja únicamente los hechos disponibles sobre la doble variante del propio paquete.

| Variante | Episodios totales | Train | Test | Trayectoria tras la liberación |
|---|---|---|---|---|
| `maniskill_v2/` | 12 352 | 11 678 | 674 | El gripper se aleja lateralmente |
| `maniskill_v1/` | 12 733 | 12 014 | 719 | El gripper asciende verticalmente |

| Criterio frente a alternativas | Valor |
|---|---|
| Datasets comparables mencionados | No disponible |
| Parametros | No aplica (dataset) |
| Contexto | 32 fotogramas por episodio, cuatro cámaras, 128 x 128 |
| Rendimiento | No disponible (sin benchmarks) |
| Licencia | Apache 2.0 |
| Disponibilidad | Pública en Hugging Face, 0 descargas y 0 likes en el momento de la consulta, creada el 2026-12-30 y actualizada ese mismo día |

## Limitaciones y advertencias

- Dominio estrecho: un único robot (Franka Panda), un objeto YCB por episodio y resolución de 128 x 128 por vista; no se documenta variabilidad de iluminación, texturas, cámara ni fricción más allá de la inherente al simulador.
- Trayectorias generadas mediante scripting, no por teleoperación humana ni por una política aprendida; capturan comportamiento programado y no la variedad de estrategias de un operador humano.
- Entorno exclusivamente simulado: no hay garantía documentada de transferencia al mundo real (sim-to-real gap), y las poses están expresadas en el marco del mundo del simulador con ejes OpenCV en cámara.
- Idiomas no disponibles y campos de idioma ausentes en los metadatos de Hugging Face: los datos son visuales y numéricos, sin anotación lingüística.
- No es un modelo: no debe esperarse generación de texto, razonamiento, tool calling ni ninguna capacidad de inferencia; los tags (`robotics`) y el pipeline (`robotics`) impiden tratarlo como un checkpoint al uso.
- Licencia Apache 2.0: permite uso comercial y derivados con atribución y aviso de cambios; al ser datos derivados de ManiSkill 3, conviene revisar las condiciones del software del simulador y de la librería de objetos YCB antes de redistribuir derivados.
- Advertencia de integridad: la model card indica comprobar `SHA256SUMS` tras la descarga y antes de la extracción; debe hacerse por directorio (`maniskill_v2/`, `maniskill_v1/`).
- Riesgo de subconjunto: en la información disponible no se detallan la distribución de objetos ni las clases YCB cubiertas en el split de entrenamiento frente al de test, por lo que no puede asegurarse la cobertura de una categoría concreta.
- Trazabilidad: el paquete se publicó con 0 descargas y 0 likes y su contenido no referencia un paper ni un repositorio asociado, lo que limita la validación externa de la calidad de las etiquetas.
- Los campos `twin_*` solo existen en el split de test; mezclarlos indebidamente con el entrenamiento invalidaría cualquier evaluación.
- No se documenta el tamaño de disco exacto ni el número de shards, por lo que hay que planificar el almacenamiento tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/gulucaptain/Camera-Coding-2
- ManiSkill 3 (enlazado en la model card): https://github.com/haosulab/ManiSkill
- Paper, blog, demo o repositorio propios del autor: no disponible
