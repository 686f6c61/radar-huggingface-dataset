# mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-2.23-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-AdaMix-2.23-Basalt es un paquete de superposicion de expertos (expert overlay) experimental creado por el usuario mixture88, derivado del checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo completo autonomo: contiene los 40 bancos de expertos enrutados de reemplazo, un nuevo layout de pesos cuantizados, metadatos y la cabecera del contenedor Basalt. Cada banco conserva los 384 expertos originales en su orden, y los 151.749.918.720 bytes de expertos promedian 2,2333 bits por peso enrutado.

El paquete esta disenado para la ruta de inferencia Ada de dos tarjetas dentro del backend DeepSeek 4.1 de Basalt, con soporte para el layout de expertos IQ v5. El modelo ensamblado completo ocupa 372.994.346.000 bytes e incluye la tabla MXFP8 Engram, DSpark y Vision, que se obtienen de archivos compartidos fijados en otro repositorio del mismo autor. La licencia declarada es MIT.

Su relevancia es practica: permite ejecutar un modelo MoE de gran escala con expertos cuantizados a ~2,23 bits en hardware con memoria limitada, sin correccion de escalas en tiempo de ejecucion, sin descarte de expertos ni sesgo de enrutamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados; el paquete contiene 40 bancos de expertos, cada uno con 384 expertos; incluye componentes Engram (tabla MXFP8), DSpark y Vision en los archivos compartidos |
| Parametros totales | No disponible (el paquete ensamblado ocupa 372.994.346.000 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados a ~2,2333 bits por peso (media); tipos GGML 16 (IQ2_XXS), 22 (IQ2_S) y 18 (IQ3_XXS); escalas finales en FP16; tabla Engram en MXFP8; referencia original con operaciones MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor Basalt (layout de expertos IQ v5); requiere el backend DeepSeek 4.1 de Basalt |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 40 capas y 384 expertos enrutados por capa. Este paquete sustituye los bancos de expertos por versiones cuantizadas mediante el metodo AdaMix 2.23, manteniendo el orden original de los expertos. El plan de 40 capas asigna GGML tipo 16 (IQ2_XXS), 22 (IQ2_S) y 18 (IQ3_XXS); las proyecciones gate y up usan el mismo formato en cada capa, y el layout refleja tiempos relativos de operadores CPU/GPU y errores de calibracion medidos en un barrido previo de formatos.

El proceso de calibracion recogio activaciones FFN nativas sobre 65.536 tokens de 104 secuencias de entrenamiento. El solver busca los codebooks IQ nativos usando segundos momentos por canal, refina escalas y ajusta su residual acoplado sobre hasta 384 filas enrutadas por experto. Los pesos de regresion de gate y up incorporan coeficientes de enrutamiento; la proyeccion down toma una mezcla equitativa de activaciones originales y cuantizadas durante el ajuste. Cuatro barridos de coordenadas alternos ajustan las correcciones de bloque con un regularizador y un cambio de escala acotado. No se requiere correccion de escalas en runtime, descarte de expertos, sesgo de enrutamiento, pesos DSpark personalizados ni adaptador Loop. Las secuencias de entrenamiento privadas y el estado del optimizador quedan excluidos. No hay datos disponibles sobre RLHF, DPO ni composicion del dataset de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214 (no detalladas en la informacion disponible).
- Capacidades de vision: el ensamblado incluye Vision y un image projector en los archivos compartidos.
- Componente DSpark incluido en los archivos compartidos (funcion concreta no disponible).
- Tabla MXFP8 Engram incluida en el ensamblado (funcion concreta no disponible).
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues y modo de pensamiento: no disponible en la informacion proporcionada.
- Inferencia en ruta Ada de dos tarjetas con cuantizacion nativa de activaciones CPU y GPU en Basalt.

## Casos de uso

- Despliegue de un MoE de gran escala en dos GPU: el paquete reduce los expertos enrutados a ~2,23 bits por peso (151,7 GB de expertos frente a los cientos de GB en BF16), lo que permite servir el modelo en un nodo de dos tarjetas con el backend Basalt en lugar de requerir un cluster mayor.
- Investigacion en cuantizacion extrema de MoE: el repositorio incluye el solver, el plan de capas y `metrics.json` con resultados por componente y por fuente, lo que permite reproducir y comparar el metodo AdaMix 2.23 frente a AdaMix 2.5 y STQ 2.5 sobre el mismo checkpoint base.
- Evaluacion de calidad de cuantizacion en tareas de lenguaje: los probes teacher-forced con NLL enmascarada sobre 2.728 tokens supervisados permiten medir la degradacion frente al modelo original antes de comprometer un despliegue.
- Pipelines de inferencia con memoria restringida: al no requerir correccion de escalas en runtime, descarte de expertos ni sesgo de enrutamiento, el paquete simplifica el grafo de ejecucion y reduce el riesgo de divergencias numericas entre entrenamiento y produccion.
- Reutilizacion de artefactos compartidos en entornos sin red: el instalador admite `--reuse /path/to/old.basalt` para evitar descargar los 221.235.973.136 bytes compartidos si ya se dispone de un pack AdaMix 2.5 o STQ 2.5 verificado, util en granjas de inferencia con almacenamiento local.
- Verificacion de integridad en produccion: el instalador comprueba SHA-256 de ambos repositorios y el indice (`5291e24c...`), lo que permite auditar la procedencia de los pesos antes de cargarlos en un servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta validacion interna:

| Metrica | Valor |
|---|---|
| Cosine medio de la salida FFN combinada (decoder CPU, 40 bancos, 2.048 tokens) | 0,994482 |
| Error cuadratico medio normalizado por capa | 0,012032 |
| NLL enmascarada, media por token: original / adamix25 / adamix223 | 0,224281 / 0,219569 / 0,223504 |
| NLL enmascarada, media por ejemplo: original / adamix25 / adamix223 | 0,313489 / 0,295794 / 0,312577 |

Los probes de NLL se realizaron sobre 2.728 tokens supervisados en 12 ejemplos retenidos, con el tronco denso original. El autor advierte que estos probes teacher-forced no establecen precision en benchmarks, velocidad extremo a extremo, fiabilidad en contexto largo ni calidad visual, y que la cuantizacion nativa de activaciones de Basalt puede alterar los resultados.

## Requisitos de hardware

- VRAM estimada: el modelo ensamblado ocupa 372.994.346.000 bytes (~373 GB), por lo que se necesita al menos esa capacidad agregada entre las dos tarjetas de la ruta Ada, mas overhead de activaciones y KV cache.
- GPU recomendadas: la ruta Ada de dos tarjetas de Basalt; no se especifican modelos concretos en la informacion disponible.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola tarjeta de 80 GB.
- Opciones de despliegue: backend DeepSeek 4.1 de Basalt con soporte de layout de expertos IQ v5; el instalador `assemble.py` requiere Linux y Python 3.10+ con modulos de biblioteca estandar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El layout de formatos se eligio segun tiempos relativos de operadores CPU/GPU medidos en un barrido previo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-AdaMix-2.23-Basalt | No disponible (373 GB ensamblado) | No disponible | NLL media por token 0,223504 en probe interno | MIT | Hugging Face (mixture88) |
| DeepSeek-V4.1-Flash-1214 (original) | No disponible | No disponible | NLL media por token 0,224281 en probe interno | No disponible | Hugging Face (deepseek-ai) |
| AdaMix 2.5 (Basalt) | No disponible | No disponible | NLL media por token 0,219569 en probe interno | No disponible | Pack Basalt del mismo autor |
| STQ 2.5 (Basalt) | No disponible | No disponible | No disponible | No disponible | Pack Basalt del mismo autor |

La comparativa se limita a las variantes del mismo checkpoint base evaluadas por el autor; no hay datos de modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete experimental: no es un modelo autonomo; descargar solo este repositorio deja pendientes los 221.235.973.136 bytes de archivos compartidos (tronco denso, tokenizer, draft model e image projector).
- Dependencia estricta del backend: requiere el backend DeepSeek 4.1 de Basalt con soporte de layout de expertos IQ v5; no funciona en otros runtimes.
- Validacion limitada: los probes de NLL y cosine se hicieron sobre pocos tokens (2.048 y 2.728) y no demuestran precision en benchmarks, velocidad, contexto largo ni calidad visual.
- Cuantizacion extrema: ~2,23 bits por peso en expertos enrutados implica perdida de precision; el error cuadratico normalizado por capa es 0,012032 y el cosine FFN 0,994482, lejos de la identidad.
- La cuantizacion nativa de activaciones de Basalt puede cambiar los resultados respecto a los probes publicados.
- Sesgos conocidos, riesgo de alucinacion, limitaciones de idioma y contexto: no disponibles en la informacion proporcionada.
- Licencia MIT declarada, pero el modelo base y los archivos compartidos pueden tener condiciones propias no detalladas; conviene revisar la licencia del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado.
- El instalador debe ejecutarse con espacio libre para el pack completo y puede reanudarse tras interrupciones de red repitiendo el mismo comando.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-2.23-Basalt
- Checkpoint original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Archivos compartidos fijados: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-AdaMix-Basalt/tree/738cd5f62197de1f2aa03f893c723effb7a595a0
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
