# himanshu5trpth/tfbrain-soil

## Resumen

TFBrain Soil es un modelo de regresión simbólica para series temporales publicado por el usuario himanshu5trpth dentro del proyecto TFBrain (world model). Su tarea concreta es estimar la temperatura del suelo a 5 y 10 cm de profundidad a partir de siete canales de sensores y un calendario futuro de radiación solar, con una actualización horaria global aprendida. El modelo se distribuye como paquete portable (`soil.tfb`) que se ejecuta en CPU con la librería `tfbrain` y Python 3.10 o superior.

El interés del modelo no está en el tamaño ni en capacidades generativas, sino en su interpretabilidad: cada paso de inferencia expone la contribución de cada capa de suelo y de la radiación solar, y las reglas aprendidas se pueden imprimir como ecuaciones lineales sobre estados estimados (por ejemplo, `cambio en soil_10 = 0.08191 × soil_5 − 0.09711 × soil_10 + 1.526 × sun` para la semilla 0). Está entrenado con observaciones horarias reales de 2024 de la estación NOAA USCRN de Mercury 3 SSW (Nevada).

La relevancia es limitada pero específica: cubre el nicho de modelos de dinámica de suelo de baja huella computacional, con licencia Apache 2.0, empaquetado reproducible (SHA-256 publicado) y capacidades de validación, predicción, explicación, evaluación y replay mediante la CLI `tfb`. No es un modelo de lenguaje ni un transformer; las etiquetas de la model card no indican arquitectura de red neuronal estándar, sino un modelo simbólico con un codificador de sensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo simbolico de dinamica (world model) con actualizacion horaria aprendida y codificador de sensores; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de ejemplo: 8 filas horarias de historia, de 01:00 a 08:00, mas 24 h de radiacion futura en sunshine.csv) |
| Tipos de cuantizacion | no aplica / no disponible (modelo simbolico portable, no requiere cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `soil.tfb` (paquete portable propio de TFBrain; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de mundo (world model) de tipo simbólico: aprende una única regla de actualización global que hace evolucionar los estados estimados (témpera del suelo a 5 y 10 cm) hora a hora, condicionada por la radiación solar futura en kW/m². Las ecuaciones impresas operan sobre estados estimados, no directamente sobre las mediciones crudas, y la model card advierte de que una ecuación impresa por sí sola no permite reconstruir el codificador de sensores. El pipeline declarado es `time-series-forecasting` y las etiquetas incluyen `symbolic-regression`, `interpretable-machine-learning`, `world-model`, `soil-temperature` y `pytorch`.

Los datos proceden de las observaciones horarias de 2024 de la estación U.S. Climate Reference Network Mercury 3 SSW (Nevada), publicadas por los National Centers for Environmental Information de NOAA (fichero `CRNH0203-2024-NV_Mercury_3_SSW.txt`). Las variables de entrada son siete canales de sensores horarios (canales en orden de entrenamiento, estandarizados con estadísticas de entrenamiento) más un calendario de radiación solar futura; la radiación de cada fila cubre la hora que termina en su marca de tiempo, por lo que el pronóstico es condicional a la radiación futura. El reentrenamiento del ejemplo sobre CPU tardó aproximadamente tres minutos. No se informa en la model card del número de tokens, composición exacta del dataset, tamaño del split ni de si hubo RLHF o DPO (conceptos no aplicables a este tipo de modelo).

## Capacidades

- Pronóstico de series temporales: estima temperatura del suelo a 5 cm (`soil_5`) y 10 cm (`soil_10`) con paso horario.
- Regresión simbólica interpretable: expone la ecuación de actualización aprendida y permite imprimir los coeficientes.
- Explicabilidad por paso y estado: el subcomando `tfb explain runs/day01 --step 9 --state soil_10` muestra la contribución de cada capa y de la radiación (en el ejemplo real, la capa profunda aporta −0,683 °C y la capa superficial y el sol suman 0,519 °C en la hora 9, con caída de 7,029 °C a 6,866 °C).
- Validación y verificación de integridad del paquete (`tfb validate soil.tfb`, SHA-256 publicado).
- Replay determinista del pronóstico (`tfb replay runs/day01 --model soil.tfb`).
- Evaluación frente a mediciones observadas (`tfb evaluate runs/day01 --truth sample/measured.csv`).
- Ejecución local en CPU sin GPU; Python 3.10 o superior; dependencias `tfbrain` y `huggingface_hub`.
- No dispone de generación de texto, razonamiento, código, matemáticas generales, visión, audio, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción agronómica de temperatura radicular: usar `history.csv` con los siete canales de sensores y una previsión de radiación para anticipar la temperatura a 5 y 10 cm y decidir riego, siembra o protección frente a heladas.
- Integración en estaciones meteorológicas de bajo coste: el modelo corre en CPU y en un paquete de 0,0 GB de repositorio, por lo que puede desplegarse en un equipo de campo junto a los sensores sin acelerador.
- Simulación de escenarios de radiación: al ser el pronóstico condicional a `sunshine.csv`, se pueden variar escenarios nubosos o de insolación para analizar el rango de temperatura esperado del suelo.
- Auditoría científica de modelos de suelo: las ecuaciones impresas permiten revisar la sensibilidad a cada variable (por ejemplo, +0,082 °C en el cambio horario a 10 cm por cada +1 °C en la estimación superficial) antes de usar el modelo en estudios.
- Sistemas de alerta temprana agrícola: alimentar alertas cuando la predicción a 10 cm cruza umbrales críticos, con la ventaja de que cada alerta se puede explicar por capa y por radiación.
- Docencia y prototipado de modelos de mundo interpretables: el ejemplo se reentrena en unos tres minutos en CPU, lo que lo hace apto para talleres y validación metodológica.
- Evaluación reproducible en pipelines de investigación: los subcomandos `validate`, `predict`, `explain`, `evaluate` y `replay` permiten encadenar una verificación de integridad, una inferencia, una evaluación y un replay exacto con fines de reproducibilidad.

## Benchmarks y rendimiento

La model card menciona una sección de precisión («How accurate is the forecast?») que comienza con «Root mean squared error», pero el valor concreto no aparece en la información proporcionada, por lo que no se puede reportar. No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible; esos benchmarks no son aplicables a este tipo de modelo.

| Metrica | Valor |
|---|---|
| RMSE | no disponible (la model card anuncia RMSE pero no incluye la cifra en el extracto) |
| Tiempo de entrenamiento de ejemplo | ~3 minutos en CPU |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU según la model card (etiqueta «runtime CPU»).
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en GPU consumer: sí, aunque no es necesario; se ejecuta sin GPU.
- Opciones de despliegue: ejecución local con el paquete Python `tfbrain` (Python 3.10+) y descarga de artefactos con `huggingface_hub`; CLI `tfb` para `validate`, `predict`, `explain`, `evaluate` y `replay`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo simbólico empaquetado en `.tfb`).
- Latencia y throughput: no disponible de forma numérica; el reentrenamiento completo del ejemplo tardó unos tres minutos en CPU y el pronóstico de ejemplo cubre 24 horas horarias.
- Tamaño del repositorio: 0,0 GB según los metadatos de Hugging Face.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de regresión simbólica para temperatura de suelo publicados por este autor u otros. Se indica «no disponible».

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFBrain Soil | no disponible (modelo simbolico) | no disponible | RMSE no disponible | Apache 2.0 | Hugging Face (`himanshu5trpth/tfbrain-soil`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado con datos de una única estación (Mercury 3 SSW, Nevada) y un único año (2024); su generalización a otros suelos, climas o latitudes no está documentada.
- El pronóstico es condicional a la radiación solar futura (`sunshine.csv`); en producción se necesita una previsión de radiación o un escenario. La radiación de cada fila cubre la hora que termina en su marca de tiempo.
- Los coeficientes describen la ecuación ajustada y no establecen relaciones de causalidad física, según advierte explícitamente la model card.
- La ecuación impresa no permite reconstruir el codificador de sensores; el modelo no es totalmente transparente de extremo a extremo.
- El ejemplo de entrenamiento reentrenado en memoria no exporta el modelo; los coeficientes y tiempos pueden variar entre ejecuciones.
- Sesgos conocidos: no disponible. Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero existe riesgo de extrapolación fuera del dominio de entrenamiento.
- Idiomas soportados: solo inglés (etiqueta `en`); la interfaz es de línea de comandos y los datos son numéricos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; los datos de NOAA tienen su propia atribución (NCEI, Diamond et al. 2013, Bell et al. 2013).
- Advertencia de la model card: el ejemplo de entrenamiento «Pump» del vídeo es independiente de este modelo de suelo.
- No dispone de capacidades de lenguaje, agentes, tool calling ni visión; no debe evaluarse como un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/himanshu5trpth/tfbrain-soil
- Descarga directa del paquete: https://huggingface.co/himanshu5trpth/tfbrain-soil/resolve/main/soil.tfb
- Directorio de muestras: https://huggingface.co/himanshu5trpth/tfbrain-soil/tree/main/sample
- Repositorio TFBrain: https://github.com/himanshu5trpth/tfbrain-world-model
- Walkthrough y demo de suelo: https://github.com/himanshu5trpth/tfbrain-world-model/tree/main/examples/walkthrough#soil-forecast
- Documentación de datos y unidades: `examples/soil/README.md` (dentro del repositorio)
- Script de entrenamiento de ejemplo: `examples/soil/try_it.py` (dentro del repositorio)
- Implementación del modelo: `tfbrain_wm/full.py` (dentro del repositorio)
- Datos NOAA USCRN 2024, Mercury 3 SSW (Nevada): https://www.ncei.noaa.gov/pub/data/uscrn/products/hourly02/2024/CRNH0203-2024-NV_Mercury_3_SSW.txt
- Diamond et al. (2013), USCRN: https://doi.org/10.1175/BAMS-D-12-00170.1
- Bell et al. (2013), mediciones de suelo USCRN: https://doi.org/10.1175/JHM-D-12-0146.1
