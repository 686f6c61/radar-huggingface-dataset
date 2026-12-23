# Javadrobatjazi/wind_erosion_beta

## Resumen

Wind Erosion Beta es un modelo de clasificación geoespacial desarrollado por Javadrobatjazi que estima la intensidad de la erosión eólica en una región rectangular de Irán para el año 2019. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un Random Forest de scikit-learn con 500 árboles entrenado sobre 23.624 muestras y 15 variables predictoras de suelo y clima. Clasifica cada celda de una rejilla de 0,05° × 0,05° (320 columnas × 110 filas, 35.199 celdas válidas) en cuatro clases de riesgo: negligible, low, high y very_high.

El modelo combina propiedades edáficas de SoilGrids (densidad aparente, capacidad de intercambio catiónico, fragmentos gruesos, arcilla, limo, arena, carbono orgánico y stock de carbono orgánico) con indicadores climáticos derivados de ERA5 (velocidad media del viento a 10 m, percentil 95, fracciones de horas con viento superior a 6 y 8 m/s, media estival JJA y humedad relativa media y estival). La variable objetivo procede de las estimaciones de erosión eólica anual de GloWE-8D para 2019, agregadas a partir de 46 periodos de ocho días.

Su relevancia es acotada pero clara: es un prototipo de investigación reproducible, con licencia MIT y un bundle de 0,5 GB en formato joblib, útil como referencia metodológica para pipelines de clasificación de riesgo ambiental con datos abiertos. El autor advierte explícitamente de que no debe interpretarse como una clasificación oficial de peligro ni como un modelo validado para otros años o regiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn), 500 árboles |
| Parámetros totales | no disponible (modelo basado en árboles, no en pesos neuronales) |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de 15 características) |
| Tipos de cuantización | no aplica |
| Idiomas soportados | inglés (documentación); las etiquetas de clase son en inglés |
| Licencia | MIT |
| Formato de pesos | joblib (bundle de scikit-learn) |
| Tarea | Clasificación de riesgo de erosión eólica en 4 clases |
| Año de estudio | 2019 |
| Área de estudio | Rectángulo aproximado 45,5°E–61,5°E, 30,5°N–36,0°N |
| Rejilla | 0,05° × 0,05°; 320 columnas × 110 filas |
| Celdas válidas | 35.199 |
| Características de entrada | 15 (suelo y clima) |
| Muestras de entrenamiento | 23.624 |
| Muestras de test | 8.800 |
| Muestras de buffer excluidas | 2.775 |
| Geografía de test | Seis bloques espaciales retenidos |
| Semilla aleatoria | 42 |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El estimador es un Random Forest de scikit-learn con 500 árboles y semilla 42. La entrada es un vector de 15 características numéricas finitas: ocho propiedades de suelo derivadas de SoilGrids 250 m (bdod, cec, cfvo, clay, ocs, sand, silt, soc) y siete indicadores climáticos derivados de ERA5 horario de 2019 (wind_mean, wind_p95, wind_frac_gt6, wind_frac_gt8, wind_jja, rh_mean, rh_jja). Las capas de suelo se agregaron a la rejilla de 0,05° mediante remuestreo promedio de GDAL, usando la media 0–5 cm salvo para ocs, que usa 0–30 cm. Las variables climáticas se derivaron de 8.760 registros horarios: velocidad del viento a 10 m a partir de u10 y v10, humedad relativa a 2 m mediante la fórmula de Magnus a partir de t2m y d2m, y se interpolaron de la rejilla ERA5 de 0,25° a 0,05° con interpolación bilineal.

La variable objetivo es la estimación anual de erosión eólica de GloWE-8D para 2019 (campo `annual_t_km2`, en toneladas por kilómetro cuadrado y año), agregada de 46 periodos de ocho días. Se discretizó en cuatro clases mediante umbrales absolutos fijos, no cuantiles: negligible (< 100), low (100 a < 1.000), high (1.000 a < 10.000) y very_high (≥ 10.000 t/km²/año). El conjunto de datos se dividió en 23.624 muestras de entrenamiento, 8.800 de test y 2.775 de buffer excluidas del ajuste; el test se organizó en seis bloques espaciales retenidos para evaluar generalización geográfica. La característica `nitrogen` se excluyó intencionadamente del modelo final. No se documenta validación cruzada adicional, ajuste de hiperparámetros ni calibración de probabilidades.

## Capacidades

- Clasificación tabular supervisada en cuatro clases de intensidad de erosión eólica a partir de 15 variables numéricas de suelo y clima.
- Predicción por celda de rejilla de 0,05° × 0,05° dentro del rectángulo de estudio.
- Detección de extrapolación: el bundle almacena los rangos de entrenamiento y la utilidad auxiliar marca entradas fuera de rango (aviso, no rechazo automático).
- Requiere valores numéricos finitos en las 15 características; no admite valores ausentes sin preprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: no es un modelo de lenguaje.
- Capacidad multilingüe no aplicable; etiquetas y documentación en inglés.

## Casos de uso

- Evaluación preliminar de riesgo de erosión eólica en estudios académicos: el modelo permite obtener una clasificación rápida por celda para el área de estudio de 2019 y comparar con métodos físicos o con GloWE-8D, siempre como estimación de investigación.
- Reproducción de pipelines geoespaciales: sirve como referencia completa de cómo agregar SoilGrids y ERA5 a una rejilla común de 0,05° y derivar indicadores de viento y humedad, reutilizable en otros proyectos ambientales.
- Priorización de campañas de campo: las celdas clasificadas como high o very_high pueden orientar la selección de emplazamientos para medición in situ, con la cautela de que no son umbrales regulatorios.
- Análisis de sensibilidad climática: variando wind_mean, wind_frac_gt6, wind_frac_gt8 o rh_jja dentro de los rangos de entrenamiento se puede explorar cómo cambia la clase asignada, útil para escenarios exploratorios.
- Docencia y formación en machine learning geoespacial: el bundle joblib y las 15 características documentadas con unidades hacen del modelo un ejemplo didáctico de clasificación tabular con validación por bloques espaciales.
- Integración en cuadernos de análisis territorial: al ser scikit-learn, se carga directamente en Python y se combina con geopandas o rasterio para generar mapas de clases dentro del rectángulo 45,5°E–61,5°E, 30,5°N–36,0°N.
- Línea base para modelos posteriores: sus umbrales absolutos y su partición espacial sirven como referencia para comparar clasificadores más complejos sobre los mismos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la partición (23.624 muestras de entrenamiento, 8.800 de test en seis bloques espaciales retenidos) pero no incluye métricas de exactitud, F1, matriz de confusión ni comparación con otros modelos.

## Requisitos de hardware

- VRAM: no aplica; es un Random Forest de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: el bundle ocupa 0,5 GB en disco y la inferencia sobre 35.199 celdas es trivial en CPU.
- Memoria RAM: del orden de unos pocos GB para cargar el bundle y los datos de entrada; no se documenta un requisito exacto.
- Opciones de despliegue: carga directa con joblib en Python y scikit-learn; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían otros clasificadores tabulares (regresión logística, gradient boosting, XGBoost) entrenados sobre las mismas 15 características, pero no hay datos publicados que permitan comparar parámetros, contexto, rendimiento ni licencia.

| Modelo | Arquitectura | Entrada | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| Wind Erosion Beta | Random Forest, 500 árboles | 15 características tabulares | MIT | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prototipo de investigación: el autor indica explícitamente que los resultados no son clasificaciones oficiales de peligro ni pronósticos validados para otros años o regiones.
- Entrenado y evaluado solo con datos de 2019; no hay evidencia de generalización temporal a otros años.
- Cobertura geográfica parcial: el rectángulo de estudio incluye porciones de países vecinos y excluye la franja costera sur para evitar celdas de mar; no es un mapa nacional completo de Irán.
- Sesgo geográfico: la validación se hizo con seis bloques espaciales retenidos dentro del mismo año, lo que no garantiza comportamiento fuera del área.
- Umbrales de clase arbitrarios: los cortes 100, 1.000 y 10.000 t/km²/año son etiquetas descriptivas del proyecto, no estándares regulatorios.
- Riesgo de extrapolación: entradas fuera de los rangos de entrenamiento se marcan como aviso, pero el modelo puede producir predicciones poco fiables en esas condiciones.
- Dependencia estricta del preprocesado: hay que respetar definiciones de características, unidades, intervalos de profundidad, productos de origen y periodos temporales; sustituir SoilGrids, ERA5 o los resúmenes temporales invalida la comparabilidad.
- Fracciones de excedencia de viento entre 0 y 1, no porcentajes; la humedad relativa sí en porcentaje. Un error de escala degrada las predicciones.
- Requiere valores finitos en las 15 características; no hay manejo nativo de valores ausentes.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía alguna; el uso en producción con fines regulatorios o de seguros no está respaldado por validación.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento, tool calling ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/Javadrobatjazi/wind_erosion_beta
- GloWE-8D (Zenodo): https://doi.org/10.5281/zenodo.18245214
- SoilGrids (ISRIC): https://www.isric.org/explore/soilgrids
- ERA5 (ECMWF): https://www.ecmwf.int/en/forecasts/dataset/ecmwf-reanalysis-v5
