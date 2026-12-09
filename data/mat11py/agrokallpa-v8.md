# Mat11py/agrokallpa-v8

## Resumen

AgroKallpa V8 es un modelo de downscaling meteorológico desarrollado por el autor Mat11py en el marco de la Hackathon IA PUCP 2026. Su función es transformar los pronósticos globales del modelo GFS (resolución aproximada de 27 km, grilla de 17 × 13) en campos de alta resolución de aproximadamente 3 km (grilla de 70 × 35) sobre la Cordillera Blanca y los valles interandinos de Áncash, en Perú. Cubre cuatro variables: humedad relativa a 2 m, temperatura a 2 m y las dos componentes del viento a 10 m.

El modelo no es un modelo de lenguaje, sino un sistema de superresolución espacial compuesto por cuatro redes U-Net con contexto regional, un modelo lineal Ridge y una mezcla ponderada por variable. Se distribuye como un único fichero PyTorch de 548 MB que incluye pesos, climatología base, relieve, grillas y normalizaciones. Está pensado para alimentar el pipeline de la aplicación AgroKallpa, que emite alertas agroclimáticas por Telegram.

Su relevancia radica en que aborda un problema real de las regiones andinas: la baja resolución de los modelos globales en terreno montañoso complejo. El modelo obtiene un skill score público de 0.49557 en Kaggle frente a la climatología, lo que indica una mejora moderada pero real sobre la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 4 U-Nets con contexto regional (configuraciones D, Dw, Ew, Gw) + modelo lineal Ridge, con mezcla ponderada por variable |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo meteorológico, no de lenguaje); requiere al menos 6 horas de contexto previo y 2 posteriores en la entrada temporal |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | español (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), requiere `weights_only=False` por contener objetos Python |
| Resolución de entrada | Grilla 17 × 13 (~27 km) |
| Resolución de salida | Grilla 70 × 35 (~3 km) |
| Variables | RH (%), T (K), U (m/s), V (m/s) |
| Tamaño del repositorio | 0.5 GB |

## Arquitectura y entrenamiento

El modelo combina dos aproximaciones complementarias. Por un lado, cuatro ensembles de U-Nets (configuraciones D, Dw, Ew y Gw), cada uno entrenado con cinco semillas distintas y un ancho de 64 canales, que aprenden la transformación espacial no lineal desde la grilla GFS de baja resolución a la grilla fina. Por otro, un modelo lineal Ridge global que opera sobre el GFS de t-2 a t+2 y la hora del día, aportando una corrección estadística estable. La predicción final es una mezcla ponderada por variable: para RH los pesos son 0.175 por U-Net y 0.30 para el Ridge; para T, 0.075 y 0.70; para U, 0.15 y 0.40; y para V, 0.20 y 0.20.

El entrenamiento se realizó con datos de febrero a junio de 2024 del dominio AIRE-ANDINO de la PUCP, lo que supone una ventana temporal estacional limitada (finales del verano austral y otoño). El fichero de pesos incorpora metadatos esenciales para la inferencia: climatología base, relieve, definición de grillas, normalizaciones y rangos de recorte. No se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset ni uso de técnicas de RLHF o DPO, algo esperable al no tratarse de un modelo generativo de texto.

## Capacidades

- Downscaling espacial de campos meteorológicos: transforma entrada de 17 × 13 a salida de 70 × 35.
- Predicción de humedad relativa a 2 m en porcentaje.
- Predicción de temperatura a 2 m en kelvin.
- Predicción de las componentes U y V del viento a 10 m en m/s.
- Procesamiento por lotes: la entrada admite dimensión N (N, 17, 13, 4) y la salida devuelve (N, 70, 35, 4).
- Uso de contexto temporal: aprovecha observaciones de t-2 a t+2 y la hora del día a través del componente Ridge.
- Integración con pipelines agroclimáticos: diseñado para alimentar alertas por Telegram en la aplicación AgroKallpa.
- Inferencia en CPU y GPU (parámetro `device` en la función de inferencia).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto: es un modelo numérico de regresión espacial.

## Casos de uso

- Alertas agroclimáticas por Telegram: el modelo genera campos de temperatura, humedad y viento a 3 km que el pipeline de AgroKallpa convierte en avisos para agricultores de Áncash, aprovechando la resolución fina sobre valles y laderas.
- Planificación de riego: la humedad relativa y la temperatura a 2 m a escala local permiten estimar demanda hídrica por parcela en los valles interandinos, donde el GFS a 27 km no distingue microclimas.
- Gestión de heladas en la Cordillera Blanca: la temperatura a 3 km sobre relieve complejo ayuda a identificar zonas con riesgo de helada nocturna, un fenómeno crítico para cultivos de altura.
- Predicción de viento para agricultura y pequeñas instalaciones: aunque el viento es la variable menos precisa (error típico ~1.6 m/s), la salida U/V a 3 km sirve para orientar prácticas de protección de cultivos y estimar evapotranspiración.
- Investigación en downscaling estadístico: el ensemble de U-Nets más Ridge constituye una línea base reproducible para comparar métodos de superresolución meteorológica en dominios andinos.
- Docencia y hackathones: al ser un artefacto autocontenido de 548 MB con licencia Apache 2.0, sirve como ejemplo práctico de pipelines de inferencia meteorológica en PyTorch.
- Alimentación de modelos agronómicos aguas abajo: los campos de 70 × 35 pueden servir de entrada a modelos de cultivo o de estrés térmico que requieren resolución de pocos kilómetros.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Kaggle (score público) | 0.49557 | Skill score frente a la climatología |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable al no tratarse de un modelo de lenguaje. El único dato de rendimiento es el skill score de Kaggle, que mide la mejora sobre la climatología de referencia. El autor indica además un error típico de ~1.6 m/s para la variable de viento, sin especificar la métrica exacta (probablemente RMSE).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 548 MB, por lo que la inferencia en CPU es viable y en GPU requiere poca memoria (por debajo de 2 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama media acelerarán el procesamiento por lotes.
- Cabe en GPU de consumo: sí, con margen amplio, dado el reducido tamaño del modelo.
- Opciones de despliegue: PyTorch nativo con el módulo `v8_inference` del repositorio de la aplicación; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| AgroKallpa V8 | Ensemble U-Net + Ridge | 17 × 13 → 70 × 35 | Apache 2.0 | Hugging Face |
| Modelos de downscaling estadístico clásicos (p. ej. regresión múltiple, análogos) | Estadísticos | Variable | Variable | No disponible |
| Downscaling dinámico con WRF | Físico-numérico | Configurable | Código abierto (dominio público) | Amplia |

No se dispone de información sobre modelos comparables directos con los que contrastar parámetros, contexto o rendimiento. La comparación con métodos clásicos o con modelización dinámica es cualitativa: AgroKallpa V8 ofrece un coste computacional muy inferior al dinámico, a cambio de depender de un entrenamiento limitado a una región y un periodo concretos.

## Limitaciones y advertencias

- Entrenado únicamente con datos de febrero a junio de 2024 del dominio AIRE-ANDINO (PUCP): su validez fuera de esa ventana estacional o de esa región geográfica no está garantizada.
- El viento es la variable menos precisa, con un error típico de ~1.6 m/s.
- Las entradas deben respetar exactamente las unidades y la orientación del entrenamiento (fila 0 = norte en la entrada, fila 0 = sur en la salida); cualquier desviación invalida las predicciones.
- Al usar Open-Meteo como fuente de entrada, debe emplearse `elevation=nan` para evitar su corrección por altura, que alteraría la distribución aprendida.
- El fichero de pesos contiene objetos Python y requiere `weights_only=False`; cargarlo solo desde este repositorio por motivos de seguridad.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de extrapolación incorrecta fuera del dominio de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni garantía de idoneidad para producción crítica.
- El skill score de 0.49557 frente a la climatología es moderado; no debe interpretarse como una mejora sustancial en todas las variables y condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/Mat11py/agrokallpa-v8
