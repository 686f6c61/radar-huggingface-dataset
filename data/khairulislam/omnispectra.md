# khairulislam/OmniSpectra

## Resumen

OmniSpectra es un autoencoder enmascarado (masked autoencoder) desarrollado por Md Khairul Islam y colaboradores (Zeyu Xia, Adam S. Bolton, Judy Fox) para aprender representaciones universales de espectros astronomicos procedentes de instrumentos con rejillas de longitud de onda y resoluciones distintas. A diferencia de los enfoques que remuestrean los espectros a una rejilla comun, el modelo ancla el codigo posicional y la consulta de reconstruccion a la longitud de onda fisica, de modo que cada espectro se procesa en su rejilla nativa de pixeles sin interpolacion. Esto permite mezclar en un mismo lote datos de DESI, SDSS, BOSS, eBOSS, SEGUE, GALAH y APOGEE.

Con 11.610.693 parametros (unos 11,6 millones), es un modelo compacto de tipo transformer con encoder y decoder, disenado como modelo fundacional de dominio para espectroscopia. El encoder devuelve un token de 384 dimensiones por cada 32 pixeles y la media de esos tokens como embedding global del espectro. Se distribuye bajo licencia MIT con pesos en safetensors y un checkpoint de Lightning, y esta pensado para extraccion de caracteristicas y para entrenar sondas (probes) supervisadas sobre las representaciones aprendidas.

Su relevancia actual radica en que unifica el preprocesamiento de espectros de multiples surveys sin necesidad de remuestreo, lo que reduce perdida de informacion y facilita el transfer learning en astronomia observacional. El modelo se entrena de forma auto-supervisada, sin etiquetas, y esta documentado con un paper en arXiv y un repositorio de codigo que incluye la guia de reproduccion de las sondas downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con encoder y decoder, masked autoencoder (MAE) con codificacion posicional anclada a longitud de onda fisica |
| Parametros totales | 11.610.693 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 800 patches de 32 pixeles (hasta 25.600 pixeles de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors float; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de dominio cientifico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint de Lightning (`model.ckpt`) |

## Arquitectura y entrenamiento

OmniSpectra es un autoencoder enmascarado con arquitectura transformer. La innovacion principal es que tanto el codigo posicional como la consulta de reconstruccion se condicionan a la longitud de onda fisica (en Angstrom) en lugar de a un indice de pixel fijo. Asi, el modelo procesa cada espectro en su rejilla nativa, sin remuestrear a una rejilla comun, y puede ingerir en un mismo lote espectros con distinto numero de pixeles y distinto rango espectral. El encoder divide la senal en parches no solapados de 32 pixeles, descarta el ultimo parche incompleto y cualquier parche con al menos un 30 por ciento de pixeles malos, y limita la entrada a 800 parches. Cada parche produce un token de 384 dimensiones; la media de los tokens validos constituye el embedding del espectro.

El preentrenamiento es auto-supervisado por reconstruccion enmascarada: se enmascara el 50 por ciento de los parches validos y se optimiza una perdida chi-cuadrado ponderada por la varianza inversa del flujo, con un suelo de ruido sistematico de 0,05, durante 100.000 pasos de optimizacion. No se usan etiquetas. El corpus de entrenamiento combina ocho surveys muestreados en proporcion a su tamano: DESI EDR (1,0 M de espectros, 3600-9824 A), SDSS Legacy (806 K, 3788-9222 A), BOSS (2,0 M, 3568-10387 A), eBOSS (1,1 M, 3583-10370 A), SEGUE-1 (213 K, 3800-9221 A), SEGUE-2 (111 K, 3786-9219 A), GALAH DR3 (588 K, 4714-7887 A) y APOGEE (620 K, 15152-16944 A). El preprocesamiento incluye marcado de pixeles malos (mascara, NaN o ivar <= 0), recorte iterativo a 5 sigma, normalizacion por el flujo medio de los pixeles buenos (con suelo de 0,1), resta de 1 y aplicacion de arcsinh. No se documenta RLHF ni DPO.

## Capacidades

- Extraccion de caracteristicas: genera un embedding de 384 dimensiones por espectro y tokens por parche de 32 pixeles (forma `(B, T, 384)`), con mascara de validez para los tokens de padding.
- Procesamiento multi-instrumento: acepta espectros de DESI, SDSS, BOSS, eBOSS, SEGUE, GALAH y APOGEE en su rejilla nativa, sin remuestreo.
- Manejo de entrada heterogenea: flujo, longitud de onda observada, varianza inversa, mascara de pixeles malos y sigma de la funcion de dispersion de linea (LSF).
- Preprocesamiento integrado: el colador `build_collator()` aplica el mismo pipeline usado en preentrenamiento (recorte 5 sigma, normalizacion, arcsinh, parcheado).
- Aprendizaje auto-supervisado: no requiere etiquetas para el preentrenamiento; las sondas downstream se entrenan por separado.
- Soporte para entrenamiento de sondas: el repositorio incluye `downstream.embed` para cachear tokens de ficheros HDF5 etiquetados y entrenar clasificadores o regresores sobre ellos.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto: es un modelo de representacion de senales espectrales.

## Casos de uso

- Clasificacion de galaxias y cuasares: entrenar una sonda lineal o MLP sobre los embeddings de 384 dimensiones para distinguir tipos de objeto a partir de espectros de SDSS o DESI, aprovechando que el modelo ya captura estructura espectral sin etiquetas.
- Estimacion de redshift y propiedades fisicas: usar los tokens por parche o el embedding global como entrada a un regresor para predecir redshift, metalicidad o temperatura efectiva, como ilustra la guia de reproduccion con el objetivo `Z_HP`.
- Busqueda por similitud espectral: indexar embeddings de un catalogo y recuperar espectros similares mediante distancia coseno, util para identificar objetos raros o duplicados en grandes surveys.
- Transferencia entre surveys: preentrenar en el corpus unificado y aplicar el encoder a un survey nuevo (por ejemplo, un instrumento con rejilla distinta) sin remuestrear, reduciendo el coste de adaptacion.
- Deteccion de anomalias: marcar espectros cuyo error de reconstruccion o embedding se aleja de la distribucion del catalogo, para priorizar revision visual de candidatos.
- Control de calidad de datos: usar la perdida de reconstruccion ponderada por varianza inversa como metrica para detectar espectros con ruido anomalo, pixeles malos no marcados o calibraciones defectuosas.
- Preentrenamiento de modelos downstream: cachear tokens con `downstream.embed` y reutilizarlos en tareas supervisadas con pocas etiquetas, aprovechando el coste computacional bajo del modelo (11,6 M de parametros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 11,6 M de parametros; en float32 ocupa aproximadamente 46 MB de pesos, y en float16 unos 23 MB. La VRAM real dependera del tamano de lote y de la longitud de los espectros (hasta 800 parches de 32 pixeles), pero en cualquier caso es muy reducida.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes pequenos.
- Despliegue: el codigo esta en el repositorio de GitHub y se carga con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo). El checkpoint de Lightning se usa con `downstream.embed`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano, se espera un throughput alto, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniSpectra | 11,6 M | Hasta 800 parches de 32 pixeles | Embeddings de espectros astronomicos multi-instrumento | MIT | Hugging Face y GitHub |
| AstroCLIP / modelos de embedding astronomico | no disponible | no disponible | Embeddings multimodales imagen-espectro | no disponible | no disponible |
| SpecFormer y variantes de transformers espectrales | no disponible | no disponible | Representacion de espectros | no disponible | no disponible |

No se dispone de datos verificables de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo de dominio: no es un modelo de lenguaje; no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Dependencia del preprocesamiento: los pesos esperan la escala de entrada del colador `build_collator()`; usar flujo en unidades distintas (por ejemplo, erg/s/cm^2/Angstrom en lugar de 10^-17 erg/s/cm^2/Angstrom) hunde la senal por debajo del suelo de normalizacion y degrada la salida.
- Cobertura espectral limitada: entrenado en el rango aproximado de 3568-16944 A segun los surveys incluidos; espectros fuera de esos rangos o con rejillas muy distintas pueden no estar bien representados.
- Descarte de datos: se eliminan parches con al menos un 30 por ciento de pixeles malos y el ultimo parche incompleto, lo que puede perder informacion en espectros con cobertura fragmentaria.
- Riesgo de sesgo de survey: el muestreo proporcional al tamano favorece a BOSS y DESI frente a SEGUE o GALAH, lo que puede sesgar las representaciones hacia las caracteristicas de esos instrumentos.
- Sin datos de benchmarks publicos en la informacion disponible: el rendimiento downstream debe validarse empiricamente antes de usarlo en produccion cientifica.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones de los datos de entrenamiento de cada survey para usos derivados.
- Fecha de creacion del repositorio (2026-12-07) y cita a AAAI 2027: verificar la vigencia y posibles actualizaciones del modelo y del paper.

## Enlaces

- Hugging Face: https://huggingface.co/khairulislam/OmniSpectra
- Repositorio de codigo: https://github.com/khairulislam/OmniSpectra
- Paper: https://arxiv.org/abs/2601.15351
- Guia de reproduccion de sondas downstream: https://github.com/khairulislam/OmniSpectra/blob/main/docs/reproduce.md#downstream-probes
- Dataset Multimodal Universe: https://huggingface.co/MultimodalUniverse
- Repositorio Multimodal Universe: https://github.com/MultimodalUniverse/MultimodalUniverse
