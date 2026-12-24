# mlboydaisuke/midas-small-litert

## Resumen
`midas-small-litert` es una conversion a LiteRT (`.tflite`) de MiDaS v2.1 small, el modelo de estimacion de profundidad monocular con backbone EfficientNet-Lite3 de Intel ISL, preparada por `mlboydaisuke` para inferencia totalmente en dispositivo. A partir de una unica imagen RGB de 256x256 predice un mapa de profundidad inversa relativa por pixel (cercano = claro, lejano = oscuro), con salida de 256x256 en float32.

El paquete incluye un unico artefacto de aproximadamente 33 MB en fp16, con E/S en formato NHWC (canal al final) para evitar transposiciones en la aplicacion Android. Segun la model card, el grafo se compila al 100 % en el delegado GPU de LiteRT (234 de 234 nodos en un Pixel 8a), sin caidas a CPU, lo que lo hace adecuado para demos y aplicaciones de profundidad en movil con latencia baja.

Su relevancia actual es practica: es el modelo empleado por la muestra `compiled_model_api/depth_estimation` de LiteRT para Android, y la conversion evita operadores Flex, Custom o `GATHER_ND`, ademas de reshapes de mas de 4 dimensiones. La ficha no dispone de informacion sobre el numero de parametros ni sobre datasets o entrenamiento propio de esta version convertida.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CNN encoder-decoder (MiDaS v2.1 small, backbone EfficientNet-Lite3); no usa DPT/ViT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x256x256x3) |
| Tipos de cuantizacion | fp16 (via AI Edge Quantizer, `FLOAT_CASTING`); no se usa int8 de rango dinamico |
| Idiomas soportados | no disponibles (tarea de vision, sin texto) |
| Licencia | MIT (pesos MiDaS); backbone EfficientNet-Lite3 bajo Apache-2.0 |
| Formato de pesos | LiteRT / TensorFlow Lite (`.tflite`, archivo `midas_small_256_fp16.tflite`, ~33 MB) |

## Arquitectura y entrenamiento
El modelo es una red convolucional de estimacion de profundidad monocular: encoder EfficientNet-Lite3 seguido de un decodificador convolucional que produce un mapa de profundidad inversa relativa a resolucion 256x256. El grafo convertido consta de 73 `CONV_2D`, 27 `ADD`, 24 `DEPTHWISE_CONV_2D`, 7 `RELU`, 5 `RESIZE_BILINEAR` y 1 `RESHAPE`, todos ellos operadores "GPU-clean" compatibles con el delegado GPU de LiteRT; `RESIZE_BILINEAR` con `align_corners=True` esta soportado tal cual, sin modificaciones.

La conversion parte de los pesos originales `torch.hub.load("intel-isl/MiDaS", "MiDaS_small")` y aplica `to_channel_last_io` para aceptar NHWC intercalado directamente, ademas de casting a fp16. La fidelidad declarada es alta: la version fp32 convertida frente al PyTorch original sobre una imagen real alcanza correlacion 1.0000 con un error maximo absoluto de ~1.6e-3, y fp16 frente a fp32 da correlacion 0.9999998 (aproximadamente el 0.27 % del rango de profundidad). El preprocesado es redimensionado a 256x256, normalizacion con estadisticas de ImageNet (`mean = [0.485, 0.456, 0.406]`, `std = [0.229, 0.224, 0.225]` sobre pixeles en `[0,1]`) y escritura como float32 NHWC RGB; el postprocesado habitual es normalizacion min-max y mapeo mediante una LUT de color (la muestra usa `inferno`).

No se especifican en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens o imagenes, ni si hubo ajuste con RLHF/DPO (no aplicable), aunque el trabajo original de MiDaS se cita como Ranftl et al., "Towards Robust Monocular Depth Estimation: Mixing Datasets for Zero-shot Cross-dataset Transfer".

## Capacidades
- Estimacion de profundidad monocular a partir de una unica imagen RGB de 256x256.
- Salida de mapa de profundidad inversa relativa por pixel en float32 (256x256), interpretable como cercania/lejania.
- Inferencia en dispositivo (on-device) con ejecucion completa en GPU via delegado GPU de LiteRT.
- Integracion directa en aplicaciones Android mediante la muestra oficial de LiteRT (`compiled_model_api/depth_estimation`).
- Entrada NHWC nativa, sin necesidad de transponer en la aplicacion.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, audio ni vision semantica mas alla de profundidad; no incluye modo "thinking".

## Casos de uso
- Efecto retrato y desenfoque de fondo en una app de camara Android: se genera un mapa de profundidad en GPU para segmentar primer plano y fondo y aplicar un desenfoque selectivo con latencia baja gracias a los ~33 MB del modelo y la residencia completa en GPU.
- Realidad aumentada ligera en movil: colocar objetos virtuales coherentes con la escena a partir de la profundidad relativa por pixel, usando la salida 256x256 como guia de oclusion.
- Escaneo de escenas y navegacion asistida: estimar distancias relativas de obstaculos cercanos en una app de asistencia visual, aprovechando la inferencia local sin conexion.
- Medicion aproximada de distancias o alturas en fotos: transformar el mapa de profundidad en mapas de calor (`inferno`) para inspeccion visual de escenas y documentar reconstrucciones sencillas.
- Prototipado de pipelines de vision 3D en dispositivo: servir como bloque de profundidad en aplicaciones de fotografia computacional (por ejemplo, refoco o reencuadre) ejecutables sin servidor.
- Aplicaciones de accesibilidad y analisis de entornos: generar mapas de profundidad en tiempo real en dispositivos Pixel-equipados para describir la disposicion de una habitacion en audio o texto.
- Uso como referencia de conversion LiteRT: base para equipos que necesitan convertir modelos de vision a fp16/NHWC GPU-clean y reproducir la conversion con el script `convert_midas_litert.py`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta medidas de fidelidad de la conversion y de compilacion en GPU:

| Medida | Resultado |
|---|---|
| Fidelidad fp32 convertido vs. PyTorch original (imagen real) | correlacion 1.0000; max absoluto ~1.6e-3 |
| Fidelidad fp16 vs. fp32 | correlacion 0.9999998 (~0.27 % del rango de profundidad) |
| Compilacion en GPU (Pixel 8a, LiteRT GPU delegate LITERT_CL) | 234 / 234 nodos en GPU, sin fallback a CPU |

No hay valores publicados de MMLU, HumanEval, GSM8K ni de errores de prediccion de profundidad (por ejemplo, AbsRel o delta) en la informacion disponible.

## Requisitos de hardware
- VRAM: no disponible como dato medido; el artefacto ocupa ~33 MB en fp16, por lo que la memoria de pesos es pequena y el pico de memoria depende de los buffers intermedios del grafo.
- GPU recomendadas: la model card solo verifica ejecucion en Pixel 8a (delegado GPU LiteRT). No se indican recomendaciones para A100, H100 o RTX 4090; el modelo esta orientado a moviles Android con soporte de delegado GPU.
- Compatibilidad con consumer GPU: no se ha verificado en GPU de escritorio; no hay datos disponibles sobre RTX 4090 u otras.
- Opciones de despliegue: LiteRT / `.tflite` (motor principal, con delegado GPU en Android). No hay informacion sobre vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo CNN de vision).
- Latencia y throughput: no se publican valores numericos; solo se confirma que no hay caida a CPU en Pixel 8a, lo que implica ejecucion integra en GPU.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de resultados de rendimiento de alternativas de profundidad monocular (por ejemplo, DPT, Depth Anything u otros MiDaS). Se recoge unicamente la comparacion estructural disponible:

| Modelo | Tipo de arquitectura | Entrada | Formato | Licencia | Datos disponibles |
|---|---|---|---|---|---|
| MiDaS small (LiteRT, esta ficha) | CNN (EfficientNet-Lite3) | 256x256 RGB | .tflite fp16 NHWC | MIT (backbone Apache-2.0) | fidelidad de conversion y compilacion GPU |
| MiDaS small (PyTorch original) | CNN (EfficientNet-Lite3) | variable a 256x256 | PyTorch | MIT | disponible como origen |
| Variantes MiDaS DPT/ViT | Transformer/DPT | no disponible | no disponible | no disponible | no disponible |

No hay numeros comparativos de calidad de profundidad en la informacion disponible.

## Limitaciones y advertencias
- La salida es profundidad inversa relativa, no metricas absolutas: no se puede interpretar directamente en metros sin calibracion adicional.
- Entrada fija de 256x256: el redimensionado reduce detalles finos y puede degradar bordes y objetos pequenos.
- No se publican sesgos, cobertura de dominios ni evaluaciones sobre imagenes fuera de distribucion en esta ficha; el trabajo original de MiDaS si aborda la transferencia zero-shot entre datasets, pero no hay metricas en la informacion disponible.
- Riesgo de artefactos y errores en superficies reflectantes, transparencias, texturas repetitivas o escenas con poca luz, comun en modelos de profundidad monocular; no hay validacion especifica documentada aqui.
- No es un modelo de lenguaje: no tiene ventana de contexto textual, capacidades multilingues ni tool calling.
- Requisitos de plataforma: la conversión esta orientada a LiteRT con delegado GPU; en entornos sin ese delegado puede haber ejecucion en CPU con rendimiento y compatibilidad no verificados.
- Licencias: pesos MiDaS bajo MIT y backbone bajo Apache-2.0; para uso comercial conviene revisar las condiciones de ambos proyectos originales.
- El repositorio figura con 0.0 GB de tamano reportado y 114 descargas, sin validacion externa adicional en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/mlboydaisuke/midas-small-litert
- MiDaS (repositorio original): https://github.com/isl-org/MiDaS
- Paper MiDaS (Ranftl et al., "Towards Robust Monocular Depth Estimation: Mixing Datasets for Zero-shot Cross-dataset Transfer"): no disponible en la informacion proporcionada
- Muestra LiteRT para Android (`compiled_model_api/depth_estimation`): no disponible como URL en la informacion proporcionada
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
