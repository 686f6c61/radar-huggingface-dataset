# Dhruv1000/TSRDA-Full-Project

## Resumen

TSRDA (siglas que no se desarrollan en la información disponible) es un sistema de segmentación semántica para cartografía de cultivos a partir de series temporales de imágenes de satélite, desarrollado por el usuario de Hugging Face Dhruv1000. El repositorio `Dhruv1000/TSRDA-Full-Project` agrupa el proyecto completo: redes convolucionales recurrentes y temporales propias (T-SRDA), un modelo fundacional congelado denominado TESSERA, y una fusión de ambos cuyas predicciones se combinan para generar el mapa de cultivos por píxel.

El problema que resuelve es la etiquetación escasa: las etiquetas de cultivo son caras de obtener, por lo que TSRDA combina preentrenamiento autosupervisado sobre las series temporales con un clasificador entrenado con muy pocas etiquetas. La innovación principal es un objetivo de preentrenamiento que resta la media diaria de la imagen (para eliminar nubes y bruma, compartidas por toda la escena) y excluye las nubes de la función de pérdida.

El proyecto es relevante porque publica resultados en cuatro conjuntos de referencia (PASTIS, PASTIS-R, MTLCC y PLANTEUR) superando al mejor método publicado hasta la fecha (STCLN_wp) en los cuatro: +13,9, +11,1, +4,1 y +2,0 puntos de mIoU respectivamente. El repositorio ocupa 121,9 GB y cuenta con 0 descargas y 20 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales para series temporales de imágenes (3D U-Net, BCLSTM, UTAE, U-BARN, SITS-Former, STCLN como líneas base); sistema propio T-SRDA más modelo fundacional congelado TESSERA, combinados mediante fusión de predicciones |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: series temporales de imágenes de satélite, sin longitud de tokens especificada) |
| Tipos de cuantización | No disponible (artefacto principal en formato joblib; el resto del repo en pesos PyTorch) |
| Idiomas soportados | No disponibles (tarea de visión por computador, no de texto) |
| Licencia | other |
| Formato de pesos | joblib (según etiquetas y tamaño del repo); pesos PyTorch en el resto del proyecto |

## Arquitectura y entrenamiento

TSRDA se compone de dos ramas que leen las mismas series temporales de imágenes de satélite: una red propia (T-SRDA, con variantes 3D U-Net, BCLSTM, UTAE, U-BARN y SITS-Former empleadas como líneas base comparativas) y el modelo fundacional congelado TESSERA. Las predicciones de ambas se mezclan para producir el mapa de cultivos final. En PASTIS-R, el sistema completo equivale a TESSERA solo, porque la validación no asigna peso a ninguna red entrenada en ese conjunto.

El entrenamiento tiene dos fases: preentrenamiento autosupervisado sin etiquetas sobre las series temporales y posterior ajuste de un clasificador con pocas etiquetas. El objetivo de preentrenamiento propio resta primero la media diaria de la imagen (eliminando nubes y bruma, que son compartidas por toda la escena y no informan sobre el cultivo) y excluye las nubes de la pérdida. Los resultados de validación con red pequeña congelada muestran que este objetivo (59,1 en PASTIS, 74,8 en MTLCC, 25,6 en PLANTEUR con el 2 % de etiquetas) supera a la reconstrucción enmascarada clásica (36,7 / 34,8 / 22,5). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset; sí se indica que T-SRDA y el sistema completo en MTLCC son medias de tres semillas.

## Capacidades

- Segmentación semántica por píxel de cultivos a partir de series temporales de imágenes de satélite.
- Cartografía de cultivos con muy pocas etiquetas (aprendizaje autosupervisado más clasificador de pocas etiquetas).
- Procesamiento de series temporales multitemporales (decenas de observaciones por campo y año).
- Aprendizaje autosupervisado con objetivo propio que elimina la componente común de la escena (nubes, bruma).
- Combinación de dos sistemas (red propia T-SRDA y modelo fundacional congelado TESSERA) mediante fusión de predicciones.
- Evaluación en cuatro conjuntos de referencia: PASTIS, PASTIS-R, MTLCC y PLANTEUR.
- Soporte de radar en PASTIS-R (la variante T-SRDA sin radar obtiene 47,5 frente a 47,5 en PASTIS).
- Sin capacidades de texto, visión general, tool calling, agentes ni multilingüismo: es un modelo específico de teledetección.

## Casos de uso

- Cartografía de cultivos a escala regional con presupuesto de etiquetado reducido: el objetivo autosupervisado permite entrenar con un 2 % de etiquetas en PLANTEUR y obtener mIoU de 25,6 en validación con la red pequeña congelada, frente a 22,5 de la reconstrucción enmascarada.
- Monitorización agrícola anual: cada campo presenta un ritmo de crecimiento y maduración propio a lo largo de decenas de pasadas del satélite; el modelo lee ese ritmo y asigna cultivo por píxel.
- Análisis multitemporal con datos ópticos y radar: PASTIS-R incluye radar y el sistema alcanza 61,9 de mIoU, lo que permite operar en escenarios con nubosidad frecuente donde el óptico solo falla.
- Validación de mapas de cultivo existentes: comparación píxel a píxel contra cartografías previas mediante mIoU por clase, con al menos 8 clases evaluadas en PLANTEUR.
- Investigación en preentrenamiento autosupervisado para teledetección: el repositorio incluye la matriz completa de todas las ejecuciones (`TSRDA_HF/BASELINES/MATRIX.md`) y el informe (`REPORT.md`) para reproducir y comparar objetivos de preentrenamiento.
- Planificación de campañas agrícolas: la clasificación por clase de cultivo por píxel permite priorizar inspecciones de campo en las parcelas con mayor incertidumbre.
- Integración en pipelines de teledetección en producción con `joblib`/PyTorch: el artefacto principal está en formato joblib, lo que facilita su carga en servicios de Python.

## Benchmarks y rendimiento

Los resultados son mIoU en test (%), con selección de tasa de aprendizaje y checkpoint en validación. En PLANTEUR es la media de ocho clases con todas las etiquetas.

| Método | PASTIS | PASTIS-R | MTLCC | PLANTEUR |
|:---|---:|---:|---:|---:|
| 3D U-Net | 33,8 | 37,8 | 47,3 | 32,8 |
| BCLSTM | 34,8 | 39,4 | 42,4 | 31,5 |
| UTAE | 37,5 | 37,2 | 56,5 | 31,4 |
| BUnetConvLSTM | 20,8 | 18,6 | 28,9 | 30,5 |
| BAtrousConvLSTM | 33,9 | 34,1 | 52,1 | 34,2 |
| U-BARN | 38,9 | 45,8 | 65,4 | 33,2 |
| SITS-Former | 43,0 | 48,2 | 63,2 | 32,1 |
| SITS-MoCo | 44,5 | 46,8 | 65,4 | 25,9 |
| STCLN_wp | 46,9 | 50,8 | 69,1 | 36,7 |
| STCLN sin preentrenamiento | 45,0 | – | 62,5 | 36,0 |
| T-SRDA solo (propio) | 47,5 | 47,5 (sin radar) | 68,7 | 37,4 |
| TESSERA solo (modelo fundacional) | 60,4 | 61,9 | 69,4 | 34,8 |
| **TSRDA completo (propio)** | **60,8** | **61,9** | **73,3** | **38,7** |

Tabla de validación del objetivo de preentrenamiento (mIoU en validación, red pequeña congelada; número de semillas entre paréntesis):

| Objetivo de preentrenamiento | PASTIS | MTLCC | PLANTEUR (2 % etiquetas) |
|:---|---:|---:|---:|
| Reconstruir fechas ocultas (reconstrucción enmascarada) | 36,7 (3) | 34,8 (3) | 22,5 (3) |
| Reconstruir la otra mitad de las fechas, nubes incluidas | 44,5 (3) | 43,5 (3) | 23,7 (3) |
| Igual, con nubes fuera de la pérdida | 56,3 (3) | 74,5 (3) | 26,5 (3) |
| Igual, solo la diferencia con la media del día, sin regla de nubes | 56,5 (3) | 74,1 (3) | 25,1 (1) |
| **Ambos: diferencia con la media y nubes fuera** | **59,1 (3)** | **74,8 (3)** | **25,6 (1)** |
| Concordancia entre dos mitades de las fechas (red actual del Track 2) | 56,8 (3) | 75,0 (3) | 27,3 (3) |

Comparación de red individual sin TESSERA (validación/test según la card):

| Red única, sin TESSERA | PASTIS | MTLCC | PLANTEUR (todas las etiquetas) |
|:---|---:|---:|---:|
| STCLN con preentrenamiento (mejor método publicado) | 51,8 ± 1,2 (3) | 74,2 (1) | 33,6 (1) |
| T-SRDA solo, aprobado | 49,4 (1) | 73,2 ± 0,1 (3) | 33,2 (1) |
| Encoder de T-SRDA, nuevo preentrenamiento, congelado | 53,5 ± 2,4 (3) | 77,5 ± 1,8 (3) | 31,1 (1) |

Nota de la card: la mayor parte de la ventaja procede de TESSERA, un modelo fundacional congelado; STCLN_wp con la misma fusión TESSERA queda casi a la par en PASTIS, MTLCC y PLANTEUR (en PLANTEUR la diferencia es +0,5 puntos, intervalo del 95 % de -0,4 a +1,3 con una semilla cada uno).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio completo ocupa 121,9 GB, lo que da una cota superior del almacenamiento necesario, pero no se detalla el tamaño de cada checkpoint ni la memoria de inferencia.
- GPU recomendadas: no disponible. El stack es PyTorch; no se especifican modelos de GPU.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: no disponibles para este proyecto; el artefacto principal está en `joblib` y el código en PyTorch, por lo que no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | PASTIS | PASTIS-R | MTLCC | PLANTEUR | Licencia | Disponibilidad |
|:---|:---|---:|---:|---:|---:|:---|:---|
| **TSRDA completo** | T-SRDA + TESSERA fusionados | 60,8 | 61,9 | 73,3 | 38,7 | other | Repo Hugging Face (121,9 GB) |
| STCLN_wp (mejor publicado) | Fusión con TESSERA | 46,9 | 50,8 | 69,1 | 36,7 | No disponible | Método publicado |
| TESSERA solo | Modelo fundacional congelado | 60,4 | 61,9 | 69,4 | 34,8 | No disponible | Componente del proyecto |
| T-SRDA solo | Red propia sin modelo fundacional | 47,5 | 47,5 | 68,7 | 37,4 | other | Repo Hugging Face |
| SITS-Former | Transformer temporal | 43,0 | 48,2 | 63,2 | 32,1 | No disponible | Método publicado |

La ventaja de TSRDA completo frente a STCLN_wp es de +13,9 puntos en PASTIS, +11,1 en PASTIS-R, +4,1 en MTLCC y +2,0 en PLANTEUR. En PASTIS-R el sistema completo coincide con TESSERA solo (61,9), sin contribución de las redes entrenadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo de teledetección, el rendimiento depende de la distribución geográfica y de los cultivos de los cuatro conjuntos de evaluación.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la asignación de cultivo por píxel puede ser errónea en parcelas con patrones temporales atípicos o con nubosidad no representada en entrenamiento; la mIoU más baja es la de PLANTEUR (38,7).
- Limitaciones de contexto o idioma: no hay idiomas; la ventana temporal y el número de observaciones de entrada no se especifican. PASTIS-R excluye la red propia en favor de TESSERA por decisión de validación, lo que reduce la generalidad del sistema en escenarios con radar.
- Restricciones de licencia: la licencia es `other`, sin condiciones de uso comercial detalladas en la información disponible; debe revisarse el fichero de licencia del repositorio antes de un uso en producción.
- Caveats para producción: la mayor parte de la ventaja procede de TESSERA, un modelo fundacional congelado, y STCLN_wp con la misma fusión queda casi a la par en tres de los cuatro conjuntos; en PLANTEUR la diferencia es de +0,5 puntos con intervalo del 95 % de -0,4 a +1,3 y una sola semilla. La mayoría de las celdas son de una semilla, por lo que las ventajas pequeñas pueden cambiar. El preentrenamiento de SITS-Former se rompió en la ronda 54 de 200 (pérdida NaN) y su resultado se basa en 17 rondas, pendiente de repetición. El repositorio tiene 0 descargas y su licencia `other` puede limitar la redistribución.
- El banner y las figuras de la card requieren descargar assets del repo; no todos los detalles de los diagramas son legibles en texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dhruv1000/TSRDA-Full-Project
- Informe completo: https://huggingface.co/Dhruv1000/TSRDA-Full-Project/blob/main/REPORT.md
- Estado del proyecto: https://huggingface.co/Dhruv1000/TSRDA-Full-Project/blob/main/STATUS.md
- Matriz de todas las ejecuciones: https://huggingface.co/Dhruv1000/TSRDA-Full-Project/blob/main/TSRDA_HF/BASELINES/MATRIX.md
- Guía de continuación del trabajo: https://huggingface.co/Dhruv1000/TSRDA-Full-Project/blob/main/HANDOFF.md
