# kammakamma/KammaNucleus

## Resumen

KammaNucleus (`KAMMA-AGN-01`) es un clasificador tabular para astronomía desarrollado por kammakamma que identifica núcleos galácticos activos (AGN) —en concreto galaxias con líneas anchas y galaxias Seyfert 2— a partir de colores fotométricos y datos morfológicos. No es un modelo de lenguaje: es un ensemble de árboles con boosting (gradient-boosted decision trees) entrenado sobre 80.994 galaxias con redshift inferior a 0,45 que combinan espectros de DESI (Data Release 1) y fotometría de Legacy Survey.

El modelo resuelve un problema clásico de selección astronómica: detectar AGN cuando no se dispone de espectroscopía completa, usando únicamente columnas del catálogo tractor de Legacy Survey (flujos en nanomaggies, varianzas inversas, extinción `ebv`, tipo morfológico, `shape_r` y `sersic`). El paquete incluye un archivo por tipo de AGN y versiones entrenadas además sobre copias con entradas ausentes o ruidosas, lo que mejora la robustez en catálogos reales con datos heterogéneos.

Su relevancia es acotada pero práctica: se distribuye como pesos sin pickle, requiere solo numpy y huggingface_hub, se ejecuta en CPU y ofrece métricas de validación cruzada documentadas (AUC 0,962 para líneas anchas y 0,917 para Seyfert 2). Está publicado bajo CC BY 4.0 para pesos y textos, con código MIT, y la versión es la 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles con boosting (gradient-boosted decision trees); media de varios ensembles entrenados de forma distinta, incluyendo copias con entradas ausentes y ruidosas |
| Parámetros totales | no disponible (el repositorio ocupa 0,0 GB; no se publican recuentos de árboles ni de parámetros) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; no procesa secuencias de texto) |
| Tipos de cuantización | no disponible (no aplica; pesos tabulares, sin cuantización) |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 (pesos y textos); MIT (código) |
| Formato de pesos | archivos propios cargados mediante la función `kamma_models.load`; el autor indica que no hay ficheros pickle |

## Arquitectura y entrenamiento

KammaNucleus es un ensemble de árboles con boosting por media de varios ensembles entrenados con configuraciones distintas. Para cada tipo de AGN se distribuye un archivo, y además de la versión "plana" hay variantes entrenadas sobre copias del conjunto de datos con entradas ausentes y con más ruido, pensadas para catálogos fotométricos incompletos. La interfaz de inferencia es `m.predict(lista_de_dicts)`, con entradas correspondientes a columnas del tractor de Legacy Survey: `flux_g`, `flux_r`, `flux_z`, `flux_w1`, `flux_w2`, `flux_w3` (nanomaggies), sus varianzas inversas `flux_ivar_*`, `ebv`, `morphtype`, `shape_r` (arcosegundos) y `sersic`.

El conjunto de entrenamiento son 80.994 galaxias con redshift por debajo de 0,45, con espectros de DESI y fotometría de Legacy Survey: 1.468 con líneas anchas, 1.887 Seyfert 2 y el resto clasificadas como formadoras de estrellas o quiescentes. Las cifras reportadas proceden de validación cruzada con todos los pasos de entrenamiento dentro de los pliegues; la versión publicada se reentrenó después con todos los objetos. No consta en la información disponible uso de RLHF ni de DPO, algo esperable en un modelo tabular, ni se detallan hiperparámetros de entrenamiento (profundidad, número de árboles, tasa de aprendizaje) ni la composición exacta de las copias con ruido.

## Capacidades

- Clasificación tabular binaria de AGN con líneas anchas (broad-line) a partir de fotometría y morfología.
- Clasificación tabular de galaxias Seyfert 2 en un archivo separado.
- Ensembles específicos por tipo de AGN: un fichero por cada tipo.
- Robustez frente a entradas ausentes o con mayor ruido en parte de las variables, con versiones "ruidosas" entrenadas para ello.
- Inferencia en CPU sin ficheros pickle, con dependencias mínimas (numpy y huggingface_hub).
- Ordenación de objetos por probabilidad de pertenecer a la clase AGN (el autor aclara que la salida no es una probabilidad calibrada).
- No soporta tool calling, ni function calling, ni agentes, ni razonamiento multi-paso: no es un modelo generativo.
- No tiene capacidades de visión, audio ni generación de texto.
- Multilingüe: no; el único idioma declarado es inglés.

## Casos de uso

- Selección de candidatos a AGN con líneas anchas en catálogos fotométricos: se aplica el modelo sobre las columnas de Legacy Survey de un campo dado y se ordenan las galaxias por puntuación; con un umbral del 1 % de falsas alarmas se recupera el 72 % de los objetos con líneas anchas según la validación cruzada, lo que permite priorizar el tiempo de telescopio para espectroscopía de seguimiento.
- Búsqueda de Seyfert 2 a partir de fotometría y estructura galáctica: el archivo específico de Seyfert 2 logra AUC 0,917 y un 40 % detectado al 1 % de falsas alarmas; se usaría para construir listas de candidatos en regiones con cobertura de Legacy Survey y DESI.
- Limpieza y filtrado de muestras para estudios cosmológicos o de formación estelar: aplicar el clasificador sirve para descartar o etiquetar posibles AGN antes de ajustar espectros, evitando contaminación en muestras de galaxias formadoras de estrellas.
- Catálogos degradados o con cobertura heterogénea: al detectar entradas ausentes o más ruidosas (AUC 0,938 en líneas anchas y 0,843 en Seyfert 2), el modelo mantiene mejor capacidad de ordenación que la versión sin robustez (0,905 y 0,777 respectivamente), lo que lo hace útil con datos incompletos de Legacy Survey.
- Análisis por lotes en un servidor sin GPU: la carga es de un repositorio de 0,0 GB y la inferencia se hace en CPU con numpy, así que encaja en pipelines de procesado sobre tablas de decenas de miles de filas.
- Reproducción y comparación metodológica: el repositorio GitHub asociado incluye tests y la lista de lo que quedó fuera del entrenamiento, lo que permite replicar la validación cruzada y comparar con la modelo de referencia anterior (un 25 % detectado al 1 % de falsas alarmas en Seyfert 2 frente al 38 % del KAMMA).
- Priorización de objetivos para programas de seguimiento espectroscópico: ordenar candidatos por puntuación y fijar el umbral según la tasa de falsas alarmas tolerada en el catálogo propio.

## Benchmarks y rendimiento

Resultados reportados en la model card, obtenidos por validación cruzada con todos los pasos de entrenamiento dentro de los pliegues:

| Tarea | Métrica | KAMMA-AGN-01 | Versión plana equivalente | Construcción-ruido (entradas ausentes/ruidosas) | Referencia anterior |
|---|---|---|---|---|---|
| Líneas anchas | AUC | 0,962 | no disponible | 0,938 | no disponible |
| Líneas anchas | Detección al 1 % de falsas alarmas | 72 % | no disponible | no disponible | no disponible |
| Seyfert 2 | AUC | 0,917 | no disponible | 0,843 | no disponible |
| Seyfert 2 | Detección al 1 % de falsas alarmas | 40 % | no disponible | no disponible | no disponible |
| Seyfert 2, test separado | Detección al 1 % de falsas alarmas | no disponible (38 % en la versión plana) | 38 % | no disponible | 25 % |

Nota de la model card: la versión plana de Seyfert 2 encontró un 38 % al 1 % de falsas alarmas en una parte de test separada, frente al 25 % de un modelo de referencia anterior. No se publican resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark de language modeling, porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM: no disponible; el modelo es tabular y no requiere GPU. El repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna; el autor indica explícitamente que se ejecuta en CPU.
- Cabida en GPU de consumo: irrelevante, al no necesitar aceleración gráfica; las dependencias son numpy y huggingface_hub.
- Opciones de despliegue: carga mediante `snapshot_download` de huggingface_hub más `kamma_models.load("KAMMA-AGN-01", folder=folder)`. No consta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Al ser un ensemble de árboles sobre un vector de unas 16 características, el coste por objeto es bajo y escalable por lotes, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Métrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaNucleus (KAMMA-AGN-01) | Ensemble de árboles con boosting, un fichero por tipo de AGN | 16 columnas del tractor de Legacy Survey | Líneas anchas AUC 0,962 / 72 % al 1 % FNR; Seyfert 2 AUC 0,917 / 40 % al 1 % FNR | CC BY 4.0 (pesos), MIT (código) | Hugging Face + GitHub |
| Modelo de referencia anterior (sin nombre en la model card) | no disponible | no disponible | Seyfert 2: 25 % al 1 % de falsas alarmas en test separado | no disponible | no disponible |
| Otros clasificadores de AGN basados en bosques o redes sobre catálogos fotométricos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han podido identificar en la información proporcionada otros modelos comparables con nombre y licencia; la única referencia explícita es el modelo de referencia anterior citado en la model card, del que no se dan más detalles que su resultado (25 % en Seyfert 2).

## Limitaciones y advertencias

- La clase "formadora de estrellas o quiescente" del entrenamiento se define a partir de líneas ópticas, por lo que núcleos muy ocultos pueden contarse como falsas alarmas.
- La salida ordena bien los objetos pero no es una probabilidad calibrada; es necesario fijar el umbral sobre la propia muestra y no interpretar el valor como probabilidad directa.
- Galaxias brillantes y cercanas con fotometría de Legacy Survey deficiente quedan fuera de la cobertura del modelo.
- Validación limitada a redshift inferior a 0,45 y a la combinación DESI + Legacy Survey + unWISE; el rendimiento fuera de ese rango o con otra procedencia fotométrica no está documentado.
- El único idioma declarado es inglés, aunque en la práctica el modelo no maneja texto: los campos de entrada son numéricos y una categoría (`morphtype`).
- Licencia CC BY 4.0 en pesos y textos y MIT en código: permite uso comercial con atribución, que la model card solicita explícitamente mediante la línea de crédito al autor.
- El modelo se ha creado "con ayuda de IA (Claude)"; no se detallan los procedimientos de verificación ni el listado completo de hiperparámetros en la información disponible.
- Número de descargas y likes en el momento de la consulta: 0 y 0. El repositorio ocupa 0,0 GB y la versión es la 1.0, por lo que se trata de una publicación reciente sin ecosistema de usuarios establecido.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaNucleus
- Repositorio de código y tests: https://github.com/KammaKamma/kamma-models
- Repositorio de modelos del autor: https://github.com/KammaKamma/kamma-models (citado como origen de todos los modelos KAMMA)
- DESI Legacy Imaging Surveys (reconocimientos, CC BY 4.0): https://www.legacysurvey.org/acknowledgment/
- DESI Data Release 1 (reconocimientos, CC BY 4.0): https://data.desi.lbl.gov/doc/acknowledgments/
- unWISE (Schlafly et al. 2019): citado en la model card, sin enlace proporcionado
