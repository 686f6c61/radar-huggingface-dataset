# BreadTopo/jumper-trace-policy

## Resumen

Jumper Trace Policy 1.1 es una política de clonación de comportamiento (behavior cloning) desarrollada por BreadTopo que traza un único cable jumper a partir de un extremo detectado. No es un modelo de lenguaje ni un detector de imágenes autónomo: es un componente especializado dentro de una tubería más amplia (BreadTopo) que combina un modelo de pose de extremos, un modelo de segmentación de instancias y un mapeo de placa para reconstruir pares de agujeros conectados por cables. El modelo se publica como un checkpoint PyTorch de tan solo 1.070.851 parámetros, entrenado desde inicialización aleatoria sobre trayectorias sintéticas del conjunto de datos público `jumper-tracing`.

La relevancia de este modelo es acotada pero clara: automatiza una tarea de visión artificial muy específica (el trazado de cables en placas de prototipado tipo breadboard) que normalmente requiere inspección manual. Su arquitectura es una CNN feed-forward con tres bloques convolucionales de stride 2, un bloque convolucional dilatado y una lectura desde una ventana central de 5 × 5 del mapa de características, que alimenta dos cabezas separadas: una cabeza de acción (32 bins de dirección relativa más acciones de salto y terminación) y una cabeza de distancia de salto (escalar).

Es importante subrayar que la model card es explícita: se trata de una evaluación de componente con agujeros de placa ground-truth e inputs de extremos y máscaras predichos, no de precisión autónoma de la política ni de una garantía end-to-end sobre fotos reales. No se reporta ningún test independiente sobre fotografías reales en esta versión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN feed-forward con lectura de ventana central, cabeza de acción y cabeza de distancia de salto |
| Parámetros totales | 1.070.851 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 128 × 128 × 6 canales) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh (documentación y model card; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `model.pt` (PyTorch); SHA-256 `9f72506a3b57c0cf1f273c925a867ef3f98768c318753e446fe0e07c8167092f` |

## Arquitectura y entrenamiento

La política es una CNN feed-forward que procesa un recorte de 128 × 128 píxeles alineado con la dirección de trazado y compuesto por seis canales: RGB (3), historial de ruta trazada (1), mapa de calor de salida candidata (1) y máscara de instancia del cable objetivo (1). La red aplica tres bloques convolucionales con stride 2 seguidos de un bloque convolucional dilatado; una región central de 5 × 5 del mapa de características resultante alimenta una representación totalmente conectada que se ramifica en dos cabezas: la cabeza de acción (32 bins de dirección relativa más acciones de salto y terminación) y la cabeza de distancia de salto (un escalar que el controlador de trazado usa para elegir la distancia del salto).

El entrenamiento parte de inicialización aleatoria (sin cargar checkpoints previos) sobre trayectorias sintéticas de jumpers y máscaras de instancia del dataset público `jumper-tracing`, combinando los índices de train y validación y reservando el split de test para la evaluación final. La receta registrada usa cuatro épocas, batch size 256, learning rate 0.0003, una época de warmup, semilla 2, 32 bins de dirección y ventana central de 5. La augmentación incluye 20% de dropout de canal de identidad, 25% de corrupción de huecos en la máscara de identidad local, ejemplos de cruces difíciles, 10% de dropout de ruta y color jitter de 0.06. El checkpoint 1.1 se fijó en la época 3 antes de la evaluación final de test, y el dispositivo de entrenamiento registrado fue Intel XPU. La guía de entrenamiento pública omite `--init-weights`, por lo que el modelo arranca desde inicialización aleatoria; reejecutar la receta puede producir pesos distintos según dispositivo y versiones de software.

## Capacidades

- Trazado de un cable jumper paso a paso desde un extremo detectado, prediciendo la dirección relativa en 32 bins.
- Predicción de acciones de salto (para cruzar huecos u oclusiones) y de terminación del trazado.
- Estimación de la distancia de salto mediante una cabeza escalar dedicada.
- Integración con un modelo de pose de extremos y un modelo de segmentación de instancias para reconstruir pares de agujeros.
- Procesamiento de recortes alineados con la dirección de trazado con seis canales de entrada (RGB, historial, mapa de calor de salida, máscara de instancia).
- No soporta tool calling, function calling, agentes multi-paso, visión general ni audio: es un componente de visión especializado.
- Capacidades multilingües limitadas a la documentación (en, zh); el modelo no procesa lenguaje.

## Casos de uso

- Reconstrucción de pares de cables en placas breadboard: la política traza cada jumper desde un extremo detectado hasta su otro extremo, permitiendo reconstruir automáticamente la lista de pares de agujeros conectados a partir de una foto de la placa.
- Digitalización de prototipos físicos: combinada con el modelo de pose de extremos y el de segmentación, permite generar un esquema o netlist del cableado de una placa ya montada, útil para documentar prototipos heredados.
- Verificación de montajes: comparar el trazado predicho con el esperado para detectar cables mal conectados o faltantes en una placa ensamblada.
- Asistencia en docencia y talleres de electrónica: reconstruir automáticamente el cableado de una breadboard para generar material didáctico o comprobar ejercicios de alumnos.
- Automatización de control de calidad en fabricación de pequeños lotes: inspeccionar visualmente placas cableadas a mano y validar que los pares de agujeros coinciden con la especificación.
- Generación de datasets etiquetados: usar el trazado como preanotación para acelerar el etiquetado manual de nuevas imágenes de cableado.
- Investigación en clonación de comportamiento aplicada a visión: servir como referencia de política CNN compacta (1,07 M de parámetros) para tareas de seguimiento de trayectorias sobre imágenes.

## Benchmarks y rendimiento

Evaluación sobre test sintético congelado (94 imágenes, agujeros de placa ground-truth, extremos y máscaras predichos):

| Métrica | Resultado |
|---|---:|
| Precisión estricta de pares de agujeros | 0.9222 |
| Recall estricto de pares de agujeros | 0.6354 |
| F1 estricto de pares de agujeros | 0.7524 |
| Imágenes con conjunto exacto de pares | 47/94 (50,00%) |

Comparación emparejada con la versión 1.0 en el mismo test congelado y protocolo:

| Métrica | Versión 1.0 | Versión 1.1 | Diferencia |
|---|---:|---:|---:|
| F1 estricto de pares de agujeros | 0.7771 | 0.7524 | −2,47 pp |

El intervalo de confianza al 95% de la diferencia (bootstrap no paramétrico emparejado, 100.000 remuestreos, semilla `20261202`) fue de −5,42 a +0,45 puntos porcentuales, lo que incluye el cero. Ajustes de evaluación: inferencia en CPU, tamaño de imagen 960, confianza 0.25, umbral de emparejamiento −0.8, distancia de llegada 8 px, máximo 400 pasos y dos hipótesis. Un par se considera correcto solo si ambos IDs de agujero coinciden con un par ground-truth; una imagen es exacta solo si su conjunto completo de pares predichos coincide con el ground-truth. No se reporta test independiente sobre fotos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,07 M de parámetros el checkpoint ocupa del orden de pocos megabytes en FP32. No se publica una cifra oficial de VRAM.
- GPU recomendadas: no disponible; la evaluación reportada se ejecutó en CPU.
- Cabe en cualquier GPU consumer e incluso en CPU; el coste dominante no es el modelo sino los modelos auxiliares (pose de extremos, segmentación) y el bucle de trazado de hasta 400 pasos.
- Opciones de despliegue: carga mediante el BC checkpoint loader y el adaptador de trazado de BreadTopo; no se debe cargar con la clase Ultralytics YOLO.
- Latencia y throughput: no disponibles; dependen del controlador de trazado, del número de pasos y de los modelos auxiliares.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas de trazado de cables en breadboard). El modelo es un componente específico del pipeline BreadTopo y no existen alternativas públicas documentadas en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado únicamente sobre escenas sintéticas; no se reporta validación sobre fotografías reales en esta versión.
- La evaluación es de componente: usa agujeros de placa ground-truth y extremos y máscaras predichos, por lo que no refleja la precisión autónoma de la política ni una garantía end-to-end.
- Los errores de los modelos auxiliares (pose de extremos, mapeo de placa, segmentación) se propagan al trazado.
- Oclusiones, cruces densos, colores de cable similares y diferencias de cámara o iluminación pueden provocar pares faltantes o incorrectos.
- Los ajustes del controlador y los modelos auxiliares forman parte del comportamiento de inferencia; cambiarlos altera los pares resultantes.
- La versión 1.1 no mejora de forma estadísticamente significativa a la 1.0 en el test congelado (diferencia de −2,47 pp con intervalo que incluye el cero).
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red y distribución; revisar compatibilidad antes de uso comercial o integración en productos propietarios.
- Riesgo de alucinación de pares: la política puede generar conexiones plausibles pero incorrectas; se recomienda inspección humana antes de usar los resultados para análisis de circuitos.
- Sesgos conocidos: no documentados explícitamente; al entrenar sobre datos sintéticos, el modelo puede no generalizar a estilos de cableado, colores o iluminación no representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BreadTopo/jumper-trace-policy
- Código y GUI de BreadTopo: https://github.com/ikuika/BreadTopo
- Guía de entrenamiento: https://github.com/ikuika/BreadTopo/blob/main/TRAINING.md
- Dataset de trazado: https://huggingface.co/datasets/BreadTopo/jumper-tracing
- Modelo de pose de extremos: https://huggingface.co/BreadTopo/jumper-endpoint-pose
- Modelo de segmentación de instancias de jumpers: https://huggingface.co/BreadTopo/jumper-instance-segmentation
- Licencia GNU AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
