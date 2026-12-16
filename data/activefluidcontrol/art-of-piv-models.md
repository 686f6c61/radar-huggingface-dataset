# activefluidcontrol/art-of-piv-models

## Resumen

ART of PIV models es un repositorio de checkpoints publicado por el usuario activefluidcontrol que contiene los pesos entrenados del artículo "ART of PIV", un sistema de enrutamiento (router) de estimadores de flujo óptico para Velocimetría por Imágenes de Partículas (PIV). No es un modelo de lenguaje: se trata de un conjunto de modelos de visión por computador especializados en estimar campos de velocidad a partir de pares de imágenes de flujo, empaquetados para su uso con la librería flowgym.

El repositorio incluye dos familias principales de artefactos: especialistas RAFT32 ajustados por clase de flujo (uniforme, cilindro, escalón, SQG, JHTDB y turbulencia DNS) en formato Orbax, y routers entrenados que seleccionan, para cada par de imágenes, el estimador más adecuado de una biblioteca de configuraciones DIS y OpenPIV. También incluye routers para datos reales de canal de agua y para ecuaciones en derivadas parciales (PDE quieting).

El interés actual del repositorio es de reproducibilidad: los checkpoints permiten replicar los resultados del artículo sin reentrenar desde semillas, y están versionados por commit para fijarlos en configuraciones de flowgym. El repositorio ocupa 1,0 GB, no tiene descargas ni likes registrados y su licencia es "other", sin detalle de términos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de estimación de flujo óptico (RAFT32) y routers de selección de estimadores; framework JAX/Flax con checkpoints Orbax |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | other |
| Formato de pesos | Orbax (checkpoints de JAX/Flax), msgpack en los routers de PDE quieting, YAML para configuración de estimadores y bibliotecas |

## Arquitectura y entrenamiento

Los especialistas de la carpeta `raft32/` son modelos RAFT32-PIV ajustados por clase de flujo a partir del checkpoint preentrenado de Lagemann et al. (Nature Machine Intelligence, 2021). El checkpoint preentrenado no se redistribuye en este repositorio: debe obtenerse de los autores (cápsula Code Ocean 7226151) y convertirse con el script `scripts/convert_raft_checkpoint.py` de flowgym. Cada carpeta es idéntica byte a byte al artefacto de Weights & Biases del que se movió.

Los routers de `routers/<row>/seed<k>/` contienen el mejor checkpoint en validación de cada una de tres semillas de entrenamiento, junto con el `estimator.yaml` resuelto que nombra la biblioteca de candidatos. Los routers eligen entre configuraciones DIS y OpenPIV con distintos parámetros de ventana y niveles. El repositorio incluye además routers de apéndice para experimentos de tamaño de biblioteca (N de 2 a 20 miembros), métodos de entrenamiento (clasificación, regresión, bandit), epsilon de exploración bandit, objetivos de regresión y routers estándar frente a grandes.

En datos reales de canal de agua, el router de `water_channel/router/` se entrenó con etiquetas de experto y aumento fotométrico, eligiendo entre dos configuraciones DIS (parche 19, paso 11, un nivel; y parche 13, paso 9, niveles 1 a 3). El router de región de `water_channel/region_router/` elige entre tres recortes de 256 x 256 con la misma configuración DIS. La ablación de aumento fotométrico entrena cinco semillas con y sin aumento, con resultados de acuerdo con etiquetas de experto (no de precisión de velocidad): con aumento, precisión de test 1, 1, 1, 0,5, 1; sin aumento, 1, 1, 1, 0,5, 0,5. Los routers de PDE quieting se entrenaron en dos conjuntos separados que no deben mezclarse: `original/` (tres routers, pasos 4750, 5000 y 2750, con SHA256 verificados contra `paper_provenance.json`) y `flowgames_reproduction/` (reproducción posterior de 2026-10-23, pasos 3750, 4750 y 3500).

## Capacidades

- Estimación de flujo óptico en PIV: los especialistas RAFT32 predicen campos de desplazamiento a partir de pares de imágenes de partículas.
- Enrutamiento adaptativo de estimadores: los routers seleccionan por par de imágenes el estimador DIS u OpenPIV más adecuado de una biblioteca configurable.
- Clasificación, regresión y aprendizaje por refuerzo (bandit) como métodos de entrenamiento de routers, con bibliotecas de 2 a 20 miembros.
- Routers para datos reales de canal de agua: selección entre ajustes DIS o entre regiones de la imagen.
- Routers para PDE quieting: selección de estimadores en problemas de ecuaciones en derivadas parciales.
- Reproducibilidad: los checkpoints corresponden exactamente a los números publicados en el artículo y en los apéndices.
- No dispone de generación de texto, razonamiento lingüístico, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Reproducción de resultados de investigación: cargar los checkpoints fijando un commit (`hf://activefluidcontrol/art-of-piv-models@<commit>/raft32/cylinder`) en la configuración de flowgym para replicar las cifras de AEPE del artículo sin reentrenar.
- Evaluación de estimadores PIV en laboratorio: usar los especialistas RAFT32 por clase de flujo (uniforme, cilindro, escalón, SQG, JHTDB, turbulencia DNS) para comparar su AEPE frente a estimadores clásicos en cada régimen.
- Enrutamiento automático en experimentos de mecánica de fluidos: el router `raft32` selecciona el estimador adecuado por par de imágenes y alcanza un AEPE de test de 0,0096 px (media de tres semillas), frente a 0,1268 px de `dis_20hz` o 0,1979 px de `openpiv_1khz`.
- Procesamiento de grabaciones reales de canal de agua: el router de `water_channel/router/` elige entre dos ajustes DIS con un 90,14% de acuerdo con las etiquetas prescritas por expertos en 3.245 de 3.600 pares de test.
- Segmentación por regiones en imágenes reales: el router de región selecciona entre tres recortes de 256 x 256 con un 10,43% de errores en el test independiente (563 de 5.400 pares), útil cuando distintas zonas del campo de visión requieren ajustes distintos.
- Estudio de métodos de entrenamiento de routers: los routers de apéndice permiten comparar clasificación, regresión y bandit, distintos tamaños de biblioteca y distintos objetivos de regresión sobre el mismo conjunto de datos.
- Investigación en PDE quieting: los routers de `quieting_pde/` permiten reproducir los experimentos de selección de estimadores en problemas de ecuaciones en derivadas parciales, con procedencia verificada por SHA256.

## Benchmarks y rendimiento

AEPE (px) en el conjunto de test PIV de clase 1 retenido, media sobre tres semillas, para los routers de la Tabla 1:

| Fila | AEPE (px) |
|---|---|
| `raft32` | 0,0096 |
| `dis_20hz` | 0,1268 |
| `dis_1khz` | 0,1385 |
| `openpiv_1khz` | 0,1979 |
| `openpiv_4khz` | 0,1974 |

Routers de datos reales de canal de agua (acuerdo con etiquetas de experto, no precisión de velocidad):

| Router | Métrica | Resultado |
|---|---|---|
| `water_channel/router/` | Acuerdo con etiqueta prescrita en test (3.600 pares) | 3.245 pares (90,14%): 80,28% para A, 100% para B |
| `water_channel/region_router/` | Error de validación (5.400 pares) | 144 pares (2,67%) en paso 2500 |
| `water_channel/region_router/` | Error en test independiente (5.400 pares) | 563 pares (10,43%) |
| Ablación con aumento fotométrico | Precisión de test (semillas 0 a 4) | 1, 1, 1, 0,5, 1 |
| Ablación sin aumento fotométrico | Precisión de test (semillas 0 a 4) | 1, 1, 1, 0,5, 0,5 |

No se han publicado en la información disponible resultados de benchmarks de los routers de apéndice ni de los routers de PDE quieting; el autor indica que el AEPE de cada ejecución está en el `results.json` junto al experimento correspondiente en flowgym.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB en disco, pero no se detalla el tamaño de cada checkpoint ni el consumo en memoria.
- GPU recomendadas: no disponible. Al estar implementado en JAX/Flax, puede ejecutarse en GPU NVIDIA con soporte CUDA o en TPU; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante flowgym fijando un commit del repositorio en la configuración del modelo; los routers de PDE quieting se restauran con la plantilla de modelo de `train.py` (Flax msgpack) o como checkpoints FlowGym/Orbax. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ART of PIV (este repositorio) | Routers y especialistas RAFT32 para PIV | no disponible | no aplica | AEPE 0,0096 px (router `raft32`) | other | Hugging Face, 1,0 GB |
| RAFT32-PIV (Lagemann et al., 2021) | Estimador de flujo óptico para PIV | no disponible | no aplica | no disponible en esta ficha | no disponible | Cápsula Code Ocean 7226151, no redistribuido aquí |
| DIS y OpenPIV | Estimadores clásicos de flujo óptico | no aplica (no neuronales) | no aplica | AEPE 0,1268-0,1979 px como miembros de biblioteca | no disponible | Librerías de código abierto |

La comparación con modelos de lenguaje no procede: este repositorio no contiene ningún modelo generativo de texto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; cualquier uso fuera de estimación de flujo óptico o enrutamiento de estimadores PIV no está soportado.
- La licencia es "other" sin términos detallados en la información disponible; debe consultarse el repositorio antes de cualquier uso comercial.
- El checkpoint preentrenado RAFT32-PIV de Lagemann et al. no se redistribuye; sin él, los especialistas de `raft32/` no pueden cargarse directamente.
- Los routers de canal de agua miden acuerdo con etiquetas de experto, no precisión de velocidad; el autor lo advierte explícitamente.
- El preprocesamiento de `estimator.yaml` debe aplicarse a los fotogramas; las rutas son relativas a la carpeta del router.
- Los dos conjuntos de routers de PDE quieting (`original/` y `flowgames_reproduction/`) no deben mezclarse: sus pesos y resultados son independientes.
- En la ablación de aumento fotométrico, las semillas 3 (ambas variantes) y 4 (sin aumento) nunca superaron el nivel de azar, con paso seleccionado 0 y precisión de test 0,5.
- No hay información sobre sesgos, alucinación, idiomas ni límites de contexto porque el modelo no tiene esas dimensiones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/activefluidcontrol/art-of-piv-models
- Librería flowgym: https://github.com/antonioterpin/flowgym
- Dataset de canal de agua: https://huggingface.co/datasets/activefluidcontrol/art-of-piv-water-channel (referenciado como `activefluidcontrol/art-of-piv-water-channel`)
- Checkpoint preentrenado RAFT32-PIV (Lagemann et al., 2021): cápsula Code Ocean 7226151
- Artículo de referencia: Lagemann et al., Nature Machine Intelligence 3, 2021
