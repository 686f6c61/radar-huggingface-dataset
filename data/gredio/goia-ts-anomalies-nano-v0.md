# gredio/goia-ts-anomalies-nano-v0

## Resumen

Goia TS Anomalies Nano es un modelo fundacional para la deteccion de anomalias en series temporales univariantes, desarrollado por el usuario gredio. Se trata de una red Transformer de 1.248.792 parametros (aproximadamente 1,25 millones) entrenada desde cero sobre senales sinteticas y datos reales de multiples dominios. El modelo compara patrones dentro de cada serie y devuelve una puntuacion de anomalia por muestra, operando tanto en modo offline como en modo causal experimental para monitorizacion en tiempo real.

La relevancia del modelo reside en su enfoque de comparacion referencia-consulta: en lugar de depender de un umbral global, compara ventanas de la propia serie para detectar desviaciones. Con solo 1,25 millones de parametros y un peso de 5,00 MB en PyTorch, es lo suficientemente ligero para ejecutarse en CPU y en dispositivos con recursos limitados, lo que lo hace adecuado para despliegues en el borde (edge computing) y monitorizacion de sensores. Incluye soporte para backend ONNX Runtime y un modo de transmision causal experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (6 bloques, 4 cabezas de atencion) con comparacion referencia-consulta |
| Parametros totales | 1.248.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 observaciones (referencia y consulta), 128 tokens de 8 muestras cada uno |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX) |
| Idiomas soportados | No aplica (modelo para series temporales, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura se basa en un Transformer compartido que recibe un par de ventanas: una de referencia y otra de consulta, cada una con 512 observaciones. La red codifica el nivel, la primera diferencia y sus magnitudes relativas a la referencia. Cada parche de 8 muestras se convierte en un token de 128 dimensiones, con embeddings de rol que distinguen los 64 tokens de referencia de los 64 de consulta. Seis bloques Transformer con cuatro cabezas de atencion comparan los 128 tokens. Antes de los bloques 1, 3 y 5, un subconjunto de canales se desplaza 1, 2 y 4 parches respectivamente dentro de cada ventana. La consulta produce puntuaciones puntuales y de intervalo, y durante el entrenamiento una cabeza auxiliar reconstruye parches enmascarados de la referencia.

El entrenamiento del encoder se realizo con 24.000 pasos de AdamW, 192 pares por paso, semilla 137. Cada lote contiene 120 procesos sinteticos, 48 patrones recurrentes sinteticos y 24 pares muestreados con reemplazo de fondos reales (49.152 pares de 17.504 series en 16 familias del dataset Salesforce/GiftEvalPretrain). Se inyectan fallos en el 80% de los pares reales en espera y se pondera a la baja los negativos reales porque los fallos existentes pueden no estar etiquetados. La perdida combina entropia cruzada binaria ponderada para puntos e intervalos con 0,12 veces el error de reconstruccion Smooth L1 en aproximadamente el 15% de los parches de referencia. La memoria de parches se entreno con 1.600 pasos de AdamW sobre 76.800 pares sinteticos, semilla 21.417. El modelo se inspira en el trabajo ICAD de Dang y Ngo (arXiv:2612.20787) para la comparacion referencia-consulta y la supervision de intervalos.

## Capacidades

- Deteccion de anomalias en series temporales univariantes, tanto puntuales (picos) como de intervalo (cambios de nivel).
- Modo offline: combina seis referencias por consulta, ambas direcciones temporales y hasta seis escalas, con una memoria de parches aprendida que compara estadisticas locales, valores, formas normalizadas y espectros.
- Modo causal experimental: monitorizacion en tiempo real mediante `stream()`, con metodos `update` y `extend` para procesar observaciones secuencialmente.
- Estimacion automatica del periodo de la serie (o especificacion manual mediante `period`), con deteccion de patrones ciclicos.
- Procesamiento por lotes de series de diferente longitud (`predict_batch`) y preservacion del indice de pandas (`predict_df`).
- Combinacion de evidencia neuronal con reglas fijas: residuales AR(16) y deteccion de actividad inusualmente baja cuando la novedad de parches es debil.
- Ejecucion en CPU mediante ONNX Runtime (el grafo ejecuta el encoder y el adaptador Python gestiona la seleccion de ventanas, la memoria y la puntuacion).
- No soporta tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Monitorizacion de sensores industriales: el modelo puede procesar lecturas de sensores en tiempo real mediante el modo causal (`stream()`), detectando picos y cambios de nivel en senales como temperatura, presion o vibracion, con umbrales de alerta calibrados sobre datos normales de cada sensor.
- Deteccion de fraudes en transacciones: usando `predict_batch` sobre series de actividad financiera por cuenta, el modelo identifica desviaciones respecto al comportamiento historico de cada usuario gracias a la comparacion referencia-consulta con ventanas de 512 observaciones.
- Monitorizacion de infraestructura IT: analisis de metricas de servidores (CPU, memoria, latencia) para detectar anomalias en series temporales, aprovechando el modo offline para analisis retrospectivo y el causal para alertas en vivo.
- Analisis de senales biomedicas: deteccion de anomalias en series de electrocardiogramas o monitorizacion de constantes vitales, donde el modelo ligero (5 MB) puede ejecutarse en dispositivos con recursos limitados.
- Control de calidad en manufactura: inspeccion de series de mediciones de sensores en lineas de produccion, usando la deteccion de intervalos para identificar derivas graduales en la calidad.
- Analisis de consumo energetico: deteccion de picos y cambios de patron en series de consumo electrico por instalacion, con la capacidad de estimar automaticamente el periodo para capturar ciclos diarios o semanales.
- Investigacion en deteccion de anomalias: el modelo sirve como linea base ligera y reproducible (licencia MIT, codigo de entrenamiento publico) para experimentar con tecnicas de comparacion referencia-consulta en series temporales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en PyTorch (pesos de 5,00 MB mas activaciones de ventanas de 512 observaciones); en ONNX Runtime el consumo es aun menor.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta consumer (GTX 1060, RTX 3060, RTX 4090) o profesional (A100, H100) funciona sin problemas.
- Cabe en cualquier GPU consumer y en dispositivos de borde con pocos recursos.
- Opciones de despliegue: PyTorch (nativo), ONNX Runtime (backend `onnx` con `threads=1`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de series temporales).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo esta disenado para inferencia en CPU con ONNX Runtime y un solo hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goia TS Anomalies Nano | 1.248.792 | Ventanas de 512 observaciones | Transformer referencia-consulta + memoria de parches | MIT | Hugging Face, GitHub |
| Chronos (Amazon) | No disponible | No disponible | Modelo fundacional de series temporales (prediccion) | Apache 2.0 | Hugging Face |
| TimesFM (Google) | No disponible | No disponible | Modelo fundacional de series temporales (prediccion) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. Goia se diferencia de Chronos y TimesFM en que esta especializado en deteccion de anomalias (no en prediccion) y en su tamano extremadamente reducido (1,25 millones de parametros frente a los cientos de millones de los modelos fundacionales de prediccion).

## Limitaciones y advertencias

- Las puntuaciones de anomalia no estan calibradas: ordenan observaciones dentro de una misma serie, pero los umbrales de alerta deben elegirse sobre datos normales separados para cada sensor.
- Una referencia contaminada (que contenga anomalias) puede ocultar anomalias en la consulta.
- Las series constantes devuelven ceros; los registros cortos ofrecen contexto limitado.
- Los valores faltantes deben tratarse antes de la puntuacion.
- El parametro `prefix = 1024` solo debe usarse si todo ese segmento se sabe normal; en caso contrario, mantener `prefix = 0`.
- El modo causal (`stream()`) es experimental y el monitor incluido por defecto tambien lo es.
- Los backends PyTorch y ONNX no son intercambiables bit a bit: pueden producir diferencias numericas que reordenen puntuaciones casi empatadas, mas pronunciadas en senales perfectamente periodicas y ventanas de referencia constantes.
- El modelo esta entrenado para series univariantes; no soporta series multivariantes ni datos irregulares.
- No se han publicado benchmarks que permitan evaluar su rendimiento frente a alternativas.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrecen garantias de idoneidad para aplicaciones criticas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gredio/goia-ts-anomalies-nano-v0
- Codigo de entrenamiento: https://github.com/gredio/goia-ts-anomalies
- Dataset Salesforce/GiftEvalPretrain: https://huggingface.co/datasets/Salesforce/GiftEvalPretrain/tree/6830b624de7ed2b3d3e5b85bb6959d81dcc5d874
- Paper ICAD (Dang y Ngo): https://arxiv.org/abs/2612.20787
- Ejemplo de inferencia PyTorch: 01_inference.ipynb (en el repositorio del modelo)
- Ejemplo de inferencia ONNX Runtime: 02_onnx_inference.ipynb (en el repositorio del modelo)
- Hash SHA-256 de model.safetensors: `c7e62e759fac271fbf5518be77aa6003485b975f23c684a7676757dd68f95422`
