# Emad500/omnifall-videomae-v2

## Resumen

OmniFall-Care es un sistema de clasificación de vídeo de 16 clases orientado a la detección de caídas y a la monitorización clínica de personas, desarrollado por el usuario Emad500 (Mohamed Emad) a partir del modelo base MCG-NJU/videomae-base. El modelo se ha afinado sobre el subconjunto sintético OF-Syn del conjunto de datos OmniFall (arXiv:2505.19889), que separa estados de acción como el impacto de caída (`fall`), la inmovilización posterior (`fallen`), el descenso intencional (`lie_down`) y el reposo voluntario (`lying`).

Con 86,24 millones de parámetros y una entrada de 16 fotogramas de 224×224 píxeles, el modelo se distribuye en formato safetensors y también en ONNX FP32 e INT8. El autor lo acompaña de una máquina de estados finita (FSM) para detectar episodios de "long-lie" (permanencia prolongada en el suelo), anonimización facial mediante Haar-cascade y alertas automáticas a cuidadores por Telegram. Es relevante porque convierte un benchmark académico de detección de caídas en un prototipo de despliegue clínico con inferencia por ventana deslizante y exportación cuantizada para dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VideoMAE-base (VideoMAEForVideoClassification, transformer de vídeo con enmascarado tipo MAE) |
| Parametros totales | 86.239.504 (86,24 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de 16 fotogramas a 224×224 píxeles; ventana de 16 frames a 7,5 fps ≈ 2,13 s) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX) e INT8 dinámica (ONNX) |
| Idiomas soportados | No disponible (modelo de clasificación de vídeo, sin salida textual) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX FP32, ONNX INT8 |
| Capas / cabezas / dimensión oculta | 12 capas, 12 cabezas, hidden 768 |
| Resolución de entrada | 16×224×224 |
| Número de clases | 16 clases de acción-estado |
| Tamaño del repositorio | 0,3 GB |
| Descargas / likes | 42 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo parte de MCG-NJU/videomae-base, un transformer de visión para vídeo con 12 capas, 12 cabezas de atención y dimensión oculta de 768, entrenado con la estrategia de autoenmascarado de VideoMAE (masked autoencoder para vídeo). Sobre esa base se ha afinado con `VideoMAEForVideoClassification` para clasificar clips de 16 fotogramas de 224×224 en 16 clases de acción-estado.

El entrenamiento se realizó bajo un protocolo de subconjunto emparejado del split OF-Syn: 5.000 clips de entrenamiento (32,6 % del train de OF-Syn), 600 de validación y 1.000 de test (51,9 % del test de OF-Syn). Se entrenaron 5 épocas con batch efectivo de 16 (`per_device_train_batch_size=8`, `gradient_accumulation_steps=2`), `lr=5e-5`, `weight_decay=0.01`, `warmup_steps=100`, `fp16=True`, optimizador `adamw_torch_fused` y semilla 42, seleccionando el mejor checkpoint por `balanced_accuracy`. Como línea base se entrenó un R3D-18 (`KINETICS400_V1`, 33,17 M de parámetros, entrada 16×112×112) con 5 épocas, batch efectivo 16, `lr=3e-4` y semilla 42 en una NVIDIA L4 (72,4 minutos). No se menciona uso de RLHF ni DPO, al tratarse de una tarea supervisada de clasificación.

## Capacidades

- Clasificación de vídeo en 16 clases de acción-estado, distinguiendo impacto de caída (`fall`), inmovilización posterior (`fallen`), descenso intencional (`lie_down`) y reposo voluntario (`lying`).
- Inferencia por ventana deslizante: clips de 16 fotogramas a 7,5 fps (≈2,13 s) con stride por defecto de 1,00 s.
- Máquina de estados finita (FSM) para long-lie con tres estados: `SAFE` (`NORMAL`), `WARNING` (`FALL_IMPACT`) y `CRITICAL` (`CRITICAL_LONG_LIE`), con umbral por defecto τ_LL = 1,5 s.
- Anonimización facial integrada mediante Haar-cascade, con fallback automático a fotograma completo antes de enviar instantáneas.
- Alertas automáticas a cuidadores por Telegram con instantánea anonimizada, marca de tiempo y puntuación de riesgo.
- Exportación a ONNX FP32 e INT8 dinámica para despliegue en CPU y dispositivos de borde.
- No dispone de generación de texto, tool calling, razonamiento multilingüe ni capacidades de audio.

## Casos de uso

- Monitorización de residencias geriátricas: el sistema procesa vídeo en ventanas de 2,13 s y aplica la FSM para detectar inmovilización prolongada en el suelo, disparando alertas por Telegram al cuidador con la instantánea anonimizada y la puntuación de riesgo.
- Prototipos clínicos de teleasistencia: la distinción entre `lie_down`, `lying` y `fallen` permite reducir falsos positivos frente a sistemas que solo detectan "persona en el suelo", diferenciando reposo voluntario de caída con inmovilización.
- Despliegue en dispositivos de borde: la versión ONNX INT8 (87,6 MB, un 73,4 % menos que FP32) permite ejecutar la inferencia en CPU sin GPU dedicada, con un 98,0 % de acuerdo de predicción respecto a PyTorch FP32.
- Investigación en detección de caídas: el modelo sirve como línea base reproducible sobre el split OF-Syn con protocolo documentado (5.000/600/1.000 clips) para comparar arquitecturas como R3D-18.
- Integración en paneles Streamlit: el autor publica un dashboard clínico en Streamlit Cloud que consume el modelo y muestra el estado de la FSM, la puntuación de riesgo y las alertas emitidas.
- Evaluación zero-shot en dominios no vistos: el modelo se ha probado sobre URFD (vídeo RGB+depth) obteniendo estado `WARNING` con 88,1 % de riesgo máximo, lo que permite validar la transferencia a cámaras reales.
- Auditoría de privacidad: el pipeline de anonimización facial con fallback a fotograma completo puede reutilizarse en cualquier sistema de vigilancia que deba cumplir requisitos de protección de datos antes de almacenar o transmitir imágenes.

## Benchmarks y rendimiento

Evaluación en 16 clases sobre OF-Syn (1.000 clips de test):

| Modelo | Train / Test | 16-Cl. Acc | Bal. Acc | Macro-F1 | `fall` F1 | `fallen` F1 | `fall ∪ fallen` F1 |
|---|---|---|---|---|---|---|---|
| R3D-18 Baseline (`KINETICS400_V1`) | 5.000 / 1.000 | 67,2 % | 44,9 % | 44,3 % | 65,3 % | 41,4 % | 73,9 % |
| VideoMAE-base (Run 2) | 5.000 / 1.000 | 68,7 % | 46,4 % | 44,7 % | 68,3 % | 47,4 % | 75,9 % |
| OmniFall Ref. VideoMAE (arXiv:2505.19889) | 15.344 / 1.928 | 81,4 % | 59,0 % | 60,5 % | 81,6 % | 66,4 % | 81,1 % |

Matriz de confusión clínica de 4 clases (Run 2, porcentajes normalizados por fila):

| Verdadero \ Predicho | `fall` | `lie_down` | `fallen` | `lying` |
|---|---|---|---|---|
| `fall` | 92,4 % | 0,0 % | 0,8 % | 0,0 % |
| `lie_down` | 34,8 % | 57,6 % | 3,0 % | 0,0 % |
| `fallen` | 40,2 % | 1,2 % | 43,9 % | 6,1 % |
| `lying` | 3,8 % | 7,5 % | 18,0 % | 61,7 % |

Optimización ONNX INT8 (300 clips de test de OF-Syn, CPU de Colab):

| Formato | Tamaño (MB) | Latencia CPU (ms) | Ratio de clip | 16-Cl. Acc | Fall F1 | Union F1 | Acuerdo con PyTorch |
|---|---|---|---|---|---|---|---|
| PyTorch FP32 | 329,1 | 8785,9 ± 3498,6 | 0,24× | 67,0 % | 68,0 % | 77,0 % | 100,0 % |
| ONNX FP32 | 333,8 | 8283,9 ± 1347,5 | 0,26× | 67,0 % | 68,0 % | 77,0 % | 100,0 % |
| ONNX INT8 | 87,6 (-73,4 %) | 7534,8 ± 1595,9 (-14,2 %) | 0,28× | 66,7 % | 67,9 % | 76,3 % | 98,0 % |

Demostraciones del prototipo en Streamlit Cloud (CPU):

- Reposo voluntario (`ofsyn_test_voluntary_lying.mp4`): estado `SAFE`, 0/4 ventanas de caída, riesgo máximo 6,9 %, 1268 ms/ventana, sin alerta.
- Caída sintética (`ofsyn_test_fall_longlie.mp4`): estado `WARNING`, 1/4 ventanas de caída, riesgo máximo 77,7 %, 1529 ms/ventana, alerta de Telegram con imagen difuminada.
- URFD zero-shot (`fall-29-cam0.mp4`, compuesto RGB+depth): estado `WARNING`, 1/2 ventanas de caída, riesgo máximo 88,1 %, 1336 ms/ventana, alerta de Telegram con imagen difuminada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 86,24 M de parámetros; en FP32 ocupa unos 329 MB de pesos (según el tamaño del export), por lo que la inferencia en GPU requiere menos de 1 GB de VRAM adicional para activaciones de clips de 16×224×224.
- GPU recomendadas: el autor reporta inferencia en tiempo real en una NVIDIA L4 con 55,78 ± 1,89 ms por ventana. Cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo RTX 3060, RTX 4060 o RTX 4090) debería poder ejecutar el modelo con holgura, aunque no se han publicado mediciones específicas en esas tarjetas.
- Cabe en GPU consumer: sí, dado el tamaño reducido de los pesos (329 MB en FP32, 87,6 MB en ONNX INT8).
- Opciones de despliegue: PyTorch (transformers con `VideoMAEForVideoClassification`), ONNX Runtime (FP32 e INT8), Streamlit para el dashboard de demostración. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificación de vídeo.
- Latencia y throughput: en NVIDIA L4, 55,78 ± 1,89 ms por ventana (tiempo real para ventanas de 2,13 s). En CPU de Colab, 8785,9 ms (PyTorch FP32), 8283,9 ms (ONNX FP32) y 7534,8 ms (ONNX INT8) por clip; en Streamlit Cloud, 1268–1529 ms por ventana. El autor advierte que la mejora de latencia de INT8 (-14,2 %) está dentro de la desviación típica entre ejecuciones y no es estadísticamente concluyente.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | 16-Cl. Acc | Bal. Acc | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| OmniFall-Care VideoMAE-base (Run 2) | 86,24 M | 16×224×224 | 68,7 % | 46,4 % | 44,7 % | MIT | Hugging Face, ONNX, Streamlit |
| R3D-18 Baseline (`KINETICS400_V1`) | 33,17 M | 16×112×112 | 67,2 % | 44,9 % | 44,3 % | No disponible | Entrenado por el autor con torchvision |
| OmniFall Ref. VideoMAE (arXiv:2505.19889) | No disponible | No disponible | 81,4 % | 59,0 % | 60,5 % | No disponible | Referencia publicada en paper |

La comparación con la referencia del paper OmniFall sugiere margen de mejora con más datos (15.344 clips de entrenamiento frente a 5.000), aunque los conjuntos de test y la configuración de entrenamiento difieren.

## Limitaciones y advertencias

- El modelo se ha entrenado con solo el 32,6 % de los clips de entrenamiento de OF-Syn, lo que explica la brecha de rendimiento frente a la referencia publicada (68,7 % frente a 81,4 % de accuracy en 16 clases).
- La matriz de confusión muestra confusión notable entre `fallen` y `fall` (40,2 % de los `fallen` se predicen como `fall`) y entre `lie_down` y `fall` (34,8 %), lo que puede generar falsos positivos en escenarios de descenso intencional.
- El rendimiento en CPU es insuficiente para tiempo real: 1268–1529 ms por ventana en Streamlit Cloud y más de 7,5 s por clip en CPU de Colab, frente a 55,78 ms en NVIDIA L4.
- La mejora de latencia de la cuantización INT8 no es estadísticamente concluyente según el propio autor.
- El modelo se ha entrenado sobre datos sintéticos (OF-Syn); la validación zero-shot en URFD es limitada (un único vídeo de prueba) y no garantiza generalización a cámaras reales.
- No se han publicado datos sobre sesgos demográficos, de género, edad o etnia, ni sobre el rendimiento en condiciones de poca luz, oclusión o ángulos de cámara no representados en el conjunto de entrenamiento.
- La licencia MIT permite uso comercial, pero el sistema incluye anonimización facial que debe revisarse para cumplir normativas de protección de datos en entornos clínicos reales.
- El sistema de alertas por Telegram requiere configuración externa y no se documentan mecanismos de reintento ni de garantía de entrega.
- El sufijo `v2` del repositorio se refiere a la segunda ejecución de afinado (Run 2), no a la arquitectura VideoMAE-v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emad500/omnifall-videomae-v2
- Dashboard clínico en Streamlit Cloud: https://omnifall-clinical-monitor-35tk6nbztoy3qlufirwo96.streamlit.app
- Código fuente en GitHub: https://github.com/Mohamed-Emad88/omnifall-clinical-monitor
- Paper OmniFall (arXiv:2505.19889): https://arxiv.org/abs/2505.19889
- Modelo base MCG-NJU/videomae-base: https://huggingface.co/MCG-NJU/videomae-base
- Conjunto de datos OmniFall: https://huggingface.co/datasets/simplexsigil2/omnifall
