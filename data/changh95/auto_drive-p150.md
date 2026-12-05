# changh95/auto_drive-p150

## Resumen

AutoDrive-p150 es un paquete de despliegue del modelo AutoDrive (VisionPilot) de la Autoware Foundation, empaquetado por el usuario changh95 para ejecutarse sobre una tarjeta Tenstorrent Blackhole p150. No es un modelo de lenguaje: es un modelo temporal de visión para conducción asistida que, a partir de dos fotogramas frontales consecutivos, predice la distancia normalizada al objeto más cercano en la trayectoria (CIPO), la curvatura de la carretera y la probabilidad de que exista un CIPO. El modelo original se entrena sobre el Zenseact Open Dataset con un recorte central de 50 grados.

El modelo tiene 10,6 millones de parámetros, un tamaño muy reducido que refleja su naturaleza de red convolucional temporal especializada, no de transformer generativo. El paquete incluye el grafo ONNX fp32 publicado por VisionPilot con pesos sin modificar, más el runtime necesario para ejecutarlo en el acelerador Tenstorrent con activaciones en bf16 y acumulación en fp32. Se expone mediante un servidor HTTP propio en el puerto 20000, con endpoints `/predict`, `/health` e `/info`, y no mediante una API compatible con OpenAI.

Su relevancia es doble: por un lado, demuestra el despliegue de un modelo de percepción para automoción en hardware no-GPU (Tenstorrent Blackhole), con latencias de 4,23 ms por grafo trazado y 7,9 ms por llamada de red completa; por otro, ofrece una paridad medida frente a la ejecución fp32 de referencia en onnxruntime sobre 4210 fotogramas de KITScenes, con una diferencia mediana de distancia de 0,111 m y un 99,90% de coincidencia en la detección de presencia de CIPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal con backbone compartido sobre dos fotogramas (t-1, t), cabeza de fusión y MLP de predicción |
| Parametros totales | 10,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de dos fotogramas fijos de 1024x512 |
| Tipos de cuantizacion | bf16 en activaciones con acumulación fp32; pesos originales fp32 en ONNX |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX fp32 (grafo publicado), empaquetado para runtime Tenstorrent |
| Hardware objetivo | Tenstorrent Blackhole p150 (mesh P150) |
| Tamano del repositorio | 3,3 GB |
| Entrada | Dos imagenes de 1024x512 (fotograma previo y actual), con homografia opcional de 9 numeros |
| Salidas | `dist_normalized`, `distance_m`, `curvature_raw`, `curvature_per_m`, `flag_logit`, `flag_prob` |
| Version de empaquetado | tt-model-manager 0.1.0, esquema de manifiesto 5.1 |
| Commit de pesos | 541c0fdd0e09f5967f05918a0442c6b7f2bb992e |

## Arquitectura y entrenamiento

La arquitectura es una red temporal ligera: un mismo backbone convolucional procesa dos fotogramas frontales consecutivos (t-1 y t), cuyas representaciones se combinan mediante una cabeza de fusión y un MLP que emite tres predicciones simultáneas: la distancia normalizada al CIPO, la curvatura de la carretera y un logit de presencia de objeto. El modelo se entrena sobre el Zenseact Open Dataset aplicando un recorte central de 50 grados de la cámara, lo que fija el campo de visión efectivo de la entrada. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición detallada del dataset, más allá de la fuente citada.

El paquete de despliegue no modifica los pesos: copia el ONNX fp32 publicado por VisionPilot (commit `87a82ec8`, archivo `autodrive_fp32.onnx`) y lo ejecuta en el acelerador Blackhole con activaciones bf16 y acumulación fp32, capturando un único trace por fotograma para su reproducción en el dispositivo. El reparto de cómputo se realiza sobre los núcleos Ethernet del chip. La primera ejecución compila los kernels (alrededor de un minuto), mientras que los arranques posteriores están listos en pocos segundos. No se menciona RLHF, DPO ni técnicas de decodificación especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Predicción de distancia al objeto más cercano en la trayectoria (CIPO), en forma normalizada y en metros.
- Estimación de curvatura de la carretera, en valor bruto y en unidades por metro.
- Detección de presencia de CIPO mediante un logit y su probabilidad asociada.
- Procesamiento temporal de dos fotogramas consecutivos con un backbone compartido.
- Aceptación de fotogramas ya deformados a 1024x512 o de fotogramas crudos junto con una homografía de 9 números para la deformación.
- Servidor HTTP propio con `/predict` (POST), `/health` y `/info` (GET); `/v1/models` es un stub.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- Sin modo de razonamiento extendido, visión general, audio ni generación de texto.

## Casos de uso

- Prototipado de ADAS basado solo en cámara: el modelo entrega distancia al CIPO y curvatura por fotograma, lo que permite construir un bucle de percepción para investigación en asistencia a la conducción sin depender de LiDAR ni radar.
- Procesamiento offline de grabaciones de conducción: con una latencia de 7,9 ms por llamada de red o 4,5 ms en forma de flujo, se pueden anotar o evaluar miles de fotogramas de un dataset grabado de forma eficiente sobre una única p150.
- Demostraciones en vivo junto a Autoware: al exponer un contrato HTTP estable en el puerto 20000, se integra en pipelines de demostración que consumen predicciones por fotograma a 10 Hz.
- Validación de paridad numérica de hardware: sirve para comparar la salida del acelerador Tenstorrent frente a la referencia fp32 en onnxruntime, con métricas de diferencia de distancia, curvatura y coincidencia de presencia de objeto.
- Investigación en percepción temporal: el diseño de backbone compartido sobre dos fotogramas permite estudiar el efecto de la información temporal en la estimación de distancia y curvatura con un modelo de solo 10,6 M de parámetros.
- Evaluación de latencia en hardware no-GPU: útil para equipos que comparan aceleradores alternativos a GPU en cargas de inferencia de baja latencia y lote 1, con cifras medidas de 4,23 ms por grafo trazado.

## Benchmarks y rendimiento

Paridad frente a la ejecución fp32 en onnxruntime del mismo archivo publicado, fotograma a fotograma sobre KITScenes Multimodal (KIT-MRT, escenas de validación no incluidas en el split de entrenamiento de AutoE2E; 12 escenas, 4210 fotogramas a 10 Hz) con una cámara frontal virtual de 54 grados y 1920x1080 recortada de `camera_ring_front` rectificada:

| Evaluacion | Valor |
|---|---|
| Diferencia de distancia, mediana | 0,111 m |
| Diferencia de distancia, p99 | 0,726 m |
| Diferencia de curvatura, p99 | 0,00175 1/m |
| Presencia de CIPO (probabilidad >= 0,5) igual a la referencia | 99,90% |

| Velocidad (lote 1, en caliente) | Valor |
|---|---|
| Grafo trazado en el dispositivo (replay) | 4,23 ms |
| Llamada de red sobre un fotograma de KITScenes (subida, dispositivo, lectura, cola en host), mediana | 7,9 ms |
| Misma operación en forma de flujo (un fotograma por llamada, salida previa del backbone retenida en el dispositivo) | 4,5 ms |

Medido con el código del paquete sobre una p150a con host AMD de 32 hilos compartido con una simulación de Autoware. KITScenes no tiene etiquetas para estas tareas, por lo que las cifras miden paridad con la red fp32, no precisión absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en un acelerador Tenstorrent Blackhole p150, no en GPU.
- GPU recomendadas: no aplica para este paquete; la ejecución de referencia fp32 en onnxruntime puede hacerse en CPU o GPU, pero el paquete está atado al hardware p150.
- Cabe en GPU de consumo: no aplica; el despliegue requiere una tarjeta p150.
- Opciones de despliegue: `tt serve changh95/auto_drive-p150` mediante Tenstorrent CLI (`uv tool install tenstorrent`) o `tt-model serve changh95/auto_drive-p150`; requiere Docker y hardware p150.
- Latencia y throughput medidos: 4,23 ms por grafo trazado, 7,9 ms por llamada de red completa y 4,5 ms en forma de flujo; procesamiento de lote 1, una petición a la vez.
- Primer arranque: compilación de kernels de alrededor de un minuto (varios minutos según la model card); arranques posteriores en pocos segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoDrive-p150 (este paquete) | 10,6 M | Dos fotogramas de 1024x512 | Distancia a CIPO, curvatura, presencia | Apache-2.0 | ONNX + runtime Tenstorrent p150 |
| VisionPilot / AutoDrive original | 10,6 M | Dos fotogramas con recorte de 50 grados | Misma tarea | Apache-2.0 | ONNX fp32, ejecutable en onnxruntime |
| Alternativas de percepción monocular para ADAS | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables de la misma categoría, por lo que la comparación cuantitativa de rendimiento entre alternativas queda como no disponible.

## Limitaciones y advertencias

- No debe usarse para conducir ni controlar un vehículo ni como función de seguridad: VisionPilot es software de investigación y este paquete no es un componente certificado.
- Las activaciones en bf16 con acumulación fp32 pueden provocar cambios en valores cercanos a un umbral de decisión; la tabla de paridad cuantifica esa deriva (p99 de 0,726 m en distancia).
- Procesamiento de lote 1 y una petición a la vez; la entrada de red está fija en 1024x512.
- Solo admite una tarjeta p150; el reparto se realiza sobre los núcleos Ethernet del chip.
- No es una API compatible con OpenAI: los formatos de petición y respuesta son propios del modelo.
- No se han publicado datos sobre sesgos, idiomas ni alucinación, al no ser un modelo generativo de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero la model card restringe explícitamente el uso como función de seguridad o control de vehículo.
- El repositorio no incluye una copia de los pesos en Hugging Face más allá del propio paquete; el hash de origen se documenta en `weights/SOURCE.md`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/auto_drive-p150
- Repositorio VisionPilot: https://github.com/autowarefoundation/vision_pilot
- Repositorio AutoDrive: https://github.com/autowarefoundation/auto_drive
- Herramienta tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI: https://github.com/tenstorrent/tt-cli
- Prerrequisitos de tt-cli: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
