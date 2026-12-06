# fj-blanco/cladeformer

## Resumen

CladeFormer 2026.12 es un modelo especializado en la predicción del haplogrupo del cromosoma Y (Y-DNA) a partir de marcadores Y-STR. Lo desarrolla fj-blanco y se publica bajo licencia MIT. A diferencia de clasificadores planos como NevGen, que reparten la predicción entre un catálogo fijo de haplogrupos, CladeFormer modela explícitamente el árbol genealógico de FamilyTreeDNA (versión del 20 de noviembre de 2026), con 96.930 clados y 155.271 nodos en total, incluyendo un nodo de paragrupo por cada clado con subclados.

El modelo acepta paneles de FamilyTreeDNA desde Y-12 hasta Y-111, los paneles forenses Yfiler y PowerPlex Y23, y cualquier conjunto parcial de marcadores. La entrada se trata como un conjunto no ordenado de tokens, uno por copia de alelo, de modo que el mismo modelo sirve para un kit de 12 marcadores o de 111 sin cambios. La salida es una distribución jerárquica sobre el árbol: la probabilidad de cada clado se obtiene como producto de las probabilidades condicionales a lo largo de su camino desde la raíz.

Con 43,5 M de parámetros, es un modelo pequeño y desplegable en CPU. Su relevancia actual reside en la calibración por panel mediante control de riesgo conformal, que limita a un 5 % la tasa de llamadas que nombran una rama incorrecta, y en el hecho de que la predicción se detiene en el nivel más profundo que los marcadores disponibles permiten sostener con esa garantía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sin codificaciones posicionales (6 capas, anchura 256, 8 cabezas) + capa de salida jerárquica sobre el árbol de haplogrupos |
| Parametros totales | 43.496.424 (3,5 M encoder, 39,9 M capa de salida, 0,09 M cabeza de preentrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada es un conjunto de marcadores, no una secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo genómico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El encoder es un transformer sin codificaciones posicionales que procesa un haplotype como un conjunto no ordenado de tokens. Cada token combina un embedding aprendido del marcador, un embedding del valor alélico (características sinusoidales seguidas de un MLP pequeño, lo que permite representar microvariantes como 18.2) y un embedding de estado (alelo observado o nulo). Los marcadores multicopia como DYS385 o DYS464 generan un token por copia, y los marcadores no testados simplemente no aparecen. Un token [CLS] resume el haplotipo en un único vector.

La capa de salida recorre el árbol de FamilyTreeDNA con 155.271 nodos. Cada nodo tiene un vector aprendido y un sesgo; en cada bifurcación, la probabilidad de cada hijo dado el padre es un softmax sobre los hijos, con puntuaciones dadas por el producto escalar entre el vector del haplotipo y el vector del hijo, más el sesgo. La probabilidad de un clado es el producto de estas probabilidades condicionales a lo largo de su camino desde la raíz, e iguala la probabilidad del clado con todos sus subclados. El entrenamiento usa cada kit a la profundidad a la que su haplogrupo es conocido: un kit conocido solo hasta R-M269 entrena las bifurcaciones hasta R-M269 y no más allá.

Los datos de entrenamiento comprenden unos 400.000 haplotipos Y-STR, más de 200.000 con haplogrupo confirmado por SNP, recogidos hasta diciembre de 2026: páginas públicas de proyectos de FamilyTreeDNA, tablas de haplotipos del proyecto Semargl, el catálogo de ramas de jewishdna.net y más de treinta estudios poblacionales publicados. El umbral de profundidad se fija por panel mediante control de riesgo conformal, con el objetivo de que como máximo el 5 % de las llamadas nombre una rama incorrecta; los umbrales de esta versión se ajustaron sobre unos 11.000 kits confirmados por SNP mediante un modelo gemelo entrenado sin ellos. No se menciona RLHF ni DPO, por tratarse de un modelo genómico supervisado.

## Capacidades

- Predicción del haplogrupo Y-DNA a partir de marcadores Y-STR, devolviendo el clado más profundo cuya probabilidad alcanza un umbral calibrado.
- Aceptación de paneles FamilyTreeDNA Y-12 a Y-111, paneles forenses Yfiler y PowerPlex Y23, y conjuntos parciales arbitrarios de marcadores.
- Salida jerárquica completa: la llamada (`haplogroup`, `probability`, panel detectado y `threshold`), el `path` desde la raíz con la probabilidad de cada clado y los `children` más probables por debajo de la llamada.
- Manejo de marcadores multicopia (DYS385, DYS464) con un token por copia y de alelos nulos (valor 0).
- Normalización de nombres de marcadores en sus variantes habituales (`Y-GATA-H4`, `GATA H4`, `DYS394` por DYS19) y unión de copias reportadas en columnas separadas (`DYS385a`, `DYS385b`).
- Emisión de dos alertas: haplotipo alejado de todos los vectores de nodo (más allá del percentil 99 de los kits de calibración) y llamada en la que al menos la mitad de la probabilidad recae en el nodo de paragrupo (rama sin kits de entrenamiento).
- Procesamiento por lotes de tablas de kits (una fila por kit, una columna por marcador) mediante `predict_table` y la interfaz de línea de comandos.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo de dominio específico para genética genealógica.

## Casos de uso

- Predicción de haplogrupo en kits de genealogía genética: un usuario con un panel Y-37 de FamilyTreeDNA obtiene el clado más profundo que sus marcadores sostienen con una tasa de error calibrada al 5 %, junto con la ruta completa desde la raíz y las probabilidades intermedias.
- Triaje de kits forenses: con perfiles Yfiler o PowerPlex Y23, el modelo devuelve una llamada más gruesa (paneles cortos producen llamadas menos profundas en lugar de llamadas profundas con alta tasa de error), útil para orientar comparaciones antes de disponer de tipado SNP.
- Enriquecimiento de bases de datos de proyectos: `predict_table` permite procesar un CSV con miles de kits y añadir una columna de haplogrupo predicho, el panel detectado y las alertas, para detectar registros anómalos o mal etiquetados.
- Control de calidad de datos: la alerta de haplotipo alejado de todos los nodos señala posibles errores de transcripción de alelos, y la alerta de paragrupo indica ramas del árbol sin cobertura de entrenamiento, lo que ayuda a decidir qué kits requieren tipado SNP adicional.
- Investigación poblacional: clasificar haplotipos Y-STR de estudios publicados en clados del árbol de FamilyTreeDNA para analizar estructura poblacional sin necesidad de genotipado SNP, con la ventaja de que el modelo acepta conjuntos parciales de marcadores.
- Integración en pipelines bioinformáticos: el paquete Python `cladeformer` y la CLI permiten incorporar la predicción como un paso más de un flujo de procesamiento, con versiones fijables mediante `revision="2026.12"` para reproducibilidad.
- Herramienta educativa o de divulgación: la salida con el camino completo y la probabilidad de cada clado facilita explicar cómo se afina una asignación de haplogrupo a medida que se añaden marcadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la tasa de error de la calibración: en la situación inmediatamente anterior (umbrales de un modelo entrenado con menos datos aplicados a uno entrenado con más), el error se mantuvo entre el 4,0 % y el 4,7 % por panel.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 43,5 M de parámetros en safetensors, los pesos ocupan del orden de 0,17 GB en fp32 y unos 0,09 GB en fp16.
- GPU recomendadas: no disponibles; por tamaño, el modelo cabe holgadamente en cualquier GPU consumer moderna, e incluso es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: paquete Python `cladeformer` (`Predictor.from_pretrained`) y CLI `cladeformer predict`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Cobertura de clados | Contexto de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CladeFormer 2026.12 | Transformer de conjuntos + salida jerárquica sobre el árbol | 96.930 clados, 155.271 nodos | Paneles Y-12 a Y-111, Yfiler, PowerPlex Y23 y conjuntos parciales | MIT | Hugging Face y GitHub |
| NevGen | Clasificador sobre catálogo fijo de haplogrupos | Catálogo fijo (no se detalla) | Paneles Y-STR | no disponible | Servicio web |
| Clasificadores planos genéricos | Clasificación plana sobre clases predefinidas | Limitada a las clases del catálogo | Paneles Y-STR | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La predicción es una inferencia estadística a partir de Y-STR, no una confirmación; la validación definitiva de un haplogrupo requiere tipado SNP.
- La calibración garantiza como máximo un 5 % de llamadas que nombran una rama incorrecta por panel, pero ese umbral se ajustó con umbrales prestados de un modelo gemelo; el autor señala que un modelo entrenado con más datos es más preciso, por lo que los umbrales prestados tienden a ser conservadores.
- Los paneles cortos producen llamadas más gruesas; no debe interpretarse una llamada poco profunda como un fallo del modelo.
- La alerta de paragrupo indica ramas del árbol sin kits de entrenamiento, lo que puede reflejar cobertura insuficiente de datos en esa región del árbol.
- La alerta de haplotipo alejado de todos los nodos puede deberse tanto a errores de datos como a haplotipos genuinamente atípicos.
- Dependencia de las convenciones de FamilyTreeDNA para los alelos (DYS389II incluye DYS389I, `0` es alelo nulo); datos con otras convenciones pueden requerir normalización previa.
- El árbol de referencia está fijado a la versión del 20 de noviembre de 2026; clados añadidos con posterioridad no serán predichos.
- La licencia MIT permite uso comercial, pero no se documentan sesgos de representación de la muestra de entrenamiento (compuesta por proyectos públicos, Semargl, jewishdna.net y estudios poblacionales), lo que puede afectar a la precisión en poblaciones poco representadas.
- No hay información publicada sobre cuantización ni sobre latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fj-blanco/cladeformer
- Código y pipeline de entrenamiento: https://github.com/fj-blanco/cladeformer
- FamilyTreeDNA (árbol de referencia): https://www.familytreedna.com
- Proyecto Semargl (datos históricos): https://semargl.me
- Catálogo de ramas jewishdna.net: https://jewishdna.net
