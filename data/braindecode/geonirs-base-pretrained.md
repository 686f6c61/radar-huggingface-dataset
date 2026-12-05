# braindecode/geonirs-base-pretrained

## Resumen

GeoNIRS-Base es un modelo fundacional de codificador para espectroscopia funcional de infrarrojo cercano (fNIRS), desarrollado por Zongsheng Li, Shengyuan Zhu, Zimo Zhang, Hanyao Li, Shengming Wang y Quanying Liu, y publicado en el repositorio `braindecode/geonirs-base-pretrained`. No es un modelo de lenguaje: procesa senales neuroimagen de oxihemoglobina (HbO) y desoxihemoglobina (HbR) para producir representaciones latentes reutilizables en tareas descendentes de decodificacion cerebral. Resuelve el problema de la heterogeneidad en fNIRS (distintos montajes de optodos, canales y geometrias) mediante un codificador consciente de la geometria del cuero cabelludo.

La arquitectura combina un compresor de canales, proyecciones por cromoforo y un transformer con embedding de posicion temporal y geometrico; el checkpoint liberado contiene unicamente el codificador (4.443.456 parametros), sin las cabezas de clasificacion ni los decodificadores de preentrenamiento. Se preentreno sobre 8 conjuntos de datos que suman 383,30 horas de senal fNIRS.

Es relevante porque ofrece un punto de partida preentrenado y verificable (equivalencia bit a bit con el checkpoint original de los autores) para investigacion en interfaces cerebro-computador y neurociencia, integrado en la libreria braindecode. El modelo se distribuye con licencia "other" y sin fichero de licencia en el repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con compresor de canales, proyecciones por cromoforo (HbO/HbR) y embeddings de posicion temporal y geometrica |
| Parametros totales | 4.443.456 (solo codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de hasta 150 muestras (30 s a 5 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other (sin fichero de licencia en el repositorio de origen) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de GeoNIRS de Li et al. (2026): un codificador que recibe pares HbO/HbR en µmol/L remuestreados a 5 Hz, con cada cromoforo estandarizado (z-score) por registro sobre todos sus canales y muestras validas. La informacion de los optodos (posiciones de fuente y detector, almacenadas en `loc[3:9]` de MNE) alimenta un modulo geometrico que condiciona las representaciones, de modo que el modelo puede manejar montajes heterogeneos sin reentrenamiento especifico por configuracion. El compresor de canales reduce la dimensionalidad antes de las proyecciones internas (`projection_dims=[128, 96]`), y el transformer opera sobre tokens temporales con un embedding de posicion de 15 filas (hasta 150 muestras).

El preentrenamiento se realizo sobre 8 conjuntos de datos (383,30 h en total: on006459, on006460, InterGenSynch, on007473, on007463, on006377, on007719, on007714 y on006545), con dos decodificadores auxiliares (`hbo_to_hbr_decoder` y `hbr_to_hbo_decoder`) que no forman parte de esta release. La conversion desde el checkpoint original elimina esos decodificadores, renombra 6 tensores del compresor de canales y conserva los 205 restantes sin cambios, con equivalencia bit a bit verificada en 60 de 60 comparaciones (diferencia maxima absoluta 0,0). No se documentan detalles sobre RLHF/DPO ni sobre la composicion exacta del dataset mas alla de la lista de identificadores.

## Capacidades

- Extraccion de caracteristicas latentes a partir de senales fNIRS crudas (HbO y HbR), con salida mediante `return_features=True`.
- Manejo de montajes heterogeneos gracias al modulo geometrico basado en posiciones de fuente y detector.
- Tolerancia a muestras faltantes: un valor NaN marca una muestra ausente y el modelo gestiona la mascara de canales (`ch_mask`).
- Soporte de pooling configurable (`pool="mean_std"`, entre otros) para agregar la secuencia de tokens.
- Adaptacion a tareas descendentes mediante fine-tuning o linear probe sobre el codificador congelado.
- Clasificacion binaria o multiclase configurable a traves de `n_outputs` (la cabeza se construye segun `n_times` y `n_outputs`).
- No dispone de tool calling, capacidades de agente, vision, audio ni generacion de texto.

## Casos de uso

- Decodificacion de intencion motora en interfaces cerebro-computador: el codificador preentrenado se puede afinar sobre senales fNIRS de sujetos nuevos para clasificar tareas motoras, aprovechando las 383,30 h de preentrenamiento y la tolerancia a montajes distintos.
- Deteccion de estados cognitivos (carga mental, atencion sostenida): con ventanas de 30 s a 5 Hz, el modelo produce representaciones que alimentan clasificadores ligeros en estudios de neuroergonomia.
- Investigacion clinica en dolor: el linear probe sobre DS19 (intensidad de dolor, ds005777) alcanza un macro-F1 de 0,5304 en la reimplementacion de braindecode, lo que sirve como linea base reproducible para replicaciones.
- Analisis de conectividad y sincronia interpersonal: los datasets InterGenSynch y otros del preentrenamiento permiten usar el codificador como extractor de caracteristicas en estudios de hiperscanning.
- Estandarizacion de pipelines de analisis fNIRS: al integrarse en braindecode, el modelo se puede encadenar con utilidades de preprocesado de MNE para construir flujos reproducibles en laboratorio.
- Prototipado rapido de clasificadores con linear probe: con el codificador congelado y una regresion logistica se obtienen resultados cercanos al pipeline completo de los autores (macro-F1 0,7039 frente a 0,7000 en DS42), lo que reduce coste computacional en fases exploratorias.
- Docencia y validacion metodologica: el modelo y el script `convert.py` permiten verificar la equivalencia numerica con el checkpoint original, util para cursos de neuroimagen computacional.

## Benchmarks y rendimiento

Evaluacion del linear probe sobre el codificador congelado, con los pliegues y semillas del paper. "Pipeline de los autores" es GeoNIRS@81f8995 ejecutado de extremo a extremo; "braindecode" es la reimplementacion del probe sobre el mismo codificador.

| Tarea | Metrica | Paper | Pipeline de los autores | braindecode |
|---|---|---|---|---|
| DS42 (modo de accion, ds005935) | macro-F1 | 0,7018 | 0,7000 | 0,7039 |
| DS42 (modo de accion, ds005935) | AUROC | 0,7840 | 0,7840 | 0,7840 |
| DS19 (intensidad de dolor, ds005777) | macro-F1 | 0,5598 | 0,5599 | 0,5304 |
| DS19 (intensidad de dolor, ds005777) | AUROC | 0,5683 | 0,5687 | 0,5549 |

Ambas implementaciones construyen las mismas ventanas (1628 y 1190 respectivamente) y el codificador de braindecode reproduce exactamente las caracteristicas de los autores.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para el codificador de 4,44 M de parametros; el peso de los tensores es de unos 18 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050 o superiores; tambien es viable en CPU para inferencia por lotes.
- Cabe en cualquier GPU de consumo actual y en entornos integrados con suficiente memoria.
- Opciones de despliegue: PyTorch nativo a traves de `braindecode.models.GeoNIRS.from_pretrained`, con soporte de CPU y CUDA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio paper cita GeoNIRS@81f8995 como implementacion de referencia, pero no se aportan metricas de otros modelos fundacionales de fNIRS (por ejemplo, variantes de BRAINWAV2VEC o modelos especificos de EEG) para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoNIRS-Base (este) | 4,44 M (codificador) | 150 muestras | other | Hugging Face |
| GeoNIRS@81f8995 (autores) | no disponible | 150 muestras | sin licencia | GitHub |
| Alternativas fNIRS | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint liberado contiene solo el codificador: la cabeza de clasificacion (`final_layer`) debe construirse y entrenarse; no es utilizable directamente sin fine-tuning o linear probe.
- La licencia es "other" y el repositorio de origen no incluye fichero de licencia, lo que genera incertidumbre sobre el uso comercial; se recomienda contactar con los autores antes de cualquier explotacion industrial.
- El modelo esta disenado exclusivamente para fNIRS con pares HbO/HbR a 5 Hz y ventanas de hasta 150 muestras; entradas con otras frecuencias, cromoforos o longitudes requieren remuestreo y pueden degradar el rendimiento.
- La calidad depende de la informacion geometrica de los optodos (`chs_info`); montajes sin posiciones validas o con metadatos incorrectos pueden producir representaciones poco fiables.
- Los resultados en DS19 son moderados (AUROC 0,5549-0,5687), lo que sugiere baja senal discriminativa en tareas de dolor con este protocolo; no debe extrapolarse a aplicaciones clinicas sin validacion.
- No se documentan sesgos demograficos ni de otro tipo, pero los datasets de preentrenamiento no se describen en detalle, lo que impide evaluar su representatividad.
- No apto para generacion de texto, razonamiento linguistico ni tareas multimodales.
- Riesgo de sobreajuste en fine-tuning con pocos sujetos, dado el reducido tamano del codificador y la variabilidad inter-sujeto inherente a fNIRS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/braindecode/geonirs-base-pretrained
- Documentacion de `braindecode.models.GeoNIRS`: https://braindecode.org/stable/generated/braindecode.models.GeoNIRS.html
- Repositorio original GeoNIRS (commit 81f8995): https://github.com/GeoNIRS/GeoNIRS/tree/81f8995e5c3aa6b70e55812b194fc04e4e7ea5b7/checkpoint
- Paper: Li, Z. et al. (2026). GeoNIRS: Geometry-Aware Pretraining for Heterogeneous fNIRS Representation Learning. arXiv:2610.17845
- Proyecto braindecode: https://braindecode.org
