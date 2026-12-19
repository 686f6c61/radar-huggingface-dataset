# -1/Brigalow-QLD-v1

## Resumen

Brigalow (v1) es un modelo de segmentacion de imagenes orientado a deteccion de cambio (change detection) sobre imagenes Sentinel-2, desarrollado por Trajectory Labs. Su objetivo es reproducir el mapa anual oficial de perdida de vegetacion lenosa de Queensland (el estudio SLATS) aproximadamente dos anos antes de que el gobierno publique el suyo, ya que el proceso oficial incluye edicion manual y se retrasa cerca de dos anos. El modelo se distribuye en formato ONNX con licencia Apache-2.0 y pesos abiertos, algo que, segun el autor, no existia hasta ahora para un modelo de deforestacion australiano.

El modelo opera como un segmentador binario de perdida fisica de vegetacion lenosa a partir de pares de imagenes antes/despues, y puede ejecutarse solo con Sentinel-2 o apoyandose en capas estatales (extension lenosa, cicatrices de incendio, cultivos) tal como estaban disponibles en el momento de generar el mapa. Se evalua a nivel de poligono sobre 27.543 poligonos SLATS de 1 ha o mas en 250 teselas de Queensland, con dos biorregiones completamente reservadas (Mulga Lands y Desert Uplands). Su relevancia actual radica en que publica mapas estatales completos para 2023-24, 2024-25 y 2025-26, los dos ultimos antes de los mapas oficiales, y en que fija por hash un test prospectivo del ejercicio 2024-25 antes de que exista la referencia oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de imagenes en ONNX; el informe tecnico no detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagenes Sentinel-2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repo; el modelo no procesa texto) |
| Licencia | Apache-2.0 (pesos y codigo); mapas bajo CC BY 4.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 2,4 GB |
| Tarea (pipeline) | image-segmentation |
| Resolucion de entrada | imagenes Sentinel-2; tolerancia de evaluacion de 20 m (un pixel) |
| Salidas | mapa de alertas (`alerts`, umbral p >= 0,398) y mapa de candidatos (`candidates`, umbral p >= 0,046) |
| Cobertura | 250 teselas Sentinel-2 de Queensland (99,98% de la superficie terrestre) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de red, numero de capas o parametros). Si se detalla el protocolo de entrenamiento y calibracion: los pesos publicados, la calibracion de probabilidades (12,8 millones de pixeles entre 2019 y 2023, incluyendo la sequia de 2019-20) y los umbrales de alerta se fijaron exclusivamente con datos de 2023 o anteriores. Despues se ejecuto una unica pasada sobre las 250 teselas de Queensland y se evaluo contra 27.543 poligonos SLATS de 1 ha o mas (274.606 ha), dejando fuera de entrenamiento y calibracion dos biorregiones completas: Mulga Lands y Desert Uplands (5.023 poligonos).

El modelo admite dos regimenes de entrada. El modo principal utiliza las capas estatales (extension lenosa, cicatrices de incendio y cultivos) tal como habrian estado disponibles en el momento de generar el mapa, lo que evita una ventaja irreal por datos mas actualizados. El modo "Sentinel-2 only" prescinde de esas capas. Tambien existe un "immediate mode" que omite las cicatrices de incendio del ano en curso. Como innovacion metodologica destaca el test prospectivo: el mapa 2024-25 se fija por hash antes de que se publique el mapa oficial 2024-25, de modo que la evaluacion futura no pueda ajustarse a posteriori.

## Capacidades

- Segmentacion binaria de perdida fisica de vegetacion lenosa a partir de pares de imagenes Sentinel-2 antes/despues.
- Deteccion de cambio (change detection) a nivel de pixel y agregacion a nivel de poligono.
- Dos niveles de salida con umbrales calibrados: alertas de alta precision (p >= 0,398) y candidatos de alta exhaustividad (p >= 0,046).
- Funcionamiento con capas auxiliares estatales (extension lenosa, cicatrices de incendio, cultivos) o solo con Sentinel-2.
- Modo inmediato sin cicatrices de incendio del ano en curso, para escenarios con menor latencia de datos.
- Evaluacion a nivel de poligono con tolerancias configurables (20 m, ventana de dos anos, pixel exacto).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue no aplicable; la etiqueta de idioma del repositorio es "en".

## Casos de uso

- Monitorizacion temprana de deforestacion en Queensland: el modelo genera un mapa estatal de perdida de vegetacion lenosa para 2024-25 y 2025-26 antes de que el gobierno publique SLATS, lo que permite a periodistas y ONG disponer de senales con casi dos anos de antelacion.
- Analisis regulatorio y de cumplimiento: con una exhaustividad del 94,0% en el mapa de candidatos, los equipos de cumplimiento pueden priorizar poligonos sospechosos para verificacion manual contra imagenes, usando el mapa de alertas (88,8% de precision con tolerancia de 20 m) como filtro previo.
- Seguimiento de permisos de desmonte: comparar las alertas del modelo con los permisos concedidos para detectar desmontes no autorizados, teniendo en cuenta que el modelo no emite juicios sobre tenencia, permisos ni legalidad.
- Investigacion en teledeteccion: el modelo sirve como linea base reproducible y abierta (Apache-2.0) para comparar metodos de deteccion de cambio sobre etiquetas SLATS, con un protocolo de evaluacion bloqueado y dos biorregiones reservadas.
- Planificacion de carbono y biodiversidad: estimar perdida de cobertura lenosa por biorregion (por ejemplo, Mulga Lands con 95,4% de exhaustividad en candidatos) para modelos de emisiones y evaluaciones de habitat.
- Integracion en pipelines geoespaciales: al distribuirse en ONNX, el modelo puede desplegarse en servicios de inferencia ligeros que procesen teselas Sentinel-2 de forma programada, sin depender de un framework de aprendizaje profundo completo.
- Verificacion de alertas por terceros: el codigo y los pesos abiertos permiten a otras administraciones o empresas reproducir los mapas y auditar las predicciones antes de actuar sobre ellas.

## Benchmarks y rendimiento

Resultados sobre SLATS 2023-24 (250 teselas, 27.543 poligonos de 1 ha o mas, 274.606 ha; Mulga Lands y Desert Uplands excluidas del entrenamiento y la calibracion):

| Capa | Exhaustividad poligonos >=1 ha (>=30% pixeles) | Exhaustividad >=5 ha | Exhaustividad ponderada por area | Precision, tolerancia 20 m + ventana 2 anos | Precision, mismo ano estricto | Precision, pixel exacto, 2 anos | Area alertada |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mapa principal (`alerts`, p >= 0,398) | 76,2% [73,9-78,2] | 82,1% | 84,9% | 88,8% [86,8-90,4] | 80,5% | 78,0% | 297.334 ha (1,08x SLATS) |
| Candidatos (`candidates`, p >= 0,046) | 94,0% [93,2-94,7] | 94,5% | 95,9% | 55,7% [49,1-61,8] | 46,3% | 42,4% | 746.641 ha |
| Modo inmediato (sin cicatrices del ano en curso), principal | 73,9% | 81,2% | 84,0% | 88,8% [86,3-90,7] | 80,8% | 78,8% | 286.962 ha |
| Modo inmediato, candidatos | 94,2% | 94,9% | 95,9% | 51,7% [45,6-57,4] | 42,8% | 39,4% | 811.398 ha |
| Solo Sentinel-2 (sin capas estatales), candidatos | 87,1% | 91,7% | 93,7% | 49,0% [45,1-52,7] | 46,3% | 36,4% | 696.405 ha |
| Solo Sentinel-2, principal | 47,5% | 61,2% | 67,8% | 75,7% [71,6-79,2] | 73,1% | 66,4% | 214.326 ha |

Biorregiones reservadas:

| Biorregion | Poligonos | Candidatos (exhaustividad / precision) | Mapa principal (exhaustividad / precision) | Area alertada vs SLATS |
|---|---:|---|---|---|
| Mulga Lands | 3.260 | 95,4% / 61,4% | 83,6% / 90,5% | no disponible |
| Desert Uplands | 1.763 | 93,5% / 64,2% | 72,7% / 89,4% | 1,01x |

La informacion proporcionada menciona ademas curvas sin umbral, pero no incluye sus valores numericos.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 2,4 GB en formato ONNX, lo que da una cota superior aproximada del espacio de pesos, pero no se especifica el consumo de memoria en inferencia ni el tamano de las teselas procesadas.
- GPU recomendadas: no disponibles. El autor no publica requisitos de hardware.
- GPU de consumo: no disponible si cabe en tarjetas RTX; el formato ONNX sugiere despliegue en CPU o GPU mediante ONNX Runtime, pero no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo. El autor publica una demo interactiva offline en un unico archivo HTML con 16 sitios de Queensland.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Ambito | Enfoque | Licencia / pesos | Evaluacion | Disponibilidad |
|---|---|---|---|---|---|
| Brigalow (v1) | Queensland (Australia) | Segmentacion de cambio sobre Sentinel-2 con capas estatales opcionales | Apache-2.0, pesos abiertos | Protocolo bloqueado, 250 teselas, 27.543 poligonos, 2 biorregiones reservadas, test prospectivo | ONNX en Hugging Face |
| Backman, Wood y Roff (NSW Government, IEEE TGRS 64, 2026, arXiv 2608.26489) | Nueva Gales del Sur (Australia) | CNN siamesa entrenada sobre etiquetas estilo SLATS | no disponible | Mismo ano 2023-24 reservado | Publicacion cientifica; pesos no disponibles en la informacion proporcionada |
| Modelos entrenados sobre PRODES (Brasil) | Amazonia (Brasil) | Redes profundas entrenadas sobre el mapa anual PRODES desde circa 2019 | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye tablas comparativas de rendimiento frente a estos trabajos; solo se cita a Backman et al. como el antecedente mas cercano. Cualquier comparacion numerica requeriria datos no disponibles.

## Limitaciones y advertencias

- El modelo mapea perdida fisica de vegetacion lenosa a partir de imagenes de satelite; no es un mapa oficial del Gobierno de Queensland y no emite juicios sobre tenencia de la tierra, permisos, exenciones ni legalidad.
- Las alertas deben verificarse contra imagenes individuales antes de actuar sobre ellas; la precision del mapa principal es del 88,8% con tolerancia de 20 m y ventana de dos anos, y baja al 78,0% en pixel exacto.
- El mapa de candidatos tiene alta exhaustividad (94,0%) pero baja precision (55,7% con tolerancia; 42,4% en pixel exacto), por lo que genera un volumen de falsos positivos considerable (746.641 ha alertadas frente a 274.606 ha SLATS).
- Sin capas estatales (solo Sentinel-2), el rendimiento cae de forma marcada: la exhaustividad del mapa principal baja al 47,5% y la precision al 75,7%.
- El modo inmediato, sin cicatrices de incendio del ano en curso, reduce ligeramente la exhaustividad (73,9% frente a 76,2% en el mapa principal).
- El rendimiento varia por biorregion: en Desert Uplands la exhaustividad del mapa principal es del 72,7% frente al 83,6% de Mulga Lands.
- La calibracion se realizo con datos hasta 2023, incluyendo la sequia de 2019-20; no hay datos sobre el comportamiento en regimenes climaticos no representados.
- No hay informacion sobre sesgos, riesgos de alucinacion (no aplica a un modelo de segmentacion) ni sobre el rendimiento fuera de Queensland.
- Restricciones de licencia: pesos y codigo bajo Apache-2.0, con atribucion; los mapas generados se publican bajo CC BY 4.0. No se indican restricciones adicionales para uso comercial.
- El test prospectivo del ejercicio 2024-25 esta fijado por hash pero aun no puntuado; el rendimiento en ese ano no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/-1/Brigalow-QLD-v1
- Trajectory Labs: https://trajectorylabs.com.au
- Articulo relacionado (Backman, Wood y Roff, NSW Government, IEEE TGRS 64, 2026): https://arxiv.org/abs/2608.26489
- Guia en lenguaje llano: PLAIN_LANGUAGE_GUIDE.md (en el repositorio del modelo)
- Informe tecnico: TECHNICAL_REPORT.md (en el repositorio del modelo)
- Demo interactiva offline: demo/index.html (en el repositorio del modelo)
- Tabla completa de resultados estatales: results/final/results_statewide.md (en el repositorio del modelo)
- Test prospectivo y preregistro: docs/PREREGISTRATION.md (en el repositorio del modelo)
