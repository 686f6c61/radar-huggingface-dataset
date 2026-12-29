# hanbin5/lehami-cloth-weights

## Resumen

LeHami cloth weights es un repositorio de pesos de investigación publicado por el usuario hanbin5 en Hugging Face, que reúne los resultados de varios entrenamientos de modelos del mundo (world models) orientados a dinámica de telas ("cloth") y al entorno físico PhyWorld, realizados en noviembre y diciembre de 2026. El repositorio no contiene un modelo generativo de lenguaje al uso, sino los checkpoints finales, ajustes y registros de distintas variantes de predictores latentes: LeHami (dinámica latente con estructura hamiltoniana), LeWM y LPWM, junto con sus decodificadores de vídeo.

El interés del paquete es reproducible: agrupa por carpeta de ejecución (`train_runs/lehami_cloth/`, `train_runs/lehami_lclong/`, `train_runs/lehami_lcfs/` y `train_runs/lehami_lpwm_lp2/`) los ajustes, los logs y los pesos de la última época, y referencia el dataset de evaluaciones `hanbin5/lehami-cloth-eval` y los entrenamientos de PhyWorld en `hanbin5/lehami-phyworld`. Está pensado como archivo de trabajo terminado, sin mantenimiento declarado.

El repositorio ocupa 0,3 GB y no registra descargas ni likes en el momento de la consulta. No incluye información sobre arquitectura concreta de red, número de parámetros, longitud de contexto ni licencia propia del paquete de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictores de dinámica latente para world models: LeHami (estructura hamiltoniana), LeWM y LPWM; decodificadores de vídeo asociados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no es de lenguaje natural) |
| Licencia | no disponible en el repositorio; los proyectos de origen son Apache 2.0 (LeHami) y MIT (LeWM, LPWM, DINO-WM), y los datos PhyWorld son CC BY 4.0 |
| Formato de pesos | no disponible (el repo incluye pesos, ajustes y logs; hay un fichero `SHA256SUMS` con la lista de ficheros) |

## Arquitectura y entrenamiento

El material procede de cuatro líneas de trabajo. LeHami es un predictor de dinámica latente con estructura hamiltoniana, publicado en el repositorio `rominay/LeHami` bajo Apache 2.0. LeWM procede de `lucas-maes/le-wm` (MIT) y LPWM de `taldatech/lpwm` (MIT). Todos ellos se apoyan en la línea de DINO-WM (Zhou et al., `gaoyuezhou/dino_wm`, MIT), que utiliza características latentes extraídas con DINO para modelar la evolución del mundo.

Las ejecuciones documentadas en el repositorio son: en `train_runs/lehami_cloth/`, varias ramas de LeHami sobre tela (`lc_k2_*`, `lc_k5_*`, `lc_k7_*`) y decodificadores de vídeo; en `train_runs/lehami_lclong/`, las ejecuciones LeWM sobre tela denominadas `LeWMlong` y sus decodificadores; en `train_runs/lehami_lcfs/`, las ejecuciones LeWM sobre tela denominadas `lcfs`; y en `train_runs/lehami_lpwm_lp2/`, LPWM sobre PhyWorld, donde se conservan también las épocas 21 y 22 junto a la última porque los resultados las referencian. Cada carpeta contiene los ajustes, los registros y los pesos finales. No se detalla en la información disponible el número de tokens, la composición del dataset, el número de épocas de cada rama ni si hubo fases de refuerzo (RLHF/DPO). Los datos de PhyWorld empleados están en `magicr/phyworld` (CC BY 4.0).

## Capacidades

- Modelado de dinámica del mundo en espacio latente para escenas de tela (cloth) y para el entorno físico PhyWorld.
- Predicción de evolución futura de estados latentes con un sesgo hamiltoniano en el caso de LeHami.
- Decodificación de estados latentes a vídeo mediante los decodificadores incluidos.
- Compatibilidad conceptual con el ecosistema DINO-WM (características latentes extraídas con DINO).
- Reproducción de experimentos: los ajustes, logs y pesos permiten reentrenar o reanudar las ejecuciones.
- Trazabilidad de resultados: el dataset de evaluaciones está separado en `hanbin5/lehami-cloth-eval`.
- Gestión documentada de privacidad en la publicación: rutas personales sustituidas por `~`, direcciones privadas por `<private-address>` y nombres de máquina por `remote-server`.
- No se documentan capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión natural, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en world models de dinámica de tela: usar los checkpoints de `lehami_cloth`, `lehami_lclong` y `lehami_lcfs` para comparar las ramas `lc_k2_*`, `lc_k5_*`, `lc_k7_*` y `LeWMlong` bajo los mismos ajustes y registros, y publicar resultados reproducibles.
- Estudio comparativo de arquitecturas latentes: contrastar LeHami (con estructura hamiltoniana) frente a LeWM y LPWM sobre el mismo dominio de tela y sobre PhyWorld, usando los pesos conservados y los ficheros de configuración.
- Simulación física de escenas con telas en robótica blanda o manipulación: emplear el predictor latente de LeHami para anticipar la evolución de una tela y alimentar un planificador o una política de agarre.
- Evaluación de decodificadores de vídeo: entrenar o validar decodificadores que reconstruyan fotogramas a partir de latentes, comparando las distintas ramas con el dataset `hanbin5/lehami-cloth-eval`.
- Reanudación y ablaciones: partir de las épocas 21 o 22 de LPWM sobre PhyWorld (conservadas junto a la última) para hacer análisis de convergencia o experimentos de ajuste fino.
- Archivo y auditoría de resultados científicos: utilizar `SHA256SUMS` para verificar la integridad de cada fichero antes de reproducir una ejecución documentada.
- Integración con entrenamientos DINO-WM: reutilizar los pesos como inicialización parcial en pipelines basados en `dino_wm` para experimentar con variantes propias del predictor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica que las salidas de las evaluaciones se encuentran en el dataset `hanbin5/lehami-cloth-eval` y que hay ejecuciones adicionales en `hanbin5/lehami-phyworld`, pero no se incluyen métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, porque no se documentan parámetros ni tipo de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (0,3 GB) sugiere que el conjunto de pesos no es grande, pero no consta el tamaño de un único checkpoint ni su arquitectura.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI). Los usos previstos giran en torno al código de los repositorios de origen (LeHami, le-wm, lpwm, dino_wm) y a los scripts de entrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | LeHami cloth weights (este repo) | DINO-WM (`gaoyuezhou/dino_wm`) | LeWM (`lucas-maes/le-wm`) |
|---|---|---|---|
| Tipo | Paquete de pesos de world models latentes | World model latente basado en DINO | World model latente de referencia |
| Parametros | no disponible | no disponible | no disponible |
| Dominio | Tela y PhyWorld | Entornos físicos con DINO | Latentes de mundo |
| Licencia | no disponible en el repo; proyectos origen Apache 2.0 / MIT | MIT | MIT |
| Mantenimiento | Archivo de trabajo terminado, sin mantenimiento | Repositorio de investigación | Repositorio de investigación |
| Evaluación | Dataset separado `hanbin5/lehami-cloth-eval` | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Es un archivo de resultados de investigación y no un modelo listo para producción: el autor declara explícitamente que no se mantiene.
- No se especifica licencia propia del paquete de pesos; cualquier uso comercial debe verificar por separado las licencias de los proyectos de origen (Apache 2.0 para LeHami; MIT para LeWM, LPWM y DINO-WM) y la licencia CC BY 4.0 de los datos PhyWorld.
- Los idiomas y la capacidad multilingüe no aplican: no es un modelo de lenguaje.
- No hay fichas de parámetros, cuantizaciones ni requisitos de hardware documentados; cualquier estimación de VRAM sería especulativa.
- Los resultados dependen de las versiones del código de origen y de los ajustes guardados por carpeta; no hay garantía de compatibilidad con versiones futuras de los repositorios citados.
- El contenido anterior se basa en la model card del autor y en los metadatos de Hugging Face; no se ha verificado el contenido interno de los checkpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanbin5/lehami-cloth-weights
- Dataset de evaluaciones: https://huggingface.co/datasets/hanbin5/lehami-cloth-eval (referenciado como `hanbin5/lehami-cloth-eval`)
- Ejecuciones de LeHami en PhyWorld: https://huggingface.co/hanbin5/lehami-phyworld (referenciado como `hanbin5/lehami-phyworld`)
- Dataset PhyWorld: https://huggingface.co/datasets/magicr/phyworld
- Código LeHami: https://github.com/rominay/LeHami
- Código LeWM: https://github.com/lucas-maes/le-wm
- Código LPWM: https://github.com/taldatech/lpwm
- Código DINO-WM: https://github.com/gaoyuezhou/dino_wm
