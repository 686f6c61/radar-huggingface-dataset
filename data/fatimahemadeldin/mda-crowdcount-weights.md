# FatimahEmadEldin/mda-crowdcount-weights

## Resumen

El repositorio `FatimahEmadEldin/mda-crowdcount-weights` no contiene un modelo fundacional unico, sino el conjunto completo de pesos entrenados para la competicion de Kaggle *MDA Ethical AI (KAUST Academy)*, centrada en el recuento de personas en la plaza de la Mezquita del Profeta en Medina a partir de trece camaras que cuentan cada minuto. El autor publica los artefactos de un sistema de ensamblado heterogeneo: modelos de gradient boosting (LightGBM y CatBoost) por tipo de hueco, ajustes finos de Chronos-2 como predictor y rellenador de huecos, un TabPFN v2 ajustado y experimentos de imputacion profunda con PyPOTS.

La tarea oculta cuatro tipos de huecos sobre dos dias de prueba: prediccion a 1-15 minutos tras un corte, huecos de 5-20 minutos, una camara completamente oscura durante todo el dia y esa misma camara oscura tras un corte. La metrica es el error absoluto agregado relativo a la referencia del anfitrion (1.0 equivale al baseline del organizador, menor es mejor). El sistema final alcanzo 0.753 en la tabla privada (sabado) y 0.621 en la publica (viernes).

El interes del repositorio es metodologico mas que de modelo individual: documenta un pipeline de ensamblado con pesos fijos por tipo de hueco, validacion pre-registrada de cambios y una separacion estricta entre modelos de produccion y experimentos post-plazo. El tamano del repositorio (30.6 GB) esta dominado por los checkpoints de Chronos-2 ajustados (28.2 GB en `chronos2_ft/`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado heterogeneo: LightGBM y CatBoost (GBDT), Chronos-2 ajustado (forecaster serie temporal), TabPFN v2 ajustado, PyPOTS (imputacion profunda, experimental) |
| Parametros totales | no disponible (no se publican recuentos por componente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de cada componente; no se especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors para Chronos-2 y TabPFN; modelos GBDT en texto `.txt` y `.cbm`) |
| Idiomas soportados | no disponible (tarea numerica de series temporales, sin procesamiento de lenguaje) |
| Licencia | `other` / `mixed-see-card` (licencia mixta, ver model card) |
| Formato de pesos | safetensors + config.json (Chronos-2, TabPFN); `.txt` (LightGBM); `.cbm` (CatBoost); `.pkl` (predicciones y banco de validacion) |

## Arquitectura y entrenamiento

El sistema no es un transformer unico sino un ensamblado por tipo de hueco. Para `forecast` combina LightGBM al 10%, Chronos-2 ajustado (`chronos2_ft/ft_mixup*`) al 12.5%, un trio zero-shot (Chronos-2, TimesFM-2.5, Moirai-2) al 37.5% y TabPFN v2 al 40%. Para `missing` usa GBM al 40%, TabPFN al 40% y el rellenador de huecos Chronos-2 (`chronos2_ft/imp_v1`) al 20%. Para `hidden` promedia seis generaciones preentrenadas de TabPFN (v2, 2.5, 2.6, 3, 3.5, auto) mas un ritmo de franjas de 20 minutos del Rawdah. Para `hidden-future` emplea solo GBM: 10 semillas de LightGBM y 3 de CatBoost. Todos los GBM usan objetivo L1 y TabPFN predice su mediana, alineados con la metrica de error absoluto.

El ajuste fino de Chronos-2 se organiza por run y por fold (dia de grabacion), con checkpoints en `chronos2_ft/<run>/<fold>/` cargables mediante `Chronos2Pipeline.from_pretrained` (chronos-forecasting >= 2.3). Los modelos GBM se guardan por tipo de hueco, grabacion, camara y semilla. El autor documenta un proceso de validacion pre-registrado: cada cambio de sabado debia superar la produccion en mas de 0.01 en la media del ensayo de rehearsal y en la mayoria de celdas; solo uno (G61) se adopto en la seleccion 1, mientras que otros (G45, G76, G77, G78b) se usaron solo en la seleccion 2. No se detalla el volumen de datos de entrenamiento ni la composicion exacta del dataset mas alla de las trece camaras y los dos dias de prueba.

## Capacidades

- Prediccion de series temporales multivariantes a corto plazo (1-15 minutos) sobre datos de conteo por minuto de trece camaras.
- Relleno de huecos de 5-20 minutos en series temporales con contexto del resto del dia y de todas las camaras.
- Imputacion de una camara completamente ausente durante un dia entero a partir de las demas camaras.
- Prediccion de la camara oscura tras un corte usando unicamente filas hasta el corte.
- Modelado de estacionalidad intradia (ritmo de franjas de 20 minutos del Rawdah en el tipo `hidden`).
- Ensamblado con pesos fijos por tipo de hueco y objetivo L1 alineado con la metrica de error absoluto.
- Experimentos de imputacion profunda con PyPOTS (no forman parte de la produccion).
- No soporta tool calling, agentes, vision ni procesamiento de lenguaje natural: es un sistema numerico de forecasting.

## Casos de uso

- Gestion de aforo en recintos religiosos: el sistema estima el conteo por minuto en trece puntos de la plaza y permite anticipar picos a 15 minutos, util para planes de evacuacion y refuerzo de personal.
- Relleno de series con sensores caidos: el rellenador Chronos-2 (`imp_v1`) reconstruye huecos de 5-20 minutos en el registro historico sin intervencion manual, manteniendo la continuidad de los datos para analisis posteriores.
- Tolerancia a fallo de una camara: el modo `hidden` reconstruye el conteo de una camara oscura todo el dia a partir de las doce restantes, lo que permite mantener la cobertura analitica ante averias.
- Planificacion de recursos en eventos multitudinarios: la prediccion a corto plazo tras un corte sirve para decidir despliegues de seguridad y sanitarios en franjas de alta afluencia.
- Benchmark metodologico de ensamblado: el repositorio sirve como referencia reproducible de como combinar GBDT, TabPFN y modelos fundacionales de series temporales con pesos fijos y validacion pre-registrada.
- Investigacion en imputacion de series: los modelos PyPOTS y el banco de validacion `bank_v2.pkl` permiten comparar tecnicas de imputacion profunda frente a GBDT y TabPFN bajo la misma metrica.
- Auditoria de competiciones: los scripts de construccion (`build_v67.py`, `build_v68hedge.py` a `build_v71hedge.py`) documentan como se genero cada envio y que cambios superaron el umbral de rehearsal.

## Benchmarks y rendimiento

| Envio | Construido por | Publico (viernes) | Privado (sabado) |
|---|---|---|---|
| `v67s10final` (seleccion 1) | `scripts/build_v67.py` | 0.621 | 0.777 |
| `v71hedge` (seleccion 2) | `build_v68hedge.py` → `v69hedge` → `v70hedge` → `build_v71hedge.py` | 0.621 | 0.753 |

Kaggle conserva la mejor de las dos selecciones, por lo que la puntuacion privada final es 0.753. La metrica es la media sobre los cuatro tipos de hueco de (suma de errores absolutos / suma de la referencia del anfitrion), con 1.0 igual al baseline del organizador. No se publican resultados desagregados por tipo de hueco ni comparaciones con otros equipos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del componente. Los checkpoints de Chronos-2 ajustado suman 28.2 GB en disco y TabPFN v2 ajustado 1.7 GB; los GBM (1.6 GB) se ejecutan en CPU.
- GPU recomendadas: no especificadas por el autor; para cargar Chronos-2 via `Chronos2Pipeline` se requiere una GPU con memoria suficiente para el checkpoint correspondiente (no cuantificado en la model card).
- Cabe en GPU de consumo: no confirmado; los GBM y TabPFN son ligeros, pero los checkpoints Chronos-2 ajustados pueden exceder la VRAM de tarjetas consumer segun el checkpoint.
- Opciones de despliegue: `chronos-forecasting >= 2.3` con `Chronos2Pipeline.from_pretrained` para Chronos-2; `run.py gbm --config configs/v10.yaml --infer` del repositorio GitHub para los GBM; descarga selectiva con `snapshot_download` y `allow_patterns`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mda-crowdcount-weights | Ensamblado GBDT + Chronos-2 + TabPFN | no disponible | no disponible | mixta (`other`) | Hugging Face, 30.6 GB |
| Chronos-2 (zero-shot) | Forecaster serie temporal | no disponible | no disponible | segun modelo base | usado como componente |
| TimesFM-2.5 (zero-shot) | Forecaster serie temporal | no disponible | no disponible | segun modelo base | usado como componente |
| Moirai-2 (zero-shot) | Forecaster serie temporal | no disponible | no disponible | segun modelo base | usado como componente |
| TabPFN v2 | Prior-fitted network tabular | no disponible | no disponible | segun modelo base | usado como componente y ajustado |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; los modelos de la tabla son componentes internos del ensamblado, no alternativas evaluadas de forma independiente.

## Limitaciones y advertencias

- Especifico de un dominio: entrenado para trece camaras de la plaza de la Mezquita del Profeta en dos dias concretos (18 y 19 de septiembre); la generalizacion a otros recintos o fechas no esta validada.
- Sin capacidades de lenguaje, vision ni agentes: no es un modelo de proposito general.
- Licencia mixta (`other` / `mixed-see-card`): es necesario revisar la model card y las licencias de los modelos base (Chronos-2, TabPFN, TimesFM, Moirai, LightGBM, CatBoost) antes de cualquier uso comercial.
- Los archivos `.pkl` pueden ejecutar codigo al cargarse; el autor advierte de cargarlos solo desde este repositorio y con el codigo del GitHub.
- Las selecciones finales no son modelos reentrenados: los scripts de construccion ensamblan predicciones de versiones anteriores y las carpetas `models/<name>/` solo contienen la comprobacion de formato; reproducir requiere `data/cache/bank_v2.pkl` en la ruta correspondiente del checkout.
- Riesgo de sobreajuste a la metrica de competicion: los pesos y umbrales de rehearsal estan optimizados para el error absoluto relativo del anfitrion, no necesariamente para otras funciones de coste.
- No se documentan sesgos, tasas de alucinacion ni cobertura linguistica porque la tarea es numerica.
- El rendimiento privado (0.753) procede de un unico dia de evaluacion (sabado); la varianza entre dias no se reporta.

## Enlaces

- Hugging Face: https://huggingface.co/FatimahEmadEldin/mda-crowdcount-weights
- GitHub: https://github.com/astral-fate/mda-crowdcount
- Informe tecnico (PDF): https://github.com/astral-fate/mda-crowdcount/blob/main/docs/paper/main.pdf
- Competicion Kaggle: https://www.kaggle.com/competitions/mda-ethical-ai-kaust-academy
- Documentacion de modelos post-plazo: `docs/handoff/09_post_deadline_models.md` (en el repositorio GitHub)
