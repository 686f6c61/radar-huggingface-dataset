# dwmoreau/mlindex-models

## Resumen

MLINDEX models es una colección de artefactos de aprendizaje automático que constituyen el motor de inferencia de MLINDEX, un programa de indexación de difracción de polvo desarrollado por dwmoreau. Dado un listado de picos de difracción observados, el sistema devuelve celdas unidad candidatas: la mayoría de los modelos inicializan las celdas candidatas para cada red de Bravais, que después se refinan mediante optimización por mínimos cuadrados, y un ranker aprendido ordena los candidatos refinados de las catorce redes según la probabilidad calibrada de que cada uno sea correcto.

No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un conjunto heterogéneo de componentes predictivos especializados en cristalografía: bosques aleatorios para la predicción de volúmenes, librerías de plantillas de índices de Miller con sus calibradores, redes ABNN cuantizadas en formato ONNX (una red basada en atención que predice celdas unidad a partir de la lista de picos) y un clasificador de gradient boosting para el ranking final. El repositorio ocupa 472 MB repartidos en 741 ficheros y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que sustituye parcialmente los métodos tradicionales de indexación (basados en figuras de mérito como M_sym) por un enfoque híbrido que combina predicción neuronal, optimización determinista y calibración probabilística, con revisiones versionadas que fijan los pesos exactos contra los que se probó cada release del programa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo: bosques aleatorios, redes ABNN basadas en atención (ONNX cuantizado), gradient-boosted classifier (TreeEnsemble ONNX) y calibradores isotónicos |
| Parametros totales | no disponible (no se publica recuento de parámetros; el repo pesa 472 MB en 741 ficheros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada: lista de picos de difracción, no secuencias de texto) |
| Tipos de cuantizacion | Redes ABNN cuantizadas en ONNX (esquema de cuantización no especificado) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), `.npz` (calibradores), `.npy` (referencias hkl_ref_*), `.csv` (tabla de frecuencias de grupos de extinción), JSON de especificación |

## Arquitectura y entrenamiento

El sistema se organiza en un directorio por sistema cristalino, cada uno con los componentes entrenados para sus redes de Bravais y grupos de split: `cubic_1/` (cF, cI, cP), `hexagonal_1/` (hP), `rhombohedral_1/` (hR), `tetragonal_1/` (tI, tP), `orthorhombic_1/` (oC, oF, oI, oP), `monoclinic_1/` (mC, mP), `triclinic_1/` (aP) y `ranker_1/` para las catorce redes. Dentro de cada uno, `random_forest/` y `random/` contienen predictores de volumen basados en bosques aleatorios; `template/` aloja las librerías de plantillas de índices de Miller y sus calibradores; `abnn/` las redes ABNN cuantizadas en ONNX que predicen celdas unidad desde la lista de picos; y `data/` los conjuntos de referencia `hkl_ref_*.npy` junto con los parámetros de entrenamiento.

El componente más reciente, introducido en la revisión v3, es el ranker aprendido: un clasificador de gradient boosting sobre dieciséis entradas por candidato (figuras de mérito, fracción de ausencias sistemáticas, frecuencia del grupo de extinción del candidato entre estructuras conocidas de su red, la red cristalina y tres distancias al mejor candidato del patrón), empaquetado como un único nodo TreeEnsemble ONNX. Se acompaña de calibradores isotónicos por red (`calibrators.npz`), una tabla de frecuencias de grupos de extinción (`group_frequency.csv`) y un `specification.json` que nombra las entradas en orden y el ajuste del que provienen. Sin este ranker, MLINDEX ordena por la figura de mérito M_sym y lo indica en su salida. La revisión v2 eliminó 43 redes de asignación de índices de Miller por pico (104,7 MB), sustituidas por una posterior cerrada, y renombró `integral_filter/` a `abnn/`. No se detallan en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de refuerzo o preferencias.

## Capacidades

- Indexación de patrones de difracción de polvo: dada una lista de picos observados, genera celdas unidad candidatas para las catorce redes de Bravais.
- Predicción de volúmenes de celda mediante bosques aleatorios por red cristalina.
- Predicción de celdas unidad directamente desde la lista de picos mediante redes ABNN con atención.
- Refinamiento de candidatos por mínimos cuadrados tras la inicialización neuronal.
- Ranking probabilístico calibrado de candidatos entre todas las redes mediante gradient boosting e calibración isotónica.
- Detección y explotación de ausencias sistemáticas y grupos de extinción para puntuar candidatos.
- Funcionamiento degradado controlado: si falta el ranker, el sistema recurre a la figura de mérito M_sym y lo declara en la salida.
- No soporta tool calling, agentes, razonamiento multi-paso genérico ni capacidades multilingües: su ámbito es exclusivamente cristalográfico.

## Casos de uso

- Indexación automática en laboratorios de difracción: el sistema recibe los picos de un difractograma de polvo y devuelve celdas candidatas ordenadas por probabilidad calibrada, lo que reduce la intervención manual en la determinación de la red de Bravais.
- Análisis de fases en ciencia de materiales: con patrones de muestras desconocidas, el ranker permite priorizar las hipótesis de celda más plausibles antes de la identificación de fase.
- Integración en pipelines de caracterización de baterías y aleaciones: al ejecutarse como modelos ONNX y bosques aleatorios ligeros, puede incorporarse a flujos automatizados de análisis de muestras sin depender de GPU.
- Docencia e investigación en cristalografía: las plantillas de índices de Miller y los calibradores permiten estudiar cómo se comportan las figuras de mérito frente al ranking aprendido en casos sintéticos.
- Validación cruzada de resultados experimentales: comparar el orden del ranker aprendido con el de M_sym sobre el mismo patrón sirve para detectar candidatos ambiguos o datos de baja calidad.
- Desarrollo de software científico: al estar bajo licencia MIT y publicarse con revisiones fijadas por versión de mlindex, es adecuado para embeberlo en herramientas propias de indexación sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los componentes son bosques aleatorios, un TreeEnsemble y redes ABNN cuantizadas en ONNX, por lo que la inferencia es ligera y probablemente ejecutable en CPU.
- GPU recomendadas: no se especifican; no se requiere GPU de forma explícita en la información disponible.
- GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (472 MB) y la naturaleza de los modelos, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime para los componentes `abnn/` y `ranker_1/model.onnx`; el paquete `mlindex` (pip) con `mlindex.download_models` para la descarga automatizada; `snapshot_download` de huggingface_hub para obtener el repositorio directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de indexación de difracción de polvo basados en aprendizaje automático.

## Limitaciones y advertencias

- Ámbito restringido: no es un modelo de propósito general; solo resuelve indexación de patrones de difracción de polvo.
- Dependencia de versión: cada release de mlindex fija una revisión concreta del repositorio, y las revisiones no son intercambiables (v2 requiere un mlindex que busque `abnn/`; v3 añade el ranker sin cambiar nada más).
- Sin ranker, la calidad del ordenamiento depende únicamente de la figura de mérito M_sym, con el riesgo de priorizar candidatos incorrectos.
- La calibración isotónica y la tabla de frecuencias de grupos de extinción están ajustadas a las estructuras conocidas incluidas en el entrenamiento; su validez fuera de esa distribución no está documentada.
- No se publican datos sobre sesgos, tasas de alucinación (candidatos plausibles pero incorrectos) ni límites de aplicabilidad por tipo de muestra.
- Licencia MIT: permite uso comercial y modificación, pero no se detallan obligaciones de atribución más allá de las habituales de la licencia.
- No se especifican requisitos de calidad mínima de los datos de entrada (resolución, número de picos, ruido) para garantizar resultados fiables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dwmoreau/mlindex-models
- Repositorio del programa MLINDEX: https://github.com/dwmoreau/MLI
