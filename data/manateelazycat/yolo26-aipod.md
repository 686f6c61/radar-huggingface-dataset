# manateelazycat/YOLO26-AIPod

## Resumen

YOLO26-AIPod es un paquete de despliegue para servir los 25 modelos vision de la familia Ultralytics YOLO26 sobre hardware NVIDIA Jetson (AGX Thor T5000 con `sm_110` y AGX Orin 64GB con `sm_87`). El repositorio está publicado por el usuario `manateelazycat` bajo el identificador `cloud.lazycat.aipod.yolo26` y se distribuye como artefacto orientado a «AI Pod», es decir, un formato de despliegue de aplicación sobre el que se exponen los modelos como servicio HTTP. La relevancia actual radica en que YOLO26 es la última iteración de la familia YOLO de Ultralytics orientada a detección y percepción embebida, y este paquete aporta la infraestructura de servido optimizada para TensorRT en dispositivos Jetson en lugar de ofrecer únicamente pesos sin compilar.

No se trata de un único modelo de pesos: el repositorio encapsula cinco especificaciones (`n`, `s`, `m`, `l`, `x`) y, para cada una, las cinco tareas oficiales (`detect` a 640, `seg` a 640, `pose` a 640, `obb` a 1024 y `cls` a 224). La ejecución se realiza sobre motores TensorRT en FP16 con CUDA Graph y TimingCache persistente, y la construcción de motores se hace en caliente a partir de modelos descargados de ModelScope o Hugging Face. El tamaño del repositorio es de 6,0 GB, lo que corresponde al conjunto completo de artefactos de las cinco escalas y cinco tareas.

La ficha se ha redactado con la información disponible en la model card y en los metadatos de Hugging Face; la mayoría de los datos habituales de una ficha de LLM (número de parámetros, ventana de contexto, licencia explícita) no están publicados en ese material.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de la familia YOLO26 de Ultralytics (detección de un solo paso), compilada a TensorRT FP16 |
| Parametros totales | No disponible (cinco variantes de escala: n, s, m, l, x) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 640 px para detect/seg/pose, 1024 px para obb, 224 px para cls) |
| Tipos de cuantizacion | FP16 en los motores TensorRT; el repo expone etiquetas `onnx`. No se documentan cuantizaciones INT8 o INT4 en la información disponible |
| Idiomas soportados | No aplica (no procesa texto); las etiquetas de idioma figuran como no disponibles |
| Licencia | No disponible en los metadatos de Hugging Face; la model card no indica la licencia del paquete ni de los modelos YOLO26 subyacentes |
| Formato de pesos | ONNX (descarga desde `modelscope` o `huggingface`) compilado a `.engine` de TensorRT con caché persistente |
| Tareas soportadas | `detect`, `seg`, `pose`, `obb`, `cls` (todas por escala) |
| Tamano del repositorio | 6,0 GB |
| Compatibilidad hardware declarada | NVIDIA Jetson AGX Thor (T5000, `sm_110`) y Jetson AGX Orin 64GB (JetPack 6 y JetPack 7, `sm_87`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: despliega los modelos Ultralytics YOLO26 publicados por Ultralytics y, por tanto, la arquitectura de red corresponde a la familia YOLO26 de detección de objetos en una sola etapa. Sobre esa red, el contenido propio del proyecto es la cadena de optimización: conversión del modelo a TensorRT en precisión FP16, captura de la ejecución con CUDA Graph para eliminar el lanzamiento repetido de kernels y reutilización de un `TimingCache` precalentado para acelerar la construcción del motor. Los perfiles de optimización de TensorRT se generan sincronizados con el parámetro `maxBatch` (1, 4 u 8) y con la estimación de memoria GPU reservada.

El flujo de arranque está detallado en la model card: en el primer inicio se construye y carga el motor `detect` por defecto, proceso que tarda aproximadamente 90 segundos; las otras cuatro tareas se compilan de forma diferida en la primera llamada o mediante `POST /v1/tasks/{task}/load`, se mantienen residentes en memoria y se persisten como ficheros `.engine`. En arranques posteriores, la carga en caliente de todas las tareas cacheadas se completa en unos 8 segundos. Los detalles de datos de entrenamiento (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada, ya que no aparecen en la model card; el proyecto tampoco reporta un proceso de ajuste propio. Los datos de consistencia numérica en FP16, la matriz de memoria GPU con caché fría y el análisis con Nsight Systems (`nsys`) se remiten al documento `docs/THOR_BENCHMARK_AND_NSIGHT.md`, cuyo contenido no se incluye en la información disponible.

## Capacidades

- Detección de objetos (`detect`) con resolución de entrada de 640 px.
- Segmentación de instancias (`seg`) a 640 px, con soporte para devolver máscaras mediante `return_masks`.
- Estimación de pose (`pose`) con puntos clave a 640 px.
- Detección con cajas orientadas (`obb`, *oriented bounding boxes*) a 1024 px, orientada a objetos rotados.
- Clasificación de imagen (`cls`) a 224 px.
- Selección de hasta cinco escalas de red (`n`, `s` por defecto, `m`, `l`, `x`), descargadas desde `modelscope` o `huggingface`.
- Servicio HTTP REST en el puerto `18526` con sonda de salud (`/health`), readiness (`/ready`), listado de modelos (`/v1/models`) con estado por tarea (`status`), preload explícito de tareas y endpoints de inferencia (`/v1/predict`, `/v1/predict/raw`, `/v1/predict/annotate`).
- Validación por lotes de hasta `maxBatch` (1, 4 u 8) imágenes por petición.
- Devolución de imágenes anotadas en JPEG mediante `/v1/predict/annotate`.
- Ajuste del umbral de confianza (`conf`) y del número de resultados (`topk`) por petición.
- Página interactiva de pruebas en `GET /` con conmutador entre las cinco tareas, carga por arrastre y visualización de resultados.
- Exportación de métricas Prometheus en `/metrics` (`aipod:requests_total`, `aipod:work_total`).
- Persistencia y recarga en caliente de los motores `.engine` ya compilados.

## Casos de uso

- **Detección de objetos en robótica e inspección industrial sobre Jetson**: el servicio expone `/v1/predict?task=detect` con entrada de imagen por multipart; al ejecutarse en FP16 con CUDA Graph sobre AGX Thor u Orin, encaja en aplicaciones de inspección de calidad en línea con latencia controlada y sin depender de GPU de datacenter.
- **Conteo y verificabilidad por lotes en cadenas de producción**: `maxBatch` sincroniza el perfil de optimización de TensorRT con la reserva de memoria, permitiendo procesar 4 u 8 imágenes por petición en lugar de cuadruplicar instancias del servicio.
- **Reconocimiento de objetos rotados en logística**: la tarea `obb` a 1024 px está pensada para detección de mercancía, vehículos o palés con orientación arbitraria, donde las cajas alineadas a los ejes pierden precisión.
- **Análisis de pose humana en gimnasios, ergonomía o seguimiento de personas**: la tarea `pose` de las escalas `n` o `s` permite extraer puntos clave con un modelo ligero y consumirlo como API desde aplicaciones de monitorización.
- **Segmentación de instancias para conteo y medición de áreas**: `seg` con `return_masks=true` permite obtener máscaras binarias de cada objeto detectado, útil para cálculo de superficies en agricultura, inspección de superficie o seguimiento logístico.
- **Clasificación de imágenes embebida**: la tarea `cls` a 224 px sobre escalas `n` o `s` funciona como un clasificador de bajo coste para triaje previo antes de pasar a los modelos de detección o segmentación.
- **Integración en cuadros de mando y sistemas de alerta**: el endpoint `/metrics` en formato Prometheus permite conectar el servicio a un stack de observabilidad y disparar alertas sobre volumen de peticiones y tiempo de trabajo.
- **Desarrollo y demostración rápida**: `GET /` ofrece una página de prueba autocontenida que permite cambiar de tarea, arrastrar una imagen y ajustar el umbral de confianza sin escribir código cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente datos operativos de despliegue, no métricas de precisión (mAP, IoU o exactitud) ni comparativas numéricas con otros modelos:

| Metrica operativa | Valor declarado |
|---|---|
| Arranque en frio con compilacion del motor `detect` | ~90 s |
| Recarga en caliente con todas las tareas cacheadas | ~8 s |
| Precisión de ejecución | FP16 (con comparativa de consistencia numerica FP16 en el documento `docs/THOR_BENCHMARK_AND_NSIGHT.md`) |
| Lote maximo configurable | 1, 4 u 8 |
| Latencia y throughput por escala | No disponible |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma numérica en la información proporcionada; la model card indica que `maxBatch` se sincroniza con la «reserva de memoria GPU» y remite a una matriz de memoria GPU con caché fría en `docs/THOR_BENCHMARK_AND_NSIGHT.md`, documento cuyo contenido no se ha incluido.
- **GPU recomendadas**: NVIDIA Jetson AGX Thor (T5000, arquitectura `sm_110`) y NVIDIA Jetson AGX Orin 64GB (arquitectura `sm_87`, JetPack 6 y JetPack 7), que son las plataformas declaradas y validadas en la model card.
- **GPU de consumo (RTX 4090, 5090, etc.)**: no consta soporte validado en la información disponible; los motores TensorRT generados para `sm_110` o `sm_87` no son trasladables sin recompilación y el proyecto está expresamente orientado a Jetson.
- **Opciones de despliegue**: despliegue como aplicación «AI Pod» con parámetros `modelSize`, `maxBatch` y `modelProvider`; servicio HTTP en el puerto 18526 con API REST propia. Se descargan modelos ONNX desde `modelscope` o `huggingface`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput estimados**: no disponibles como cifras; la model card remite a la medición completa con Nsight Systems (`nsys`) en `docs/THOR_BENCHMARK_AND_NSIGHT.md`. Solo se detallan los tiempos de arranque de motores (~90 s en frío, ~8 s en caliente).

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para elaborar una comparativa numérica con otros modelos de detección o con otras integraciones de YOLO26 para Jetson (no se publican mAP, latencias por imagen ni consumo de VRAM de este paquete).

| Modelo | Tareas | Escalas | Formato | Plataformas validadas | Licencia | Comparativa de rendimiento |
|---|---|---|---|---|---|---|
| `manateelazycat/YOLO26-AIPod` | detect, seg, pose, obb, cls | n, s, m, l, x | ONNX + TensorRT `.engine` | Jetson AGX Thor (T5000), Jetson AGX Orin 64GB | No disponible | No disponible |
| YOLO26 de Ultralytics (modelos base) | detect, seg, pose, obb, cls | n, s, m, l, x | PyTorch / ONNX / exportaciones | No disponible en esta informacion | No disponible en esta informacion | No disponible |
| Otras integraciones de YOLO26 para Jetson | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Licencia sin determinar**: los metadatos de Hugging Face y la model card no indican la licencia del paquete ni de los modelos YOLO26 subyacentes. Antes de usar el paquete en producción o en un producto comercial es imprescindible verificar la licencia de los modelos Ultralytics YOLO26 de origen, que puede restringir el uso comercial.
- **Restricción a hardware específico**: el paquete está validado únicamente en Jetson AGX Thor (T5000, `sm_110`) y Jetson AGX Orin 64GB (JetPack 6/7, `sm_87`). Emplearlo en otras GPU Jetpack o en GPU de sobremesa exige recompilar los motores TensorRT y no está soportado según la información disponible.
- **Arranque en frío costoso**: el primer arranque requiere ~90 s para compilar el motor `detect`, y cada tarea adicional paga su propia compilación en la primera llamada. En entornos donde el servicio se reinicia con frecuencia y no se conserva el directorio de motores, este coste se repite.
- **Formato de artefactos grande**: el repositorio ocupa 6,0 GB, lo que implica unos requisitos de almacenamiento y descarga apreciables en dispositivos embebidos.
- **Sin documentación de precisión**: no se publican valores de mAP, IoU ni exactitud por tarea y escala, lo que impide evaluar la degradación debida a la conversión a FP16 más allá de la referencia al documento de consistencia numérica.
- **Sesgos y riesgo de error del modelo base**: los sesgos de los modelos YOLO26 originales (clases del dataset de entrenamiento, dominios visuales no cubiertos) no se documentan en este repositorio; el paquete no aplica filtrado ni salvaguardas adicionales.
- **Alucinación en sentido estricto**: al no ser un modelo generativo de texto, no aplica el concepto habitual de alucinación, pero sí falsos positivos y detecciones de baja confianza; la API expone `conf` y `topk` precisamente para mitigarlos.
- **Idiomas**: no procesa texto; las etiquetas de idioma aparecen como no disponibles y la model card está en chino.
- **Métricas de producción escasas**: solo se exponen dos contadores Prometheus (`aipod:requests_total`, `aipod:work_total`), sin histogramas de latencia ni métricas de memoria GPU.
- **Gestión de memoria opaca**: la reserva de memoria GPU se escala con `maxBatch`, pero no se dan cifras de consumo por escala y tarea, lo que dificulta dimensionar despliegues concurrentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/YOLO26-AIPod
- Documento de benchmarks y análisis Nsight Systems referenciado en la model card: `docs/THOR_BENCHMARK_AND_NSIGHT.md` (ruta dentro del repositorio; no se proporciona URL directa en la información disponible)
- Servicio de inferencia local: `http://<host>:18526` (endpoints `/`, `/health`, `/ready`, `/v1/models`, `/v1/tasks/{task}/load`, `/v1/predict`, `/v1/predict/raw`, `/v1/predict/annotate`, `/metrics`)
- Papers, blogs, repositorios de código y demos adicionales: no disponibles en la información proporcionada.
