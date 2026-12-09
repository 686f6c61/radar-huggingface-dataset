# fj-blanco/cladeformer

## Resumen

CladeFormer 2026.12 es un modelo especializado en la predicción del haplogrupo de ADN-Y a partir de marcadores Y-STR. Lo desarrolla fj-blanco y se distribuye con licencia MIT. No es un modelo de lenguaje: es un predictor genómico que resuelve un problema concreto de genealogía genética, asignar un kit de STR a un nodo del haplotree de FamilyTreeDNA (versión del 20 de noviembre de 2026). Su relevancia radica en que sustituye los clasificadores planos al uso (como NevGen, que eligen entre un catálogo fijo de haplogrupos) por una predicción jerárquica sobre los 96.930 clados del árbol, con 155.271 nodos en total, incluyendo nodos paragrupo.

La arquitectura combina un codificador tipo transformer sin codificaciones posicionales que trata el haplotipo como un conjunto desordenado de marcadores, y una capa de salida jerárquica sobre el árbol filogenético. Tiene 43,5 millones de parámetros en total: 3,5 M en el codificador, 39,9 M en la capa de salida y 0,09 M en una cabeza auxiliar usada solo en preentrenamiento. Acepta paneles de FamilyTreeDNA desde Y-12 hasta Y-111, paneles forenses Yfiler y PowerPlex Y23, y cualquier subconjunto parcial de marcadores.

El modelo calibra la profundidad de la llamada mediante control de riesgo conformal por panel, de modo que como máximo el 5 % de las predicciones nombran una rama incorrecta. Es relevante ahora porque ofrece una alternativa calibrada y de código abierto a los predictores cerrados de haplogrupos, con pipeline de entrenamiento reproducible y despliegue web y CLI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer sin codificaciones posicionales (codificador de conjuntos) + capa de salida jerárquica sobre haplotree |
| Parámetros totales | 43.496.424 (3,5 M codificador, 39,9 M salida, 0,09 M cabeza de preentrenamiento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada como conjunto de marcadores, no secuencia); paneles de 12 a 111 marcadores |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo genómico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El codificador es un transformer de 6 capas, anchura 256, 8 cabezas de atención y 3,5 M de parámetros, sin codificaciones posicionales. Cada alelo se representa como un token que combina un embedding aprendido del marcador, un embedding del valor alélico (características sinusoidales seguidas de un MLP pequeño, para representar microvariantes como 18.2) y un embedding de estado (observado o alelo nulo). Los marcadores multicopia como DYS385 o DYS464 generan un token por copia, y los marcadores no testados simplemente están ausentes. Un token [CLS] resume el haplotipo en un vector.

La capa de salida recorre el haplotree de FamilyTreeDNA: 96.930 clados más un nodo paragrupo por cada clado con subclados, hasta 155.271 nodos. Cada nodo tiene un vector y un sesgo aprendidos; en cada bifurcación la probabilidad de cada hijo dado su padre es un softmax sobre los hijos, con puntuaciones dadas por el producto escalar entre el vector del haplotipo y el vector del hijo más su sesgo. La probabilidad de un clado es el producto de las probabilidades condicionales a lo largo de su camino desde la raíz. Esto permite entrenar cada kit a la profundidad a la que se conoce su haplogrupo y predecir en cualquier nivel del árbol.

El entrenamiento usa unos 400.000 haplotipos Y-STR, más de 200.000 con haplogrupo confirmado por SNP, recogidos hasta diciembre de 2026, procedentes de páginas públicas de proyectos de FamilyTreeDNA, tablas del proyecto Semargl y otras fuentes. Los umbrales de calibración se ajustaron con control de riesgo conformal sobre unos 11.000 kits confirmados por SNP. No se menciona RLHF ni DPO, por tratarse de un modelo genómico.

## Capacidades

- Predicción del haplogrupo Y-DNA a partir de marcadores Y-STR, al nivel más profundo que los marcadores permiten.
- Acepta paneles Y-12 a Y-111 de FamilyTreeDNA, paneles forenses Yfiler y PowerPlex Y23, y conjuntos parciales arbitrarios de marcadores.
- Independencia del orden de los marcadores y del número de marcadores presentes.
- Devuelve la probabilidad de cada clado a lo largo del camino desde la raíz, además de los hijos más probables por debajo de la llamada.
- Calibración por panel mediante control de riesgo conformal: como máximo el 5 % de llamadas nombran una rama incorrecta.
- Alertas integradas: haplotipo alejado de todos los vectores de nodo (por encima del percentil 99 de los kits de calibración) y llamada con al menos la mitad de la probabilidad en el nodo paragrupo.
- Normalización de nombres de marcadores (variantes como Y-GATA-H4 o GATA H4, DYS394 para DYS19) y unión de copias en columnas separadas (DYS385a, DYS385b).
- Procesamiento por lotes de ficheros CSV con una fila por kit y una columna por marcador.
- No soporta tool calling, agentes ni capacidades multilingües, por su naturaleza de modelo genómico.

## Casos de uso

- Genealogía genética de aficionados: un usuario con un kit Y-12 puede obtener una llamada de clado más gruesa pero calibrada, y refinarla a medida que amplía el panel a Y-37, Y-67 o Y-111, ya que el modelo ajusta la profundidad al número de marcadores.
- Predicción previa a la secuenciación SNP: dado un perfil STR, el modelo orienta qué rama del haplotree conviene confirmar con un test SNP o Big Y, reduciendo el coste de exploración.
- Análisis forense: con paneles Yfiler o PowerPlex Y23, el modelo puede asignar un perfil a un clado del árbol con una tasa de error acotada por panel, útil como apoyo en la interpretación de mezclas.
- Investigación en genética de poblaciones: la salida jerárquica con probabilidades por clado permite estudiar la distribución de linajes en cohortes sin necesidad de SNP, usando los STR ya disponibles en biobancos.
- Validación y control de calidad de bases de datos: las alertas de haplotipo atípico y de concentración en paragrupo permiten detectar kits mal tipados, marcadores mal etiquetados o ramas sin datos de entrenamiento.
- Integración en pipelines bioinformáticos: el paquete Python (`Predictor.from_pretrained`) y la CLI (`cladeformer predict`) permiten procesar tablas de kits por lotes y exportar predicciones a CSV para su cruce con otras herramientas.
- Servicio web interactivo: la demo en navegador permite a usuarios no técnicos introducir sus marcadores y obtener la llamada, el camino de probabilidades y las alertas sin instalar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la tasa de error de calibración: en la situación equivalente previa (umbrales de un modelo entrenado con menos datos aplicados a uno entrenado con más), el error se mantuvo entre el 4,0 % y el 4,7 % por panel, con un objetivo de como máximo el 5 %.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; con 43,5 M de parámetros, los pesos en fp32 ocupan unos 174 MB y en fp16 unos 87 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en GPU consumer: sí, en cualquier modelo con soporte CUDA o incluso en CPU.
- Opciones de despliegue: paquete Python del repositorio de GitHub, CLI `cladeformer`, exportación ONNX (tag del repo) y demo web estática en GitHub Pages.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en lote, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Enfoque | Cobertura del árbol | Calibración | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CladeFormer 2026.12 | Transformer jerárquico | Predicción sobre 155.271 nodos del haplotree FTDNA | Completa (96.930 clados + paragrupos) | Control de riesgo conformal por panel (≤5 % error) | MIT | Hugging Face, GitHub, demo web |
| NevGen | Predictor STR | Clasificador plano sobre catálogo fijo de haplogrupos | Catálogo fijo, no árbol completo | No documentada en la información disponible | Cerrada | Web |
| Predictores de haplogrupo basados en SNP | Reglas / filogenia | Asignación por SNPs confirmados | Depende de la versión del árbol | No aplica | Variable | Herramientas diversas |

No se dispone de datos de benchmarks comparativos publicados entre CladeFormer y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo predice sobre el haplotree de FamilyTreeDNA en su versión del 20 de noviembre de 2026; cualquier actualización posterior del árbol deja clados fuera de cobertura.
- La precisión depende del panel: con Y-12 las llamadas son gruesas por diseño; no debe interpretarse una llamada profunda con pocos marcadores como fiable.
- La calibración se ajustó sobre unos 11.000 kits confirmados por SNP y los umbrales de esta versión se tomaron de un modelo gemelo entrenado sin ellos, lo que puede hacerlos conservadores; el error real de esta release no se reporta explícitamente.
- Riesgo de sesgo por composición del dataset: los datos provienen mayoritariamente de proyectos públicos de FamilyTreeDNA y de Semargl, lo que puede sobrerrepresentar ciertos linajes y regiones y subrepresentar otros.
- Las alertas de haplotipo atípico y de concentración en paragrupo indican ramas sin kits de entrenamiento; una llamada en esas condiciones debe tratarse con cautela.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite instrucciones; su uso indebido fuera del dominio genómico no está soportado.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre interpretaciones clínicas o forenses recae en el usuario; no se documenta validación regulatoria alguna.
- No se dispone de información sobre cuantización ni sobre latencia en producción, lo que limita la planificación de despliegues con requisitos estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fj-blanco/cladeformer
- Código y pipeline de entrenamiento: https://github.com/fj-blanco/cladeformer
- Demo en navegador: https://fj-blanco.github.io/cladeformer/
