# Irsyadhm/hashwatt

## Resumen

HASHWATT es un modelo tabular de regresión basado en LightGBM que estima la producción eléctrica "razonable" de un tejado solar en intervalos de 15 minutos y devuelve dos umbrales adicionales: uno de duda y otro de rechazo temporal. Lo desarrollan Irsyad Hakim Fith Sach y Bimo Satrio (Universidad de Brawijaya) como material para el ensayo IYIEC 2027, y se publica en Hugging Face bajo el identificador `Irsyadhm/hashwatt`.

El problema que aborda es la detección de anomalías y fraude en la generación fotovoltaica distribuida, un aspecto relevante para los sistemas de certificados de energía renovable (REC): el modelo predice la producción esperada en kW por kWp y, mediante predicción conforme (conformal prediction), acota cuándo un valor debe revisarse por un humano o rechazarse. No es un modelo de lenguaje ni un transformer: es un conjunto de árboles potenciado por gradientes entrenado sobre datos tabulares, por lo que su huella de cómputo es muy reducida y su despliegue puede hacerse en CPU.

El modelo se entrenó con 72 tejados de 2014-2015 y se calibró en 2016; se evaluó en 2017 sobre tejados no vistos. El autor advierte explícitamente que no se ha entrenado para Indonesia y que debe reentrenarse y recalibrarse antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (árboles potenciado por gradientes), regresión tabular con predicción conforme |
| Parametros totales | No aplica / no disponible (modelo de árboles; el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada tabular de 22 características por observación; ventana temporal de 15 minutos) |
| Tipos de cuantizacion | No disponible (no aplica a LightGBM) |
| Idiomas soportados | Indonesia (`id`) para documentación y etiquetas; el modelo opera sobre datos numéricos |
| Licencia | CC BY 4.0 |
| Formato de pesos | Modelos LightGBM serializados en texto (`hashwatt_tebakan.txt`, `hashwatt_ragu.txt`) + `kalibrasi.json` |

## Arquitectura y entrenamiento

El modelo es un ensemble de árboles potenciado por gradientes implementado con la librería LightGBM. La entrada consiste en 22 características calculadas a partir de datos de generación fotovoltaica de los conjuntos de Visser et al. (175 sistemas, CC BY 4.0) y de datos meteorológicos horarios de NASA POWER; los datos originales se remuestrearon a intervalos de 15 minutos y se normalizaron por la capacidad instalada. La salida es una predicción en kW por kWp, más dos límites calibrados (duda y rechazo temporal) que permiten decidir si un valor debe aceptarse, revisarse por un humano o rechazarse.

El entrenamiento se realizó con 72 tejados de los años 2014-2015, con 15 tejados adicionales para seleccionar el diseño, calibración en 2016 y prueba en 2017. Los pesos publicados corresponden a la primera repetición (semilla 0), con un error de capacidad del 2,70%. El autor reporta además un experimento de réplica en Brasil con 22 plantas del conjunto BR-PVGen (datos solo para prueba, no incluidos), reentrenando con la misma receta.

## Capacidades

- Predicción tabular de producción fotovoltaica cada 15 minutos, expresada en kW por kWp.
- Cuantificación de incertidumbre mediante predicción conforme, con dos umbrales calibrados: duda y rechazo temporal.
- Detección de anomalías y valores anómalos en informes de generación.
- Descomposición a escala diaria y mensual (el autor reporta MAE diaria y mensual además de la de 15 minutos).
- Funcionamiento offline en CPU y ejecución en navegador mediante la carpeta `web/` incluida en el repositorio.
- Interfaz Python (`HashWatt`) y notebook de demostración en Colab.
- No dispone de generación de texto, razonamiento simbólico, código, visión, audio ni capacidad conversacional.

## Casos de uso

- Verificación de informes de generación en certificados de energía renovable: el modelo predice la producción esperada para cada intervalo de 15 minutos y señala los valores fuera de los umbrales de duda, de forma que solo se revisan los casos anómalos.
- Auditoría de sistemas fotovoltaicos distribuidos: con 22 características y datos meteorológicos horarios se puede comparar la producción reportada con la esperada y detectar desviaciones sostenidas.
- Detección de fraude en la declaración de kWh: el autor simula ataques y reporta un 3,3 % de kWh falsos que pasan los límites y un 1,1 % de informes honrados rechazados (con dos sensores).
- Planificación de mantenimiento: predicciones diarias y mensuales permiten identificar caídas de rendimiento que sugieran suciedad, sombreado o fallos de inversor.
- Integración en pipelines de datos: al ser LightGBM serializado en texto y con un script Python mínimo, se puede embeber en procesos de control de calidad de series temporales energéticas.
- Réplica geográfica: el autor reporta que la receta se reentrenó en Brasil (22 plantas BR-PVGen) con un error diario del 8,8 %, lo que muestra un patrón de transferencia a otros mercados previa recalibración.
- Ejecución en navegador: la carpeta `web/` permite demostraciones interactivas sin instalar dependencias.

## Benchmarks y rendimiento

El autor publica una comparativa frente a una línea base de "media de vecinos" (valores medios de los tejados cercanos) evaluada en 5 repeticiones sobre tejados no vistos de 2017. El archivo publicado corresponde a la repetición 1 (semilla 0).

| Metrica | Media de vecinos | HASHWATT |
|---|---|---|
| MAE cada 15 min / capacidad del panel | 5,6 % | 2,7 % |
| MAE cada 15 min / producción | 20,7 % | 10,1 % |
| MAE diaria / producción | 10,0 % | 4,2 % |
| MAE mensual / producción | 7,7 % | 2,4 % |
| R² | 0,826 | 0,959 |
| Cobertura bajo el límite de duda (promesa 95 %) | — | 95,6 % |

En la prueba de simulación de ataques, el 3,3 % de los kWh falsos pasa y el 1,1 % de los informes honrados se rechaza (conjunto de dos sensores). En Brasil (reentrenamiento con la misma receta, 22 plantas BR-PVGen no vistas), el error diario es del 8,8 % y el 95,9 % de los valores honrados queda por debajo del límite del 95 %.

## Requisitos de hardware

- Inferencia en CPU: al ser un modelo LightGBM en texto, cabe en cualquier máquina; el repositorio ocupa 0,0 GB según Hugging Face.
- VRAM: no disponible; no requiere GPU.
- GPU recomendadas: no disponibles; no es necesario GPU.
- Modelos consumer: el conjunto cabe en CPU de portátil y se ha empaquetado una versión para navegador (`web/`).
- Opciones de despliegue: el propio script `hashwatt_model.py` incluido en el repositorio, la notebook de Colab y la carpeta `web/`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; el autor reporta entrenamiento y prueba mediante scripts en `kode/`.

## Comparativa con modelos similares

| Modelo / referencia | Tipo | Contexto o entrada | Rendimiento reportado | Licencia |
|---|---|---|---|---|
| HASHWATT (este modelo) | LightGBM + predicción conforme | 22 características, ventana de 15 min | MAE 15 min 2,7 % / capacidad; R² 0,959 | CC BY 4.0 |
| Línea base "media de vecinos" | Valores medios de tejados cercanos | Ventana de 15 min | MAE 15 min 5,6 % / capacidad; R² 0,826 | no aplica (referencia del propio autor) |
| Modelos estadísticos clásicos para PV (p. ej. regresión lineal o random forest) | Regresión tabular | 15 min | no disponible en la información proporcionada | no disponible |
| Modelos de detección de anomalías para PV (p. ej. Isolation Forest) | Detección de anomalías | 15 min | no disponible en la información proporcionada | no disponible |

No se dispone de una comparativa directa con otros modelos publicados de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- **No entrenado para Indonesia.** El autor indica explícitamente que debe reentrenarse y recalibrarse antes de cualquier uso en ese país.
- La prueba de fraude es una simulación: el instrumental de medida aún no está construido.
- Incrementos del 10-20 % de producción a menudo pasan inadvertidos en un informe individual.
- El modelo se debilita cuando muchos vecinos actúan coordinadamente o cuando los vecinos están a más de 3 km de distancia.
- No debe usarse como única base para sancionar a personas: los casos dudosos deben ser revisados por humanos.
- La línea base de comparación y las métricas corresponden a tejados de 2017 no vistos; los resultados pueden variar en otras regiones y condiciones climáticas.
- La documentación y las etiquetas están en indonesio, lo que puede dificultar la adopción en otros mercados.
- Licencia CC BY 4.0: permite uso comercial con atribución; no se documentan restricciones de uso adicionales.
- El repositorio de pesos ocupa 0,0 GB en Hugging Face y los pesos se publican en formato de texto de LightGBM, no en safetensors ni GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Irsyadhm/hashwatt
- Notebook de demostración (Colab): https://colab.research.google.com/#fileId=https://huggingface.co/Irsyadhm/hashwatt/blob/main/HASHWATT_demo.ipynb
- Dataset Visser et al. (2022), Zenodo, CC BY 4.0: https://doi.org/10.5281/zenodo.10953360
- Dataset BR-PVGen (de Jesus et al., 2026), IEEE Access, 14: https://doi.org/10.1109/ACCESS.2026.3744444
- NASA POWER (datos meteorológicos): no se proporciona URL en la información disponible
