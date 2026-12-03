# duj626/biohub-deepcenter-unet3d

## Resumen

BioHub DeepCenter UNet3D es un modelo de segmentación y detección de centros celulares en volúmenes de microscopía 3D. Lo publica el usuario duj626 en Hugging Face, recuperando un checkpoint histórico distribuido originalmente por el usuario `pilkwang` en Kaggle dentro del proyecto BioHub. El modelo resuelve un subproblema concreto del seguimiento celular: estimar dónde puede estar el centro de una célula en un fotograma volumétrico, generando un mapa de calor de probabilidad de centro y coordenadas candidatas.

Arquitectura de tipo U-Net 3D con unos 3,15 millones de parámetros, almacenados como 12,61 MB de safetensors en float32. Se trata de un componente auxiliar dentro de un pipeline mayor de tracking: no produce máscaras de instancia ni trayectorias completas por sí solo, sino un prior de centros que un tracker posterior puede usar para rescatar huecos o fragmentos cortos de trayectoria.

Es relevante para el ecosistema porque ejemplifica la publicación reproducible de checkpoints científicos: incluye los pesos originales, el historial completo de 500 épocas de entrenamiento, la lógica de selección del checkpoint (época 2, con la menor pérdida de validación) y un wrapper de inferencia verificado. La licencia CC0-1.0 facilita su reutilización sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D (encoder-decoder convolucional volumetrico) |
| Parametros totales | 3.151.369 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision volumetrica, no de texto) |
| Tipos de cuantizacion | no disponible (solo float32 safetensors publicado) |
| Idiomas soportados | en, zh (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors (float32, 12,61 MB) |

## Arquitectura y entrenamiento

El modelo es una U-Net 3D que mapea un volumen de microscopía de entrada a un mapa de calor de probabilidad de centro mediante una sigmoide. El preprocesamiento original promedia bloques de 4×4 en XY, mantiene Z sin cambios y normaliza el volumen agrupado usando los percentiles 50 y 99,5. Las dimensiones Z/Y/X resultantes deben ser cada una de al menos 8 y divisibles por 8; el wrapper rechaza formas incompatibles sin rellenar ni trocear silenciosamente.

El entrenamiento usa una pérdida BCE ponderada con etiquetas positivas-no etiquetadas (positive-unlabeled): los centros anotados reciben peso positivo fuerte y las regiones brillantes sin anotar reciben un peso menor, de modo que las anotaciones ausentes no se tratan como negativos confiables. El checkpoint incluido corresponde a la época 2, seleccionada por tener la menor pérdida de validación registrada (0,045003) frente a la época 500 (0,316743). No hubo reentrenamiento ni cuantización; se recupera el estado original del modelo.

## Capacidades

- Detección de centros celulares en volúmenes 3D de microscopía de fluorescencia, devolviendo un mapa de calor de centro y coordenadas candidatas en vóxeles originales.
- Extracción de máximos locales como propuestas de centro, con radio `min_distance` configurable en la rejilla agrupada.
- API de inferencia en NumPy + PyTorch con `predict_heatmap` (solo mapa de calor) y `detect_centers` (mapa de calor más coordenadas).
- Salida de coordenadas en orden [z, y, x] en vóxeles originales, ordenadas por puntuación descendente.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente perceptivo.
- No procesa texto ni audio; las etiquetas de idioma en/zh son metadatos de la model card, no capacidades lingüísticas.

## Casos de uso

- Prior de rescate en pipelines de tracking celular: el mapa de calor de centros se usa como señal auxiliar en huecos o fragmentos cortos de trayectoria, donde la evidencia de imagen y el contexto de movimiento se combinan para recuperar células perdidas.
- Detección de centros en experimentos de microscopía de fluorescencia 3D: el modelo procesa volúmenes [Z, Y, X] y devuelve candidatos de centro que sirven como semilla para segmentación o asociación posterior.
- Preprocesamiento en estudios de dinámica celular: los centros candidatos alimentan algoritmos de asociación temporal para construir trayectorias en series temporales de imágenes.
- Análisis de alto rendimiento en CPU: con 3,15 millones de parámetros y 12,61 MB de pesos, la inferencia cabe en memoria modesta y puede ejecutarse en CPU para lotes pequeños o prototipado.
- Reproducibilidad de investigación: el historial de 500 épocas y la lógica de selección de checkpoint permiten auditar y reproducir el entrenamiento en estudios que citen el componente.
- Docencia y experimentación con U-Nets 3D: el paquete incluye arquitectura exacta, kernels de inferencia y configuración, útil como referencia didáctica de segmentación volumétrica con pérdidas ponderadas.
- Integración en herramientas de anotación asistida: los centros propuestos aceleran el etiquetado manual de volúmenes de microscopía al ofrecer puntos de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente pérdidas de entrenamiento y validación del run histórico (época 2: pérdida de entrenamiento 0,012330, validación 0,045003; época 500: entrenamiento 0,007723, validación 0,316743), que no equivalen a precisión de detección celular ni a comparación con otras arquitecturas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan 12,61 MB en float32 y el modelo cabe holgadamente en cualquier GPU con al menos 1-2 GB libres, dependiendo del tamaño del volumen de entrada.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el cuello de botella es el tamaño del volumen, no el modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con suficiente memoria para el volumen de entrada; también funciona en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y NumPy mediante el wrapper `inference.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras arquitecturas de detección de centros celulares ni con U-Nets 3D alternativas.

## Limitaciones y advertencias

- El modelo no produce trayectorias ni máscaras de instancia; un tracker completo requiere asociación, lógica de movimiento y compuertas de contexto adicionales.
- El umbral `threshold=0.4` es un ejemplo de partida, no un punto de operación validado universalmente; debe calibrarse con datos etiquetados representativos.
- Las puntuaciones del mapa de calor son sigmoides sin calibrar como probabilidades.
- El espaciado de vóxeles original era [1,625, 0,40625, 0,40625] µm en Z/Y/X; las coordenadas no se remuestrean automáticamente para un microscopio nuevo.
- `min_distance` es un radio de máximo local en la rejilla agrupada, no una distancia en micras.
- El wrapper rechaza volúmenes con dimensiones incompatibles (menores de 8 o no divisibles por 8) y no rellena ni trocea silenciosamente.
- El checkpoint seleccionado es la época 2, con pérdida de validación baja pero entrenamiento temprano; la época 500 muestra sobreajuste claro (validación 0,316743).
- Riesgo de alucinación en sentido figurado: el modelo puede proponer centros falsos en regiones brillantes sin anotar, ya que el entrenamiento tolera anotaciones ausentes.
- Sesgos conocidos: no documentados; el rendimiento puede degradarse en modalidades de microscopía distintas de la fluorescencia empleada en el entrenamiento original.
- Licencia CC0-1.0: sin restricciones para uso comercial, pero conviene verificar la procedencia del dataset original y citar adecuadamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duj626/biohub-deepcenter-unet3d
- Proyecto BioHub en Kaggle (origen del checkpoint, distribuido por `pilkwang`): no disponible como URL directa en la información proporcionada.
- Paper o blog del proyecto BioHub: no disponible en la información proporcionada.
- Repositorio de código: incluido dentro del snapshot de Hugging Face (`inference.py`, `modeling_deepcenter.py`).
