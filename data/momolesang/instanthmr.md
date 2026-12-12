# momolesang/InstantHMR

## Resumen

InstantHMR es un modelo de recuperación de malla humana 3D (human mesh recovery, HMR) en tiempo real a partir de una única imagen. Lo desarrolla el autor momolesang bajo el paraguas de Naturalpad-studio, y se distribuye en formato ONNX con pesos PyTorch para reentrenamiento. Su objetivo es reconstruir la pose y la forma del cuerpo humano en el rig MHR (Momentum Human Rig) de Meta, devolviendo 70 keypoints 3D y una malla de 18.439 vértices.

La familia incluye cinco variantes (nano, tiny, small, medium y medium-commercial) con entre 20,0 y 32,2 millones de parámetros, pensadas para ejecutarse en NPUs de teléfono (se reportan latencias de 4,6 a 5,5 ms en un Galaxy S23) y en GPUs de consumo con TensorRT (0,85 a 1,53 ms en una RTX 4070). La versión v1.1 añade un ajuste cinemático sin parámetros aprendidos que refina la pose proyectando los keypoints en la imagen, con una mejora de precisión de varios milímetros de PA-MPJPE.

Es relevante porque demuestra que la captura de movimiento humano por imagen única puede llevarse a dispositivos móviles con latencias de milisegundos, algo útil para realidad aumentada, telepresencia y análisis deportivo. La licencia SAM limita el uso comercial de las variantes entrenadas con SA-1B, aunque se ofrece una variante medium-commercial entrenada solo con datos de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone HGNetV2 (B0, B1, B2, B4 según variante) y cabezas de regresión para parámetros MHR |
| Parametros totales | 20,0 M (nano), 20,3 M (tiny), 24,4 M (small), 32,2 M (medium y medium-commercial) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los grafos ONNX son fp16 internamente; entradas y salidas en float32 o uint8) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | SAM License (other); variantes con SA-1B son no comerciales; medium-commercial usa datos permisivos |
| Formato de pesos | ONNX (grafos de inferencia) y PyTorch (.pth para fine-tuning) |

## Arquitectura y entrenamiento

El modelo es una red convolucional que toma un recorte de persona (crop) normalizado con media y desviación estándar de ImageNet, junto con un vector `cliff_cond` de 3 dimensiones que codifica la posición de la caja en el fotograma completo, y produce cuatro salidas: `mhr_params` (204 dimensiones), `shape_params` (45), `cam_trans` (3, en metros) y `joints_2d` (70 keypoints en [-1, 1] sobre el crop). El backbone es HGNetV2 en cuatro escalas (b0 a b4) según la variante. Un grafo auxiliar, `mhr-body.onnx`, convierte los parámetros en 70 keypoints 3D y una malla de 18.439 vértices con sus caras en metadatos.

El entrenamiento usa mezclas de datos que incluyen SA-1B, AI Challenger, Harmony4D, COCO y MPII para las variantes estándar, mientras que medium-commercial se entrena solo con Harmony4D y COCO (CC BY o sin copyright conocido). Los checkpoints PyTorch corresponden a la mejor época de validación en 3DPW de cada ejecución (épocas 307 a 474). La innovación principal de la v1.1 es el ajuste cinemático: un grafo adicional sin parámetros aprendidos que refina la pose MHR para que los keypoints proyectados coincidan con los keypoints 2D de la red, con variantes `-fit1` (un crop) y `-fit2` (dos crops, uno ajustado y otro con zoom), añadiendo aproximadamente 1 ms en NPU móvil.

## Capacidades

- Recuperación de malla humana 3D completa (pose y forma) a partir de una sola imagen RGB.
- Salida de 70 keypoints 2D y 3D, parámetros de forma (45) y parámetros de pose MHR (204).
- Generación de malla de 18.439 vértices con topología fija MHR.
- Estimación de translación de cámara en metros (`cam_trans`).
- Ajuste cinemático opcional que mejora la alineación 2D-3D sin parámetros aprendidos.
- Ejecución en tiempo real en NPU de teléfono y GPU de consumo.
- Procesamiento por lotes de múltiples personas (el grafo de ajuste acepta N crops por persona).
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Captura de movimiento en dispositivos móviles: integrado en una app Android o iOS vía ONNX Runtime con el proveedor NPU, permite reconstruir la pose de un usuario en 5-6 ms por fotograma, adecuado para avatares en tiempo real en videollamadas o redes sociales.
- Realidad aumentada y filtros: la malla de 18.439 vértices y los keypoints 3D permiten anclar ropa virtual o efectos sobre el cuerpo con latencia inferior a 10 ms en un Galaxy S23.
- Análisis deportivo: a partir de vídeo monocámara, el modelo extrae la cinemática articular (70 keypoints) para evaluar la técnica de un atleta, con la variante medium-fit2 como la más precisa (44,4 mm PA-MPJPE en EMDB-1).
- Telepresencia y avatares: la salida `mhr_params` y `shape_params` se puede retargetear a un rig de avatar en un motor 3D, con la ventaja de que el modelo es ligero (20-32 M de parámetros) y cabe en un móvil.
- Vigilancia y análisis de multitudes: el pipeline acepta múltiples crops por persona y el ajuste `-fit2` procesa dos escalas, lo que ayuda en escenas con personas pequeñas o parcialmente ocluidas.
- Investigación en visión por computador: los checkpoints PyTorch y el código de entrenamiento permiten fine-tuning con datos propios (por ejemplo, dominios médicos o industriales) usando `--init-from` y exportación a ONNX con `tools/export_onnx.py`.
- Prototipado en GPUs de consumo: con TensorRT en una RTX 4070 se alcanzan 0,85-1,53 ms por inferencia, lo que permite procesar vídeo a cientos de fotogramas por segundo en un equipo de escritorio.

## Benchmarks y rendimiento

| Modelo | Parametros | EMDB-1 PA-MPJPE (mm) | 3DPW PA-MPJPE (mm) | Galaxy S23 NPU (ms) | RTX 4070 TensorRT (ms) |
|---|---|---|---|---|---|
| nano | 20,0 M | 61,7 | 46,6 | 4,60 | no disponible |
| tiny | 20,3 M | 58,0 | 44,0 | 4,84 | no disponible |
| small | 24,4 M | 53,3 | 41,7 | 5,38 | no disponible |
| medium | 32,2 M | 48,8 | 40,0 | 5,49 | no disponible |
| medium-commercial | 32,2 M | 72,2 | 50,7 | 5,49 | no disponible |
| nano-fit1 / fit2 | 20,0 M | 57,2 / 55,9 | 44,5 / 44,1 | 5,49 / 8,73 | 0,85 / 1,10 |
| tiny-fit1 / fit2 | 20,3 M | 53,8 / 52,6 | 42,4 / 42,0 | 5,84 / 9,20 | 0,87 / 1,13 |
| small-fit1 / fit2 | 24,4 M | 49,2 / 48,1 | 40,3 / 40,0 | 6,37 / 10,36 | 1,00 / 1,30 |
| medium-fit1 / fit2 | 32,2 M | 45,2 / 44,4 | 39,4 / 39,3 | 6,40 / 10,22 | 1,12 / 1,53 |
| medium-commercial-fit1 / fit2 | 32,2 M | 68,8 / 68,3 | 47,7 / 47,5 | 6,40 / 10,22 | 1,12 / 1,53 |

## Requisitos de hardware

- VRAM estimada: al ser modelos de 20-32 M de parámetros en fp16, el peso de los grafos ONNX ronda decenas de MB; la VRAM necesaria para inferencia por lotes pequeños es inferior a 1 GB.
- GPU recomendadas: RTX 4070 o superior para TensorRT (se reportan 0,85-1,53 ms); A100/H100 no son necesarias pero funcionarían con mayor throughput.
- Cabe en GPU de consumo: sí, cualquier GPU con soporte ONNX Runtime CUDA o TensorRT, incluidas GTX 1660, RTX 3060 y superiores.
- Despliegue: ONNX Runtime con proveedores CPU, CUDA y TensorRT; también en NPUs de teléfono (probado en Galaxy S23). No se mencionan vLLM, llama.cpp ni Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: 4,6-6,4 ms en NPU de Galaxy S23 para la red sola; 5,5-10,4 ms con ajuste; 0,85-1,53 ms en RTX 4070 con TensorRT para las variantes con ajuste.
- Almacenamiento: el repositorio completo ocupa 2,3 GB, incluyendo todos los grafos ONNX y los checkpoints PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | PA-MPJPE 3DPW (mm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InstantHMR medium-fit2 | 32,2 M | imagen única | 39,3 | SAM License (no comercial en variantes SA-1B) | Hugging Face, GitHub |
| InstantHMR medium-commercial-fit2 | 32,2 M | imagen única | 47,5 | SAM License (comercial) | Hugging Face, GitHub |
| Otros modelos HMR (p. ej. CLIFF, CameraHMR) | no disponible | imagen única | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a las variantes internas de la propia familia.

## Limitaciones y advertencias

- La licencia SAM License restringe el uso comercial de las variantes entrenadas con SA-1B (nano, tiny, small, medium); solo medium-commercial está pensada para uso comercial, con peor precisión (72,2 mm frente a 48,8 mm en EMDB-1).
- El modelo requiere un detector de personas externo que genere los crops y el vector `cliff_cond`; el rendimiento depende de la calidad de la detección.
- La precisión en 3DPW (39,3-50,7 mm PA-MPJPE) es inferior a la de modelos HMR más grandes basados en transformers, aunque con latencias mucho menores.
- No procesa lenguaje ni audio; es exclusivamente visual.
- Riesgo de fallo en poses extremas, oclusiones severas, personas recortadas por el borde de la imagen o crops de muy baja resolución.
- El ajuste cinemático `-fit2` duplica el coste (hasta 10,4 ms en NPU) y requiere dos crops por persona.
- No se han publicado datos sobre sesgos demográficos, de género o de tono de piel en la información disponible.
- La licencia "other" con nombre sam-license puede requerir revisión legal antes de un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/momolesang/InstantHMR
- Paper: https://huggingface.co/papers/2611.09195
- Repositorio de código y demo: https://github.com/Naturalpad-studio/InstantHMR
- Código de entrenamiento: https://github.com/Naturalpad-studio/InstantHMR/tree/main/training
- Momentum Human Rig (MHR): https://github.com/facebookresearch/MHR
