# Jonatasperaza/s9c-jena-rain-nowcaster

## Resumen

S9c es un clasificador tabular de precipitación a muy corto plazo (nowcasting) diseñado para ejecutarse en un microcontrolador ESP32. Desarrollado por el usuario Jonatasperaza, responde a una pregunta binaria concreta: si lloverá (≥ 0,2 mm) en los próximos 60 minutos en la estación meteorológica del MPI-BGC de Jena (Alemania). El modelo combina 90 variables de entrada —sensores locales de la estación, datos de lluvia de 14 estaciones DWD cercanas y la previsión NWP de Open-Meteo— para producir un logit que se transforma en probabilidad mediante una regresión logística auxiliar.

La relevancia de este modelo no reside en su tamano, sino en su extrema eficiencia: 638 pesos de red en int8 más 9 pesos del combinador suman 736 bytes, y la inferencia completa (incluido el preprocesado) tarda unos 194 µs de mediana en un ESP32-D0WDQ6 a 240 MHz. Es un ejemplo de TinyML aplicado a meteorología operativa, con validación en hardware real y comparación contra alternativas mayores (~117 KB) que logran un rendimiento similar.

El modelo es específico del emplazamiento: sus características están ligadas a la estación de Jena y a sus vecinas, por lo que no es trasladable sin reentrenamiento. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (90 → 6 ReLU + conexión skip lineal → logit) + combinador de regresión logística |
| Parámetros totales | 638 pesos de red (int8) + 9 pesos del combinador |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantización | int8 (pesos de red); el combinador se almacena en JSON |
| Idiomas soportados | No disponible (modelo numérico, sin procesamiento de lenguaje) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | JSON (`preprocessing.json`, `s9c_combiner.json`) y código Python (`inference.py`) |
| Tamano del modelo | 736 bytes |
| Entradas | 90 variables (26 de estación + 64 de vecinos DWD) + 4 términos NWP en el combinador |
| Librería | numpy |
| Pipeline | tabular-classification |

## Arquitectura y entrenamiento

La red es un MLP de 90 entradas que se entrena como 90→8→1 y posteriormente se comprime a 90→6→1 mediante edición directa de pesos: dos unidades resultaron ser copias casi lineales de otras, por lo que su peso de salida se plegó en las restantes. Los pesos se cuantizan después a int8. Según la model card, ninguno de los dos pasos degradó la precisión (ΔAUC-PR en desarrollo de +0,0001). El preprocesado aplica `log1p(10·mm)` a las cantidades de lluvia, `sqrt(s/600)` a las duraciones, z-score con estadísticas de entrenamiento y recorte a ±4.

El combinador es una regresión logística sobre `[logit de la red, lluvia NWP próxima hora, lluvia NWP máxima ±1 h, cobertura nubosa NWP, indicador de sequedad, y cada término NWP multiplicado por el indicador de sequedad]`. Sus pesos aprendidos indican que en horas secas conviene confiar más en la señal de nubosidad y lluvia de la previsión. Los datos de entrenamiento son muestras horarias de 2010 a 2022; los términos NWP se ajustaron sobre 2017-2022 porque el archivo histórico de Open-Meteo comienza en 2017. Los datos de vecinos deben tener al menos 20 minutos de antigüedad, ya que el feed "now" de DWD presenta un retraso real de 20 a 50 minutos.

## Capacidades

- Clasificación binaria de precipitación: predice si lloverá ≥ 0,2 mm en los próximos 60 minutos.
- Detección de inicio de lluvia (onset): AP de 0,405 en el conjunto de test de 2025, frente a 0,011 de una predicción aleatoria.
- Integración de fuentes heterogéneas: sensores locales, telemetría de estaciones vecinas y previsión NWP.
- Inferencia en microcontrolador: ejecución en ESP32 con latencia de centenas de microsegundos y sin asignación de heap durante la inferencia.
- Reproducibilidad numérica: la salida en hardware coincide con la implementación Python con un error máximo de 1,4e-6.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo numérico de propósito único.

## Casos de uso

- Estaciones meteorológicas de bajo consumo: un ESP32 puede ejecutar el modelo localmente y emitir alertas de lluvia inminente sin depender de conectividad continua, usando el servidor solo para descargar los datos de vecinos y el JSON de Open-Meteo.
- Riego agrícola de precisión: activar o posponer el riego según la probabilidad de lluvia en la próxima hora, con un coste computacional despreciable y sin necesidad de GPU.
- Automatización de toldos y cubiertas: cerrar toldos o cubiertas en instalaciones expuestas cuando la probabilidad de onset supera un umbral configurable, aprovechando la detección específica de inicio de lluvia.
- Redes de sensores distribuidos: desplegar el modelo en múltiples nodos de una red de estaciones de bajo coste, cada uno con su propio modelo reentrenado para su ubicación.
- Monitorización de drenaje urbano: anticipar picos de precipitación en sumideros y sistemas de alcantarillado con una hora de antelación para activar protocolos de mantenimiento.
- Investigación en TinyML: servir como caso de referencia para estudiar compresión de redes, cuantización int8 y despliegue en microcontroladores con restricciones de memoria (6,5 KB de pila en el peor caso).
- Sistemas de alerta temprana en zonas remotas: operación autónoma con paneles solares y baterías, donde el consumo energético de la inferencia es marginal frente al de la comunicación.

## Benchmarks y rendimiento

Conjunto de test congelado de 2025 (8.760 h, 389 horas de lluvia, 82 inicios), umbral elegido sobre 2023, media sobre 4 retardos de datos de vecinos (20-50 min):

| Modelo | Tamano | AUC-PR | Onset AP | F1 | Precisión | Recall | Recall de onset |
|---|---|---|---|---|---|---|---|
| Red sin NWP (D8) | 3,3 KB | 0,682 | 0,203 | 0,622 | 0,595 | 0,650 | 14,6% |
| S9c (este modelo) | 736 B | 0,741 | 0,405 | 0,672 | 0,640 | 0,707 | 26,8% |
| Blend mayor (MLP 32 + 300 árboles, NWP) | ~117 KB | 0,741 | 0,409 | 0,679 | 0,634 | 0,730 | 32,9% |

Por retardo de datos de vecinos (test de 2025):

| Retardo | D8 AUC-PR | D8 onset AP | S9c AUC-PR | S9c onset AP |
|---|---|---|---|---|
| 20 min | 0,693 | 0,229 | 0,749 | 0,437 |
| 30 min | 0,685 | 0,216 | 0,743 | 0,414 |
| 40 min | 0,677 | 0,183 | 0,738 | 0,390 |
| 50 min | 0,673 | 0,183 | 0,734 | 0,378 |

Frescura realista de la previsión (abr-nov 2026, 5.097 h, 264 horas de lluvia, 57 inicios):

| Previsión usada | AUC-PR | Onset AP |
|---|---|---|
| Sin NWP (D8) | 0,726 | 0,293 |
| Archivo (optimista) | 0,792 | 0,479 |
| Runs reales, 1 h de retardo | 0,772 | 0,461 |
| Runs reales, 2 h de retardo | 0,775 | 0,483 |
| Runs reales, 3 h de retardo | 0,767 | 0,473 |

Puntos de referencia en desarrollo (2023, 8.756 h): persistencia 0,380 AUC-PR; solo previsión ICON-D2 0,593 (onset 0,392); S9c 0,764 (onset 0,415), aunque con sesgo optimista por reutilización del conjunto.

## Requisitos de hardware

- Inferencia en ESP32-D0WDQ6 a 240 MHz: mediana de 194 µs, máximo de 329 µs, pila de 6,5 KB, sin asignación de heap.
- Memoria flash: 736 bytes de pesos más el código de inferencia; cabe holgadamente en cualquier ESP32.
- No requiere GPU para inferencia; el modelo está pensado para microcontroladores.
- Para el reentrenamiento o la evaluación offline se puede usar cualquier máquina con Python y numpy; no se especifican requisitos de GPU para entrenamiento.
- Despliegue: código Python de referencia (`inference.py`) para validación y firmware Arduino con `-O2` para el dispositivo.
- El dispositivo necesita además descargar unos 60 valores de vecinos (datos abiertos DWD) y un JSON pequeño de Open-Meteo por hora; la model card recomienda hacerlo a través de un servidor pequeño en lugar de implementar TLS y descompresión en el microcontrolador.

## Comparativa con modelos similares

| Modelo | Tamano | AUC-PR (2025) | Onset AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S9c (este modelo) | 736 B | 0,741 | 0,405 | CC-BY-4.0 | Hugging Face |
| Red sin NWP (D8) | 3,3 KB | 0,682 | 0,203 | No disponible | Referencia interna de la model card |
| Blend mayor (MLP 32 + 300 árboles) | ~117 KB | 0,741 | 0,409 | No disponible | Referencia interna de la model card |
| Persistencia (referencia) | No aplica | 0,380 | No disponible | No aplica | Referencia interna |
| ICON-D2 solo (referencia) | No aplica | 0,593 | 0,392 | No disponible | Servicio NWP |

## Limitaciones y advertencias

- Modelo específico del emplazamiento: entrenado y evaluado solo para la estación de Jena; no es trasladable a otras ubicaciones sin reentrenamiento.
- El conjunto de test de 2025 se usó una sola vez, pero el periodo de 2026 se empleó dos veces durante el desarrollo, por lo que debe tratarse como una comprobación de sanidad y no como un test limpio.
- Los números de onset en 2026 son ruidosos (solo 57 inicios).
- El archivo histórico de Open-Meteo es optimista; en tiempo real se pierde aproximadamente un cuarto de la ganancia de AUC-PR del archivo.
- Los datos de vecinos DWD llegan con 20-50 minutos de retraso, lo que limita la actualidad de las entradas.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos y negativos en la clasificación; el umbral debe calibrarse para cada aplicación.
- No hay información sobre sesgos demográficos o lingüísticos porque el modelo no procesa texto ni datos personales.
- La licencia CC-BY-4.0 permite uso comercial con atribución; no se especifican restricciones adicionales.
- Para producción se necesita infraestructura auxiliar (servidor para datos de vecinos y Open-Meteo), lo que añade dependencia externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jonatasperaza/s9c-jena-rain-nowcaster
- README en portugués (pt-BR): https://huggingface.co/Jonatasperaza/s9c-jena-rain-nowcaster/blob/main/README.pt-BR.md
- Open-Meteo (fuente NWP): https://open-meteo.com/
- Datos abiertos DWD: https://www.dwd.de/EN/ourservices/opendata/opendata.html
- Estación MPI-BGC Jena: https://www.bgc-jena.mpg.de/
