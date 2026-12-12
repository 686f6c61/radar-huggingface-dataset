# int-brain-lab/ea-encoder-unit

## Resumen

ELECTRA unit-level model 1.0.0 es un modelo desarrollado por el International Brain Laboratory (IBL) que predice, a partir de una coordenada estereotaxica del cerebro, que tipos de neuronas cabe esperar registrar en esa posicion y cual seria su fenotipo de forma de onda. No es un modelo de lenguaje: es un modelo cientifico especializado en electrofisiologia de alta densidad con sondas Neuropixels, publicado en Hugging Face bajo el identificador `int-brain-lab/ea-encoder-unit`.

El sistema se compone de cuatro etapas encadenadas: un autoencoder multimodal que embebe cada unidad en un espacio latente de 60 dimensiones (su "fenotipo"), una mezcla jerarquica de gaussianas con 30 tipos celulares putativos y hasta 300 subtipos, dos redes que modulan los pesos de la mezcla segun el contexto molecular y celular de la posicion, y un modulo de lectura que proyecta el resultado sobre 10 caracteristicas de forma de onda interpretables (pendiente de despolarizacion, anchura de espiga, amplitud, polaridad, etc.).

Su relevancia es practica para la neurociencia experimental: permite planificar experimentos, validar el rendimiento de una sonda y detectar desviaciones respecto a lo esperado en una region cerebral concreta. El modelo se entreno sobre 69.878 unidades spike-sorted del data release `2026_W50` del IBL y se distribuye con licencia CC-BY-4.0, con un repositorio de 0,7 GB y 57 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder multimodal + mezcla jerarquica de gaussianas (GMM) + redes de contexto + readout de miembros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (la entrada es una posicion 3D, no una secuencia de texto) |
| Tipos de cuantizacion | no disponible (pesos en `autoencoder.pt`, `context_weights_types.pt`, `context_weights_subtypes.pt`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`), joblib (`.joblib`), NumPy (`.npy`, `.npz`) |
| Dimension latente | 60 |
| Tipos celulares putativos | 30 |
| Subtipos por tipo | hasta 10 (300 en total) |
| Caracteristicas de salida | 10 features de forma de onda |
| Unidades de entrenamiento | 69.878 |
| Data release | `2026_W50` |
| Tamano del repositorio | 0,7 GB |
| Libreria | pytorch |
| Entrada | Coordenadas `x, y, z` en metros (marco IBL/Allen) |

## Arquitectura y entrenamiento

El modelo sigue una cadena de cuatro modulos. Primero, un autoencoder multimodal procesa tres modalidades por unidad: la forma de onda multicanal, el autocorrelograma 3D y el acoplamiento poblacional (stpc). El resultado es un latente de 60 dimensiones estandarizado con `shared_latent_scaler.joblib`, que constituye el fenotipo de la unidad. Segundo, una mezcla jerarquica de gaussianas (`types_gmm.joblib`, `subtypes_gmm.joblib`) asigna la unidad a uno de 30 tipos putativos y luego a uno de sus subtipos mediante asignacion top-down: primero el tipo mas probable y despues el subtipo mas probable dentro de ese tipo, garantizando que el subtipo siempre pertenece a su tipo. Tercero, dos redes de contexto (`context_weights_types.pt`, `context_weights_subtypes.pt`) predicen los pesos de la mezcla a partir de volumenes PCA de los atlas molecular (AGEA) y celular (MERFISH) en la posicion, de modo que la composicion esperada varia espacialmente. Cuarto, un readout de miembros (`members.npz`) mapea la mezcla a 10 features interpretables ponderando las unidades de entrenamiento por su posterior de subtipo.

El entrenamiento se realizo sobre 69.878 unidades spike-sorted del release `2026_W50` del IBL, con un split de sondas documentado en `split.json` y estadisticas de preprocesamiento en `preprocessing/unit_stats.npz`. El repositorio incluye `ephysatlas_model.json` con el entorno de entrenamiento y la semilla aleatoria, y `model.selftest()` permite verificar que la instalacion reproduce las salidas publicadas sin necesidad de cuenta IBL. Los volumenes de contexto molecular y celular son los mismos que usa el modelo a nivel de canal `int-brain-lab/ea-encoder-channel@1.0.0`. No se especifican en la informacion disponible detalles sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no aplican a este tipo de modelo.

## Capacidades

- Prediccion del fenotipo esperado de unidades neuronales en una posicion 3D del cerebro a partir de las coordenadas `x, y, z` en metros (marco IBL/Allen).
- Estimacion de la composicion de tipos celulares putativos en una posicion mediante `mixture_weights(df, level="type")`.
- Estimacion de la composicion de subtipos dentro de cada tipo mediante `mixture_weights(df)`.
- Proyeccion sobre 10 features de forma de onda interpretables: `depolarisation_slope`, `recovery_slope`, `repolarisation_slope`, `spatial_spread_um`, `tip_val`, `spike_width_secs`, `predepolarisation_width_secs`, `spike_amplitude`, `peak_to_trough_ratio_log` y `polarity`.
- Embedding de unidades propias grabadas por el usuario con `model.encode(waveform, acg, stpc)` y asignacion a tipo y subtipo con `model.assign(z)`.
- Muestreo de unidades de entrenamiento en cada posicion con `model.sample(df, n_samples=16)`, util para analisis de incertidumbre.
- Verificacion de reproducibilidad mediante `model.selftest()`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo de texto.

## Casos de uso

- Planificacion de experimentos de electrofisiologia: antes de implantar una sonda Neuropixels, el investigador consulta `mixture_weights` en las coordenadas de las regiones objetivo para saber que tipos celulares esperar y ajustar el diseno experimental y la profundidad de insercion.
- Control de calidad en tiempo real de registros: tras spike sorting, se comparan las features de forma de onda observadas con las predichas por `predict` en la posicion de la sonda; desviaciones sistematicas pueden indicar problemas de calibracion, deriva o unidades mal aisladas.
- Anotacion asistida de unidades: `model.encode` y `model.assign` permiten etiquetar automaticamente unidades propias con un tipo y subtipo putativos, acelerando la revision manual en estudios con miles de unidades.
- Analisis comparativo entre animales y laboratorios: al ser un atlas de referencia global, permite contrastar la composicion celular registrada en un experimento concreto contra la esperada por el modelo en la misma region, detectando diferencias biologicas o tecnicas.
- Integracion con atlas anatomicos: las coordenadas en marco IBL/Allen y los volumenes de contexto AGEA y MERFISH permiten cruzar las predicciones con datos de transcriptomica espacial y anatomia molecular para formular hipotesis sobre subtipos concretos.
- Analisis de incertidumbre y potencia estadistica: `model.sample` genera unidades de entrenamiento en cada posicion, lo que permite estimar la variabilidad esperada del fenotipo y dimensionar el numero de unidades necesarias para detectar efectos en un estudio.
- Docencia y divulgacion: el modelo sirve para ilustrar la relacion entre posicion anatomica, contexto molecular y fenotipo electrofisiologico en cursos de neurociencia computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un directorio `results/` con resumenes de evaluacion sobre datos held-out, pero los valores concretos no se detallan en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 0,7 GB e incluye el autoencoder, las GMM, las redes de contexto y los volumenes PCA, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o A100 funcionaran sin problema. La inferencia tambien es viable en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: la libreria `ephysatlas` con `load_pretrained("int-brain-lab/ea-encoder-unit", revision="1.0.0")`; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La primera ejecucion descarga el volumen Allen CCF (varios cientos de MB) una vez por maquina, lo que anade latencia inicial.
- Almacenamiento: 0,7 GB para el repositorio mas el volumen Allen CCF descargado en el primer uso.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| int-brain-lab/ea-encoder-unit (este) | Autoencoder + GMM jerarquica + contexto | Posicion 3D | Fenotipo y composicion de tipos/subtipos | CC-BY-4.0 | Hugging Face |
| int-brain-lab/ea-encoder-channel | Modelo a nivel de canal del mismo IBL | Senal de canal | Predicciones a nivel de canal | no disponible | Hugging Face |
| Otros atlas electrofisiologicos | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificado en la informacion proporcionada es el modelo a nivel de canal `int-brain-lab/ea-encoder-channel@1.0.0`, que comparte los volumenes de contexto molecular y celular con este modelo pero opera a nivel de canal en lugar de a nivel de unidad. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo predice lo que es estadisticamente esperable en una posicion, no lo que hay en un animal concreto; la variabilidad individual y entre cepas puede ser considerable.
- Las predicciones dependen de la calidad del spike sorting y de la calibracion de la sonda; unidades mal aisladas produciran embeddings poco fiables.
- La asignacion a tipos y subtipos es top-down y jerarquica: un error en el tipo arrastra el subtipo, y los subtipos con pocas unidades de entrenamiento tendran posteriores menos fiables.
- Los tipos celulares son "putativos": no equivalen necesariamente a tipos definidos por transcriptomica, aunque se apoyan en los atlas AGEA y MERFISH.
- La cobertura anatomica depende del data release `2026_W50` del IBL; regiones poco muestreadas tendran predicciones menos robustas.
- La primera ejecucion descarga el volumen Allen CCF (varios cientos de MB) desde internet, lo que puede fallar en entornos sin conectividad.
- Se recomienda fijar `revision="1.0.0"` para garantizar reproducibilidad; omitirla resuelve a `main`, que puede cambiar.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero exige citar ELECTRA, el modelo `int-brain-lab/ea-encoder-unit` version `1.0.0` y el data release `2026_W50`.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo ni tareas lingüisticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/int-brain-lab/ea-encoder-unit
- International Brain Laboratory: https://www.internationalbrainlab.com/
- Modelo a nivel de canal relacionado: https://huggingface.co/int-brain-lab/ea-encoder-channel
