# dronefreak/OpenSTL-KittiCaltech

## Resumen

OpenSTL-KittiCaltech es un repositorio de checkpoints preentrenados para predicción espacio-temporal de vídeo, publicado como espejo no oficial por el usuario dronefreak en Hugging Face. Los pesos originales provienen del proyecto OpenSTL (CAIRI AI Lab, Westlake University), presentado en NeurIPS 2023 Datasets and Benchmarks, y se corresponden con el benchmark KITTI → Caltech Pedestrian en configuración 10 → 1 frame: predecir el siguiente fotograma a partir de 10 fotogramas observados de 128×160 píxeles en RGB.

El repositorio agrupa 23 checkpoints que cubren distintas arquitecturas de la familia de modelos espacio-temporales (ConvLSTM, PredNet, PredRNN, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN, entre otras), cada uno con su log de entrenamiento y una copia en safetensors bit-idéntica al state dict original en PyTorch. No es un modelo de lenguaje: es una colección de pesos para investigación en forecasting de vídeo, útil para reproducir resultados del benchmark y para experimentar con arquitecturas recurrentes convolucionales aplicadas a conducción autónoma.

La relevancia actual es acotada pero concreta: permite disponer de forma estable de pesos que en origen solo se distribuían como assets de GitHub Releases, con un loader (`openstl_hub.py`) que reconstruye cada arquitectura a partir de su log de entrenamiento. Conviene tener presente que el entrenamiento usa KITTI raw (licencia CC BY-NC-SA 3.0, no comercial) y la evaluación Caltech Pedestrian, por lo que el uso comercial de estos pesos requiere revisar las condiciones de los datos originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Múltiples arquitecturas espacio-temporales (ConvLSTM, PredNet, PredRNN family, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN, entre otras) |
| Parámetros totales | Variable por checkpoint: desde 3.1M (PhyDNet) hasta 54.9M (E3D-LSTM) en la tabla publicada |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada (128×160 RGB), 1 fotograma de salida |
| Tipos de cuantización | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica, tarea de visión) |
| Licencia | Apache-2.0 (repositorio); datos de entrenamiento KITTI con CC BY-NC-SA 3.0 |
| Formato de pesos | `.pth` (PyTorch state dict) y `model.safetensors` bit-idéntico |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura única, sino que reúne checkpoints de 23 variantes del zoo de OpenSTL. Todas comparten el mismo planteamiento: modelos de aprendizaje predictivo espacio-temporal que, dado un clip de 10 fotogramas consecutivos de 128×160 píxeles RGB, generan el siguiente fotograma. Las familias incluidas abarcan desde recurrentes convolucionales clásicas (ConvLSTM, PredRNN, PredRNN++, PredRNNv2, E3D-LSTM) hasta enfoques con memoria (MIM), separación de dinámica física (PhyDNet), transformers eficientes (MAU, SwinLSTM, ViT) y modelos de flujo óptico deformable (DMVFN). Cada checkpoint se entrenó 100 épocas con optimizador Adam y scheduler Onecycle, en una sola GPU para la mayoría de métodos y en 4 GPUs para los más costosos (marcados con asterisco, como E3D-LSTM).

El entrenamiento se realiza sobre KITTI raw (Geiger et al., IJRR 2013, licencia CC BY-NC-SA 3.0) y la evaluación sobre Caltech Pedestrian (Dollár et al., CVPR 2009), siguiendo el protocolo de PredNet (Lotter et al., 2016) en configuración 10 → 1. No se documentan fases de RLHF ni DPO (no aplica a esta tarea). La innovación principal del repositorio es de empaquetado y reproducibilidad: safetensors bit-idénticos, logs agrupados por checkpoint, corrección de 28 enlaces erróneos en la documentación upstream y un loader que reconstruye cada arquitectura a partir de su log.

## Capacidades

- Predicción del siguiente fotograma en vídeo de conducción a partir de 10 fotogramas observados.
- Forecasting espacio-temporal con resolución fija de 128×160 RGB.
- Reproducción de resultados del benchmark KITTI → Caltech Pedestrian para 23 arquitecturas distintas.
- Comparación controlada entre familias de modelos (recurrentes convolucionales, memoria, física, transformers, flujo óptico).
- Carga directa en PyTorch mediante `openstl_hub.py`, que reconstruye la arquitectura desde el log de entrenamiento.
- Inspección de logs de entrenamiento originales para auditar curvas de pérdida y configuraciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de visión puro.

## Casos de uso

- Reproducción de benchmarks académicos: cargar cada checkpoint con `openstl_hub.py` y evaluar MSE, MAE, SSIM, PSNR y LPIPS sobre Caltech Pedestrian para replicar la tabla del paper de OpenSTL sin depender de los assets de GitHub Releases.
- Investigación en predicción de vídeo: usar los checkpoints como línea base frente a nuevas arquitecturas espacio-temporales, comparando parámetros, FLOPs y FPS bajo el mismo protocolo 10 → 1.
- Estudio de arquitecturas recurrentes convolucionales: analizar el comportamiento de ConvLSTM, PredRNN y E3D-LSTM en un dominio concreto (conducción) con pesos ya entrenados, evitando el coste de reentrenar 100 épocas.
- Prototipado de sistemas ADAS en investigación: simular la predicción del siguiente fotograma en secuencias de conducción para estudiar anticipación de movimiento, siempre en contexto no comercial por la licencia de KITTI.
- Docencia en visión por computador: ilustrar diferencias entre familias de modelos con pesos listos para usar y logs de entrenamiento auditables, en un entorno de 3.4 GB de repositorio.
- Análisis de robustez y generalización: evaluar cómo generalizan modelos entrenados en KITTI al dominio Caltech Pedestrian, un caso clásico de domain shift en predicción de vídeo.
- Auditoría de releases: verificar discrepancias documentadas (por ejemplo, el checkpoint `kitticaltech_tau_one_ep100` figura con 44.7M parámetros en la documentación pero contiene 14.96M) y usar los safetensors para comprobar integridad bit a bit.

## Benchmarks y rendimiento

Resultados publicados en la model card para el benchmark KITTI → Caltech Pedestrian (10 → 1 frame), copiados de la documentación de OpenSTL y no re-medidos en este repositorio. Métricas: MSE, MAE, SSIM, PSNR, LPIPS; parámetros en millones, FLOPs en gigas, FPS medidos en V100.

| Método | Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|---|
| ConvLSTM-S | 100 epoch | 15.0M | 595.0G | 33 | 139.6 | 1583.3 | 0.9345 | 27.46 | 0.08575 |
| E3D-LSTM* | 100 epoch | 54.9M | 1004G | 10 | 200.6 | 1946.2 | 0.9047 | 25.45 | 0.12602 |
| PredNet | 100 epoch | 12.5M | 42.8G | 94 | 159.8 | 1568.9 | 0.9286 | 27.21 | 0.11289 |
| PhyDNet | 100 epoch | 3.1M | 40.4G | 117 | 312.2 | 2754.8 | no disponible | no disponible | no disponible |

La model card solo incluye la tabla completa de los 23 métodos en la documentación upstream; los valores restantes no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: los checkpoints van de 3.1M a 54.9M parámetros en FP32, lo que supone entre ~12 MB y ~220 MB de pesos; el cuello de botella es la activación de los clips de 10×128×160, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en FP32; los FPS reportados se midieron en V100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; los modelos más ligeros (PhyDNet, PredNet) funcionan incluso en GPUs de gama baja.
- Opciones de despliegue: PyTorch nativo con `openstl_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a esta tarea).
- Latencia y throughput: FPS de referencia en V100 entre 10 (E3D-LSTM) y 117 (PhyDNet); ConvLSTM-S a 33 FPS y PredNet a 94 FPS.

## Comparativa con modelos similares

| Modelo | Params | Contexto | MSE (KittiCaltech) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvLSTM-S (este repo) | 15.0M | 10 → 1 frames | 139.6 | Apache-2.0 (repo), datos NC | Hugging Face + GitHub |
| PredNet (este repo) | 12.5M | 10 → 1 frames | 159.8 | Apache-2.0 (repo), datos NC | Hugging Face + GitHub |
| PhyDNet (este repo) | 3.1M | 10 → 1 frames | 312.2 | Apache-2.0 (repo), datos NC | Hugging Face + GitHub |
| E3D-LSTM (este repo) | 54.9M | 10 → 1 frames | 200.6 | Apache-2.0 (repo), datos NC | Hugging Face + GitHub |

Los cuatro son variantes del mismo zoo de OpenSTL, por lo que la comparativa útil es interna al repositorio. No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; cualquier problema debe reportarse en el repositorio original.
- Los datos de entrenamiento (KITTI raw) tienen licencia CC BY-NC-SA 3.0, no comercial; revisar términos antes de cualquier uso comercial de los pesos.
- Varias arquitecturas son reimplementaciones de OpenSTL de trabajos de otros autores (ConvLSTM, PredNet, PredRNN family, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN); hay que acreditar también a los autores originales.
- Resolución fija de 128×160 y horizonte de predicción de un solo fotograma: no es un modelo general de generación de vídeo.
- Dominio restringido a vídeo de conducción (KITTI) evaluado en peatones (Caltech); el domain shift es significativo y los errores en escenas fuera de distribución pueden ser altos.
- Discrepancia documentada en `kitticaltech_tau_one_ep100`: la documentación indica 44.7M parámetros y el checkpoint contiene 14.96M.
- 28 enlaces de la documentación upstream apuntan a nombres de fichero incorrectos; este repositorio los corrige, pero conviene verificar rutas al integrar.
- No hay métricas de sesgo ni de robustez publicadas; el riesgo de alucinación no aplica en el sentido de LLM, pero sí el de predicciones visualmente plausibles pero incorrectas.
- Repositorio de 3.4 GB: descarga considerable para experimentación.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Repositorio original OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release original de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Documentación del model zoo: https://github.com/chengtan9907/OpenSTL/tree/OpenSTL-Lightning/docs/en/model_zoos
- Configs del benchmark: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0/configs/kitticaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper PredNet: https://arxiv.org/abs/1605.08104
- Paper KITTI (Geiger et al., IJRR 2013): https://dl.acm.org/doi/10.1177/0278364913491297
- Paper adicional referenciado (arXiv:2211.12509): https://arxiv.org/abs/2211.12509
- Paper adicional referenciado (arXiv:2111.11418): https://arxiv.org/abs/2111.11418
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
