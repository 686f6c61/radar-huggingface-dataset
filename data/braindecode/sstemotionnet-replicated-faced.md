# braindecode/sstemotionnet-replicated-faced

## Resumen

SSTEmotionNet (Replicated on FACED) es un checkpoint de replicación supervisada del modelo SST-EmotionNet, una red neuronal densa 3D con atención espacial, espectral y temporal diseñada originalmente para el reconocimiento de emociones a partir de señales EEG. Lo publica la organización `braindecode` dentro del marco de evaluación NeuralBench, y se ha entrenado desde cero sobre el conjunto de datos FACED (Chen2023Large) para la tarea de clasificación de emociones.

El modelo tiene 1.579.539 parámetros totales y se ha entrenado con una ventana de 5 segundos a 200 Hz, sin pesos preentrenados. Su relevancia es fundamentalmente metodológica: forma parte de una iniciativa de replicación reproducible (PR `braindecode/braindecode#2142`) que estandariza el preprocesado y las particiones de evaluación, permitiendo comparar arquitecturas de decodificación EEG bajo condiciones homogéneas.

Los resultados obtenidos son muy limitados: la precisión de test del mejor seed es 0,1326 y el AUROC es 0,5138, valores cercanos al azar, tal como el propio autor advierte sobre modelos entrenados desde cero sin pesos liberados. Es, por tanto, un artefacto de referencia para investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red densa 3D con atención espacial, espectral y temporal (SST-EmotionNet) |
| Parametros totales | 1.579.539 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 5,0 s a 200 Hz |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch Lightning en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de señales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch Lightning checkpoint (`best.ckpt`, 6,44 MB) |

## Arquitectura y entrenamiento

SST-EmotionNet es una arquitectura de red densa 3D que procesa características de entropía diferencial (DE) en bandas de frecuencia repartidas sobre una rejilla 2D del cuero cabelludo, junto con marcos temporales. En la publicación original (ACM Multimedia 2020) se emplean 5 bandas DE (1-50 Hz) y 25 marcos temporales mapeados a una rejilla de 32×32. La atención se aplica en tres dimensiones (espacial, espectral y temporal) antes de la clasificación.

En esta replicación de NeuralBench, el modelo se ha entrenado desde cero con inicialización aleatoria, sin cargar pesos preentrenados, durante un máximo de 50 épocas con parada temprana (paciencia 15) monitorizando `val/bal_acc`. La ventana de entrada es `sfreq=200,0 Hz`, `start=0,0 s`, `duration=5,0 s`, con la partición predefinida train/val/test del estudio. El checkpoint subido corresponde al seed 33, el mejor de una ejecución de tres seeds (33, 34, 35) registrada en `wave2a/sstemotionnet_faced`. La evaluación se ha realizado con el pipeline estandarizado de NeuralBench sobre la tarea `emotion` de FACED.

## Capacidades

- Clasificación de emociones a partir de señales EEG (tarea `emotion` de FACED).
- Procesamiento de características espectrales y temporales mediante atención 3D sobre bandas de frecuencia.
- Inferencia sobre ventanas de 5 segundos muestreadas a 200 Hz.
- No dispone de generación de texto, código, matemáticas ni visión.
- No soporta tool calling, function calling ni agentes.
- No soporta capacidades multilingües.
- Capacidad especial: ninguna destacada; es un clasificador discriminativo puro.

## Casos de uso

- Investigación reproducible en decodificación EEG: sirve como punto de referencia fijo para comparar nuevas arquitecturas bajo el mismo protocolo NeuralBench.
- Validación de pipelines de preprocesado: al fijar la frecuencia de muestreo (200 Hz) y la ventana (5 s), permite verificar de forma controlada si un cambio en el preprocesado altera las métricas.
- Estudio de la brecha entre protocolos: permite comparar los resultados de NeuralBench (cross-subject) con los reportados en el paper original (within-subject) y cuantificar la diferencia.
- Punto de partida para fine-tuning: sus 1,58 M de parámetros y su reducido tamaño lo hacen manejable como inicialización experimental para datasets EEG pequeños.
- Análisis de reproducibilidad de seeds: el autor publica la media y desviación de tres seeds (33, 34, 35), lo que permite estudiar la variabilidad estadística del entrenamiento.
- Benchmarking de hardware en decodificación EEG: con 6,44 MB de checkpoint, es útil para medir latencias de inferencia en entornos de bajo recursos (edge, microcontroladores con PyTorch Mobile).
- Didáctica y divulgación: ejemplo mínimo y trazable de integración NeuralBench + Braindecode con commits y hashes documentados.

## Benchmarks y rendimiento

Resultados publicados en la model card (mejor seed 33 frente a la media de 3 seeds):

| Metrica | Seed 33 (subido) | Media 3 seeds ± std |
|---|---:|---:|
| test/acc | 0,1326 | 0,1148 ± 0,0156 |
| test/bal_acc | 0,1326 | 0,1148 ± 0,0156 |
| test/f1_score_macro | 0,1282 | 0,1100 ± 0,0162 |
| test/f1_score_micro | 0,1326 | 0,1148 ± 0,0156 |
| test/auroc | 0,5138 | 0,5120 ± 0,0032 |
| test/auprc | 0,1234 | 0,1219 ± 0,0025 |
| test/loss | 2,4033 | 2,3855 ± 0,1287 |
| val/bal_acc | 0,1845 | 0,1926 ± 0,0110 |

Los valores de AUROC (~0,51) indican un rendimiento prácticamente equivalente al azar. El autor atribuye este comportamiento a que el modelo se entrena desde cero sin pesos preentrenados y a que la evaluación cross-subject de NeuralBench no es comparable a las configuraciones within-subject del paper original.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas de MB (checkpoint de 6,44 MB y 1,58 M de parámetros); cabe en cualquier GPU consumer, en CPU e incluso en dispositivos edge.
- GPU recomendadas: no se requiere GPU dedicada; cualquier RTX, A100, H100 o equivalente funciona sin sobrecarga.
- Cabe en GPU consumer: sí, sin ninguna restricción práctica.
- Opciones de despliegue: PyTorch / PyTorch Lightning nativo, exportación a TorchScript u ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de señales).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SSTEmotionNet (esta replicación) | 1.579.539 | Ventana 5 s @ 200 Hz | MIT | HF: braindecode/sstemotionnet-replicated-faced |
| SST-EmotionNet (paper original, 2020) | no disponible en la info | 5 bandas DE + 25 frames (32×32) | no disponible | no disponible (no se publican pesos) |
| Otros modelos de NeuralBench | no disponible | no disponible | MIT (probable, mismo marco) | no disponible sin búsqueda adicional |

No se dispone en la información proporcionada de otros modelos comparables con métricas directas bajo el mismo protocolo NeuralBench.

## Limitaciones y advertencias

- Rendimiento cercano al azar: AUROC 0,5138 y precisión 0,1326 en test, lo que lo invalida para cualquier uso de clasificación fiable.
- Sesgos conocidos: no documentados explícitamente, pero al entrenarse sobre FACED con partición cross-subject hereda los sesgos de ese conjunto (demografía, adquisición y etiquetado del estudio).
- Riesgo de alucinación: no aplica como modelo de texto; el riesgo equivalente es una clasificación aleatoria presentada como señal.
- Limitaciones de contexto e idioma: la entrada está restringida a ventanas de 5 s a 200 Hz; cualquier otra frecuencia o duración requiere reentrenamiento o adaptación del pipeline.
- Licencia MIT: permite uso comercial sin restricciones, aunque el uso comercial de este checkpoint concreto carece de sentido dada su precisión.
- Caveat para producción: el autor advierte explícitamente de que los resultados de NeuralBench no son comparables con los del paper original (within-subject vs. cross-subject) y que los modelos entrenados desde cero sin pesos publicados tienden a rendimientos cercanos al azar.
- Desbalanceo de clases probable: el AUPRC (0,1234) es muy bajo frente al azar equilibrado, lo que sugiere una distribución de clases muy desbalanceada en FACED emotion.
- Repositorio sin descargas ni likes: no hay señales de adopción ni de validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/sstemotionnet-replicated-faced
- Pull request de Braindecode: https://github.com/braindecode/braindecode/pull/2142
- Paper original (ACM Multimedia 2020): https://doi.org/10.1145/3394171.3413724
- Commit de Braindecode usado: `7b062b84f0b71730967f36e7dde620da3a297d75`
- Commit de NeuralBench/neuraltrain: `a70d83f546228b706e474f8d3342e82c2894f63e`
- SHA256 del checkpoint: `8a7971f039bfd96cec94e8ec61ff2d680da2d019cd0469a3f44b8b0fcc16db03`
