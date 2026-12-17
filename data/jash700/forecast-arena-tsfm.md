# Jash700/forecast-arena-tsfm

## Resumen

`Jash700/forecast-arena-tsfm` es un transformer decoder-only de muy pequeno tamano (446.520 parametros) desarrollado por el autor Jash700 dentro del proyecto Forecast Arena, orientado a la prediccion de precios horarios del mercado day-ahead de electricidad en Alemania. El modelo recibe como entrada las ultimas 21 jornadas completas de precios horarios y devuelve cuantiles de los 24 precios de la jornada siguiente en EUR/MWh. Es un modelo de evaluacion, no el registro en produccion del proyecto.

Su relevancia es metodologica: sirve como comparacion controlada frente a un modelo LightGBM de regresion cuantilica sobre los mismos dias de test, con pre-registro publico y trazabilidad de hashes. Con solo 446.520 parametros y un entrenamiento de 4,24 minutos en CPU, obtiene una perdida pinball de perfil de 7,262 frente a 8,299 de LightGBM en 320 dias de test, lo que ilustra que un transformer diminuto puede ser competitivo en una serie univariante bien acotada.

No es un modelo de proposito general: no tiene capacidades de lenguaje, vision ni tool calling, y su ambito se limita a una unica serie temporal (precios spot alemanes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 446.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 21 dias completos de precios horarios (504 horas de entrada); salida de 24 horas |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, sin capacidad linguistica) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json` de tamano |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only pequeno escrito especificamente para el proyecto. La profundidad se infiere del state dict (numero de bloques en `blocks.*`) y el codigo de carga construye `TSModel(Config(depth=...))` a partir de esa cuenta. Incluye un flag `use_calendar` para incorporar informacion de calendario, activado en la carga de ejemplo. El pipeline es de prediccion cuantilica: la salida son cuantiles de los 24 precios horarios del dia siguiente, no una prediccion puntual.

El entrenamiento se estructuro en tres etapas (pretrain, mid-train, post-train) con seleccion de checkpoints unicamente sobre dias de validacion. El corpus es una unica serie (precios horarios day-ahead alemanes), de modo que el pretrain es auto-supervisado de prediccion del dia siguiente sobre el split de train, no un corpus multi-fuente. El entrenamiento completo se ejecuto en CPU en 4,24 minutos. Los datos provienen de Bundesnetzagentur / SMARD.de bajo CC BY 4.0, con estadisticas diarias calculadas por el propio proyecto.

## Capacidades

- Prediccion cuantilica de series temporales: devuelve cuantiles de 24 pasos horarios a partir de 21 dias de contexto.
- Modelado de estacionalidad diaria y semanal mediante el contexto de 21 dias y el flag de calendario.
- Evaluacion comparativa frente a baselines (LightGBM, persistencia, last_week, climatologia) bajo una misma metrica (pinball loss de perfil).
- No soporta generacion de texto, codigo, matematicas, vision, audio ni razonamiento multi-paso.
- No soporta tool calling ni function calling.
- No soporta agentes ni planificacion.
- No tiene capacidades multilingues: es un modelo numerico sin modulo linguistico.

## Casos de uso

- Evaluacion metodologica de transformers pequenos frente a gradient boosting: el modelo esta disenado para compararse con LightGBM en los mismos 320 dias de test, con pre-registro y hashes, lo que permite reproducir el experimento y auditar la comparacion.
- Prediccion de precios day-ahead para investigacion de mercados electricos: dado el contexto de 21 dias de precios horarios alemanes, genera cuantiles de las 24 horas siguientes utiles para estudiar incertidumbre de precios.
- Analisis de valor de decision en dispositivos ilustrativos: el proyecto traduce la mejora en pinball loss a euros al ano en vehiculo electrico, bateria y bomba de calor, con intervalos del 95 %, lo que sirve para cuantificar el impacto economico de una mejor calibracion.
- Baseline reproducible para nuevos modelos de forecasting: al ser un modelo diminuto con entrenamiento de minutos en CPU, se puede reentrenar y usar como referencia rapida antes de invertir en modelos mayores.
- Docencia y prototipado de forecasting cuantilico: el codigo de carga es minimo (`hf_hub_download` + `load_file` + `TSModel`) y el modelo cabe en cualquier maquina, lo que facilita demostraciones en aula o laboratorio.
- Auditoria de calibracion de intervalos: la cobertura de la banda del 80 % (71,9 %) frente a LightGBM (79,8 %) permite estudiar el compromiso entre nitidez y cobertura en prediccion cuantilica.
- Integracion en pipelines de investigacion con trazabilidad: el repo publica SHA-256 de pesos y pre-registro, lo que encaja en flujos que exigen reproducibilidad estricta.

## Benchmarks y rendimiento

Resultados de test publicados en `evals/results/lab-tsfm-own-r1.json` (320 dias de test comunes a ambos brazos):

| Modelo | Dias de test | Pinball loss de perfil | Cobertura banda 80 % (%) |
|---|---|---|---|
| `tsfm_own` | 320 | 7,262 | 71,9 |
| `lightgbm` | 320 | 8,299 | 79,8 |
| `persistence` | 320 | 15,385 | no disponible |
| `last_week` | 320 | 18,954 | no disponible |
| `climatology` | 320 | 15,794 | no disponible |

Menor pinball loss es mejor. H-TS1 (pinball dentro del 5 % de LightGBM) se cumple con ratio 0,875.

Impacto economico ilustrativo (diferencia transformer propio menos LightGBM, 320 dias):

| Dispositivo | Comparacion | Dias | EUR/ano | Intervalo 95 % |
|---|---|---|---|---|
| ev | transformer propio menos LightGBM | 320 | -2,4 | [-6,4; 0,9] |
| battery | transformer propio menos LightGBM | 320 | -1,0 | [-6,0; 3,7] |
| heatpump | transformer propio menos LightGBM | 320 | 0,2 | [-0,8; 1,3] |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 para 446.520 parametros; cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: innecesarias; el entrenamiento se realizo en CPU en 4,24 minutos. Cualquier GPU consumer (RTX 3060 o superior) es sobrada.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch y `safetensors` mediante el paquete `arena.lab.tsfm` del repositorio `JASHD12/forecast-arena`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, la inferencia es del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pinball loss de perfil (320 dias) | Cobertura 80 % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tsfm_own` (este modelo) | 446.520 | 21 dias de entrada, 24 h de salida | 7,262 | 71,9 % | CC BY 4.0 | Hugging Face + repo GitHub |
| `lightgbm` (mismo proyecto) | no disponible | no disponible (features tabulares) | 8,299 | 79,8 % | no disponible | repo del proyecto |
| `persistence` | no disponible | no aplica | 15,385 | no disponible | no disponible | baseline del proyecto |
| `last_week` | no disponible | no aplica | 18,954 | no disponible | no disponible | baseline del proyecto |
| `climatology` | no disponible | no aplica | 15,794 | no disponible | no disponible | baseline del proyecto |

No se dispone de comparacion con modelos fundacionales de series temporales (por ejemplo, familias tipo Chronos, TimesFM o Moirai) en la informacion proporcionada; el propio autor indica que no reclama comparacion frente a modelos fundacionales establecidos.

## Limitaciones y advertencias

- Ambito muy restringido: una unica serie (precios horarios day-ahead alemanes), un unico mercado y un unico ano de test. No hay evidencia de generalizacion a otros mercados o series.
- Semillas reportadas pero no promediadas: los resultados corresponden a la semilla principal (hash de pesos `dd181d4e...`), sin media sobre multiples semillas.
- Cobertura de intervalos inferior a la nominal: 71,9 % frente al 80 % objetivo, lo que indica infraconfianza en la banda; LightGBM calibra mejor (79,8 %).
- Dias excluidos: el transformer necesita 21 dias completos de contexto, por lo que 17 dias con 23 o 25 horas quedan fuera del test.
- Es un modelo de evaluacion, no el registro en produccion del proyecto; las predicciones publicadas antes del resultado no se editan, pero este artefacto concreto no es el registro vivo.
- No es un consejo financiero ni energetico; el propio autor lo declara como proyecto de investigacion.
- Impacto economico no concluyente: los intervalos del 95 % de las diferencias en euros cruzan cero en los tres dispositivos, por lo que la mejora en pinball no se traduce en una ventaja economica demostrada.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero los datos de origen (Bundesnetzagentur / SMARD.de) tienen sus propias condiciones de atribucion.
- Divulgacion de IA: el codigo del proyecto fue escrito por agentes de programacion con IA bajo revision del propietario, y los forecasters incluyen modelos de lenguaje; conviene tenerlo en cuenta en auditorias.
- Sin capacidades linguisticas ni de proposito general: no debe usarse fuera de su tarea de forecasting univariante.

## Enlaces

- Hugging Face: https://huggingface.co/Jash700/forecast-arena-tsfm
- Repositorio GitHub del proyecto: https://github.com/JASHD12/forecast-arena
- Lab card: https://github.com/JASHD12/forecast-arena/blob/main/docs/lab/tsfm-own-r1.md
- Fichero de resultados: https://github.com/JASHD12/forecast-arena/blob/main/evals/results/lab-tsfm-own-r1.json
- Fuente de datos (SMARD.de / Bundesnetzagentur, CC BY 4.0): https://www.smard.de
- Pre-registro SHA-256: `d1f0048a8dd87708a7bb57e990d01375fbbb1c91096ae9f17f4b543f80f1e1e6`
- SHA-256 de pesos (semilla principal): `dd181d4e7471d6b46bb391354cae5c293995e0554798da4a53f9dc46c9e02276`
- SHA-256 de `model.safetensors`: `bd8cb835b6202001cb3048297ca8ac425e329c4c2bb5a765af610ab16a69ea68`
