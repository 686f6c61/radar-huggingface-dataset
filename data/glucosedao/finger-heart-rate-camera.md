# GlucoseDao/finger-heart-rate-camera

## Resumen

`GlucoseDao/finger-heart-rate-camera` es un modelo ONNX de 15 KB que estima la frecuencia cardiaca a partir de la señal de fotopletismografía (PPG) capturada al colocar un dedo sobre la cámara trasera de un smartphone con la linterna encendida. El modelo recibe la media del canal rojo de cada fotograma (escala 0-255) muestreada a 30 Hz y devuelve una señal de latido por muestra junto con una puntuación de calidad entre 0 y 1 que indica si la medición es fiable. Lo desarrolla GlucoseDao como código de investigación dentro del proyecto glucosuite-ml, y no está concebido como dispositivo médico.

Se trata de un modelo muy pequeño (el grafo completo ocupa unos 15 KB) que integra todo el procesado de señal: eliminación de deriva, filtro paso banda de 40 a 180 lpm, análisis espectral para localizar la frecuencia dominante y un modelo logístico de calidad sobre tres características del espectro. Está entrenado y evaluado sobre el conjunto BUT PPG (1.926 grabaciones de 10 segundos de 30 personas), lo que lo hace relevante para aplicaciones móviles de bajo consumo que necesitan una primera estimación de frecuencia cardiaca con control explícito de fiabilidad.

La relevancia práctica del modelo reside en su transparencia: publica métricas de error frente a ECG de referencia y una puntuación de calidad calibrada (AUROC 0,77 frente a la etiqueta de calidad de expertos), lo que permite descartar mediciones dudosas antes de mostrar un número al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Procesado de señal en grafo ONNX: eliminación de deriva, filtro paso banda 40-180 lpm, análisis espectral, señal de latido y modelo logístico de calidad |
| Parametros totales | No disponible (grafo de 15 KB; predominan operaciones de procesado de señal, no pesos densos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de T muestras (300 a 1800, equivalentes a 10-60 s a 30 Hz) |
| Tipos de cuantizacion | No disponible (modelo ya exportado a ONNX en float32) |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo no es una red neuronal profunda al uso, sino un pipeline de procesado de señal empaquetado en un único grafo ONNX. Recibe una señal PPG de una sola dimensión (media del canal rojo por fotograma, `[1, 1, T]`, float32, valores 0-255, a 30 Hz) y aplica secuencialmente: eliminación de deriva de línea base, filtro paso banda entre 40 y 180 lpm, transformada espectral para localizar la frecuencia cardiaca dominante, extracción de la señal de latido mantenida cerca de esa frecuencia y, finalmente, un modelo logístico de calidad calculado sobre tres características del espectro. La salida son dos tensores: `beat` (`[1, T]`, puntuación por muestra donde un latido es un máximo local por encima de 0,5, contando el mayor de dos picos separados por menos de 10 muestras) y `quality` (`[1]`, escalar 0-1).

El entrenamiento y la validación se realizaron sobre BUT PPG (Brno University of Technology Smartphone PPG Database), con 1.926 grabaciones de 10 segundos de 30 personas capturadas con un Xiaomi Mi9 y un Huawei P20 Pro, comparadas contra frecuencia cardiaca obtenida por ECG de pecho. La validación de la calidad se hizo con 5 particiones por persona (personas no vistas en entrenamiento). El autor indica que comparó contra una CNN pequeña (peor resultado) y contra un chequeo de calidad más fuerte (sin mejora). El script de exportación es `scripts/finger_hr_export.py` en el commit b34e5eb del repositorio glucosuite-ml.

## Capacidades

- Estimación de frecuencia cardiaca a partir de PPG de cámara de smartphone (dedo sobre la lente trasera con linterna).
- Detección de latidos individuales mediante máximos locales de la señal `beat`.
- Puntuación de calidad de la grabación (0-1) que permite descartar mediciones no fiables.
- Procesado completo autocontenido dentro del grafo ONNX (sin dependencias de preprocesado externo más allá de calcular la media del canal rojo por fotograma).
- Ejecución en dispositivos móviles por su tamaño reducido (15 KB).
- No soporta tool calling, agentes, razonamiento multilingüe ni generación de texto: es un modelo de señal, no de lenguaje.
- No ofrece modo thinking, visión general ni audio.

## Casos de uso

- Aplicaciones móviles de bienestar: integración en una app Android/iOS que capture la media del canal rojo por fotograma y llame al modelo ONNX para mostrar una estimación de frecuencia cardiaca en reposo, descartando resultados con calidad inferior a 0,7.
- Triaje previo en telemedicina: usar la puntuación de calidad para decidir si la medición del paciente es apta para enviar al profesional o si conviene pedir un reintento, reduciendo falsos datos en el historial.
- Investigación en PPG de smartphone: el modelo sirve como línea base reproducible (con métricas publicadas sobre BUT PPG) para comparar nuevos algoritmos de extracción de frecuencia cardiaca.
- Monitorización de estrés o recuperación: al estimar la frecuencia cardiaca puntual en reposo, puede alimentar índices derivados en apps de salud, siempre que se respete la advertencia de que la dispersión de intervalos no es una medida de variabilidad de la frecuencia cardiaca.
- Educación y demos de procesado de señal: el grafo de 15 KB y el script `example.py` permiten ilustrar un pipeline completo de PPG (deriva, filtrado, espectro, calidad) en cursos o talleres.
- Validación de hardware de cámara: comparar la calidad de señal PPG entre distintos modelos de smartphone usando la puntuación `quality` como métrica objetiva.
- Filtrado de grabaciones en estudios poblacionales: aplicar el modelo a grandes volúmenes de grabaciones de 10-60 s para seleccionar automáticamente las que superan el umbral de calidad antes del análisis manual.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre BUT PPG (1.926 grabaciones de 10 s, 30 personas, Xiaomi Mi9 y Huawei P20 Pro), comparando con ECG de pecho:

| Registros | Proporción | Dentro de 5 lpm del ECG | Error medio, lpm [IC 95 %] |
|---|---|---|---|
| Calidad ≥ 0,7 | 12 % | 76 % | 4,9 [2,5; 9,4] |
| Calidad ≥ 0,5 | 24 % | 61 % | 8,3 [4,8; 13,4] |
| Todos | 100 % | 27 % | 20,5 [17,1; 23,8] |
| Adivinar la media | — | — | 11,2 |

Calidad frente a la etiqueta bueno/malo de los expertos: AUROC 0,77. Los expertos solo pudieron leer el 32 % de las grabaciones de BUT PPG, que incluyen casos deliberadamente malos (presión excesiva, movimiento del dedo, caminar, hablar, cambios de luz). En la grabación de referencia el modelo lee 85,1 lpm donde el ECG marca 81 lpm.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un grafo ONNX de 15 KB que se ejecuta en CPU.
- GPU: no requiere GPU; puede ejecutarse en CPU de smartphone, Raspberry Pi o servidor sin aceleración.
- Cabe en cualquier GPU consumer y en cualquier dispositivo móvil; no necesita aceleración por hardware.
- Despliegue: ONNX Runtime (`pip install onnxruntime numpy scipy`), tal como indica el ejemplo del autor; también puede integrarse en apps móviles mediante ONNX Runtime Mobile.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del grafo se espera una latencia muy baja, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (estimación de frecuencia cardiaca por PPG de cámara de smartphone en formato ONNX) con parámetros, contexto o licencia verificables.

## Limitaciones y advertencias

- No es un dispositivo médico; es código de investigación y no debe usarse para diagnóstico ni decisiones clínicas.
- Solo es útil junto con su control de calidad: con calidad ≥ 0,7 solo el 12 % de las grabaciones de BUT PPG superan el umbral, y el usuario necesitará a menudo más de un intento.
- El modelo se entrenó y evaluó únicamente con un Xiaomi Mi9 y un Huawei P20 Pro; su comportamiento en otros teléfonos es desconocido.
- BUT PPG solo contiene grabaciones de 10 s; no se ha validado con grabaciones más largas (hasta 60 s en la entrada).
- No se ha evaluado el rendimiento en piel oscura bajo la linterna, un factor conocido de sesgo en PPG óptico.
- La dispersión de los intervalos entre latidos no es una medida de variabilidad de la frecuencia cardiaca, porque el filtro paso banda estrecho suaviza los cambios latido a latido.
- Riesgo de estimaciones erróneas si la señal de entrada no cumple el formato esperado (media del canal rojo por fotograma, 30 Hz, 0-255, 10-60 s).
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el autor declara explícitamente que no es un dispositivo médico.
- El modelo no procesa texto ni idiomas; no aplican capacidades de generación, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/finger-heart-rate-camera
- Repositorio glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Commit de exportación: https://github.com/GlucoseDAO/glucosuite-ml/commit/b34e5eb
- Dataset BUT PPG (PhysioNet): https://physionet.org/content/butppg/2.0.0/
- Artículo de BUT PPG: https://doi.org/10.1155/2021/3453007
