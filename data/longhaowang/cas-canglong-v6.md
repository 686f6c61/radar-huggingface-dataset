# LonghaoWang/CAS-Canglong-V6

## Resumen
CAS-Canglong V6 es un modelo de predicción meteorológica subestacional desarrollado por LonghaoWang (grupo asociado al proyecto WeatherPre), orientado a la previsión de medias semanales a seis semanas vista con resolución de 0,25°. A diferencia de los modelos de predicción a corto plazo (días), se centra en el rango subestacional (S2S), prediciendo 26 campos de superficie y 10 variables en 5 niveles de presión (200, 300, 500, 700 y 850 hPa) a partir de las dos medias semanales previas a la inicialización.

El modelo tiene 137.038.844 parámetros en precisión float32 (pesos EMA) y se publica en formato safetensors bajo licencia MIT. Cada previsión es la media de cuatro miembros con semillas distintas (configuración "Stage B, ENS4"), lo que produce salidas más suaves que un ensamblado grande pero con menor varianza. Está pensado para generar outlooks semanales operativos.

Su relevancia radica en que cubre un nicho poco servido por modelos abiertos (S2S meteorológico) con pesos descargables, datos de normalización incluidos y un hindcast publicado para octubre de 2020. El modelo se finetuneó sobre medias semanales de ERA5 de 1979–2018, con selección de checkpoint en 2019.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda (detalles de red en `config.json`; no especificada en la model card) |
| Parametros totales | 137.038.844 (float32, pesos EMA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de predicción meteorológica, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No aplica (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` y `static.safetensors`) |

## Arquitectura y entrenamiento
CAS-Canglong V6 es un modelo de predicción meteorológica subestacional a 0,25° de resolución espacial (rejilla de 721×1440, con entradas de 26 campos de superficie y 10 variables en 5 niveles de presión). Acepta como entrada las medias de los días −14 a −8 y −7 a −1 antes de la inicialización (00 UTC), en unidades físicas de ERA5, y predice medias semanales de las seis semanas siguientes. La inferencia produce una previsión como media de cuatro miembros con semillas distintas (ENS4).

El entrenamiento se realizó sobre medias semanales de ERA5 de 1979–2018, con el checkpoint seleccionado sobre 2019. La model card señala que el modelo base (backbone, CAS-Canglong V3.5) se entrenó con datos anteriores a 2020, pero sus checkpoints se seleccionaron por pérdida de validación en 2020–2023, por lo que esos años no son un test completamente independiente. La ejecución "Stage B" conservó como mejor checkpoint su punto de partida (paso de optimizador 0), de modo que los pesos publicados equivalen al final de la Stage A. No se aplica corrección de deriva.

## Capacidades
- Predicción meteorológica subestacional: medias semanales a seis semanas vista con resolución de 0,25°.
- Salida de 26 campos de superficie y 10 variables en 5 niveles de presión (200, 300, 500, 700 y 850 hPa).
- Generación de ensembles deterministas mediante media de cuatro miembros con semillas distintas (ENS4).
- Entrada basada en ERA5 o análisis equivalentes, con variables normalizadas mediante `normalization.json` (media y desviación estándar por variable y nivel, ERA5 1940–2023).
- Uso en GPU (aproximadamente 18 GB libres) o mediante hindcast publicado sin GPU.
- No es un modelo de lenguaje: no soporta tool calling, agentes, generación de texto ni capacidades multilingües.

## Casos de uso
- Elaboración de outlooks semanales operativos: uso directo de las medias semanales a seis semanas para boletines meteorológicos subestacionales, aprovechando la resolución de 0,25° para mapas regionales.
- Predicción de precipitación acumulada semanal: la model card reporta mejor colocación de áreas de lluvia y lluvias semanales fuertes sobre China (error de área húmeda 12,7 frente a 15,8 puntos porcentuales del modelo anterior).
- Análisis de variables en altura: los 10 campos en 5 niveles de presión permiten estudiar patrones de circulación (z500, etc.) a escala subestacional.
- Evaluación retrospectiva mediante hindcasts: el directorio `hindcast/` incluye los nueve pronósticos de octubre de 2020 (a 1,5°), útiles para reproducir comparaciones sin GPU.
- Investigación en post-procesado y corrección de deriva: al no aplicar corrección de deriva, el modelo sirve de base para experimentos de calibración.
- Integración en pipelines de investigación climática: la API de WeatherPre (`weatherpre.canglong.CanglongV6`) permite ejecutar previsiones desde fechas arbitrarias con datos ERA5 normalizados.
- Docencia y prototipado de modelos S2S: pesos MIT y código abierto facilitan la reproducibilidad en entornos académicos.

## Benchmarks y rendimiento
La model card indica que la comparación "se está calculando a partir de estos ficheros" y que los resultados se añadirán; no hay tabla de benchmarks publicada. Sí se incluyen dos métricas cualitativas en la sección de límites: sobre 16 inicializaciones en 2020–2023 sobre China, el error de área húmeda es de 12,7 puntos porcentuales frente a 15,8 del modelo anterior, mientras que el RMSE de lluvia por punto de rejilla es mayor (3,21 frente a 3,09 mm/día).

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 18 GB libres en GPU (dato explícito de la model card).
- GPU recomendadas: no especificadas; cualquier GPU con al menos 18 GB de VRAM libre (por ejemplo, A100, H100, L40S o RTX 4090 de 24 GB) debería ser suficiente según el requisito declarado.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090), siempre que se disponga de ~18 GB libres.
- Opciones de despliegue: paquete `weatherpre` (instalación con `pip install "weatherpre[canglong] @ git+https://github.com/GISWLH/WeatherPre.git"`), ejecución con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Modo sin GPU: acceso a hindcasts publicados mediante `wp.forecast("canglong-v6", ...)` para las fechas disponibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks comparativos publicados en la información proporcionada. La model card menciona dos referencias internas del mismo grupo:

| Modelo | Tipo | Resolución / horizonte | Miembros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAS-Canglong V6 | Predicción S2S semanal | 0,25°, 6 semanas | 4 (ENS4) | MIT | Hugging Face + WeatherPre |
| CAS-Canglong R5.1 | Predicción diaria | Pasos diarios | 200 | No disponible | Hugging Face (modelo hermano) |
| Modelo anterior del grupo (no nombrado) | Predicción S2S | Semanal sobre China | No disponible | No disponible | Referenciado en límites |

## Limitaciones y advertencias
- La media de cuatro miembros es más suave que la de un ensemble grande; puede subestimar la variabilidad y los extremos.
- En 16 inicializaciones de 2020–2023 sobre China, el RMSE de lluvia por punto de rejilla fue peor que el del modelo anterior (3,21 frente a 3,09 mm/día), aunque mejoró la colocación de áreas de lluvia.
- No se aplica corrección de deriva, lo que puede introducir sesgos sistemáticos a plazos largos.
- Solo produce medias semanales; no sustituye avisos meteorológicos oficiales.
- Los años 2020–2023 no son un test completamente independiente (se usaron para seleccionar checkpoints del backbone V3.5), por lo que las puntuaciones en ese periodo pueden ser ligeramente optimistas.
- Requiere datos de entrada coherentes con ERA5 (medias diarias de los flujos; un único valor a las 00 UTC distorsiona los campos de radiación). SST y hielo marino sobre tierra pueden ser NaN.
- Licencia MIT para pesos y código, pero contiene información modificada del Copernicus Climate Change Service (ERA5); ni la Comisión Europea ni ECMWF se responsabilizan de su uso.
- No es un modelo de lenguaje: no soporta texto, código, tool calling ni agentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LonghaoWang/CAS-Canglong-V6
- Código (WeatherPre, módulo canglong v6): https://github.com/GISWLH/WeatherPre/tree/main/weatherpre/canglong/v6
- Repositorio WeatherPre: https://github.com/GISWLH/WeatherPre
- Modelo hermano CAS-Canglong R5.1: https://huggingface.co/LonghaoWang/CAS-Canglong-R5.1
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
