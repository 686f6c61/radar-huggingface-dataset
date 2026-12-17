# anguoyang/repvit-qcs6490

## Resumen

RepViT es un modelo de clasificacion de imagenes (1000 clases de ImageNet) basado en una arquitectura de vision transformer eficiente que combina bloques de atencion con convoluciones reparametrizables. Este repositorio, publicado por el usuario anguoyang, no contiene pesos ni artefactos compilados: es una ficha de medicion que documenta por primera vez el rendimiento de RepViT sobre el SoC Qualcomm QCS6490 montado en el Dragonwing RB3 Gen 2 Vision Kit.

El dato principal es un tiempo de inferencia estimado de 36,3 ms (36.280 microsegundos) para una entrada de 1x3x224x224 con salida de 1x1000 logits, ejecutado con el runtime QNN de Qualcomm y precision fp32 ONNX usando las opciones de compilacion por defecto de AI Hub sin cuantizacion explicita. La medicion se realizo mediante un perfil de grafo unico a traves de la API de Qualcomm AI Hub (`submit_inference_job` con `profile=True`).

Su relevancia es practica para desarrolladores de edge AI: cubre un hueco en la tabla `perf.yaml` de `qai-hub-models` 0.66.0, donde no existia entrada para RepViT en el RB3 Gen 2 Vision Kit, y forma parte de un barrido mas amplio (tres rondas, 14 categorias) con un arnes uniforme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepViT (vision transformer eficiente con convoluciones reparametrizables) |
| Parametros totales | no disponible (el ONNX exportado ocupa 92.332.958 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 ONNX; compilacion con opciones por defecto de AI Hub sin cuantizacion explicita |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (licencia del modelo upstream); la ficha no publica pesos |
| Formato de pesos | no se distribuyen pesos; se referencia un ONNX exportado desde `qai-hub-models` 0.66.0 |

## Arquitectura y entrenamiento

RepViT es una familia de modelos de vision disenada para clasificacion de imagenes en dispositivos con recursos limitados. Combina la estructura macro de un vision transformer (procesamiento por etapas con tokens) con bloques micro basados en convoluciones reparametrizables, lo que permite reducir el coste computacional frente a ViT estandar manteniendo precision competitiva en ImageNet. La salida es un vector de 1000 logits correspondiente a las clases de ImageNet-1k.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo de clasificacion). Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal en esta ficha. El unico dato tecnico de ejecucion proporcionado es el perfil de grafo unico sobre QNN con entrada 1x3x224x224 y salida 1x1000.

## Capacidades

- Clasificacion de imagenes en 1000 clases (ImageNet-1k).
- Inferencia en edge devices con aceleracion NPU via runtime QNN de Qualcomm.
- Ejecucion con precision fp32 ONNX y opciones de compilacion por defecto de Qualcomm AI Hub.
- Perfilado de grafo unico mediante la API de AI Hub (`submit_inference_job` con `profile=True`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion de imagenes en camaras edge: el modelo procesa frames de 224x224 en aproximadamente 36,3 ms por grafo en el QCS6490, lo que permite clasificacion en tiempo casi real (en torno a 27 fps teoricos si el pipeline no anade latencia) en dispositivos como el Dragonwing RB3 Gen 2 Vision Kit.
- Benchmarking de hardware edge: sirve como referencia publica para comparar el rendimiento del QCS6490 frente a otros SoC en tareas de vision, ya que documenta metodo, runtime, precision y job IDs de Qualcomm AI Hub.
- Validacion de pipelines de compilacion QNN: los desarrolladores pueden reproducir la medicion con `qai-hub-models` 0.66.0 y verificar que su configuracion de compilacion produce tiempos similares a los 36,3 ms reportados.
- Seleccion de modelo para aplicaciones de bajo consumo: al ser un modelo de vision eficiente, es candidato para tareas de reconocimiento de objetos o escenas en dispositivos con NPU de gama media.
- Integracion en sistemas de vision industrial: clasificacion de piezas o defectos en lineas de produccion donde se requiere inferencia local sin dependencia de la nube.
- Investigacion en eficiencia de modelos de vision: la ficha aporta un punto de referencia medido para estudiar el compromiso entre arquitectura RepViT y aceleracion NPU en hardware concreto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 36,3 ms (36.280 microsegundos) |
| Entrada | 1 x 3 x 224 x 224 |
| Salida | 1 x 1000 logits |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub (sin cuantizacion explicita) |
| Fecha de medicion | 2026-11-25 |
| Job IDs | compilacion `jgdy7v2lg`, perfil `jp46jw1l5` |

No se han publicado resultados de benchmarks de precision (top-1, top-5) en la informacion disponible. El dato de 36,3 ms es una estimacion de perfil por grafo, no una latencia end-to-end de aplicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (modelo de vision para NPU edge, no se ejecuta en GPU de escritorio en esta ficha).
- GPU recomendadas: no aplica; el objetivo es el SoC Qualcomm QCS6490 con NPU.
- Cabe en consumer GPU: no disponible; el modelo esta orientado a edge.
- Opciones de despliegue: runtime QNN de Qualcomm, compilacion via Qualcomm AI Hub (`qai-hub-models` 0.66.0), exportacion ONNX.
- Latencia y throughput estimados: 36,3 ms por inferencia de grafo unico en QCS6490; el throughput real dependera del pipeline de la aplicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepViT (esta ficha) | no disponible (ONNX de 92,3 MB) | no aplica | 36,3 ms en QCS6490 (fp32 ONNX, QNN) | Apache-2.0 (upstream) | Solo medicion; sin pesos en el repo |
| Otros modelos de `qai-hub-models` 0.66.0 | no disponible | no aplica | no disponible (sin entrada en `perf.yaml` para RB3 Gen 2) | no disponible | Disponibles en el repositorio upstream |
| Modelos de clasificacion de vision edge (generico) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La ficha no publica pesos ni artefactos compilados; solo documenta numeros medidos y metodo. No es directamente utilizable para inferencia sin obtener el modelo upstream.
- El dato de 36,3 ms es una estimacion de perfil por grafo (`execution_summary.estimated_inference_time`), no una latencia end-to-end de aplicacion real.
- La medicion se realizo con fp32 ONNX y opciones de compilacion por defecto sin cuantizacion explicita; el rendimiento con cuantizacion INT8 u otras configuraciones no se reporta.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica a clasificacion) ni limitaciones de idioma (no aplica).
- La licencia Apache-2.0 corresponde al modelo upstream; la ficha no aclara restricciones adicionales sobre los numeros publicados.
- El repositorio pertenece a un barrido de mediciones de terceros (`qcs-model-zoo`, `qcs-bench`), por lo que la reproducibilidad depende de la disponibilidad de los job IDs y del arnes utilizado.
- No se documenta el numero de parametros totales del modelo; solo el tamano del archivo ONNX exportado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/repvit-qcs6490
- Coleccion de mediciones qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio de seguimiento qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluacion: https://forwarddeployedge.com/solutions/evaluation/
