# Irsyadhm/hashwatt

## Resumen
HASHWATT es un modelo tabular de regresión basado en LightGBM desarrollado por Irsyad Hakim Fith Sach y Bimo Satrio (Universidad de Brawijaya) para la IYIEC 2027. Su objetivo es estimar la producción eléctrica "razonable" de un tejado solar en intervalos de 15 minutos, expresada en kW por kWp, y emitir simultáneamente dos cotas de decisión: una banda de "duda" y un límite de "rechazo temporal". El modelo se plantea como una herramienta de control de calidad y detección de anomalías en certificados de energía renovable, aplicable a datos de generación fotovoltaica.

Técnicamente no es un modelo de lenguaje: se trata de un conjunto de modelos de boosting de gradiente sobre árboles (LightGBM) con predicción conforme para cuantificar incertidumbre. Se distribuye junto a un runner en Python (`hashwatt_model.py`) y una demo en Jupyter/Colab, y se entrenó sobre datos públicos de 175 sistemas fotovoltaicos (Visser et al., Zenodo, CC BY 4.0) agregados a 15 minutos con 22 características derivadas y datos meteorológicos horarios de NASA POWER. El modelo entra en una categoría poco cubierta por los catálogos habituales: modelos ligeros y auditables para verificación de producción solar, con calibración estadística explícita de sus límites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de árboles de decisión con boosting de gradiente (LightGBM) más predicción conforme para bandas de decisión |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; ventana de 15 minutos por observación) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Indonesio (id) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Modelos LightGBM serializados en texto (`hashwatt_tebakan.txt`, `hashwatt_ragu.txt`) más `kalibrasi.json` |

## Arquitectura y entrenamiento
El modelo es un regresor tabular de LightGBM que estima la producción esperada en kW por kWp para una ventana de 15 minutos. A partir de esa predicción y de un fichero de calibración (`kalibrasi.json`) se calculan dos umbrales: `batas_ragu` (banda de duda) y `batas_tolak` (límite de rechazo), lo que permite clasificar cada observación como aceptable, dudosa o rechazable. La salida incluye la predicción, ambos límites y la decisión (`keputusan`). La conversión a kWh por 15 minutos se obtiene multiplicando por la capacidad del panel (kWp) por 0,25.

El entrenamiento usó 72 tejados con datos de 2014 y 2015; la selección de diseño empleó 15 tejados adicionales, la calibración 2016 y la evaluación 2017. Los datos provienen del conjunto público de Visser, Elsinga, AlSkaif y van Sark (Zenodo, CC BY 4.0), remuestreado a 15 minutos, normalizado por capacidad y transformado en 22 características, complementado con datos meteorológicos horarios de NASA POWER. El repositorio incluye el código de entrenamiento y evaluación (`kode/`), los resultados agregados (`hasil_v2.json`) y dos ficheros de datos de ejemplo.

## Capacidades
- Regresión tabular para estimar producción solar en kW por kWp cada 15 minutos.
- Emisión de dos bandas de decisión calibradas (duda y rechazo) mediante predicción conforme.
- Detección de anomalías y de manipulación en informes de generación.
- Agregación a escala diaria y mensual a partir de las predicciones de 15 minutos.
- Ejecución en navegador mediante la carpeta `web/`.
- Integración en Python con un API mínima (`HashWatt(p).periksa(...)`).
- Modelo de tamaño reducido y entrenable de nuevo con datos propios.
- No dispone de capacidades de generación de texto, razonamiento conversacional, código, visión ni tool calling.

## Casos de uso
- Verificación de certificados de energía renovable: el modelo compara la producción declarada por un tejado con la banda razonable y marca informes dudosos o rechazables, gracias a sus límites calibrados (95,6 % de cobertura bajo la banda de duda).
- Control de calidad de telemetría fotovoltaica: permite separar fallos de sensor o caídas anómalas de la variabilidad meteorológica normal en series de 15 minutos.
- Detección de fraude en agregadores solares: con dos sensores vecinos midiendo de forma independiente, la simulación indica un 3,3 % de kWh falsos admitidos y un 1,2 % de informes honestos rechazados.
- Auditoría de carteras de tejados en mercados con certificación por generación: agregando las predicciones diarias y mensuales (MAE del 4,2 % y 2,4 % sobre producción) se generan informes de consistencia a escala de cartera.
- Herramienta de priorización para revisión humana: los casos clasificados como dudosos se derivan a inspección, mientras los aceptables se validan automáticamente.
- Prototipado en cuadernos y demos web: el modelo cabe en el repositorio y se carga con `snapshot_download`, lo que permite desplegarlo en Colab o en una página estática para presentaciones y validaciones rápidas.
- Reentrenamiento regional: la estructura de 22 características y el pipeline de calibración sirven de plantilla para adaptar el modelo a otras redes de tejados con datos locales.

## Benchmarks y rendimiento
Resultados publicados por el autor, media de 5 repeticiones sobre tejados no vistos en 2017 (el fichero distribuido corresponde a la repetición 1, semilla 0, con error de capacidad del 2,70 %):

| Metrica | Modelo anterior | HASHWATT |
|---|---|---|
| MAE por 15 minutos / capacidad del panel | 3,4 % | 2,7 % |
| MAE por 15 minutos / producción | 12,7 % | 10,1 % |
| MAE diario / producción | 6,2 % | 4,2 % |
| MAE mensual / producción | 4,7 % | 2,4 % |
| R² | 0,938 | 0,959 |
| Cobertura bajo la banda de duda (objetivo 95 %) | No disponible | 95,6 % |

En la simulación de ataques con dos sensores: 3,3 % de kWh falsos aceptados y 1,2 % de informes honestos rechazados.

## Requisitos de hardware
- Inferencia en CPU: modelos LightGBM de tamaño reducido; el repositorio ocupa 0,0 GB, por lo que cabe en cualquier portátil o incluso en un navegador (versión `web/`).
- No requiere GPU.
- Despliegue en Python mediante `huggingface_hub.snapshot_download` y el módulo `hashwatt_model`; también existe una demo en Colab y una versión web.
- Latencia y throughput: no disponibles de forma explícita; al ser árboles de decisión, la evaluación por fila es de milisegundos u órdenes de magnitud inferiores.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la misma categoría (predicción fotovoltaica tabular con calibración conforme emitidos como modelos de Hugging Face). El único punto de comparación documentado es el "modelo anterior" del propio autor, con los resultados recogidos en la tabla de benchmarks (MAE del 3,4 % frente al 2,7 % por 15 minutos y capacidad; R² de 0,938 frente a 0,959).

## Limitaciones y advertencias
- No está entrenado para Indonesia: el autor advierte que es obligatorio reentrenar y recalibrar antes de cualquier uso real en ese país.
- Los datos de entrenamiento proceden de sistemas fotovoltaicos de Europa (Visser et al.), no de Indonesia.
- Las pruebas de fraude son simulaciones; el instrumental de medida físico no está construido.
- Incrementos del 10–20 % en la producción declarada suelen pasar desapercibidos en un único informe.
- El mecanismo se debilita cuando muchos vecinos conspiran o cuando los vecinos están a más de 3 km.
- No debe usarse como única base para sancionar a una persona: los casos dudosos requieren revisión humana.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de atribución y de adaptación.
- No aporta capacidades conversacionales, de visión ni de generación de texto; su ámbito es exclusivamente tabular.
- Riesgo de alucinación no aplica como tal, pero sí la dependencia de la calidad de las 22 características de entrada y de la calibración regional.

## Enlaces
- Hugging Face: https://huggingface.co/Irsyadhm/hashwatt
- Demo en Colab: https://colab.research.google.com/#fileId=https://huggingface.co/Irsyadhm/hashwatt/blob/main/HASHWATT_demo.ipynb
- Conjunto de datos de origen (Visser et al., 2022, Zenodo): https://doi.org/10.5281/zenodo.10953360
- NASA POWER (datos meteorológicos): https://power.larc.nasa.gov/
