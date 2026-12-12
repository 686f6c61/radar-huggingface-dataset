# int-brain-lab/ea-decoder-channel-xgboost

## Resumen

El Ephys Atlas region classifier 1.0.0 (Cosmos) es un modelo de clasificacion supervisada basado en XGBoost, desarrollado por el International Brain Laboratory (IBL), que predice la region cerebral de cada canal de registro Neuropixels a partir unicamente de caracteristicas electrofisiologicas, sin necesidad de histologia. El modelo esta entrenado sobre la release de caracteristicas Ephys Atlas `2026_W50` y se distribuye a traves del paquete `ephysatlas` en Hugging Face.

No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un ensamblado de arboles de decision potenciado por gradiente (gradient boosting) con 48 caracteristicas de entrada por canal. Resuelve un problema clasico en neurociencia de sistemas: la asignacion anatomica de electrodos de silicio de alta densidad, tradicionalmente dependiente de reconstruccion histologica post-mortem, que es lenta, costosa y propensa a errores de alineacion.

Su relevancia actual radica en que permite obtener etiquetas anatomicas por canal de forma inmediata y reproducible durante o justo despues de un experimento, con una precision out-of-fold del 59,94 % sobre 13 regiones de la parcelacion Cosmos y 956 inserciones. La licencia CC-BY-4.0 facilita su reutilizacion academica y comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado XGBoost (gradient boosted trees) con transformador de caracteristicas scikit-learn |
| Parametros totales | no disponible (modelo de arboles; el tamano del repo es de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 48 caracteristicas por canal) |
| Tipos de cuantizacion | no disponible (no aplica a XGBoost en este formato) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | XGBoost binario (`.ubj`) para el modelo global; 5 modelos de fold para el modo ensemble |
| Entrada | Tabla indexada por `(pid, channel)`, 48 caracteristicas obligatorias |
| Salida | `predicted_acronym`, `predicted_atlas_id`, `prediction_probability`, `fold_agreement`, columnas `p_<acronym>` por clase |
| Numero de clases | 13 regiones (parcelacion Cosmos) |
| Version / revision | `1.0.0` (tag inmutable); id `2026_W50_Cosmos_immense-celadon-kestrel` |
| Libreria | xgboost, con dependencia de scikit-learn (<1.9) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de arboles XGBoost que opera sobre una tabla de 48 caracteristicas electrofisiologicas agregadas y desruidificadas por canal, producidas por el pipeline de agregacion de Ephys Atlas (`raw_ephys_features_denoised.pqt`). Las unidades estan fijadas por el pipeline (caracteristicas RMS en dB, `spike_count` en log2), de modo que alimentar caracteristicas en bruto o de otra vintage produce predicciones erroneas con alta confianza. El modelo se entrena con 5 folds con particion por insercion (`pid`), de forma que ningun canal de una insercion de test aparece en entrenamiento, y por defecto `predict` promedia los 5 modelos de fold; existe ademas un modelo global entrenado con todos los datos (`model.ubj`), seleccionable con `estimator="global"`, que reduce el coste de inferencia a una quinta parte pero devuelve `fold_agreement` como NaN.

El entrenamiento se realizo sobre 956 inserciones de Neuropixels 1.0 en raton, con cobertura dictada por el mapeo cerebral del IBL, lo que implica infrarrepresentacion de regiones raras. El repositorio registra el entorno de entrenamiento (versiones de xgboost, scikit-learn, numpy, ephysatlas y Python) y la semilla aleatoria en `ephysatlas_model.json`, y el modelo incluye un `selftest()` para verificar que la instalacion reproduce la salida distribuida. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, al no ser un modelo generativo.

## Capacidades

- Clasificacion anatomica por canal de registros Neuropixels en 13 regiones de la parcelacion Cosmos.
- Prediccion a partir exclusivamente de caracteristicas electrofisiologicas, sin histologia ni datos de imagen.
- Salida probabilistica por clase (`p_<acronym>`) y senal de incertidumbre mediante `fold_agreement` (fraccion de folds que votan por la clase ganadora).
- Dos modos de inferencia: ensemble de 5 folds (por defecto) y modelo global (menor coste).
- Verificacion de integridad mediante `selftest()` y validacion de esquema de entrada (lanza error nombrando caracteristicas ausentes).
- Integracion con el ecosistema `ephysatlas` mediante `load_pretrained`, independiente de la familia de modelo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Anotacion anatomica durante experimentos de electrofisiologia: el modelo etiqueta cada canal de una insercion Neuropixels con su region cerebral probable en segundos, permitiendo ajustar el diseno experimental sin esperar a la histologia.
- Sustitucion o priorizacion de la reconstruccion histologica: en estudios con presupuesto limitado, las predicciones con alta `fold_agreement` pueden usarse como etiquetas primarias y reservar la histologia para los canales con baja concordancia entre folds.
- Control de calidad de inserciones: canales con `fold_agreement` bajo o probabilidades repartidas entre regiones adyacentes pueden senalar inserciones mal alineadas o problemas de senal, actuando como filtro automatico.
- Analisis poblacional a gran escala: procesar el archivo completo del IBL (956 inserciones) para agregar estadisticas por region sin coste histologico adicional.
- Estandarizacion entre laboratorios: usar la parcelacion Cosmos como referencia comun para comparar resultados entre rigs y experimentos, dado que la salida sigue identificadores Allen (`predicted_atlas_id`).
- Docencia y prototipado: el ejemplo incluido en `example/features_sample.parquet` permite ejecutar el modelo sin acceso a datos brutos ni a S3, util para cursos y pruebas de pipeline.
- Integracion en pipelines de analisis reproducibles: fijando `revision="1.0.0"` y verificando con `selftest()`, el modelo puede incorporarse a flujos automatizados de procesamiento de Neuropixels con garantias de reproducibilidad.

## Benchmarks y rendimiento

| Metrica | Valor | Detalle |
|---|---|---|
| Precision out-of-fold agrupada | 0,5994 | 13 regiones Cosmos, 956 inserciones, particion por `pid` |
| Metodo de evaluacion | Un fold por canal | El fold que dejo fuera el canal; el ensemble de 5 folds suele ser marginalmente mejor, por lo que la cifra es conservadora |
| Matriz de confusion | `confusion_matrix.png` | Incluida en el repositorio |

No se han publicado resultados comparativos frente a otros clasificadores de region cerebral en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: XGBoost no requiere GPU; el modelo completo ocupa 0,2 GB en disco y cabe holgadamente en memoria RAM de cualquier equipo moderno.
- Memoria RAM estimada: inferior a 2 GB para cargar los 5 modelos de fold y procesar tablas de decenas de miles de canales.
- GPU: no necesaria ni soportada de forma nativa por el flujo descrito; no se documentan aceleraciones.
- Despliegue: paquete Python `ephysatlas` con `load_pretrained`; dependencias xgboost y scikit-learn (<1.9). No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modo `estimator="global"` reduce el coste de inferencia a una quinta parte respecto al ensemble.
- Requisito adicional: para calcular las caracteristicas de entrada desde datos brutos se necesitan `ibllib` / `ibl-neuropixel` y acceso a los datos alojados por el IBL.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros clasificadores de region cerebral comparables ni resultados frente a alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con Neuropixels 1.0 en raton; la transferencia a NP2, otras especies u otros rigs no esta validada.
- Cobertura sesgada por el mapeo cerebral del IBL: las regiones raras estan infrarrepresentadas y su precision sera previsiblemente menor.
- Cosmos es una parcelacion gruesa; las predicciones son por canal y sin regularizacion espacial, por lo que canales vecinos pueden discrepar.
- Las inserciones con desalineacion conocida se excluyeron del entrenamiento, lo que puede reducir la robustez ante ese tipo de error en produccion.
- Alimentar caracteristicas en bruto, de otra vintage o con unidades distintas produce "confident nonsense"; es imprescindible usar la tabla `2026_W50` y ejecutar `selftest()`.
- La revision `main` cambia cuando se publica una nueva vintage de caracteristicas; cualquier resultado publicado debe fijar `revision="1.0.0"`.
- scikit-learn 1.9 rompe `OneToOneFeatureMixin.get_feature_names_out`; se requiere version inferior a 1.9.
- El modelo global y el ensemble discrepan en una fraccion pequena de canales; conviene elegir un modo por analisis y no mezclarlos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion al International Brain Laboratory Ephys Atlas; no se documentan restricciones adicionales.
- Riesgo de alucinacion no aplica (modelo discriminativo), pero si de sobreconfianza en regiones fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/int-brain-lab/ea-decoder-channel-xgboost
- International Brain Laboratory: https://www.internationalbrainlab.com/
