# GlucoseDao/finger-heart-rate-camera

## Resumen

`GlucoseDao/finger-heart-rate-camera` es un modelo ONNX de 15 KB desarrollado por GlucoseDAO dentro de su proyecto GlucoSuite, pensado para medir la frecuencia cardiaca a partir de la cámara trasera de un smartphone con el flash encendido. El modelo no es una red neuronal generativa: combina procesado de señal determinista (eliminación de deriva, filtro paso banda de 40 a 180 bpm, análisis espectral para localizar la frecuencia dominante y una señal de latido anclada a esa frecuencia) con un modelo logístico de calidad entrenado sobre tres características del espectro. La entrada es la media del valor rojo de cada fotograma a 30 Hz durante 10 a 60 segundos, y la salida es una puntuación de latido por muestra más un score de calidad entre 0 y 1.

El modelo resuelve un problema concreto de salud móvil: obtener una estimación fiable de pulsaciones usando solo hardware de consumo, sin sensores dedicados, y con un mecanismo explícito para descartar lecturas poco fiables. Está entrenado sobre el dataset público BUT PPG (1.926 grabaciones de 30 personas en Xiaomi Mi9 y Huawei P20 Pro) y se integra en la aplicación GlucoWatch/GlucoPhone para Android y Wear OS. Su relevancia radica en que demuestra que una pipeline de señal clásica más un clasificador ligero de calidad puede ejecutarse íntegramente en el dispositivo, con una huella de 15 KB y latencia despreciable, y con métricas de fiabilidad publicadas de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de procesado de señal (eliminación de deriva, filtro paso banda 40-180 bpm, análisis espectral, señal de latido) más modelo logístico de calidad sobre tres características del espectro; todo empaquetado en un grafo ONNX |
| Parametros totales | No disponible (grafo ONNX de 15 KB; no se detalla el número de parámetros del modelo logístico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 10 a 60 s (T entre 300 y 1800 muestras a 30 Hz) |
| Tipos de cuantizacion | No disponible (el artefacto es un grafo ONNX de 15 KB; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo numérico, sin componente lingüístico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (grafo único de 15 KB) más `anymodel.json` para la integración con GlucoPhone |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni MoE. El núcleo es un pipeline determinista de procesado de señal fotopletismográfica: a partir de la media del canal rojo de cada fotograma (valores 0-255 a 30 Hz), se elimina la deriva de baja frecuencia, se aplica un filtro paso banda entre 40 y 180 bpm, se calcula el espectro para localizar la frecuencia dominante y se construye una señal de latido anclada a esa frecuencia. Sobre la salida de latido se aplica una regla fija: un latido es un máximo local por encima de 0,5, y entre dos candidatos separados por menos de 10 muestras (0,33 s) se conserva el de mayor valor. La frecuencia cardiaca se obtiene como 60 dividido por el tiempo medio entre latidos.

El único componente entrenado es el modelo logístico de calidad, supervisado sobre el dataset BUT PPG (CC BY 4.0), que contiene 1.926 grabaciones de 10 segundos de 30 personas en un Xiaomi Mi9 y un Huawei P20 Pro, etiquetadas contra la frecuencia cardiaca de un ECG de pecho. La validación se realizó con 5 folds agrupados por persona para que el modelo de calidad nunca viera individuos durante el entrenamiento. El modelo se entrenó y publica dentro del repositorio `glucosuite-ml` de GlucoseDAO. A partir de la versión v2 (2026-12-12) el sistema selecciona los 10 segundos más estables de una grabación más larga; en un Samsung S22 con una grabación de 47 s esto elevó la calidad de 0,14 a 0,65 manteniendo 70,7 bpm, aunque el autor advierte que no se ha medido si la selección de la mejor ventana deja pasar más tasas erróneas.

## Capacidades

- Estimación de frecuencia cardiaca a partir de la media del canal rojo de la cámara trasera del teléfono con el flash encendido, en ventanas de 10 a 60 segundos a 30 Hz.
- Detección de latidos individuales mediante la salida `beat` (puntuación por muestra con umbral 0,5 y separación mínima de 10 muestras).
- Puntuación de calidad `quality` entre 0 y 1 que permite descartar grabaciones poco fiables; por debajo de 0,7 la aplicación no muestra número y pide repetir la medición.
- Funcionamiento completamente en el dispositivo (on-device), sin conexión a servidor, con un grafo ONNX de 15 KB.
- Procesado de vídeo subido además de cámara en directo: `reference.mp4` (10 s, 30 fps, 160x120, H.264) produce 14 latidos, 84,5 bpm y calidad 0,87.
- Integración con la aplicación GlucoWatch/GlucoPhone mediante `anymodel.json` para la entrada de cámara.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües; es un modelo numérico específico de una única tarea.

## Casos de uso

- Medición de pulsaciones en aplicaciones de bienestar móvil: el modelo procesa la señal PPG capturada por la cámara trasera con el flash encendido y devuelve la frecuencia cardiaca junto con un score de calidad que permite al usuario saber si la lectura es fiable antes de mostrarla.
- Integración en aplicaciones Android y Wear OS mediante GlucoWatch/GlucoPhone: el modelo se carga desde el menú "Any model → Add a model → On this phone" y funciona tanto con la cámara en directo como con un vídeo subido, lo que permite validar la pipeline en el emulador sin hardware real.
- Filtrado de grabaciones en estudios de investigación: el score de calidad (AUROC 0,77 frente a la etiqueta bueno/malo de expertos) permite descartar automáticamente grabaciones ruidosas antes de análisis posteriores, algo relevante dado que en BUT PPG solo el 32 % de las grabaciones fueron legibles por expertos.
- Telemedicina de bajo coste: al no requerir sensor dedicado ni conexión, el modelo permite obtener una estimación de frecuencia cardiaca en dispositivos de gama media con hardware de cámara estándar, útil en contextos donde no hay pulsímetro disponible.
- Validación y pruebas de pipeline de vídeo: el fichero `reference.mp4` y el script `example.py` permiten verificar que una integración produce los resultados esperados (14 latidos, calidad 0,89, 85,1 bpm con `reference.csv`) antes de desplegar en producción.
- Monitorización puntual en aplicaciones de salud preventiva: el modelo puede ejecutarse en segundo plano durante una ventana de 10 a 60 s y, a partir de la v2, seleccionar automáticamente los 10 segundos más estables de una grabación más larga para mejorar la calidad de la lectura.
- Investigación en procesado de señal PPG: el código fuente en `glucosuite-ml` y el registro de ejecuciones (`RUN_LOG.md`, RM13) sirven como referencia reproducible para comparar pipelines de extracción de frecuencia cardiaca desde cámara.

## Benchmarks y rendimiento

Resultados publicados sobre BUT PPG (1.926 grabaciones de 10 s de 30 personas, Xiaomi Mi9 y Huawei P20 Pro, contra ECG de pecho; validación con 5 folds agrupados por persona):

| Grabaciones | Proporción | Dentro de 5 bpm del ECG | Error medio, bpm [IC 95 %] |
|---|---|---|---|
| Calidad ≥ 0,7 | 12 % | 76 % | 4,9 [2,5; 9,4] |
| Calidad ≥ 0,5 | 24 % | 61 % | 8,3 [4,8; 13,4] |
| Todas | 100 % | 27 % | 20,5 [17,1; 23,8] |
| Adivinar la media | — | — | 11,2 |

- AUROC del score de calidad frente a la etiqueta bueno/malo de expertos: 0,77.
- Banda de calidad 0,4-0,7 (mostrada como "uncertain" cuando la app lo soporte): 18 % de las grabaciones, 45 % dentro de 5 bpm, error medio 12,5 bpm.
- Referencia de vídeo (`reference.mp4`): 14 latidos, 84,5 bpm, calidad 0,87.
- Referencia de CSV (`reference.csv`): 14 latidos, calidad 0,89, 85,1 bpm.
- Mejora con la ventana estable v2: en un Samsung S22 con 47 s de grabación, la calidad pasó de 0,14 a 0,65 manteniendo 70,7 bpm.
- No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el grafo ONNX ocupa 15 KB y el procesado se ejecuta sobre la señal de la cámara, no sobre un modelo de gran tamaño.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU de smartphone Android o Wear OS.
- Cabe en cualquier dispositivo con ONNX Runtime y acceso a la cámara trasera; validado en emulador Android y en un Samsung S22 real.
- Opciones de despliegue: ONNX Runtime (`pip install onnxruntime numpy scipy` para el script `example.py`), aplicación GlucoWatch/GlucoPhone para Android y Wear OS.
- Latencia y throughput: no disponibles de forma explícita; el procesado se realiza sobre ventanas de 10 a 60 s de señal a 30 Hz (300 a 1800 muestras), por lo que el coste computacional es mínimo comparado con la captura.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GlucoseDao/finger-heart-rate-camera | Pipeline de señal + logístico de calidad (ONNX) | 15 KB | Media del canal rojo de la cámara a 30 Hz, 10-60 s | Latidos + score de calidad | CC BY 4.0 | Hugging Face + GlucoWatch/GlucoPhone |
| Otros modelos PPG en GlucoSuite | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible | Colección GlucoSuite en Hugging Face |
| Librerías clásicas de PPG (p. ej. implementaciones de detección de picos) | Procesado de señal sin modelo de calidad entrenado | Variable | Señal PPG | Frecuencia cardiaca | Variable | Repositorios abiertos |

No se dispone de información detallada sobre modelos comparables adicionales en la documentación proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el propio autor lo describe como código de investigación de `glucosuite-ml`, no apto para diagnóstico ni uso clínico.
- El modelo solo es útil junto con su comprobación de calidad: sobre todas las grabaciones de BUT PPG, solo el 27 % queda dentro de 5 bpm del ECG, con un error medio de 20,5 bpm; el score de calidad es imprescindible para descartar lecturas malas.
- En BUT PPG la mayoría de las grabaciones son malas a propósito (presión fuerte, movimiento del dedo, caminar, hablar, cambios de luz); los expertos solo pudieron leer el 32 %, por lo que el usuario necesitará a menudo más de un intento.
- La banda de calidad 0,4-0,7 está pendiente de soporte en la aplicación (issue glucowatch #27); hasta entonces, por debajo de 0,7 no se muestra número.
- La selección de la mejor ventana de 10 s introducida en v2 no ha sido evaluada en cuanto a si deja pasar más tasas erróneas.
- La dispersión de los intervalos entre latidos no es una medida de variabilidad de la frecuencia cardiaca: el filtro paso banda estrecho suaviza los cambios latido a latido.
- Una sola foto no funciona: la tasa requiere una secuencia de fotogramas.
- No se ha comprobado con un dedo real en un teléfono real ni está incluido en una release; las pruebas se limitaron al emulador Android y a un Samsung S22 con una grabación concreta.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el autor no ofrece garantías de idoneidad clínica.
- No se documentan sesgos demográficos ni de tono de piel, aunque el dataset de entrenamiento (30 personas, dos modelos de teléfono) es reducido y puede no representar a poblaciones diversas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/finger-heart-rate-camera
- Colección GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Repositorio glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Registro de ejecuciones (RUN_LOG.md): https://github.com/GlucoseDAO/glucosuite-ml/blob/main/docs/RUN_LOG.md
- Aplicación GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Última release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Guía de instalación en teléfono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Issue #27 (soporte de banda "uncertain"): https://github.com/GlucoseDAO/glucowatch/issues/27
- Dataset BUT PPG: https://physionet.org/content/butppg/2.0.0/
