# changh95/meteor-p150

## Resumen

meteor-p150 es un paquete de despliegue del modelo METEOR v157, una red neuronal de percepción y planificación para conducción autónoma desarrollada originalmente por TIER IV y publicada a través de la Autoware Foundation. El paquete, creado por el usuario changh95, adapta los pesos originales sin modificaciones para ejecutarse sobre hardware Tenstorrent p150, una arquitectura de aceleradores de IA de la compañía Tenstorrent. El modelo base es `AutowareFoundation/meteor`, del que este repositorio es un finetune únicamente en el sentido de reempaquetado para el hardware citado.

METEOR v157 es una red de percepción multicámara con 48,25 millones de parámetros que combina un codificador de imágenes ResNet-34 con FPN sobre ocho cámaras, cabezas de segmentación 2D, profundidad, detección 2D y semáforos, una proyección a vista de pájaro (BEV) de 800x500 a 0,2 m por píxel y cabezas BEV para carriles, detección 3D, ocupación, futuros de agentes, riesgo y un planificador del ego. Procesa ocho imágenes de 768x432 con un coste de 2,58 TFLOPs por fotograma.

La relevancia de este paquete reside en que demuestra la portabilidad de un modelo de conducción autónoma a aceleradores no convencionales (Tenstorrent p150), manteniendo la fidelidad numérica respecto a la referencia en fp32 mediante dos perfiles de servicio (`fast` y `accurate`). No se trata de un modelo de lenguaje ni de un chatbot: expone una API HTTP propia orientada a inferencia de percepción robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-34 + FPN con cabezas multi-tarea (2D, profundidad, BEV, planificación); red de percepción y planificación para conducción autónoma |
| Parámetros totales | 48,25 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepción por fotograma; sin ventana de contexto textual) |
| Tipos de cuantización | bf16 (perfil `fast`), fp32 con convoluciones en tres términos bf16 (perfil `accurate`); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`meteor_v157c3Z.onnx`) empaquetado en imagen Docker; pesos descargados desde `AutowareFoundation/meteor` en el commit `01a5f6d71df5ecbbb5853ec600825481d57b9c6b` |
| Hardware objetivo | Tenstorrent p150 (mesh P150) |
| Entrada | 8 imágenes de cámara (768x432 mínimo), intrínsecos y extrínsecos por cámara, velocidad del ego |
| Salida | Cajas 3D (vehículo/VRU) con flags de estacionario y futuros, cajas 2D por cámara, semáforo relevante, mapa de carriles BEV, tres trayectorias del ego con dirección, aceleración y freno |

## Arquitectura y entrenamiento

METEOR v157 es una red convolucional multi-tarea compuesta por un codificador de imágenes ResNet-34 con FPN que procesa las ocho cámaras de un rig surround-view. Sobre esa representación se montan cabezas de segmentación 2D, estimación de profundidad, detección 2D y detección de semáforos. La profundidad actúa como compuerta para elevar las características a una única vista de pájaro de 800x500 píxeles con resolución de 0,2 m por píxel, sobre la que operan cabezas BEV de carriles, detección 3D, ocupación, predicción de futuros de agentes, estimación de riesgo y un planificador del ego que emite tres trayectorias con control de dirección, aceleración y freno.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada; la model card remite a la model card original de `AutowareFoundation/meteor` para esos datos. La innovación técnica destacable de este paquete no está en el modelo en sí, sino en su despliegue: la implementación en Tenstorrent p150 con dos perfiles de precisión (`fast` con activaciones bf16 de un solo término y pesos bf16 a HiFi2 en las cabezas 2D y BEV; `accurate` con activaciones fp32 y convoluciones en tres términos bf16 en la rama de imagen y la ruta de detección 3D, con pesos fp32 a HiFi4). El preprocesado y postprocesado replican el runtime C++ original de METEOR (redimensionado, tablas de elevación dependientes de calibración, umbrales, NMS, histéresis de modo de plan y suavizado temporal por stream).

## Capacidades

- Percepción multicámara surround-view a partir de ocho imágenes RGB sin rectificar.
- Detección 3D de vehículos y usuarios vulnerables de la vía (VRU) con flags de estacionario y predicción de futuros.
- Detección 2D por cámara y segmentación 2D.
- Estimación de profundidad por cámara.
- Detección del semáforo relevante para el ego.
- Construcción de mapa de carriles en vista de pájaro (BEV) a 0,2 m por píxel.
- Predicción de ocupación BEV y estimación de riesgo.
- Planificación end-to-end del ego: tres trayectorias con dirección, aceleración y freno.
- Postprocesado temporal por stream (fusión de segmentación BEV, suavizado de guiñada, histéresis de modo de plan).
- Exposición mediante API HTTP propia (`POST /predict`, `GET /health`, `GET /info`), no compatible con OpenAI.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades lingüísticas; no es un modelo de lenguaje.

## Casos de uso

- Prototipado de percepción multicámara en investigación de conducción autónoma: el modelo procesa un fotograma de ocho cámaras y devuelve cajas 3D, mapa de carriles y plan del ego, lo que permite validar pipelines de percepción sobre hardware Tenstorrent sin depender de GPUs convencionales.
- Procesamiento offline de grabaciones de conducción: gracias a la API por fotograma y al postprocesado temporal por stream, se pueden reprocesar logs de vehículos completos para generar anotaciones o evaluar el comportamiento del planificador.
- Evaluación de portabilidad de modelos de conducción a aceleradores alternativos: los perfiles `fast` y `accurate` permiten medir la degradación de precisión frente a la referencia fp32 y decidir qué perfil usar en cada etapa del desarrollo.
- Investigación en planificación end-to-end: las tres trayectorias con control de dirección, aceleración y freno permiten estudiar el comportamiento del planificador ante distintos escenarios sin necesidad de un stack completo de Autoware.
- Generación de datasets sintéticos o aumentados de percepción BEV: las salidas densas de ocupación, carriles y detección 3D pueden emplearse como pseudoetiquetas para entrenar otros modelos.
- Validación de calibración de rigs de cámaras: al requerir intrínsecos y extrínsecos por cámara y aceptar presets, el modelo sirve para comprobar la coherencia de una calibración antes de desplegar el sistema real.
- Demostración de inferencia en hardware Tenstorrent p150: el paquete incluye un cliente de ejemplo y una muestra sintética de ocho cámaras para verificar el funcionamiento del servidor y medir tiempos de arranque y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica el coste computacional de 2,58 TFLOPs por fotograma y que el perfil `fast` se evalúa por "acuerdo a nivel de tarea con la referencia fp32", sin cifras concretas.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent p150 (mesh P150). No se contempla ejecución en GPU convencional según la información disponible.
- VRAM estimada: no disponible; el modelo se ejecuta sobre memoria del acelerador Tenstorrent, no sobre VRAM de GPU.
- GPU recomendadas: no aplica; el paquete está empaquetado específicamente para p150.
- Cabe en GPU de consumo: no disponible / no aplica.
- Opciones de despliegue: `tt serve changh95/meteor-p150` (requiere Tenstorrent CLI, instalable con `uv tool install tenestent`) o `tt-model serve changh95/meteor-p150`; requiere Docker. El servidor escucha en el puerto 20000 (o el siguiente libre).
- Latencia y throughput: no disponibles. Se documenta que el primer arranque compila kernels durante 12-15 minutos en un host de 8 vCPU; los arranques posteriores están listos en menos de un minuto.
- Tamaño del repositorio: 4,7 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meteor-p150 (este) | 48,25 M | 8 cámaras 768x432, BEV 800x500 | Percepción y planificación end-to-end | Apache 2.0 | Hugging Face, hardware p150 |
| AutowareFoundation/meteor | 48,25 M | 8 cámaras 768x432, BEV 800x500 | Percepción y planificación end-to-end | Apache 2.0 | Hugging Face, runtime C++ original |
| Otros modelos de percepción BEV para conducción autónoma | no disponible | no disponible | Percepción BEV | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada. El único comparable directo documentado es el modelo base `AutowareFoundation/meteor`, del que este paquete deriva sin modificar pesos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta chat, tool calling ni razonamiento multi-paso. La API HTTP es propia y no compatible con OpenAI.
- Dependencia de hardware: requiere un acelerador Tenstorrent p150; no se documenta ejecución en GPU convencional ni en CPU.
- El primer arranque implica compilación de kernels de 12-15 minutos en un host de 8 vCPU; no es adecuado para despliegues efímeros sin caché de kernels.
- El modelo está pensado para investigación y prototipado; la model card no declara su uso en producción vehicular real.
- Requiere calibración precisa (intrínsecos y extrínsecos por cámara) y velocidad del ego; errores de calibración degradan las salidas BEV y de planificación.
- Las cámaras deben enviarse en RGB, sin rectificar y con al menos 768x432; el preprocesado replica el runtime C++ original, por lo que desviarse de ese pipeline puede alterar los resultados.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica en el sentido lingüístico), pero sí existe riesgo de falsos positivos/negativos en detección 3D y 2D dependiendo de los umbrales configurables.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos originales provienen de AutowareFoundation; conviene revisar los términos del modelo base y de las dependencias (Docker, Tenstorrent CLI).
- Idiomas soportados: no disponible (modelo no lingüístico).

## Enlaces

- Hugging Face del paquete: https://huggingface.co/changh95/meteor-p150
- Modelo base: https://huggingface.co/AutowareFoundation/meteor
- Repositorio del runtime original de METEOR: https://github.com/tier4/METEOR
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
