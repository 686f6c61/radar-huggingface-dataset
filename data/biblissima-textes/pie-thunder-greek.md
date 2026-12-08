# biblissima-textes/pie-thunder-greek

## Resumen

pie-thunder-greek es un modelo de etiquetado de secuencias (token classification) especializado en griego antiguo y bizantino, desarrollado por el proyecto biblissima-textes. Resuelve dos tareas conjuntas sobre texto griego: lematización (asignar a cada forma su lema, alineado con las entradas del léxico LSJ) y etiquetado morfosintáctico (POS según el inventario UPOS de Universal Dependencies). No es un modelo generativo: su salida es una anotación por token, lo que lo hace adecuado para pipelines de humanidades digitales y corpus clásicos.

El repositorio agrupa cuatro variantes del mismo modelo (`gold`, `full`, `ikelos-gold`, `ikelos`), diferenciadas por el conjunto de ajuste fino y por el uso opcional de características candidatas procedentes de Ikelos, un port en Python puro del analizador Morpheus. La variante `gold` alcanza una precisión de lema de 0,9583 y de POS de 0,9160 en el split de test general, y de 0,9581 y 0,9236 respectivamente en el test restringido a lemas LSJ.

El modelo se distribuye mediante la librería `papie`, con pesos en formato safetensors, licencia CC-BY-4.0 y un tamaño de repositorio de 0,1 GB. Está pensado para investigadores que necesitan anotar corpus griegos a escala con precisión alta y sin depender de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder con estados de byte y vector de palabra; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | griego antiguo y bizantino (código `grc`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tarea | token classification (lematización y POS tagging) |
| Libreria de carga | papie (`papie.hub.from_pretrained`) |
| Variantes | gold, full, ikelos-gold, ikelos |
| Limite de decodificacion de lema | max_lemma_len = 48 bytes |
| Normalizacion de entrada | NFKC |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card describe un encoder que combina un vector de palabra con estados de byte, sobre el que se decodifican lemas con un límite de 48 bytes (`max_lemma_len=48`). No se especifican el número de capas, la dimensión oculta ni el número de parámetros. En las variantes `ikelos`, las lecturas del analizador Ikelos para cada palabra se incorporan como un vector multi-hot (50 etiquetas de análisis propias de Ikelos más una bolsa hasheada de lemas candidatos) que se suma tanto al vector de palabra como a los estados de byte.

El entrenamiento se realizó sobre un conjunto unificado de griego antiguo y bizantino con fuentes como LXX, AGDT, Pedalion, UD PROIEL, UD Perseus, Gregori, Gorman y PapyGreek, con lemas alineados a las entradas del léxico LSJ. La variante `full` se entrenó sobre todos los tokens del dataset unificado; `gold` parte de ese modelo y se ajusta finamente sobre el conjunto gold resuelto contra LSJ (train-lsj). Las variantes `ikelos` añaden las características candidatas descritas. La model card indica una única ejecución sin semillas fijas, por lo que la reproducibilidad exacta no está garantizada. La entrada se normaliza en NFKC.

## Capacidades

- Lematización de griego antiguo y bizantino con lemas alineados a las entradas del léxico LSJ.
- Etiquetado morfosintáctico (POS) según el inventario UPOS de Universal Dependencies.
- Procesamiento a nivel de token sobre listas de palabras (`tagger.annotate([["word", "word"]])`).
- Cuatro variantes seleccionables según el compromiso entre precisión y dependencias externas.
- Variantes con características candidatas de Ikelos que mejoran ligeramente la precisión de lema a costa de requerir Ikelos en inferencia.
- No soporta generación de texto, tool calling, agentes ni multimodalidad.

## Casos de uso

- Anotación de corpus clásicos: lematización y POS de ediciones de autores griegos para construir corpus de investigación con precisión de lema superior al 95 % en el split de test.
- Humanidades digitales y filología: generación de índices de lemas y concordancias alineadas con LSJ, útiles para léxicos y estudios de frecuencia.
- Enriquecimiento de ediciones digitales: anotación automática de textos TEI con información morfosintáctica para portales de textos clásicos.
- Entrenamiento de modelos posteriores: producción de datos anotados (lema y POS) que sirvan como señal débil para modelos generativos de griego antiguo.
- Análisis de papiros y textos bizantinos: la cobertura del dataset (PapyGreek, Pedalion, fuentes bizantinas) permite aplicar el modelo a material documental y patrístico.
- Búsqueda léxica en bibliotecas digitales: normalización de formas flexionadas a lemas LSJ para mejorar la recuperación de pasajes en repositorios de textos griegos.
- Pipelines de investigación reproducibles: al ser un modelo local de 0,1 GB con licencia CC-BY-4.0, puede integrarse en flujos de anotación por lotes sin dependencia de APIs.

## Benchmarks y rendimiento

Resultados publicados en la model card (una sola ejecución, sin semillas):

| Variante | test-lsj lemma_acc | test-lsj pos_acc | test lemma_acc | test pos_acc |
|---|---|---|---|---|
| gold (por defecto) | 0,9581 | 0,9236 | 0,9583 | 0,9160 |
| full | 0,9566 | 0,9201 | 0,9576 | 0,9170 |
| ikelos-gold | 0,9620 | 0,9268 | 0,9613 | 0,9185 |
| ikelos | 0,9608 | 0,9243 | 0,9614 | 0,9206 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un repositorio de 0,1 GB, la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales.
- Opciones de despliegue: la vía documentada es la librería `papie` (`papie.hub.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio repositorio compara sus variantes entre sí (ver tabla de benchmarks), y la variante `ikelos-gold` obtiene la mejor precisión de lema (0,9620 en test-lsj) a cambio de requerir la dependencia Ikelos fijada a un commit concreto.

| Modelo | Parametros | Contexto | Lemma acc (test-lsj) | POS acc (test-lsj) | Licencia |
|---|---|---|---|---|---|
| pie-thunder-greek (gold) | no disponible | no disponible | 0,9581 | 0,9236 | CC-BY-4.0 |
| pie-thunder-greek (ikelos-gold) | no disponible | no disponible | 0,9620 | 0,9268 | CC-BY-4.0 |
| Alternativas de lematización de griego antiguo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento de una sola ejecución sin semillas fijas: los resultados pueden no ser exactamente reproducibles.
- El límite de decodificación de lema es de 48 bytes; la primera versión usaba 20 bytes y truncaba lemas de más de diez letras griegas, por lo que conviene verificar la revisión cargada.
- Las variantes `ikelos` requieren instalar Ikelos fijado al commit `d0f98292840e7eb827626b4961672ced51e7fcf3`; cambios en esa dependencia pueden alterar los resultados.
- El modelo solo cubre griego antiguo y bizantino (`grc`); no es multilingüe ni generativo.
- No se documentan sesgos específicos, pero la composición del corpus (fuentes literarias, bíblicas, papirológicas y bizantinas) condiciona la cobertura léxica y dialectal.
- Riesgo de error en formas poco representadas en el dataset, especialmente en variantes dialectales o términos ausentes del léxico LSJ.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y respetar las licencias de las fuentes del dataset recogidas en el archivo ATTRIBUTION.
- No se especifican requisitos de contexto ni límites de longitud de secuencia, lo que dificulta planificar el procesamiento de documentos largos sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biblissima-textes/pie-thunder-greek
- Ikelos (analizador Morpheus en Python, MPL-2.0): https://github.com/jmyerston/ikelos
- Commit de Ikelos usado en entrenamiento: https://github.com/jmyerston/ikelos/tree/d0f98292840e7eb827626b4961672ced51e7fcf3
- Léxico LSJ (referencia de lemas): no disponible en la información proporcionada
- Dataset unificado de griego y archivo ATTRIBUTION: no disponible en la información proporcionada
