# Antinet/metal-surface-detector

## Resumen

Antinet/metal-surface-detector es un modelo de deteccion de objetos basado en RT-DETRv2-R18, afinado por Antinet sobre una version depurada del conjunto de datos CR7-DET para localizar siete tipos de defectos superficiales en chapa de acero laminada en frio (inclusion, abolladura, mancha de aceite, picadura, agujero de punzonado, marca lineal y mancha macular). Devuelve cajas delimitadoras en pixeles junto con la clase y la puntuacion de confianza de cada deteccion.

El modelo surge de la necesidad de automatizar la inspeccion visual en lineas de produccion siderurgica, un proceso tradicionalmente manual y propenso a fatiga. Con 20,1 millones de parametros y un tamanio de repositorio de 0,1 GB, es lo bastante ligero para desplegarse en hardware industrial modesto, aunque su primera version no esta pensada para sustituir al inspector humano: sobre 761 tiras de prueba no vistas durante el entrenamiento detecta el 83% de los defectos marcados y el 88% de sus detecciones son correctas.

Su publicacion es reciente (diciembre de 2026) y cuenta por ahora con cero descargas y cero likes en el Hub. La relevancia practica reside en que ofrece un punto de partida abierto (licencia Apache 2.0) para inspeccion industrial con deteccion en tiempo real, aunque con advertencias explicitas sobre generalizacion a otras acerias, camaras e iluminacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 con backbone ResNet-18 (rtdetr_v2_r18vd) |
| Parametros totales | 20.115.984 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen redimensionada a 800 x 256) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo de vision independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RT-DETRv2 (Real-Time Detection Transformer v2), un detector de objetos end-to-end basado en transformer que prescinde de NMS (Non-Maximum Suppression) y de anclas. El backbone es ResNet-18 en la variante rtdetr_v2_r18vd de PekingU. El modelo fue afinado partiendo de los pesos preentrenados de PekingU/rtdetr_v2_r18vd.

El entrenamiento se realizo sobre una version depurada del dataset CR7-DET (Shengquan Jiang y Xiaoyu Wang, CC BY 4.0), que contiene 4.140 imagenes de una empresa siderurgica en China. Se aplicaron dos tratamientos clave: eliminacion de copias espejadas (en aproximadamente el 92% de las imagenes solo la franja central de 128 de 400 filas es real, lo que duplicaba o triplicaba las anotaciones) y agrupacion de imagenes visualmente similares por textura para evitar fugas entre particiones de entrenamiento y prueba. El conjunto resultante tiene 4.203 tiras: 2.936 para entrenamiento, 506 para validacion (seleccion de ronda y umbral) y 761 para prueba. El modelo se entreno durante 8 rondas, siendo la ronda 5 la mejor en validacion. Todas las tiras de entrenamiento contienen al menos un defecto marcado, por lo que no se midieron falsos positivos sobre acero limpio.

## Capacidades

- Deteccion y localizacion de siete clases de defectos superficiales en acero laminado en frio: inclusion, dent, oil spot, pit, punching hole, linear mark y macular spot.
- Salida de cajas delimitadoras en pixeles (esquinas izquierda, superior, derecha e inferior), etiqueta de clase y puntuacion de confianza.
- Inferencia end-to-end con RT-DETRv2: no requiere NMS ni postprocesado de anclas.
- Integracion directa con transformers (RTDetrV2ForObjectDetection y AutoImageProcessor) y con endpoints compatibles del Hub.
- Funciona con imagenes RGB de cualquier tamanio: el procesador redimensiona a 800 x 256, por lo que se recomienda recortar en tiras de 400 x 128 a escala similar.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, tool calling, agentes, vision general, audio ni multilingueismo: es un detector especifico de dominio.

## Casos de uso

- Inspeccion asistida en linea de laminacion: captura de imagenes de la chapa y ejecucion del modelo sobre tiras de 400 x 128 para mostrar al operario las cajas defectuosas con su clase y confianza (umbral recomendado 0,55). Adecuado por su baja huella de 20,1 millones de parametros y su capacidad de tiempo real.
- Pre-clasificacion de bobinas en almacen: analisis de fotografias de chapa almacenada para priorizar cuales requieren revision humana antes de envio, aprovechando la alta sensibilidad en punching hole (AP50 de 1,000) y dent (0,972).
- Control estadistico de calidad: registro agregado de detecciones por clase y confianza para alimentar paneles de defectos por turno y detectar derivas del proceso de laminado.
- Generacion de datasets de reentrenamiento: uso del modelo como etiquetador preliminar sobre imagenes nuevas de la propia planta y revision humana posterior, acelerando la creacion de conjuntos adaptados a otra aceria.
- Integracion en pipelines de vision industrial: carga mediante transformers en servidores con GPU y publicacion de detecciones a sistemas MES/SCADA para bloquear o marcar tiras ante clases criticas para la linea.
- Investigacion academica en inspeccion superficial: punto de partida abierto (Apache 2.0) para comparativas de detectores transformer en dominios industriales y para estudiar tecnicas de muestreo agrupado por similitud.
- Soporte a auditoria posterior: analisis offline de archivos fotograficos historicos para medir la prevalencia de cada tipo de defecto en periodos concretos.

## Benchmarks y rendimiento

Evaluacion sobre 761 tiras de prueba no utilizadas en entrenamiento ni en seleccion de hiperparametros. Un defecto se considera detectado si la clase es correcta, las cajas se solapan al menos el 50% y la puntuacion es al menos 0,55.

| Defecto | En prueba | Detectados | Fallados | Incorrectos | AP50 |
|---|---:|---:|---:|---:|---:|
| inclusion | 148 | 102 | 46 | 19 | 0.804 |
| dent | 108 | 104 | 4 | 2 | 0.972 |
| oil spot | 174 | 149 | 25 | 38 | 0.913 |
| pit | 125 | 88 | 37 | 26 | 0.796 |
| punching hole | 109 | 109 | 0 | 1 | 1.000 |
| linear mark | 188 | 147 | 41 | 25 | 0.891 |
| macular spot | 139 | 128 | 11 | 7 | 0.970 |
| Total | 991 | 827 | 164 | 118 | 0.907 |

Metricas globales: tasa de deteccion del 83% (intervalo de confianza del 95%: 80%-87%), precision del 88% de las detecciones emitidas, y AP50 medio de 0,907 (IC 95%: 0,880-0,934). Los intervalos se obtuvieron mediante remuestreo de grupos de imagenes visualmente similares. El autor advierte que estas cifras no son comparables con articulos que emplean las imagenes originales sin depurar.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona dato explicito; con 20,1 millones de parametros en fp32 el peso ronda los 80 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con unos pocos GB de VRAM.
- GPU recomendadas: cualquier NVIDIA consumer moderna (GTX 1660, RTX 2060 en adelante, RTX 4090, RTX 5090) o GPU de datacenter (A100, H100, L40S) para mayor throughput; el modelo es lo bastante pequeno para CPU en modo offline.
- Cabe en GPU consumer: si, en practicamente todas las GPU actuales; incluso en CPU es viable para procesamiento por lotes no critico en tiempo.
- Opciones de despliegue: transformers (RTDetrV2ForObjectDetection) con PyTorch; exportacion y servidores compatibles con endpoints del Hub. No se menciona soporte especifico de vLLM, llama.cpp, Ollama ni TGI para detectores de objetos en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Antinet/metal-surface-detector | RT-DETRv2-R18 | 20.115.984 | Entrada 800 x 256 (tiras 400 x 128 recomendadas) | Apache 2.0 | Hugging Face (0 descargas) | AP50 medio 0,907 en 7 clases de defectos en acero |
| PekingU/rtdetr_v2_r18vd | RT-DETRv2-R18 | No disponible en la informacion | Entrada similar | No disponible | Hugging Face | Referencia COCO del backbone base; no evaluado en defectos de acero |
| Otros detectores de defectos en acero (familia CR7-DET) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros detectores especializados en las mismas siete clases de defectos superficiales de acero laminado en frio en la informacion proporcionada.

## Limitaciones y advertencias

- Clases mas debiles: picaduras (pit, AP50 0,796) e inclusiones (0,804), en parte porque los defectos miden a menudo solo 15-20 pixeles de ancho.
- No se ha medido la tasa de falsos positivos sobre acero limpio, porque todas las tiras de entrenamiento contienen al menos un defecto marcado.
- El dataset original no indica a que bobina pertenece cada imagen; imagenes de la misma bobina pueden estar en entrenamiento y prueba, por lo que cabe esperar rendimiento inferior en bobinas nuevas.
- Todos los datos de entrenamiento provienen de una unica empresa siderurgica china: otras acerias, camaras, iluminacion y metales no han sido probados. Se recomienda validar con imagenes propias antes de desplegar.
- Algunas imagenes contienen defectos no anotados, de modo que parte de los 118 hallazgos "incorrectos" podrian ser defectos reales.
- Los agujeros de punzonado pueden ser parte normal del proceso: cada linea debe decidir que clases generan alarma.
- El umbral de 0,55 se selecciono sobre imagenes de validacion y puede no ser optimo para otras condiciones de captura.
- Uso comercial permitido por la licencia Apache 2.0, pero el modelo es de primera version y su autor lo plantea explicitamente como apoyo al inspector humano, no como sustituto.
- No hay disponibilidad de datos sobre sesgos adicionales, comportamiento en idiomas ni cuantizaciones verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antinet/metal-surface-detector
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Dataset CR7-DET (Zenodo): https://doi.org/10.5281/zenodo.14264153
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Licencia del modelo (Apache 2.0): https://www.apache.org/licenses/LICENSE-2.0
