# mjoez26/traffic-signs-under-damage

## Resumen

Traffic signs under degradation es un conjunto de pesos de demostración para un sistema de clasificación y detección de señales de tráfico publicado por Mibienpan Joseph PARE bajo el identificador mjoez26. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red neuronal convolucional (CNN) pequeña orientada a visión por computador, concretamente a la clasificación de recortes de señales de tráfico del dataset GTSRB y a la verificación de propuestas sobre fotografías de GTSDB. El repositorio tiene un tamaño de 0,0 GB y cero descargas en el momento de la consulta.

El problema que aborda es la pérdida de precisión de los clasificadores de señales cuando la imagen sufre degradaciones (desenfoque, ruido, polvo, etc.). El autor entrena dos variantes de la misma red: una limpia (`clean/`) y otra adaptada (`adapted/`) mediante aumento de datos con daño aleatorio sobre la mitad de los recortes. Según la model card, la variante adaptada alcanza un 94,5 % de precisión en imágenes limpias y un 76,7 % bajo daño, frente al 60,6 % de la variante limpia en esas mismas condiciones, promediando tres semillas y evaluando sobre ocho tipos de daño y cinco severidades.

La relevancia es acotada: es un artefacto de demostración asociado a una aplicación local (`app.py`) y a un informe técnico en GitHub, no un modelo listo para producción a gran escala. Su interés reside en la receta de robustez frente a degradaciones y en la combinación de un clasificador CNN de 75 000 parámetros con un verificador HOG + SVM para la etapa de detección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequeña (clasificador) + verificador HOG + SVM lineal (detección) |
| Parametros totales | 75 000 (red `clean/` y `adapted/`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | no especificado; el verificador se distribuye como `verifier.pkl` (pickle) y el resto como JSON (`temperature.json`, `proposals.json`, `detector.json`) |

## Arquitectura y entrenamiento

El clasificador es una CNN de 75 000 parámetros que opera sobre recortes de GTSRB redimensionados a 64 px. Existen dos variantes con la misma topología: `clean/`, entrenada solo con recortes limpios, y `adapted/`, entrenada con daño aleatorio aplicado a la mitad de los recortes. La variante limpia incluye además una temperatura de calibración de validación almacenada en `temperature.json`. La etapa de detección se compone de un proponedor basado en umbrales de color y forma (`proposals.json`), un verificador HOG + SVM lineal entrenado sobre fotos de entrenamiento de GTSDB (`verifier.pkl`) y un umbral de corte de la puntuación del verificador ajustado para el mejor F1 sobre fotos de validación de GTSDB (`detector.json`).

El dato más relevante del entrenamiento es la receta de robustez: aplicar daño aleatorio a la mitad de los recortes. Sobre tres semillas, esta receta obtiene 94,5 % en limpio y 76,7 % bajo daño, frente al 60,6 % de la variante limpia bajo daño, evaluando sobre los ocho tipos de daño y cinco severidades vistos en entrenamiento. El autor reporta además un experimento de generalización dejando una familia de daño fuera del entrenamiento: el desenfoque y el ruido conservan parte de la ganancia, mientras que la neblina de polvo no conserva ninguna. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset más allá de GTSRB y GTSDB.

## Capacidades

- Clasificación de recortes de señales de tráfico de GTSRB a 64 px de resolución.
- Clasificación robusta bajo ocho tipos de daño y cinco severidades sobre las que fue entrenada.
- Detección de señales en fotografías completas de GTSDB mediante proponedor de color y forma más verificador HOG + SVM.
- Verificación binaria señal frente a fondo.
- Calibración de confianza mediante temperatura de validación en la variante limpia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de procesamiento de audio o vídeo.

## Casos de uso

- Demostración local de clasificación robusta: ejecutar `app.py` con los pesos `clean/` y `adapted/` para comparar en vivo el comportamiento de ambas variantes sobre imágenes degradadas.
- Investigación sobre aumento de datos: usar la receta de daño aleatorio sobre la mitad de los recortes como línea base reproducible para estudiar robustez en clasificación de señales.
- Evaluación de generalización a daños no vistos: reproducir el experimento de dejar una familia de daño fuera del entrenamiento para medir qué tipos de degradación transfieren y cuáles no.
- Prototipado de pipelines de detección en dos etapas: combinar el proponedor de color y forma con el verificador HOG + SVM para experimentar con umbrales de F1 sobre GTSDB.
- Docencia y prácticas de visión por computador: el tamaño reducido (75 000 parámetros) y los artefactos JSON permiten inspeccionar cada decisión de diseño sin grandes recursos de cómputo.
- Estudio de calibración: analizar el efecto de `temperature.json` sobre la fiabilidad de las probabilidades en la variante limpia frente a la adaptada.

## Benchmarks y rendimiento

| Metrica | `adapted/` | `clean/` |
|---|---|---|
| Precision en limpio | 94,5 % | no disponible |
| Precision bajo daño | 76,7 % | 60,6 % |

Los valores corresponden al promedio de tres semillas sobre los ocho tipos de daño y cinco severidades del entrenamiento. En el experimento de generalización con una familia de daño excluida, desenfoque y ruido conservan parte de la ganancia y la neblina de polvo no conserva ninguna. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 75 000 parámetros la red cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo actual e incluso en hardware integrado.
- Opciones de despliegue: ejecución local mediante `app.py` con PyTorch; el verificador requiere cargar `verifier.pkl` con pickle. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Traffic signs under degradation (mjoez26) | 75 000 | Clasificación y detección de señales | no aplica | apache-2.0 | Hugging Face |
| Clasificadores GTSRB genéricos | no disponible | Clasificación de señales | no aplica | variable | no disponible |
| Detectores GTSDB en dos etapas | no disponible | Detección de señales | no aplica | variable | no disponible |

No se dispone de datos de benchmarks de alternativas concretas en la información proporcionada, por lo que la comparación cuantitativa con modelos similares queda como no disponible.

## Limitaciones y advertencias

- El alcance es exclusivamente la clasificación y detección de señales de tráfico de GTSRB y GTSDB; no es un modelo de propósito general.
- La robustez está validada sobre los ocho tipos de daño y cinco severidades del entrenamiento; ante neblina de polvo no vista en entrenamiento no se conserva ninguna ganancia.
- El verificador se distribuye como `verifier.pkl`; el propio autor advierte de que solo debe cargarse si se confía en el repositorio, por el riesgo inherente a los pickles.
- No se documentan sesgos demográficos ni geográficos, pero el dataset GTSRB/GTSDB está sesgado hacia señales europeas y condiciones de captura concretas.
- Riesgo de alucinación no aplica; el riesgo equivalente es la clasificación errónea con alta confianza, mitigable parcialmente con la temperatura de calibración de la variante limpia.
- No hay información sobre cuantizaciones, latencias ni throughput en producción.
- La licencia apache-2.0 permite uso comercial, pero el modelo se presenta como pesos de demostración y no se ofrece garantía de idoneidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/mjoez26/traffic-signs-under-damage
- Repositorio de código, entrenamiento y evaluación: https://github.com/mibienpanjoe/traffic-signs-under-degradation
- Informe técnico: https://github.com/mibienpanjoe/traffic-signs-under-degradation/blob/main/report/report.pdf
