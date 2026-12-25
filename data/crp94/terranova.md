# crp94/terranova

## Resumen

TerraNova es un modelo fundacional para el sistema Tierra desarrollado por Carlos Rodriguez-Pardo y Massimo Tavoni, orientado a representar de forma conjunta variables fisicas del planeta e indicadores socioeconomicos nacionales. Su propuesta central es geometrica: los campos fisicos se miden en rejilla continua (0,25 grados, 721 x 1440 nodos) mientras que las sociedades se reportan por unidades administrativas, y TerraNova evita la perdida de informacion que supone promediar sobre fronteras codificando ambas geometrias por separado y fusionandolas en un estado espaciotemporal compartido.

El checkpoint publicado es el backbone congelado, con 363.431.610 parametros en fp32 y 1,45 GB en safetensors. Se entreno sobre 512 campos de rejilla del sistema Tierra y 512 indicadores nacionales (1.025 filas de tarea, incluida una fila de alineamiento interna, mas 256 filas reservadas para adaptacion), cubriendo 247 paises ISO3 y el pseudo-pais sintetico `OCN` para oceano abierto.

Su relevancia actual radica en que expone un pipeline de extraccion de caracteristicas (`feature-extraction`) con cuantificacion de incertidumbre evidencial y un adaptador (`terranova.Adapter`) que permite ajustar nuevas variables sobre el backbone congelado en pocos minutos. La licencia CC BY 4.0 facilita su reutilizacion en investigacion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificadores dedicados (ubicacion, pais, tiempo y tarea), fusion mediante cross-modal transformers y decodificador por consulta generado por una hiperred con cabeza evidencial Normal-Inverse-Gamma |
| Parametros totales | 363.431.610 (501 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens; el rango temporal del codificador es [1900, 2035]) |
| Tipos de cuantizacion | no disponible (el release se distribuye en fp32) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (fp32, 1,45 GB) |

## Arquitectura y entrenamiento

TerraNova codifica cuatro ejes de forma independiente: coordenadas geograficas (lon/lat en grados), pais (codigo ISO3 del registro del checkpoint), ano (entero en el rango [1900, 2035]) y tarea (variable objetivo). Estos codificadores se fusionan con transformadores cross-modales en un estado espaciotemporal compartido. Para cada consulta, una hiperred genera un decodificador especifico cuya cabeza evidencial Normal-Inverse-Gamma devuelve una distribucion predictiva (media y sigma), lo que permite cuantificar incertidumbre de forma nativa en lugar de emitir solo una estimacion puntual.

El entrenamiento cubre 1.025 filas de tarea (512 campos de rejilla del sistema Tierra, 512 indicadores nacionales y una fila de alineamiento interna), 247 filas de pais ISO3 (incluido el pseudo-pais sintetico `OCN` para oceano abierto) y la rejilla WorldTensor de 721 x 1440 nodos a 0,25 grados. El run documentado es `evidential_full_512_drop015_tr2048_s42`, con pesos EMA del epoch 126 y step global 4.195.121. No se detalla en la informacion disponible el numero total de tokens ni si se emplearon tecnicas de RLHF o DPO. El adaptador `terranova.Adapter` permite ajustar una variable nueva sobre el backbone congelado con rango 4 MiSS.

## Capacidades

- Extraccion de embeddings espaciotemporales de 256 dimensiones para ubicaciones, paises y anos concretos (`space="spatiotemporal"`).
- Prediccion de 1.024 variables entrenadas: 512 campos de rejilla del sistema Tierra (por ejemplo `t2m_mean`) y 512 indicadores nacionales.
- Cuantificacion de incertidumbre por consulta mediante distribucion predictiva (media y sigma), no solo prediccion puntual.
- Downscaling sub-nacional para variables que varian dentro de los paises.
- Adaptacion a nuevas variables con datos etiquetados mediante `terranova.Adapter`, entrenable en un portatil en minutos.
- Codificacion conjunta de geometrias dispares: rejilla continua y unidades administrativas nacionales.
- Salida en unidades estandarizadas (z-score) para tareas entrenadas y en unidades fisicas para tareas adaptadas.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni vision.

## Casos de uso

- Modelado climatico y estudio de teleconexiones: extraer el embedding espaciotemporal de una celda a 0,25 grados y usarlo como caracteristica en modelos posteriores de precipitacion o temperatura sin reentrenar la rejilla.
- Analisis socioeconomico acoplado a variables fisicas: consultar simultaneamente un indicador nacional y un campo de rejilla del mismo ano para estudiar relaciones entre exposicion climatica y actividad economica.
- Downscaling de variables fisicas a nivel sub-nacional: desagregar una variable que varia dentro del pais a partir de su campo de rejilla, aprovechando que el modelo codifica ambas geometrias sin promediar por fronteras.
- Adaptacion rapida a nuevas variables regionales: con unas pocas etiquetas y el adaptador de rango 4 MiSS, ajustar una variable no incluida en las 1.024 originales en minutos en un portatil.
- Sistemas de alerta con gestion de incertidumbre: usar la prediccion evidencial (media y sigma) para priorizar zonas donde la confianza es baja y requiere observacion adicional.
- Extraccion de caracteristicas para modelos supervisados: generar embeddings de ubicacion y ano como entrada de clasificadores o regresores de riesgo climatico y vulnerabilidad.
- Investigacion economica comparada: consultar la representacion latente de paises en un ano dado para construir indicadores sinteticos de desarrollo complementarios a los oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo de pesos, mas memoria de activaciones; en la practica cabe sobradamente en GPUs consumer.
- GPU compatibles: funciona en tarjetas de 8 GB o superiores como RTX 3060, RTX 4060 o RTX 4090; tambien en A100 y H100 sin necesidad de parallelism.
- Inferencia en CPU: viable dado el tamano del modelo, aunque no se documenta latencia.
- Despliegue: la libreria oficial es `terranova` (`pip install terranova`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de extraccion de caracteristicas y prediccion geoespacial, no de generacion de texto.
- Latencia y throughput: no disponibles.
- Adaptacion: el adaptador de rango 4 MiSS se entrena en minutos en un portatil segun el repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rango | Licencia | Enfoque |
|---|---|---|---|---|
| TerraNova (crp94) | 363 M | rango temporal 1900-2035 | CC BY 4.0 | Campos de rejilla + indicadores nacionales |
| Alternativas de modelo fundacional geoespacial/climatico | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos ni de referencias directas a modelos equivalentes; se indica "no disponible" para los campos de comparativa.

## Limitaciones y advertencias

- No es un modelo causal; sus predicciones no deben usarse como unica base para decisiones que afecten a personas o ecosistemas sin validacion independiente.
- Las predicciones sobre tareas entrenadas se devuelven en unidades estandarizadas (z-score), no fisicas, porque las estadisticas de normalizacion por tarea no se publican en esta version; las tareas adaptadas si devuelven unidades fisicas.
- Los anos posteriores a 2025 son extrapolacion; el registro observado de entrenamiento termina en 2025 y el codificador limita a 2035.
- El downscaling solo recupera estructura dentro del pais y solo para variables que varian intra-pais; los indicadores institucionales no tienen campo sub-nacional significativo.
- El pseudo-pais `OCN` es un artefacto de entrenamiento para oceano abierto y esta marcado como sintetico, no oculto.
- Los codigos ISO3 deben existir en el registro del checkpoint (`model.countries`); nada se auto-registra. Se recomienda la columna `ISO_A3_EH` de Natural Earth porque la columna `ISO_A3` bruta contiene el centinela `-99` para Francia y Noruega.
- Uso comercial permitido con atribucion bajo CC BY 4.0, citando arXiv:2607.29527.
- No se documenta el sesgo ni el comportamiento del modelo en regiones con cobertura observacional escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crp94/terranova
- Paper arXiv: https://arxiv.org/abs/2607.29527
- DOI: https://doi.org/10.48550/arXiv.2607.29527
- Repositorio de codigo: https://github.com/crp94/terranova-model
- Pagina del proyecto: https://carlosrodriguezpardo.es/projects/TerraNova/
- Licencia de pesos: https://creativecommons.org/licenses/by/4.0/
