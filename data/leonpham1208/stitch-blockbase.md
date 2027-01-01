# leonpham1208/stitch-blockbase

## Resumen

STITCH (Shared-anchor Transfer of Interchangeable Time-series blocks with Continual calibration across Heterogeneous domains) es un modelo de prediccion de series temporales multimodales desarrollado por el usuario leonpham1208. Combina series numericas con textos asociados (noticias, informes) para generar pronosticos calibrados, incorporando una "ancla" explicita que proporciona un centro y una banda de incertidumbre para cada prediccion. Se construye sobre un backbone congelado derivado de mistralai/Timestral-5M y utiliza sentence-transformers/all-MiniLM-L6-v2 como codificador de texto.

El modelo destaca por su enfoque de "model stitching": en lugar de entrenar un unico modelo monolitico, compone bloques intercambiables especificos de dominio sobre un backbone compartido, con adaptadores LoRA por dominio. Ademas incorpora calibracion continua sobre el flujo de test, lo que permite adaptarse a cambios de distribucion sin reentrenamiento completo. No realiza llamadas a LLM en inferencia.

Es relevante porque aborda la prediccion de series temporales con contexto textual de forma modular y ligera, con soporte para multiples dominios (economia, energia, clima, salud, trafico, seguridad) y frecuencias (horaria, diaria, semanal, mensual), y con pesos publicados para varios datasets de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone congelado (base mistralai/Timestral-5M), adaptadores LoRA por dominio, bloques intercambiables (stitching), cabeza de ancla y calibracion continua |
| Parametros totales | No disponible (el tamano del repo es de 5,7 GB; el backbone base Timestral-5M tiene 5M de parametros, el total del sistema no se detalla) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (repo en PyTorch, 5,7 GB) |

## Arquitectura y entrenamiento

STITCH se apoya en un backbone congelado compartido entre dominios. Cada dominio anade adaptadores LoRA y un codificador de frases (basado en all-MiniLM-L6-v2) que proyecta los textos asociados en tokens de memoria. En los ultimos bloques, un estado oculto atiende conjuntamente a los tokens de la serie y a los tokens de memoria, con logits de texto escalados y desplazados por parametros aprendidos gamma y nu. La prediccion se realiza mediante cuantiles entrenados con pinball loss mas un termino de frecuencia.

El mecanismo de stitching permite trazar un camino (pi) a traves de los bloques de distintos pronosticadores de dominio sobre el backbone congelado. Sobre esa salida actua una cabeza de ancla que produce centro y banda de incertidumbre, y un estado de calibracion Sigma que se actualiza de forma continua con los objetivos ya madurados del flujo de test (calibracion continua en linea). Los valores se estandarizan con estadisticas de entrenamiento y se transforman con asinh antes de medir errores en el espacio original.

Los datos de entrenamiento provienen de cuatro familias de datasets multimodales de series temporales: Time-MMD (8 dominios, frecuencia semanal y mensual), TimesX (precios de materias primas, divisas, tendencias de busqueda; diaria y semanal), TTC (clima y medico; diaria) y FNF (noticias a pronostico; horaria). No se detalla el numero total de tokens ni si se empleo RLHF o DPO.

## Capacidades

- Prediccion de series temporales multimodales: combina la serie numerica con textos asociados (noticias, informes) para generar pronosticos.
- Pronostico calibrado con banda de incertidumbre explicita mediante cabeza de ancla (centro, limite inferior y limite superior).
- Prediccion por cuantiles con pinball loss y termino de frecuencia.
- Calibracion continua en linea sobre el flujo de test (adaptacion a deriva de distribucion sin reentrenamiento completo).
- Composicion modular de bloques especificos de dominio sobre backbone congelado (model stitching).
- Soporte para multiples horizontes de prediccion (por ejemplo, 12 y 24 pasos) configurables.
- Soporte para multiples dominios y frecuencias (horaria, diaria, semanal, mensual).
- No realiza llamadas a LLM en inferencia.
- Preprocesado de datasets personalizados mediante la utilidad `preprocess`.

## Casos de uso

- Pronostico de indicadores economicos con contexto de noticias: el modelo fusiona series mensuales de economia con textos asociados para predecir horizontes de 12 a 24 pasos con banda de incertidumbre, util para planificacion financiera.
- Gestion de energia y demanda electrica: serie de consumo horaria/mensual combinada con informes del sector para pronosticar demanda y picos, con calibracion continua que se adapta a cambios estacionales.
- Prediccion de trafico y movilidad: series de trafico con textos de incidencias para anticipar congestion, aprovechando el dominio Traffic de Time-MMD.
- Vigilancia climatica: prediccion de variables climaticas diarias con contexto textual en el dominio Climate de TTC, con cuantiles para cuantificar riesgo.
- Monitorizacion de salud publica: series de Health_US o Medical con informes textuales para anticipar tendencias sanitarias.
- Analisis de mercados financieros: precios de materias primas y divisas en TimesX con noticias asociadas para pronosticos diarios y semanales.
- Investigacion en aprendizaje continuo: el mecanismo de calibracion en linea y stitching de bloques sirve como banco de pruebas para metodos de adaptacion sin reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona evaluacion mediante MSE y MAE promediados sobre horizontes, con media y desviacion tipica sobre 3 semillas, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repo es de 5,7 GB, lo que da una cota inferior orientativa del peso en disco, pero no se especifica memoria de GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye como codigo PyTorch con repositorio propio (github.com/LeonStandford/STITCH); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STITCH (leonpham1208/stitch-blockbase) | No disponible (backbone Timestral-5M de 5M) | No disponible | No publicado | MIT | Hugging Face y GitHub |
| mistralai/Timestral-5M | 5M | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| sentence-transformers/all-MiniLM-L6-v2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (codificador de texto base) |

No se dispone de datos comparativos de rendimiento frente a alternativas de prediccion de series temporales multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no aplica como generacion de texto libre, pero los pronosticos pueden ser inexactos si el contexto textual no es representativo.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; la cobertura se limita a los dominios y frecuencias de los datasets de entrenamiento (Time-MMD, TimesX, TTC, FNF).
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no obstante, deben verificarse las licencias de los modelos base (mistralai/Timestral-5M y all-MiniLM-L6-v2).
- Caveats para produccion: el modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica adopcion minima y ausencia de validacion comunitaria; no hay benchmarks publicados que respalden el rendimiento; la calibracion continua requiere acceso a los objetivos madurados del flujo de test, lo que implica gestion de datos en produccion.
- El estado de calibracion se actualiza secuencialmente, por lo que la reproducibilidad exacta puede depender del orden del flujo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leonpham1208/stitch-blockbase
- Repositorio de codigo: https://github.com/LeonStandford/STITCH
- Modelos base y resultados: https://huggingface.co/leonpham1208/stitch/blob/main/foundation-models/README.md
- Pesos Time-MMD: https://huggingface.co/leonpham1208/stitch/tree/main/foundation-models/time-mmd
- Pesos TimesX: https://huggingface.co/leonpham1208/stitch/tree/main/foundation-models/timesx
- Pesos TTC: https://huggingface.co/leonpham1208/stitch/tree/main/foundation-models/ttc
- Pesos FNF: https://huggingface.co/leonpham1208/stitch/tree/main/foundation-models/fnf
- Dataset Time-MMD: https://github.com/AdityaLab/Time-MMD
- Dataset TimesX: https://github.com/haoxin1998/TimesX-project
- Dataset TTC: https://github.com/Rose-STL-Lab/Multimodal_Forecasting
- Dataset FNF: https://huggingface.co/datasets/lamblamb/from_news_to_forecast
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
- Codificador de texto base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
