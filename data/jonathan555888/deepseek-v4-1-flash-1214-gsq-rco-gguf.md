# Jonathan555888/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen
`Jonathan555888/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF` es una coleccion de cuantizaciones GGUF no uniformes del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un MoE disperso de 763.2B parametros con 384 expertos enrutados por capa (6 activos por token), codificador de vision y ventana de contexto de 1M tokens. Las cuantizaciones han sido producidas por Jonathan555888 aplicando los metodos GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) del DASLab del Institute of Science and Technology Austria.

A diferencia de la cuantizacion uniforme, cada tensor recibe un tipo de cuantizacion distinto asignado mediante busqueda basada en gradientes segun la sensibilidad del tensor y sujeto a un presupuesto de tamano total. El repositorio ofrece tres builds: IQ1_S (1.50 bpw), IQ1_M (1.75 bpw) e IQ2_XXS (2.00 bpw), con tamanos totales de entre 214.44 GB y 249.40 GB repartidos entre el backbone (561.9B parametros) y una tabla Engram compartida de 196.6B parametros.

La relevancia radica en que estas cuantizaciones extremas (1.50-2.00 bpw) permiten desplegar un modelo fronterizo de 763B en hardware muy restringido: segun el autor, con Strata cada build puede ejecutarse en una unica GPU con 12 GB de VRAM, ya que las tablas Engram se leen de forma dispersa y pueden permanecer mapeadas en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (384 expertos enrutados por capa, 6 activos por token) con codificador de vision |
| Parametros totales | 763.2B (backbone 561.9B + Engram 196.6B); 196.613.849.600 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | 6 de 384 expertos por token (no se indica el numero exacto de parametros activos) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | No uniforme por tensor: builds IQ1_S (1.50 bpw), IQ1_M (1.75 bpw) e IQ2_XXS (2.00 bpw); Engram fijo en IQ4_NL; vision projector en BF16 o Q8_0; draft DSpark en MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (backbone en 5 shards; archivos Engram, mmproj y dspark separados) |

## Arquitectura y entrenamiento
El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos dispersa con 763.2B parametros, 384 expertos enrutados por capa de los cuales se activan 6 por token, un codificador de vision para entrada de imagen y una ventana de contexto de 1M tokens. Los expertos enrutados concentran la mayor parte del conteo de parametros y, por tanto, del presupuesto de tamano.

Sobre ese modelo base se aplican dos tecnicas de posentrenamiento de cuantizacion desarrolladas en el DASLab (IST Austria). GSQ es una cuantizacion escalar que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits manteniendo compatibilidad con formatos escalares como GGUF. RCO asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto de tamano total, reformulando la restriccion como una variedad riemanniana suave en el espacio de logits que permite optimizar directamente sobre la perdida de tarea imponiendo el presupuesto de forma exacta. Los expertos enrutados se cuantizan por capa (GGUF no permite granularidad por experto). Las tablas Engram se mantienen a IQ4_NL fijo y se excluyen de la busqueda. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en formato multi-turno.
- Entrada de imagen (pipeline image-text-to-text) mediante el vision projector `mmproj`.
- Razonamiento, matematicas y codigo: el autor muestra comparativas en AIME25, GPQA-Diamond y LiveCodeBench v6 frente a los cuantizados y al modelo base.
- Contexto largo de 1M tokens, apto para documentos extensos y conversaciones prolongadas.
- Decodificacion especulativa mediante el archivo draft DSpark en MXFP4 (`dspark-DeepSeek-V4.1-Flash-1214-MXFP4.gguf`, 8.51 GB).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue de un modelo de 763B en una unica GPU de 12 GB: con Strata y el build IQ1_S, el backbone cabe en VRAM mientras las tablas Engram se leen de forma dispersa desde disco mapeado en memoria, lo que permite servir un modelo fronterizo en equipos de gama de consumo.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes o repositorios completos en una sola pasada sin fragmentacion ni recuperacion externa.
- Asistencia conversacional multi-turno: el pipeline conversacional y el contexto largo facilitan mantener historiales extensos de cliente sin truncado agresivo.
- Razonamiento matematico y cientifico: los benchmarks publicados por el autor (AIME25, GPQA-Diamond) indican que los cuantizados IQ1/IQ2 preservan capacidades de razonamiento del modelo base, utiles en resolucion de problemas y QA tecnico.
- Generacion y revision de codigo: LiveCodeBench v6 se usa como referencia de rendimiento; el modelo puede integrarse en asistentes de programacion o revisiones automatizadas.
- Procesamiento de imagenes con texto asociado: gracias al vision projector mmproj, admite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Experimentacion en investigacion sobre cuantizacion: el repositorio sirve como referencia reproducible de GSQ y RCO aplicados a un MoE de 763B, con codigo abierto en GitHub.

## Benchmarks y rendimiento
El autor publica una comparativa grafica del modelo base frente a los cuantizados GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6 (imagen `assets/plots/DeepSeek-V4.1-Flash-1214-benchmarks_bars.png`), pero no se incluyen valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware
- Backbone en VRAM: 103.84 GB (IQ1_S), 121.04 GB (IQ1_M) y 138.81 GB (IQ2_XXS); el archivo Engram (110.60 GB) es compartido y puede permanecer mapeado en disco gracias a su lectura dispersa de una fila por token.
- Vision projector: 0.97 GB (BF16) o 0.52 GB (Q8_0).
- Draft DSpark para decodificacion especulativa: 8.51 GB (MXFP4).
- GPU recomendadas: el autor afirma que con Strata cada build corre en una unica GPU de 12 GB de VRAM, lo que incluye GPUs de consumo como la RTX 4090 (24 GB) o inferiores; para servidores, A100, H100 o H200 son opciones naturales para mantener mayor parte del backbone y del draft en VRAM.
- Opciones de despliegue: llama.cpp (el archivo Engram se carga con la opcion `--ple`), GGUF estandar y Strata del autor para ejecucion con VRAM reducida.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763.2B | 1M | Pesos originales | MIT (segun este repo) | Referencia sin cuantizar; mayor calidad pero sin reduccion de tamano |
| Este repo, IQ1_S | 763.2B (561.9B backbone) | 1M | No uniforme 1.50 bpw | MIT | 214.44 GB totales; el mas pequeno |
| Este repo, IQ1_M | 763.2B (561.9B backbone) | 1M | No uniforme 1.75 bpw | MIT | 231.64 GB totales |
| Este repo, IQ2_XXS | 763.2B (561.9B backbone) | 1M | No uniforme 2.00 bpw | MIT | 249.40 GB totales; el de mayor calidad |

No se dispone de datos numericos comparativos frente a otras cuantizaciones GGUF de terceros en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 1.50-2.00 bpw implica perdida de calidad frente al modelo base; el autor solo muestra comparativas graficas sin valores numericos.
- El archivo Engram es especifico de esta release: la tabla Engram de DeepSeek-V4.1-Flash-1017 contiene valores distintos y no es intercambiable.
- La granularidad por capa (no por experto) es una limitacion impuesta por el formato GGUF, que reduce la libertad de asignacion de precision dentro de los expertos enrutados.
- El repositorio es de terceros (Jonathan555888), no oficial de DeepSeek; la licencia MIT se declara en este repositorio y debe verificarse respecto al modelo base antes de uso comercial en produccion.
- El uso con VRAM de 12 GB depende de Strata y de mantener las tablas Engram en disco, lo que puede degradar la latencia en funcion del almacenamiento.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los sesgos generales del modelo base no detallados.
- Idiomas soportados no disponibles en los metadatos; conviene validar el rendimiento en castellano antes de produccion.
- El repositorio ocupa 484.3 GB; descargar varios builds junto con Engram y el draft requiere espacio considerable.
- Popularidad muy baja (0 descargas, 1 like) en el momento de la consulta: no hay evidencia comunitaria de validacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Jonathan555888/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
- Strata (runtime para ejecucion con VRAM reducida): https://github.com/Niko1221/Strata
