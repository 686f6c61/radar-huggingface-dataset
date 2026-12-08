# aezggg/chaika-predict

## Resumen

ChaikaPredict es un modelo de prediccion de series temporales orientado a la previsión de demanda y al cálculo de stock inicial por producto en rutas ferroviarias. Lo desarrolla el usuario aezggg y se distribuye como el artefacto exacto exportado del servicio ChaikaPredict desplegado, con versión `20261206-143240-5f04cd67` y corte de historial el 2026-12-06. No es una red neuronal ni un checkpoint de transformer: es un modelo Python serializado con joblib que combina estimadores de kernel contextuales.

El modelo fusiona dos estimaciones de kernel ajustadas sobre uno y treinta y seis meses de historial, con pesos 0,5/0,5, y aplica una política de stock ajustada que convierte la venta media en una recomendación de stock inicial correspondiente al percentil 90 por producto. Está entrenado sobre ventas sintéticas del dataset `chaika-train-sales` y solo cubre cuatro rutas concretas (`SYN-MOW-KAZAN`, `SYN-MOW-SOCHI`, `SYN-MOW-SPB`, `SYN-SPB-PSKOV`).

Su relevancia es acotada y muy específica: sirve como referencia reproducible de un pipeline de forecasting operativo con política de inventario, no como modelo de propósito general. La ventana de predicción está limitada a 90 días después del corte de historial y las entradas se interpretan como UTC sin sufijo de zona horaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión por kernel contextual (custom Python), no neuronal |
| Parametros totales | no disponible (no aplicable; modelo estadístico serializado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable; ventana de predicción de 90 días desde el corte de historial |
| Tipos de cuantizacion | no disponible (no aplicable) |
| Idiomas soportados | ru |
| Licencia | no disponible (el autor no declara licencia nueva para el modelo ni el código) |
| Formato de pesos | joblib (`model.joblib`) más módulos Python (`chaikapredict/`) |

## Arquitectura y entrenamiento

El modelo es un ensemble de dos estimadores de kernel contextual: uno ajustado sobre un mes de historial y otro sobre 36 meses, combinados con pesos 0,5/0,5. Sobre la predicción de venta media se aplica una política de stock ajustada que devuelve el percentil 90 por producto como cantidad entera de stock inicial. El artefacto almacena estadísticos suficientes del historial como parte de los kernels ajustados; no es un checkpoint de red neuronal y no requiere GPU ni framework de deep learning.

El entrenamiento se realizó sobre ventas sintéticas del dataset `chaika-train-sales`, distribuido por separado. No hay información sobre volumen de tokens, composición del dataset, RLHF, DPO ni innovaciones de decodificación. Las métricas de calibración guardadas son metadatos operativos, no una puntuación de test independiente, y el autor advierte explícitamente que los datos ya vistos por el modelo no deben presentarse como evaluación held-out. El export no se reentrena ni se actualiza automáticamente.

## Capacidades

- Predicción de demanda de ventas por producto para cuatro rutas ferroviarias sintéticas.
- Cálculo de stock inicial recomendado por producto mediante cuantil 90 de la política ajustada.
- Salida con ID de producto, nombre en ruso y cantidad entera de stock.
- Metadatos de soporte y supuestos equivalentes a los de la API de producción (`support: limited` para horarios de salida poco familiares).
- Rechazo de rutas desconocidas, timestamps malformados, fechas anteriores al corte y fechas más de 90 días posteriores al corte.
- Interfaz CLI (`predict.py`) y wrapper Python (`ChaikaPredictor`), además de script de carga desde el Hub (`run_from_hub.py`).
- Opción de aplicar la puerta de frescura de 40 días en tiempo de reloj de pared (`enforce_source_freshness=True` o `--enforce-source-freshness`).
- No soporta tool calling, agentes, visión, audio, ni generación de texto libre.

## Casos de uso

- Planificación de inventario en rutas de cercanías y larga distancia: el modelo devuelve el cuantil 90 de stock por producto para una salida concreta, útil para fijar el stock inicial de cada viaje en las cuatro rutas soportadas.
- Reproducción de resultados de producción: el paquete incluye `example_request.json` y `example_response.json` con una consulta y su respuesta observada, lo que permite auditar el comportamiento del servicio desplegado.
- Integración en un servicio Docker: el autor indica que `space_repo` puede subirse como Docker Space, de modo que el modelo puede exponerse como API interna de previsión.
- Validación de un pipeline de forecasting antes de sustituir datos sintéticos por reales: el modelo sirve como referencia funcional para comprobar el flujo de entrada/salida y la política de stock.
- Análisis de sensibilidad de la política de inventario: al variar la ruta y la fecha de salida dentro del horizonte de 90 días se puede estudiar cómo responde el cuantil 90 por producto.
- Automatización de informes operativos: mediante `predict.py` en un cron o job programado se pueden generar recomendaciones de stock por salida para las rutas cubiertas.
- Docencia o prototipado de forecasting con kernel regression: el código fuente incluido (`chaikapredict/`) permite estudiar una implementación concreta de ensemble de kernels con estadísticos suficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las métricas de calibración guardadas son metadatos operativos y no una puntuación de test independiente, por lo que no deben interpretarse como evaluación held-out.

## Requisitos de hardware

- VRAM: no aplicable; el modelo es un artefacto joblib de regresión por kernel y se ejecuta en CPU.
- GPU recomendadas: no aplicable; no requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y las dependencias son numéricas (Python 3.11 y `requirements.txt` con versiones fijadas del servidor desplegado).
- Despliegue: ejecución local con `python predict.py`, importación como `ChaikaPredictor`, carga desde el Hub con `snapshot_download` y `run_from_hub.py`, o publicación como Docker Space.
- Latencia y throughput: no disponibles. Al ser un modelo de kernel sobre estadísticos suficientes y con pocas rutas, la inferencia es ligera, pero no se han publicado cifras.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (forecasting de demanda ferroviaria con política de stock) en la información disponible. Las alternativas genéricas de series temporales (por ejemplo, modelos estadísticos clásicos o librerías de forecasting) no se han evaluado en esta ficha por falta de datos del autor.

## Limitaciones y advertencias

- Entrenado sobre ventas sintéticas: los resultados no reflejan demanda real ni disponibilidad real de stock.
- Cobertura limitada a cuatro rutas (`SYN-MOW-KAZAN`, `SYN-MOW-SOCHI`, `SYN-MOW-SPB`, `SYN-SPB-PSKOV`); las rutas no vistas se rechazan.
- Horizonte máximo de 90 días desde el corte de historial; fechas anteriores al corte o posteriores al horizonte se rechazan.
- El cuantil 90 por producto es una política estimada, no una garantía de disponibilidad para cada artículo en cada viaje.
- No infiere etiquetas de horario de verano ni de salida temprana/tardía.
- Los recuentos de pasajeros, los stockouts reales, las zonas horarias locales y las rutas arbitrarias no vistas requieren datos y validación separados.
- Las métricas de calibración guardadas no son una evaluación independiente; no deben presentarse como held-out.
- El export no se reentrena ni se actualiza automáticamente; queda congelado en la versión `20261206-143240-5f04cd67`.
- Riesgo de seguridad: joblib deserializa objetos Python, por lo que solo debe cargarse código y artefactos de repositorios de confianza. El checksum detecta corrupción, no autenticidad del repositorio.
- Licencia no declarada: el autor no afirma una licencia nueva para el modelo ni el código, por lo que el uso comercial queda sin marco explícito y debe consultarse con el autor.
- El modelo no incluye widget de inferencia estándar en el Hub; es necesario usar el loader incluido o desplegar el Docker Space.
- Idiomas: solo ruso en los nombres de producto y metadatos; no hay capacidades multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aezggg/chaika-predict
- Dataset de entrenamiento (referenciado, distribuido por separado): `HF_USERNAME/chaika-train-sales`
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
