# ishruq/bhela-sar

## Resumen

Bhela SAR es un modelo de segmentación de imágenes por satélite diseñado para detectar agua de inundación en imágenes de radar (SAR) de Sentinel-1. Lo desarrolla el autor de Hugging Face ishruq como parte de Bhela, una aplicación de rescate, ayuda y vigilancia fluvial para Bangladesh. El modelo resuelve un problema concreto de teledetección: la detección de inundaciones en condiciones de nubosidad y nocturnas, donde los sensores ópticos no son operativos, aprovechando que el radar penetra las nubes.

Arquitectónicamente es una red UNet++ con codificador EfficientNet-b4, implementada con `segmentation-models-pytorch`. Opera sobre entradas de 512×512 píxeles con los canales VV y VH de Sentinel-1 en decibelios, normalizados con media (-11.5, -18.5) y dispersión (4.5, 5). El modelo se entrenó con el conjunto Sen1Floods11 (4.385 chips de etiquetado débil y 446 etiquetados manualmente de once eventos de inundación). Su relevancia radica en que ofrece una alternativa ligera y de código abierto (CC BY 4.0) frente a modelos ópticos como Prithvi-EO-2.0, que quedan inutilizados por las nubes durante una inundación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNet++ con codificador EfficientNet-b4 (segmentation-models-pytorch) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 512×512 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | no disponible (repo de 0.4 GB; incluye mapas GeoTIFF en `maps/`) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura UNet++ con codificador EfficientNet-b4, una combinación habitual en segmentación semántica de imágenes. La entrada consiste en dos bandas del radar Sentinel-1 (VV y VH) expresadas en decibelios, normalizadas con la media (-11.5, -18.5) y la dispersión (4.5, 5), y redimensionadas a 512×512 píxeles. Para la inferencia final se promedian cuatro semillas de entrenamiento y se aplica un umbral de decisión definido en el archivo `bhela.json`.

El entrenamiento se realizó sobre el conjunto Sen1Floods11, que comprende 4.385 chips de radar con etiquetado débil y 446 chips etiquetados manualmente procedentes de once eventos de inundación. El propio autor señala que la licencia del repositorio Sen1Floods11 no está especificada, por lo que recomienda consultar a sus autores antes de reutilizar los datos para entrenar modelos propios.

## Capacidades

- Segmentación semántica de agua de inundación en imágenes de radar Sentinel-1, con funcionamiento diurno y nocturno.
- Entrada bimodal (VV y VH en decibelios) a resolución de 512×512 píxeles.
- Salida en forma de probabilidad de agua que, tras aplicar el umbral configurado, produce una máscara de inundación.
- Inferencia orientada a ejecutarse una vez por pasada de satélite, no en el dispositivo del usuario.
- Generación de mapas GeoTIFF a 20 m de resolución (valor dividido por 200; 255 indica sin datos), como los incluidos para Feni (agosto de 2024) y Sylhet (junio de 2022) antes, durante y después de la inundación.

## Casos de uso

- Vigilancia fluvial automatizada: procesando cada pasada de Sentinel-1, el modelo genera mapas de agua que alimentan alertas tempranas de crecida en cuencas como las de Bangladesh.
- Apoyo a la respuesta ante desastres: los mapas de inundación sirven como capa de decisión para equipos de rescate y planificación logística, aunque el propio autor advierte que el modelo solo ayuda a decidir y nunca debe cerrar, rechazar o enviar nada por sí solo.
- Análisis histórico de eventos: el despliegue sobre archivos Sentinel-1 permite reconstruir la evolución antes, durante y después de inundaciones concretas (como los casos de Feni y Sylhet incluidos en el repo).
- Investigación en teledetección: modelo base ligero para experimentar con detección de agua en radar, comparar con umbrales como Otsu sobre VH (43.6 de IoU) y desarrollar variantes.
- Integración en aplicaciones civiles: alimenta paneles de situación como la app Bhela para una visualización geoespacial de zonas inundadas a 20 m.
- Evaluación de generalización: el modelo se ha probado en Bolivia, país no visto durante el entrenamiento, obteniendo un IoU del 61.9 con las cuatro semillas, útil para medir el rendimiento fuera de distribución.

## Benchmarks y rendimiento

**Detección de agua en imágenes de radar, once eventos de inundación (IoU de agua, %; intervalos bootstrap del 95 % sobre los ítems de test):**

| Modelo | IoU (%) |
|---|---|
| Bhela radar, cuatro semillas juntas | 66.3 (53.3–76.3) |
| Una semilla, en media | 65.2 |
| Sin chips de etiquetado débil | 66.9 |
| Umbral Otsu sobre VH | 43.6 |
| Prithvi-EO-2.0 600M (publicado, óptico) | 82.5 |

**Detección de agua en Bolivia, país no visto durante el entrenamiento (15 chips etiquetados manualmente):**

| Modelo | IoU (%) |
|---|---|
| Bhela radar, cuatro semillas juntas | 61.9 (46.9–69.5) |
| Una semilla, en media | 56.5 |
| Sin chips de etiquetado débil | 56.1 |
| Umbral Otsu sobre VH | 61.5 |

El autor advierte que la comparación con Prithvi-EO-2.0 es orientativa, ya que Prithvi opera sobre imágenes ópticas bloqueadas por nubes, mientras que Bhela usa únicamente radar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 0.4 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; la arquitectura (UNet++ con EfficientNet-b4) y el tamaño reducido del repo sugieren viabilidad en GPU de consumo, pero el autor no lo confirma.
- Opciones de despliegue: inferencia con PyTorch y `segmentation-models-pytorch`; no se documentan otros servidores como vLLM, Ollama o TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de entrada | IoU (Sen1Floods11) | IoU (Bolivia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhela SAR | Radar Sentinel-1 (VV, VH) | 66.3 (4 semillas) | 61.9 | CC BY 4.0 | Hugging Face |
| Prithvi-EO-2.0 600M | Óptico | 82.5 (publicado) | no disponible | no disponible en la info | no especificada |
| Umbral Otsu sobre VH | Estadístico simple | 43.6 | 61.5 | no aplica | implementación propia |

## Limitaciones y advertencias

- Falla en zonas con agua bajo árboles o entre edificios; el área estimada es un límite inferior.
- No ha sido probado en un rescate real y no debe usarse para cerrar, rechazar o enviar decisiones de forma autónoma.
- La licencia CC BY 4.0 hereda de los datos y modelos de entrenamiento; el repositorio Sen1Floods11 no declara licencia, por lo que conviene consultar a sus autores antes de reentrenar.
- Sesgos conocidos: no documentados explícitamente más allá de la limitación por cobertura vegetal y urbana.
- Riesgo de alucinación: no aplica como tal en un modelo de segmentación, pero sí existe riesgo de falsos positivos y negativos en la máscara de agua.
- Limitaciones de contexto o idioma: no aplica (modelo visual).
- En Bolivia, país fuera de entrenamiento, el IoU con cuatro semillas (61.9) empata con el umbral Otsu (61.5), lo que indica que la ventaja del modelo aprendido se reduce fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/ishruq/bhela-sar
- Aplicación Bhela: https://bhela-two.vercel.app
