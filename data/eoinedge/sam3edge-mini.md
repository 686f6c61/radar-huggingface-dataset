# eoinedge/sam3edge-mini

## Resumen

sam3edge-mini es una versión destilada y cuantizada a int8 del detector con prompts de texto de SAM 3 (facebook/sam3), empaquetada en ONNX para ejecutarse sin PyTorch en placas ARM, CPUs x86, GPUs NVIDIA y NPUs Hexagon de Qualcomm. El modelo recibe una imagen y una frase nominal corta ("red bus", "person wearing a helmet") y devuelve cajas, puntuaciones y, opcionalmente, máscaras de instancia para cada objeto detectado. Lo publica el usuario eoinedge y no entrena nada nuevo: convierte, cuantiza y empaqueta los pesos originales de SAM 3 junto con los encoders destilados de EfficientSAM3.

Su relevancia está en el despliegue: reduce los 860M parámetros de SAM 3 a 524M (445M de ellos en 8 bits) en los bundles de calidad, o a 93M en el bundle rápido, con un consumo de memoria de entre 0,7 GB y 1,9 GB y un peso en disco de 0,4 GB a 0,8 GB. Eso permite segmentación abierta de vocabulario y detección zero-shot en hardware sin GPU, con latencias de 1,4 s a 4,3 s en una Rubik Pi 3 (Qualcomm QCS6490) para la primera frase de una imagen.

La arquitectura subyacente es la de SAM 3: un encoder de imagen, un encoder de texto y un decodificador que produce cajas y máscaras. El proyecto ofrece tres bundles (quality-672, quality-336 y fast-1008) con distintos compromisos entre resolución, precisión y velocidad, y una API mínima en Python sobre ONNX Runtime, numpy y Pillow.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SAM 3 (encoder de imagen + encoder de texto + decodificador de detección/segmentación), exportado a ONNX |
| Parámetros totales | 524.435.764 (bundles de calidad); 93M en el bundle rápido |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantización | int8 (8-bit) para los bundles de calidad; encoder de imagen fp32 adicional en quality-672; encoder de imagen de punto fijo para NPU Hexagon en fast-1008 |
| Idiomas soportados | en (inglés) |
| Licencia | sam-license (licencia de SAM, uso comercial sujeto a sus términos) |
| Formato de pesos | ONNX (safetensors en el repo como artefacto auxiliar); runtime sin PyTorch |
| Resolución de entrada | 672 px (quality-672), 336 px (quality-336), 1008 px con 36x36 tokens (fast-1008) |
| Tamaño del repo | 4,9 GB |
| Memoria necesaria | 1,9 GB (quality-672), 1,0 GB (quality-336), 0,76 GB (fast-1008) |
| Ficheros del bundle | 0,77 GB (quality), 0,39 GB (fast) |
| Proveedores de ejecución | CPU (onnxruntime), CUDA (onnxruntime-gpu), NPU Hexagon (onnxruntime-qnn) |
| Modelo base | facebook/sam3 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SAM 3, que combina un encoder de imagen con un encoder de texto que procesa la frase nominal de consulta y un decodificador que genera cajas, puntuaciones y máscaras por instancia. En los bundles de calidad se usa el encoder de imagen propio de SAM 3 con pesos en 8 bits; en el bundle rápido se sustituye por un EfficientViT-B1 destilado de EfficientSAM3, que produce 36x36 tokens a 1008 px de entrada. El encoder de texto va incluido en el bundle, de modo que cualquier frase nominal funciona sin lista cerrada de conceptos (a diferencia de sam3edge-micro, que limita a 104 conceptos fijos).

No hay entrenamiento propio por parte del autor: los pesos son los de SAM 3 y los encoders destilados de EfficientSAM3, únicamente convertidos, cuantizados y empaquetados con un runtime ligero. La model card no detalla el dataset de entrenamiento original de SAM 3, el número de tokens ni si hubo RLHF o DPO, por lo que esos datos no están disponibles en la información proporcionada. La innovación técnica del proyecto es de ingeniería de despliegue: cuantización int8 del encoder y del decodificador, exportación ONNX con variantes fp32 y de punto fijo para distintos backends, y una comprobación de memoria libre que impide cargar un bundle si la placa no tiene RAM suficiente (con opción `--force`).

## Capacidades

- Detección de objetos open-vocabulary con prompts de texto libre en inglés (frases nominales cortas).
- Segmentación de instancias: devuelve máscaras booleanas del tamaño de la imagen cuando se solicita `masks=True`.
- Detección zero-shot sin entrenamiento específico por clase.
- Reutilización del pase de imagen: `encode_image` se calcula una vez y se reutiliza para múltiples frases sobre la misma imagen.
- Ejecución sin PyTorch: solo ONNX Runtime, numpy y Pillow.
- Soporte de backend CPU, GPU NVIDIA (CUDA) y NPU Hexagon de Qualcomm.
- API de línea de comandos (`detect`, `bench`, `info`) y API de Python (`Mini`).
- No soporta tool calling, agentes ni razonamiento multi-step: es un modelo puramente perceptivo de visión.
- Capacidad multilingüe limitada al inglés en los prompts.

## Casos de uso

- Vigilancia y analítica de vídeo en placas ARM: procesar fotogramas de una cámara IP en una Rubik Pi 3 con el bundle quality-336, reutilizando el encoder de imagen por fotograma y consultando varias frases ("person", "car", "backpack") con 1,0 GB de memoria.
- Control de calidad industrial en línea: detectar y segmentar defectos o piezas concretas con prompts como "scratch" o "bolt" en una CPU x86, sin dependencia de PyTorch en el entorno de planta.
- Automatización de inventario en comercio: contar y segmentar productos ("paper bag", "bottle") sobre imágenes de estantería, usando las máscaras para medir áreas ocupadas.
- Asistencia a la conducción de bajo coste: detección de peatones, vehículos y bicicletas en tiempo casi real en hardware embebido, con el bundle fast-1008 y NPU Hexagon para objetos grandes y claros.
- Anotación semiautomática de datasets: generar cajas y máscaras preliminares para revisión humana, acelerando el etiquetado de imágenes con prompts específicos por clase.
- Robótica de manipulación: localizar y segmentar objetos sobre una mesa ("cup", "red block") para alimentar un pipeline de agarre, con el pase de imagen compartido entre varias consultas.
- Procesado de documentos y escenas: detección de elementos concretos ("sign", "helmet") en imágenes de campo para aplicaciones de seguridad laboral.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre una muestra sembrada de 60 imágenes de COCO val2017, tarea de detección con prompt de texto:

| Bundle | Resolución | F1 a IoU 0,5 | Verificado |
|---|---|---|---|
| quality-672 | 672 px | 0,698 | No |
| quality-336 | 336 px | 0,408 | No |
| fast-1008 | 1008 px | 0,385 | No |

El autor indica que un SAM 3 completo en 8 bits obtiene 0,73 de F1 en la misma muestra, frente a 0,70 del bundle quality-672. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de visión.

Latencias declaradas por el autor para la primera frase sobre una imagen:

| Plataforma | Rango de latencia |
|---|---|
| Rubik Pi 3 (QCS6490) | 1,4 s a 4,3 s |
| CPU de portátil | 0,7 s a 6,6 s |

## Requisitos de hardware

- VRAM/RAM estimada: 1,9 GB (quality-672), 1,0 GB (quality-336), 0,76 GB (fast-1008). El runtime rechaza la carga si la memoria libre es inferior a la requerida, salvo con `--force`.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA y cuDNN mediante `onnxruntime-gpu`; el bundle quality-672 incluye un encoder de imagen fp32 (1,8 GB) porque las GPU no ejecutan la forma int8.
- Cabe en GPU de consumo: sí, con el encoder fp32 de quality-672 o con los bundles de 336 px y fast-1008; no se especifican modelos concretos de GPU de consumo en la información disponible.
- Placas embebidas: Rubik Pi 3 (Qualcomm QCS6490) y otras placas ARM; NPU Hexagon con `onnxruntime-qnn` y el bundle fast-1008 (encoder de punto fijo `image-npu.onnx`).
- Opciones de despliegue: ONNX Runtime en CPU, CUDA o QNN; API Python `Mini` y CLI `python -m sam3edge_mini`; no requiere vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: ver tabla de benchmarks; el pase de imagen es el coste dominante y se amortiza entre varias frases sobre la misma imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | F1 (COCO, muestra) | Licencia | Despliegue sin GPU |
|---|---|---|---|---|---|
| sam3edge-mini (quality-672) | 524M (445M en int8) | 672 px | 0,698 | sam-license | Sí |
| facebook/sam3 (8 bits, referencia del autor) | 860M | no disponible | 0,73 | sam-license | No indicado |
| sam3edge-micro | no disponible | no disponible | no disponible | sam-license | Sí (placas de 4 GB) |
| sam3edge-nano | no disponible | no disponible | no disponible | no disponible | Planeado, no publicado |

La comparativa con otros modelos de segmentación open-vocabulary (por ejemplo, variantes de SAM 2 o Grounding DINO) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo acepta prompts en inglés; no hay soporte multilingüe declarado.
- El bundle fast-1008 pierde precisión en objetos pequeños o ambiguos: la model card documenta que falla en un camión y duda con bolsas que los bundles de calidad sí detectan.
- El bundle quality-336 reduce notablemente la precisión (F1 0,408 frente a 0,698 a 672 px) y no resuelve figuras pequeñas que sí aparecen a 672 px.
- Los benchmarks son una muestra de 60 imágenes de COCO, declarados por el autor y no verificados; no deben tomarse como evaluación exhaustiva.
- Riesgo de falsos positivos y negativos en escenas con oclusiones, objetos pequeños o prompts ambiguos; se recomienda validación propia antes de producción.
- La licencia sam-license impone condiciones al uso comercial; es necesario revisar sus términos antes de desplegar en producto.
- El runtime bloquea la carga si falta memoria libre, lo que puede impedir el arranque en placas con poca RAM; `--force` puede provocar bloqueos por falta de swap.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El proyecto no entrena pesos propios; la calidad final depende de SAM 3 y de los encoders destilados de EfficientSAM3, con las limitaciones de estos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eoinedge/sam3edge-mini
- Demo en el navegador: https://huggingface.co/spaces/eoinedge/sam3edge-mini-demo
- Modelo hermano sam3edge-micro: https://huggingface.co/eoinedge/sam3edge-micro
- Modelo base facebook/sam3: https://huggingface.co/facebook/sam3
- EfficientSAM3 (encoders destilados): https://github.com/SimonZeng7108/efficientsam3
- Script de validación: https://huggingface.co/eoinedge/sam3edge-mini/blob/main/validate/README.md
- Paper de referencia (arXiv:2511.16719): https://arxiv.org/abs/2511.16719
