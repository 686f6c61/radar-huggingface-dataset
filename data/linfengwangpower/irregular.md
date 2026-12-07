# linfengwangpower/irregular

## Resumen

QiYao-I es un modelo de predicción de series temporales multivariantes irregulares desarrollado por el usuario de Hugging Face `linfengwangpower`. A diferencia de los modelos de forecasting convencionales, QiYao-I no requiere remuestrear el historial ni exige valores futuros de las variables objetivo: genera predicciones directamente en marcas de tiempo especificadas por el usuario, incluso cuando cada variable de una misma entidad tiene observaciones en instantes distintos. Para cada timestamp consultado devuelve la mediana y las 21 cuantilas de la distribución predictiva, en las unidades originales de entrada.

El modelo se distribuye en tres checkpoints de distinto tamano (4,59 M, 30,84 M y 324,67 M de parametros), todos ellos entrenados en dos etapas y publicados con pesos en formato `safetensors`. La inferencia se realiza mediante un paquete Python que depende de PyTorch y Transformers, funciona tanto en CPU como en GPU y procesa la entrada en formato JSON Lines. El checkpoint de 5 M corresponde a los pesos de la tabla principal del paper asociado; los dos mayores provienen de una comparación de escalado archivada.

La relevancia actual del modelo reside en su enfoque nativo para datos irregulares: no impone una rejilla temporal uniforme, admite hasta cinco variables por ventana, conserva hasta 576 puntos de historial válido y permite hasta 192 consultas futuras por variable. Es una herramienta especializada en pronóstico cuantílico para entornos industriales, de sensórica o financieros donde las observaciones llegan de forma asíncrona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de forecasting de series temporales; no se detalla en la informacion) |
| Parametros totales | 4.592.657 (checkpoint 5m); 30.838.233 (checkpoint 30m); 324.670.889 (checkpoint 324m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 576 puntos de historial valido por variable (por defecto); hasta 192 consultas futuras por variable |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la salida son valores numericos, no texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (no se especifica si es un transformer, un modelo de estado espacio o una arquitectura híbrida). Lo que sí se documenta es el proceso de entrenamiento: los checkpoints publicados corresponden a la etapa 2 (Stage 2) del entrenamiento, en los pasos 25.000 para el modelo de 5 M y 5.000 para el de 324 M. El checkpoint de 5 M se presenta como los pesos de la tabla principal del paper, mientras que los dos mayores se seleccionaron retrospectivamente a partir de resultados en el conjunto de test, eligiendo en cada tamano el checkpoint con menor MSE relativo medio y menor MAE relativo medio en siete conjuntos de datos comparables, con cada conjunto ponderado por igual tras normalizar por la puntuacion del modelo de 5 M.

El modelo admite dos modos de inferencia: `joint` (por defecto), que permite interaccion entre variables, e `independent`, que predice cada objetivo por separado sin mensajes cruzados entre variables. El entrenamiento se realizo con ventanas de como maximo cinco variables. Una advertencia relevante: el checkpoint de 324 M incluyo en su etapa 2 historiales de entrada de las ventanas de test de GIFT-Eval y TIME, por lo que sus pesos no deben considerarse estrictamente como pesos sobre datos no vistos en esos benchmarks. El bundle no empalma checkpoints distintos por conjunto de datos ni establece una comparacion de escalado con datos emparejados.

## Capacidades

- Pronostico puntual y cuantilico de series temporales multivariantes irregulares en marcas de tiempo arbitrarias definidas por el usuario.
- Prediccion directa sin remuestreo del historial ni necesidad de valores futuros de las variables objetivo.
- Salida de 21 cuantilas por timestamp consultado, ademas de la mediana (cuantil 0,5), en las unidades originales de entrada.
- Manejo de variables con historiales de distinta longitud y distintos instantes de observacion dentro de la misma entidad.
- Soporte de variables solo-historial (sin `future_times`) y de objetivos con historial vacio si otra variable de la ventana tiene observaciones.
- Modo conjunto (`joint`) con interaccion entre variables y modo independiente (`independent`) sin mensajes cruzados.
- Procesamiento por ventanas, una entidad por linea en formato JSON Lines UTF-8.
- Inferencia en CPU y GPU (CUDA) mediante seleccion automatica de dispositivo.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades de agente: es un modelo puramente numerico de forecasting.

## Casos de uso

- Monitorizacion industrial multiparametrica: predecir temperatura, presion y otras senales de una maquina cuyos sensores muestrean a intervalos distintos, consultando valores futuros en instantes concretos sin remuestrear el historial.
- Mantenimiento predictivo: estimar la evolucion de variables de desgaste en marcas de tiempo especificas antes de una parada programada, aprovechando la salida cuantilica para acotar escenarios pesimistas y optimistas.
- Gestion energetica: pronosticar consumo y generacion en entidades con lecturas asincronas de contadores, usando el modo `joint` para capturar correlaciones entre variables.
- Series financieras de alta frecuencia irregular: obtener distribuciones predictivas (21 cuantilas) en timestamps de interes para alimentar modelos de riesgo o de decision bajo incertidumbre.
- Sensórica medioambiental: predecir contaminantes o variables meteorologicas con observaciones faltantes o espaciadas, aprovechando que el modelo admite valores nulos y no exige rejilla uniforme.
- Backtesting de estrategias de pronostico: generar ventanas en cada corte de prediccion, alimentar solo historial y timestamps futuros, y puntuar contra valores retenidos, tal como recomienda la model card.
- Prototipado rapido en CPU: usar el checkpoint de 5 M para validar pipelines de datos y formato JSONL antes de escalar al de 324 M en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los checkpoints mayores se seleccionaron por menor MSE y MAE relativos medios en siete conjuntos de datos comparables (excluyendo USHCN en ambos tamanos por diferencias de normalizacion), y cita GIFT-Eval y TIME como benchmarks de evaluacion, pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa por tamano de pesos en `safetensors`: el checkpoint de 5 M ocupa unos pocos MB, el de 30 M decenas de MB y el de 324 M aproximadamente 1,3 GB en precision de entrenamiento (el repositorio completo pesa 1,4 GB).
- GPU recomendadas: no especificadas. Cualquier GPU con CUDA compatible con la build de PyTorch instalada deberia poder ejecutar los checkpoints; el de 324 M es el mas exigente en memoria.
- Cabe en GPU de consumo: si, previsiblemente todos los checkpoints caben en GPUs de consumo actuales dado su tamano; la model card no fija minimos.
- Opciones de despliegue: paquete Python propio con `infer.py`, PyTorch 2.4.1 y Transformers 4.49.0 como referencia (probado con Python 3.10). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card advierte que aumentar `--max-history` o `--max-future` solo modifica la admision de entrada y no garantiza precision ni memoria en consultas largas; recomienda reducir el numero de variables procesadas conjuntamente o la longitud del historial si la memoria es limitante.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de forecasting irregular multivariante ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El checkpoint de 324 M incluyo historiales de las ventanas de test de GIFT-Eval y TIME en su entrenamiento (etapa 2), por lo que no debe tratarse como pesos sobre datos estrictamente no vistos en esos benchmarks.
- Los checkpoints de 30 M y 324 M se seleccionaron retrospectivamente sobre resultados de test, no mediante una regla de validacion retenida; para evaluar en un conjunto nuevo conviene elegir el checkpoint de antemano o usar una particion de validacion separada.
- El modelo se entreno con un maximo de cinco variables por ventana; la inferencia no descarta variables silenciosamente, por lo que exceder ese limite puede degradar el comportamiento.
- Los limites de 576 puntos de historial y 192 consultas futuras son recuentos, no duraciones; subirlos no garantiza precision ni memoria suficiente en consultas largas.
- No se debe asumir precision en escenarios de arranque en frio (variable objetivo sin historial).
- Las predicciones cuantilicas son salida nativa del modelo; el wrapper no las reordena, por lo que pueden aparecer cruces de cuantiles que el consumidor debe gestionar.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- No hay informacion sobre sesgos, idiomas ni riesgos de alucinacion aplicables, al ser un modelo numerico sin generacion de texto; el riesgo principal es de calibracion y extrapolacion fuera de la distribucion de entrenamiento.
- El tiempo debe expresarse en una unidad y origen comunes dentro de cada ventana; las fechas en texto deben convertirse antes de construir el JSONL.

## Enlaces

- Hugging Face: https://huggingface.co/linfengwangpower/irregular
- README en chino: README.zh-CN.md (referenciado en la model card, dentro del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
