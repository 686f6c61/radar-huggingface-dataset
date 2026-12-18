# 0xlean/spy-lstm-forecast

## Resumen

`0xlean/spy-lstm-forecast` es un experimento reproducible de prediccion de series temporales financieras publicado por el usuario 0xlean. El modelo es una red LSTM pequena (50.497 parametros) entrenada en PyTorch para predecir el cierre ajustado de la sesion siguiente del ETF SPY a partir de los ultimos 60 cierres diarios ajustados. El repositorio incluye pesos congelados en formato safetensors, scripts de entrenamiento e inferencia, y un protocolo de evaluacion prospectiva.

Su relevancia no reside en el rendimiento predictivo, sino en la metodologia: el autor publica una evaluacion retrospectiva honesta en la que el modelo supera por poco a una regla trivial (59/100 aciertos direccionales frente a 54/100 de "siempre bajista"), pero obtiene un error de precio (MAE de 9,84 USD) notablemente peor que simplemente arrastrar el ultimo cierre (5,50 USD). Es un ejemplo de diseno experimental riguroso con auditoria de datos, hashes de artefactos y separacion entre resultados historicos y prospectivos.

El modelo no es un LLM ni un modelo de proposito general: es un predictor numerico de un solo activo, sin capacidades de lenguaje, vision ni tool calling. Su interes para desarrolladores e investigadores es como linea base reproducible y como caso de estudio de evaluacion sin fuga de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas con hidden size 64, dropout 0,2 y cabeza lineal de salida |
| Parametros totales | 50.497 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 60 sesiones diarias de cierre ajustado como ventana de entrada |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo numerico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (con config.json y MANIFEST.json con hashes) |

## Arquitectura y entrenamiento

La arquitectura es una LSTM estandar de dos capas con tamano oculto 64, dropout de 0,2 entre capas y una cabeza lineal que proyecta el estado final a un unico valor escalar: el cierre ajustado previsto para la sesion siguiente. La entrada es una ventana movil de 60 cierres diarios ajustados por dividendos y splits, normalizados con z-score. La media y la desviacion estandar del z-score se ajustaron exclusivamente sobre el segmento de entrenamiento, con fecha de corte el 17 de julio de 2026.

El entrenamiento se realizo sobre historia reconstruida de Yahoo Finance para SPY, con semilla 20261213, optimizador Adam a tasa 0,001, batch size 32 y 10 epocas. El fichero de entrada original se perdio; la auditoria comparo 3.001 sesiones solapadas contra una copia superviviente de los datos posteriores a 2015 y observo una diferencia maxima absoluta de cierre de 0,000183 USD. No se emplearon tecnicas de RLHF, DPO ni decodificacion especulativa, dado que no es un modelo generativo de texto. El paquete excluye los datos de mercado; el evaluador verifica por defecto el SHA-256 del Parquet auditado y los hashes del modelo y la configuracion.

## Capacidades

- Prediccion univariante del cierre ajustado de SPY para la sesion siguiente a partir de 60 cierres previos.
- Inferencia en CPU sin dependencias de datos de mercado para el smoke test sintetico.
- Evaluacion retrospectiva reproducible con verificacion de hashes de datos y artefactos.
- Protocolo prospectivo v2 que fija checkpoint, calendario, metrica y umbral de reporte, con almacenamiento separado de predicciones y resultados en SQLite.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Linea base reproducible para investigacion en prediccion financiera: el modelo sirve como referencia minima contra la que comparar arquitecturas mas complejas (Transformers, SSM, modelos fundacionales de series temporales) bajo el mismo protocolo de evaluacion y las mismas ventanas de datos.
- Auditoria metodologica de experimentos: el repositorio demuestra como separar resultados retrospectivos de prospectivos, verificar hashes de datos y documentar la perdida de ficheros originales, util como plantilla para equipos que publican modelos de investigacion.
- Docencia en evaluacion sin fuga de informacion: el caso ilustra por que una precision direccional del 59 % frente a una regla trivial del 54 % no constituye evidencia solida, y por que un MAE de 9,84 USD frente a 5,50 USD del arrastre del ultimo cierre invalida el uso practico del predictor.
- Integracion en pipelines de investigacion cuantitativa: los scripts de inferencia (`infer_one_day.py`) aceptan Parquet, CSV o listas de cierres, lo que permite encadenar el modelo a un proceso de generacion de caracteristicas en un entorno de backtesting.
- Pruebas de infraestructura de evaluacion prospectiva: el runner del protocolo v2 deriva la siguiente sesion de mercado, valida la ventana de emision y registra predicciones en SQLite, util para validar sistemas de sellado de tiempo antes de desplegar modelos mas costosos.
- Formacion en reproducibilidad de artefactos: el uso de `MANIFEST.json`, hashes SHA-256 y modos explicitos de reconstruccion (`--allow-reconstructed`) sirve como ejemplo de gestion de procedencia de datos en proyectos de ML aplicado.

## Benchmarks y rendimiento

Resultados retrospectivos publicados en la model card sobre una ventana bloqueada de 100 sesiones (del 20 de julio de 2026 al 8 de diciembre de 2026):

| Comparativa retrospectiva | Aciertos direccionales | MAE de precio |
|---|---:|---:|
| LSTM publicado | 59/100 | 9,8391 USD |
| Siempre bajista | 54/100 | no disponible |
| Siempre alcista | 46/100 | no disponible |
| Repetir la direccion de la sesion anterior | 53/100 | no disponible |
| Arrastrar el ultimo cierre | no disponible | 5,4980 USD |

El RMSE de precio del LSTM fue de 12,5163 USD. La ventaja de 5 aciertos sobre "siempre bajista" se descompuso en 16 aciertos exclusivos del LSTM y 11 exclusivos de la regla. Una ejecucion anterior sin semilla fija obtuvo 61/100 sobre las mismas 100 fechas reservadas; ambas puntuaciones comparten ventana de test y cuentan como un unico periodo de evaluacion historica. No hay resultados prospectivos publicados: el repositorio contiene unicamente resultados retrospectivos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (50.497 parametros en precision de entrenamiento); la memoria de inferencia esta dominada por el framework PyTorch, no por el modelo.
- GPU recomendadas: no requiere GPU; la model card lo describe explicitamente como un experimento apto para CPU.
- Cabe en cualquier GPU consumer, incluida una RTX 4090, y tambien en CPU de portatil.
- Opciones de despliegue: ejecucion directa con PyTorch (`code/infer_one_day.py`, `code/smoke_test.py`); no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo y la ventana de 60 pasos, la inferencia de un dia es del orden de milisegundos en CPU, aunque el dato no esta documentado.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Las unicas referencias del propio autor son reglas triviales (siempre bajista, siempre alcista, repetir direccion previa y arrastrar el ultimo cierre), recogidas en la seccion de benchmarks. Como alternativas conceptuales de la misma tarea (prediccion de series temporales financieras) cabria citar modelos fundacionales de series temporales como Chronos o TimesFM, pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo predice un unico activo (SPY) y una unica magnitud (cierre ajustado de la sesion siguiente); no generaliza a otros activos sin reentrenamiento.
- El error de precio es peor que la regla trivial de arrastrar el ultimo cierre (9,84 USD frente a 5,50 USD de MAE), lo que invalida su uso como predictor de precios en produccion.
- La ventaja direccional sobre "siempre bajista" (59 frente a 54) es pequena y se basa en un unico bloque retrospectivo de 100 sesiones; el propio autor indica que aporta evidencia limitada sobre fechas nuevas.
- No hay resultados prospectivos: el protocolo v2 esta definido pero el repositorio solo contiene resultados retrospectivos.
- El fichero de datos original se perdio; la reconstruccion desde Yahoo Finance puede variar por revisiones del proveedor y serializacion Parquet, alterando hashes y resultados numericos.
- El experimento no mide costes de transaccion, rentabilidad de cartera ni rendimiento en trading en vivo.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de sobreinterpretar una precision direccional cercana al azar como senal predictiva.
- Licencia MIT: permite uso comercial, pero el modelo no tiene aplicacion comercial realista dada su precision.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) y el corte de entrenamiento (17 de julio de 2026) son posteriores a la fecha actual; conviene verificar la coherencia temporal de los artefactos antes de reutilizarlos.

## Enlaces

- Hugging Face: https://huggingface.co/0xlean/spy-lstm-forecast
- Experimento original en GitHub: https://github.com/0xstylus-wq/huntsv2/blob/fbf5012cb329dadc57a4533f5a67c62558f23586/simple_lstm_baseline.py
- Codigo de reproduccion: `code/train_repro.py` (en el repositorio)
- Nota tecnica en castellano: `docs/LECCIONES_ES.md`
- Informe tecnico en castellano (PDF): `docs/spy-lstm-informe-tecnico.pdf`
- Auditoria: `docs/AUDIT_REPORT.md`
- Resultados legibles por maquina: `docs/metrics_retrospective.json`
- Protocolo prospectivo v2: `docs/PROSPECTIVE_PROTOCOL.md`
- Metadatos de reconstruccion: `docs/reconstruction_meta.json`
- Pesos: `model/model.safetensors`; configuracion: `model/config.json`; hashes: `MANIFEST.json`
