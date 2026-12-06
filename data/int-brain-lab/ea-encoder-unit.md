# int-brain-lab/ea-encoder-unit

## Resumen

ELECTRA unit-level model 0.0.1 es un modelo cientifico desarrollado por el International Brain Laboratory (IBL) que predice, dada una posicion tridimensional en el cerebro, que tipos de neuronas cabe esperar registrar con una sonda Neuropixels en esa localizacion y que fenotipo de forma de onda presentarian. No es un modelo de lenguaje: es un encoder multimodal con un modelo generativo jerarquico encima, empaquetado como artefacto PyTorch con dependencias en joblib y NumPy. Forma parte de ELECTRA, el Electrophysiological Reference Atlas del IBL, y se entreno sobre 70 564 unidades spike-sorted del data release `2026_W42`.

El modelo resuelve un problema concreto de la electrofisiologia de sistemas: al planificar un experimento o interpretar un registro, el investigador necesita una referencia previa de la composicion celular esperada en cada coordenada del atlas. ELECTRA convierte esa pregunta en una prediccion cuantitativa, devolviendo pesos de mezcla sobre 30 tipos celulares putativos (hasta 300 subtipos) y 10 caracteristicas interpretables de la forma de onda.

La relevancia es doble: por un lado ofrece una linea base reproducible y versionada (tag inmutable `0.0.1`) para el analisis de registros Neuropixels; por otro, su diseno es inusual en el ecosistema de Hugging Face, ya que la entrada es una coordenada espacial y no texto, y el "conocimiento" del modelo incluye los propios puntos de entrenamiento como parte del artefacto (readout de miembros). El repositorio ocupa 0,7 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder multimodal (waveform, ACG, STPC) + mezcla gaussiana jerarquica + dos redes de contexto + readout de miembros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (la entrada es una posicion x, y, z; no hay contexto secuencial) |
| Tipos de cuantizacion | no disponible (artefacto PyTorch/joblib, no orientado a cuantizacion de inferencia) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `autoencoder.pt`, `context_weights_types.pt`, `context_weights_subtypes.pt` (PyTorch); `types_gmm.joblib`, `subtypes_gmm.joblib`, `shared_latent_scaler.joblib`, `context_transform.joblib` (joblib); `members.npz`, `subtype_parent.npy`, `agea_vol_pca.npy`, `merfish_vol_pca.npy` (NumPy) |

## Arquitectura y entrenamiento

El modelo se organiza en cuatro etapas encadenadas. La primera es un autoencoder multimodal que embebe cada unidad en un espacio latente de 60 dimensiones a partir de tres modalidades: la forma de onda multicanal, el autocorrelograma 3D y el acoplamiento poblacional (population coupling). Ese vector latente constituye el "fenotipo" de la unidad. La segunda etapa es una mezcla gaussiana jerarquica sobre los latentes estandarizados: 30 tipos celulares putativos, cada uno dividido en hasta 10 subtipos (300 en total), con asignacion top-down (primero el tipo mas probable, luego el subtipo mas probable dentro de ese tipo), de modo que el subtipo asignado siempre pertenece al tipo.

La tercera etapa introduce el contexto anatomico: los pesos de los subtipos dependen del contexto molecular y celular en la posicion consultada, tomado de volumentes PCA de los atlas molecular y celular (`agea_vol_pca.npy` y `merfish_vol_pca.npy`, los mismos volumentes congelados que usa el modelo a nivel de canal `int-brain-lab/ea-encoder-channel@0.0.1`). Una red predice los pesos de tipo y una segunda predice las proporciones de subtipos dentro de cada tipo. La cuarta etapa es un readout de miembros que proyecta el modelo a 10 caracteristicas interpretables de la forma de onda: `depolarisation_slope`, `recovery_slope`, `repolarisation_slope`, `spatial_spread_um`, `tip_val`, `spike_width_secs`, `predepolarisation_width_secs`, `spike_amplitude`, `peak_to_trough_ratio_log` y `polarity`. Cada subtipo queda representado por sus unidades de entrenamiento, ponderadas por su posterior.

El entrenamiento se realizo sobre 70 564 unidades spike-sorted del release `2026_W42` del IBL. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo etapas de refinamiento tipo RLHF o DPO (no aplicables en este dominio). El repositorio incluye `split.json` (particion train/probe), `config.json`, `preprocessing/unit_stats.npz` y `results/` con resumenes de evaluacion en held-out, ademas de `ephysatlas_model.json`, que registra el entorno de entrenamiento y la semilla aleatoria. El dataset por unidad (formas de onda, ACGs, posiciones) no se distribuye en el repo: permanece en IBL S3 y solo es necesario para reentrenar o reproducir analisis a escala de atlas.

## Capacidades

- Prediccion de composicion celular putativa en una coordenada del cerebro: `mixture_weights(df, level="type")` devuelve los pesos de los 30 tipos; sin `level` devuelve los subtipos.
- Prediccion del fenotipo esperado de forma de onda en una posicion: `predict(df)` genera una columna `pred_<feature>` por cada una de las 10 caracteristicas interpretables.
- Embedding de unidades propias: `encode(waveform, acg, stpc)` proyecta registros del usuario al latente de 60 dimensiones.
- Asignacion de unidades a tipo y subtipo putativos: `assign(z)` sobre el latente.
- Muestreo de unidades de entrenamiento en una posicion: `sample(df, n_samples=16)` devuelve unidades reales ponderadas, util para analisis de sensibilidad y para construir distribuciones empiricas.
- Verificacion de instalacion: `selftest()` reproduce las salidas empaquetadas sin requerir cuenta del IBL.
- Integracion con el flujo de analisis del IBL mediante el paquete `ephysatlas` y carga de pesos con `load_pretrained`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo generativo de lenguaje.

## Casos de uso

- Planificacion de experimentos Neuropixels: antes de implantar una sonda, se consultan las coordenadas previstas y `mixture_weights` devuelve la composicion de tipos celulares esperada, lo que permite elegir trayectorias con mayor probabilidad de registrar las poblaciones de interes.
- Control de calidad de registros: dada la posicion de un electrodo y las formas de onda observadas, se compara el fenotipo predicho por `predict` con el medido para detectar desviaciones que sugieran mala localizacion o deriva del tejido.
- Anotacion asistida de unidades: `encode` + `assign` proporciona una etiqueta putativa de tipo y subtipo para cada unidad spike-sorted, util como prior en pipelines de curation manual.
- Analisis de composicion por region: agregando `mixture_weights` sobre una malla de posiciones se obtiene un mapa de proporciones celulares por estructura, reutilizable en estudios comparativos entre animales o laboratorios.
- Estandarizacion entre laboratorios: al ser un artefacto versionado con tag inmutable y `selftest`, sirve como referencia comun para que distintos grupos comparen sus registros contra la misma linea base.
- Generacion de datos sinteticos plausibles: `sample` permite extraer unidades de entrenamiento representativas de una posicion para simulaciones, aumento de datos o validacion de metodos de clasificacion.
- Docencia y formacion en electrofisiologia: el modelo hace explicita la relacion entre coordenada anatomica, contexto molecular y fenotipo de forma de onda, lo que facilita demostraciones cuantitativas en cursos de neurociencia de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un directorio `results/` con resumenes de evaluacion en held-out generados por los autores, pero sus cifras no se detallan en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 0,7 GB, pero el desglose por componente no se publica; buena parte del tamano corresponde a `members.npz` y a los volumentes PCA de contexto.
- GPU recomendadas: no disponible. El modelo es pequeno en comparacion con modelos generativos y la inferencia consiste en un forward del autoencoder mas operaciones de mezcla gaussiana y busquedas sobre los miembros; una GPU consumer reciente es suficiente en la practica, aunque no hay cifras publicadas.
- Cabe en GPU consumer: si, con alta probabilidad, dado el tamano del artefacto; no se especifica el minimo de VRAM.
- Opciones de despliegue: el camino soportado es el paquete Python `ephysatlas` con `load_pretrained("int-brain-lab/ea-encoder-unit", revision="0.0.1")`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Nota operativa: la primera ejecucion descarga el volumen Allen CCF (publico, sin cuenta, varios cientos de MB) al construir el `AllenAtlas` para muestrear el contexto. Conviene precalentar ese paso en entornos sin salida a internet o con almacenamiento efimero.

## Comparativa con modelos similares

| Modelo | Entrada | Salida | Unidades de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| int-brain-lab/ea-encoder-unit | Posicion (x, y, z) | Pesos de tipo/subtipo y 10 features de waveform | 70 564 | CC-BY-4.0 | Hugging Face |
| int-brain-lab/ea-encoder-channel | Posicion (x, y, z) | Prediccion a nivel de canal | no disponible | no disponible | Hugging Face |
| Otros modelos de referencia electrofisiologica | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificable en la informacion disponible es el modelo hermano a nivel de canal, `int-brain-lab/ea-encoder-channel@0.0.1`, que comparte los volumentes de contexto congelados pero opera sobre canales en lugar de unidades spike-sorted. No se dispone de datos para comparar parametros, contexto ni rendimiento con alternativas de otros grupos.

## Limitaciones y advertencias

- El modelo predice composicion esperada, no verdad fundamental: los tipos y subtipos son putativos y derivados de un clustering no supervisado sobre latentes, no de identificacion molecular directa.
- Dependencia fuerte de la cobertura del dataset: las predicciones son fiables en regiones bien muestreadas por el release `2026_W42` del IBL y menos fiables en zonas con pocas unidades, donde el readout de miembros queda dominado por pocos puntos.
- Los volumentes de contexto molecular y celular estan congelados; actualizaciones de los atlas AGEAs o MERFISH no se reflejan hasta una nueva version del modelo.
- La primera ejecucion requiere descargar el volumen Allen CCF; en entornos aislados o con almacenamiento efimero esto puede fallar o ralentizar el arranque.
- El dataset por unidad no se distribuye: reproducir el entrenamiento o los analisis a escala de atlas exige acceso a IBL S3.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero obliga a citar ELECTRA, el modelo `int-brain-lab/ea-encoder-unit` version `0.0.1` y el data release `2026_W42`. Conviene revisar los terminos de los datos subyacentes del IBL, que no se incluyen en el repo.
- No apto para decisiones clinicas ni para diagnostico: es una herramienta de investigacion sobre registros preclinicos de roedores.
- No es un modelo de lenguaje: no procesa texto, no admite prompts y no tiene capacidades de razonamiento general, codigo ni matematicas.
- Recomendacion de reproducibilidad: fijar siempre `revision="0.0.1"`; omitirla resuelve a `main`, que puede cambiar y romper comparaciones entre ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/int-brain-lab/ea-encoder-unit
- International Brain Laboratory: https://www.internationalbrainlab.com/
- Modelo hermano a nivel de canal: https://huggingface.co/int-brain-lab/ea-encoder-channel
- Paquete `ephysatlas` (referenciado en el quickstart; URL no disponible en la informacion proporcionada)
- Paper de ELECTRA (no disponible en la informacion proporcionada)
- Repositorio de codigo del IBL (no disponible en la informacion proporcionada)
