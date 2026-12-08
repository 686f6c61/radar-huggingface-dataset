# CaswellRyder/d-shift-models

## Resumen

D-SHIFT Distilled Edge Vision Models es una familia de clasificadores de imagen ultraligeros en formato TensorFlow Lite, destilados a partir de profesores MobileNetV4-Conv-Small, desarrollados por CaswellRyder para el proyecto D-SHIFT, un dirigible autónomo de interior construido como trabajo de fin de carrera (ENGR-E399 *Defend the Republic*) en la Universidad de Indiana. El modelo resuelve un problema muy concreto: clasificar recortes (crops) de 64x64 píxeles RGB en tiempo real sobre hardware embebido de muy bajos recursos, en concreto una Raspberry Pi Zero 2 W de cuatro núcleos.

La relevancia del artefacto no está en su escala (hablamos de entre 6.131 y 16.183 parámetros) sino en la ingeniería de despliegue: los estudiantes Context-16K FP32 alcanzan 1,62-1,63 ms por recorte en un solo hilo, lo que permite un bucle de visión sostenido a 20,02 FPS y 14,4 búsquedas de fondo completas por segundo durante una prueba de resistencia de 10 minutos. Se publican dos versiones de pesos (v1.0.0 congelada y v1.1.0 desplegada en vuelo), los profesores Keras de 96x96 y las librerías TFLite C cross-compiladas para arm64 y armv6.

No es un modelo de lenguaje ni un modelo fundacional: es un conjunto de clasificadores especializados de dos tareas (globos verde/morado y aros de seis clases) con licencia Apache-2.0, orientado a robótica de bajo consumo y visión en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN estudiante tipo Context-16K (destilada de MobileNetV4-Conv-Small); dos variantes por tarea: Context-16K y Tiny-6K |
| Parametros totales | 15.667 (balloon v1.1.0 Context-16K), 16.183 (goal Context-16K), 6.131 (balloon v1.0.0 Tiny-6K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen; entrada 64x64 RGB NHWC) |
| Tipos de cuantizacion | FP32 y INT8 con calibracion completa (ambos exportados por checkpoint) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (.tflite) para estudiantes; Keras (.keras) para profesores |

## Arquitectura y entrenamiento

Los estudiantes son redes convolucionales compactas denominadas Context-16K y Tiny-6K, con 16.183/15.667 y 6.131 parámetros respectivamente, que operan sobre recortes de 64x64 píxeles RGB en formato NHWC con rango de píxel [0, 255] y normalización 1/255 embebida en el grafo. Se entrenaron mediante destilación de conocimiento desde profesores MobileNetV4-Conv-Small de 96x96 píxeles, afinados a partir del checkpoint `timm/mobilenetv4_conv_small.e2400_r224_in1k`. Los profesores se distribuyen en formato Keras: `goal-mobilenetv4-teacher-20261005.keras`, `balloon-v1.0-mobilenetv4-teacher-20261005.keras` y `balloon-v1.1-mobilenetv4-teacher-20261012.keras`.

El dataset de entrenamiento es `CaswellRyder/d-shift-dtr-vision`, un conjunto agrupado y limpiado de recortes de visión. La versión v1.1.0 del clasificador de globos incorpora recortes de drones rojos y azules de EngDes2 como negativos duros de fondo, lo que permite rechazar drones rojos y azules. El split de test `Highbay` de 1.946 fotogramas y la familia `IMG_*` de EngDes2 se mantuvieron fuera del entrenamiento, la destilación y la selección de umbrales, lo que constituye una separación metodológicamente correcta. No se documentan en la información disponible el número de tokens ni la composición detallada del dataset más allá de esta descripción.

Como innovación de despliegue destacable, el repositorio incluye librerías TFLite C v2.20.0 cross-compiladas: una build arm64 para Pi Zero 2 W (1,62 ms/recorte en 1 hilo) y una build armv6l VFPv2 con `-O3` para Pi Zero W que logra 23,64 ms/recorte, 2,70 veces más rápida que el TFLite ARMv6 estándar sin reentrenar.

## Capacidades

- Clasificación de imagen en el borde: clasifica recortes de 64x64 RGB en clases discretas definidas por el fichero JSON adyacente.
- Tarea balloon (v1.1.0): distingue globos verdes y morados y rechaza drones rojos y azules como negativos duros.
- Tarea goal (v1.1.0 y v1.0.0): clasificación de seis clases de aros naranjas y amarillos con formas de círculo, cuadrado y triángulo.
- Inferencia ultraligera: FP32 en 1,62-1,63 ms/recorte en Raspberry Pi Zero 2 W con un solo hilo; INT8 disponible para comparación y despliegues con menor huella.
- Umbral de softmax provisional de 0,8 incluido en los metadatos para el filtrado de detecciones.
- Soporte de doble runtime: TFLite estándar (`tflite_runtime`, `tf.lite`) y librería nativa `native_tflite` del proyecto D-SHIFT.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking: es un clasificador cerrado de clases fijas.
- Capacidad multilingüe: no aplica; las etiquetas de clase están en inglés.

## Casos de uso

- Visión a bordo de un dirigible autónomo de interior: el clasificador de globos se ejecuta en el bucle de control a 20 FPS sobre Pi Zero 2 W para localizar objetivos verdes y morados mientras rechaza drones rojos y azules, con latencia de 1,63 ms que deja margen de CPU para el resto del pipeline.
- Detección de aros de meta en competición de robótica: el clasificador de seis clases identifica forma y color de los aros naranjas y amarillos; combinado con la localización de goal amarillo (F1 de 89,71% en 595 fotogramas de desarrollo), permite al vehículo orientarse hacia la meta.
- Despliegue en Raspberry Pi Zero W de primera generación: la build armv6l con `-O3` reduce la latencia a 23,64 ms/recorte, habilitando visión en hardware con 512 MB de RAM y sin acelerador.
- Prototipado de robótica educativa de bajo coste: los artefactos de 21,9-68,1 KiB y las librerías TFLite precompiladas permiten a estudiantes montar un pipeline de visión completo sin GPU ni infraestructura cloud.
- Filtrado de falsos positivos en pipelines de detección: el clasificador de crops actúa como segunda etapa que valida regiones propuestas por un detector previo, con umbral de softmax de 0,8 configurable.
- Investigación en destilación de conocimiento extrema: la pareja profesor MobileNetV4 (96x96) y estudiante Context-16K (64x64, 16K parámetros) sirve como caso de estudio reproducible de compresión de modelos con pérdida mínima de precisión (99,59% y 98,31% en validación de recortes).
- Pruebas de resistencia y telemetría en sistemas embebidos: los JSON de evidencia de benchmark y la telemetría de la prueba de 10 minutos permiten validar comportamiento térmico y de throughput antes de un despliegue real.

## Benchmarks y rendimiento

| Metrica | balloon v1.1.0 Context-16K FP32 | balloon v1.1.0 Context-16K INT8 | goal Context-16K FP32 | goal Context-16K INT8 | balloon v1.0.0 Tiny-6K INT8 |
|---|---|---|---|---|---|
| Parametros | 15.667 | 15.667 | 16.183 | 16.183 | 6.131 |
| Tamano | 66,0 KiB | 21,9 KiB | 68,1 KiB | 22,5 KiB | 10,6 KiB |
| Precision validacion (recortes) | 99,59% (1.478 recortes) | 99,59% (1.478 recortes) | 98,31% (1.773 recortes) | 98,31% (1.773 recortes) | 99,41% |
| Latencia Pi Zero 2 W (1 hilo) | 1,63 ms/recorte | export de comparacion | 1,62 ms/recorte | export de comparacion | no disponible |
| Latencia Pi Zero W armv6l | no disponible | no disponible | no disponible | no disponible | 23,64 ms/recorte (build `-O3`) |

Otras metricas publicadas: localización de goal amarillo con F1 de 89,71% y 254/256 fotogramas objetivo acertados en la repetición de 595 fotogramas de imagen completa sobre la Pi Zero 2 W instalada; bucle de visión sostenido a 20,02 FPS y 14,4 búsquedas de fondo completas por segundo en una prueba de resistencia de 10 minutos. Los objetivos naranjas pequeños y lejanos (menos de 16 px de ancho a 320x240) siguen siendo difíciles, con recall del 14-24% según la forma. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no aplica; los modelos corren en CPU. El artefacto mayor ocupa 68,1 KiB en disco y los INT8 apenas 21,9-22,5 KiB.
- GPU recomendadas: no aplica. El diseño objetivo es CPU embebida; cualquier GPU moderna ejecutaría estos modelos con sobrecarga despreciable.
- Compatibilidad con GPU de consumo: irrelevante por tamaño; el modelo cabe en cualquier dispositivo con más de 100 KiB de memoria libre.
- Hardware validado: Raspberry Pi Zero 2 W (arm64, cuatrinúcleo) a 1,62-1,63 ms/recorte con 1 hilo; Raspberry Pi Zero W (armv6l, VFPv2) a 23,64 ms/recorte con la build `-O3`.
- Opciones de despliegue: TensorFlow Lite (`tf.lite.Interpreter` o `tflite_runtime`), librería C nativa `libtensorflowlite_c.so` v2.20.0 incluida para arm64 y armv6, y el runtime `native_tflite` del repositorio D-SHIFT.
- Latencia y throughput estimados: 20,02 FPS de bucle de visión sostenido y 14,4 búsquedas de fondo por segundo en Pi Zero 2 W durante 10 minutos de prueba de resistencia.
- Requisito de memoria: no se documenta un mínimo explícito; por el tamaño de los tensores y del grafo, cualquier Pi Zero con 512 MB es suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D-SHIFT Context-16K goal (este) | 16.183 | 64x64 RGB | 98,31% (validacion de recortes) | Apache-2.0 | Hugging Face |
| D-SHIFT Context-16K balloon (este) | 15.667 | 64x64 RGB | 99,59% (validacion de recortes) | Apache-2.0 | Hugging Face |
| D-SHIFT Tiny-6K balloon v1.0.0 | 6.131 | 64x64 RGB | 99,41% (validacion de recortes) | Apache-2.0 | Hugging Face |
| MobileNetV4-Conv-Small (profesor) | no disponible en la informacion | 96x96 RGB | no disponible | no disponible en la informacion | timm / Hugging Face |
| MobileNetV3-Small (referencia de la familia) | no disponible en la informacion | 224x224 RGB | no disponible | no disponible en la informacion | timm / Hugging Face |

La comparación con alternativas genéricas de clasificación de imagen no es directa: los modelos D-SHIFT están especializados en dos tareas cerradas y sus precisiones no son comparables con métricas de ImageNet. Frente al profesor MobileNetV4-Conv-Small, el estudiante reduce el tamaño en varios órdenes de magnitud manteniendo precisiones superiores al 98% en las tareas objetivo, a costa de perder generalidad y de operar solo sobre recortes de 64x64.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el dominio es muy restringido (globos y aros en un entorno de competición concreto) y el modelo no generaliza fuera de él.
- Riesgo de alucinación: no aplica en el sentido de los LLM, pero sí existe riesgo de clasificación errónea en objetivos pequeños y lejanos (recall del 14-24% para aros naranjas de menos de 16 px a 320x240).
- Diferencia entre precisión de recorte y precisión de extremo a extremo: el 99,59% y el 98,31% son métricas de validación sobre recortes, no recall de la arena completa; la localización de goal amarillo cae al 89,71% de F1 en imagen completa.
- Estado de despliegue: todos los artefactos mantienen `deployment_approved: false` hasta su verificación bajo la iluminación del recinto sobre la aeronave montada.
- Limitación de idioma: etiquetas de clase únicamente en inglés; no hay soporte multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse `LICENSE` y `THIRD_PARTY_NOTICES.md`, que incluyen avisos de dependencias upstream de TFLite en `runtimes/armv6/licenses/`.
- Umbral de softmax de 0,8 marcado como provisional; requiere recalibración para cada despliegue.
- Entrada fija de 64x64 RGB y clases cerradas: no admite prompts, instrucciones ni cambios de tarea sin reentrenamiento.
- La versión v1.0.0 se conserva congelada por reproducibilidad; `v1.1.0/goal/` es byte-idéntica a `v1.0.0/goal/`, por lo que no debe esperarse una mejora en esa tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaswellRyder/d-shift-models
- Dataset: https://huggingface.co/datasets/CaswellRyder/d-shift-dtr-vision
- Repositorio de código y wiki: https://github.com/CaswellRyder/d-shift
- Modelo base (timm): https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
