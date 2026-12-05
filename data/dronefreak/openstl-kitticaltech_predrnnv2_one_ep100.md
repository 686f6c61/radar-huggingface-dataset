# dronefreak/OpenSTL-kitticaltech_predrnnv2_one_ep100

## Resumen

OpenSTL-kitticaltech_predrnnv2_one_ep100 es un checkpoint de predicción de vídeo espacio-temporal basado en PredRNN.V2, publicado como espejo no oficial del release `kitti-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es una red recurrente convolucional entrenada para pronosticar el siguiente fotograma a partir de 10 fotogramas observados de secuencias de conducción, con una entrada de 10x3x128x160 y una salida de 1x3x128x160. El checkpoint tiene 23,76 millones de parámetros y se distribuye en formato safetensors con copia bit a bit del `.pth` original.

El modelo forma parte del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), que estandariza la evaluación de métodos de aprendizaje predictivo espacio-temporal. Este checkpoint concreto se entrena con KITTI raw y se evalúa en Caltech Pedestrian, un escenario de transferencia entre dominios habitual en predicción de vídeo. Su relevancia es la de un artefacto de referencia reproducible: pesos verificados, hiperparámetros registrados y una métrica publicada en la documentación de OpenSTL, útil para comparar implementaciones y para integrar predicción de fotogramas en pipelines de percepción.

La ficha describe un modelo de visión por computador con salida de vídeo, no un modelo generativo de texto, por lo que las secciones de capacidades, casos de uso y requisitos de hardware se adaptan a ese perfil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (recurrente convolucional espacio-temporal, reimplementación en OpenSTL) |
| Parametros totales | 23.764.992 (23,76 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada (10 x 3 x 128 x 160); salida de 1 fotograma |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors y `.pth` en precisión original) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KITTI con CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors (`model.safetensors`), PyTorch (`.pth`), `config.json`, loader `openstl_hub.py` |
| FLOPs | 1223 G |
| FPS (referencia) | 52 |
| Resolución de entrada | 128 x 160 píxeles, 3 canales, valores en [0, 1] |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

PredRNN.V2 es una red recurrente espacio-temporal que combina celdas convolucionales con una memoria espacial y una memoria temporal que se actualizan de forma acoplada a lo largo de los pasos de predicción. OpenSTL reimplementa el método original y lo envuelve en una interfaz común (`_predict`) que recibe la secuencia observada y una secuencia objetivo vacía, y devuelve los fotogramas predichos. El checkpoint tiene 23,76 M de parámetros y consume 1223 GFLOPs por inferencia según la documentación de OpenSTL.

El entrenamiento se realizó durante 100 épocas con un schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013), y la evaluación se hace sobre Caltech Pedestrian (Dollár et al., CVPR 2009). No se documenta en la información disponible el número de tokens ni la composición detallada del dataset más allá de esas dos fuentes, ni si hubo etapas de ajuste fino adicionales. El espejo verifica una carga estricta y un forward en CPU con OpenSTL v0.3.0, pero no reevalúa las métricas: los resultados publicados proceden de la documentación del proyecto original.

## Capacidades

- Predicción de vídeo a corto plazo: genera el siguiente fotograma a partir de 10 fotogramas de entrada de 128x160 píxeles.
- Pronóstico espacio-temporal en escenarios de conducción y de peatones, con transferencia KITTI a Caltech Pedestrian.
- Salida densa a nivel de píxel (3 canales RGB en [0, 1]), apta para evaluación con MSE, MAE, SSIM, PSNR y LPIPS.
- Inferencia determinista con `torch.no_grad()` a través del método `_predict`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento explícito.
- No procesa audio ni modalidades distintas de vídeo RGB.

## Casos de uso

- Predicción de fotogramas en percepción de conducción autónoma: el modelo anticipa el siguiente fotograma de una secuencia de cámara a 128x160, lo que permite evaluar la coherencia temporal de un pipeline de percepción antes de desplegar modelos mayores.
- Detección temprana de peatones: al entrenarse en KITTI y evaluarse en Caltech Pedestrian, sirve como línea base para estudiar cómo la predicción de movimiento ayuda a anticipar la trayectoria de peatones en secuencias urbanas.
- Reproducción de benchmarks académicos: al ser un espejo bit a bit del release oficial, permite reproducir las métricas publicadas de OpenSTL sin depender de la descarga del `.pth` original.
- Comparación de implementaciones: el `config.json` con hiperparámetros registrados y la carga estricta facilitan contrastar una reimplementación propia de PredRNN.V2 contra la referencia.
- Prototipado de sistemas de vigilancia y análisis de tráfico: la predicción del siguiente fotograma a baja resolución es suficiente para tareas de detección de anomalías o de flujo en secuencias de vídeo de bajo coste computacional.
- Docencia e investigación en aprendizaje espacio-temporal: el modelo cabe en cualquier GPU consumer y su API de carga es mínima, lo que lo hace adecuado para prácticas y experimentos de laboratorio.
- Evaluación de robustez ante cambio de dominio: el par KITTI (entrenamiento) y Caltech Pedestrian (test) es un caso de estudio listo para medir la degradación de un modelo predictivo al cambiar de dominio.

## Benchmarks y rendimiento

Resultados publicados en la documentación de OpenSTL para el setting de 100 épocas (no reevaluados en este espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 23,8 M | 1223 G | 52 | 147,8 | 1610,5 | 0,9330 | 27,12 | 0,08920 |

No se han publicado en la información disponible resultados comparativos con otros métodos del benchmark (por ejemplo, ConvLSTM, SimVP o MIM) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en precisión original, dado el tamaño de 23,76 M de parámetros y entradas de 10x3x128x160.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo está pensado para ejecutarse en CPU o en GPUs de gama baja.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX moderna e incluso en iGPU con soporte PyTorch.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 52 FPS de referencia según la documentación de OpenSTL (1223 GFLOPs por inferencia); no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN.V2 (este) | 23,76 M | 10x3x128x160 → 1x3x128x160 | 10 fotogramas | Apache-2.0 (datos KITTI no comerciales) | Hugging Face, espejo no oficial |
| PredRNN.V2 original | no disponible en la información | no disponible | no disponible | según implementación original | repositorio de los autores originales |
| Otros métodos OpenSTL (ConvLSTM, SimVP, MIM) | no disponible en la información | mismos shapes del benchmark | 10 fotogramas | Apache-2.0 | release `kitti-weights` de OpenSTL |

No se dispone de datos suficientes en la información proporcionada para comparar métricas con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: los datos de entrenamiento (KITTI) proceden de escenas de conducción en entornos urbanos europeos, por lo que el modelo puede generalizar mal a otras geografías, condiciones meteorológicas o tipos de cámara.
- Riesgo de alucinación: como modelo predictivo de píxeles, puede generar fotogramas plausibles pero incorrectos en escenarios fuera de distribución; no debe usarse como fuente de verdad en sistemas de seguridad.
- Limitaciones de contexto: solo acepta 10 fotogramas de 128x160 y predice un único fotograma; no está diseñado para horizontes largos ni para resoluciones mayores sin reentrenamiento.
- Restricciones de licencia: los pesos son Apache-2.0, pero KITTI raw se distribuye bajo CC BY-NC-SA 3.0, lo que puede restringir el uso comercial de los pesos entrenados con esos datos. Hay que revisar los términos antes de cualquier despliegue comercial.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL, y las métricas no se han reevaluado en este repositorio.
- Requiere la versión OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta del checkpoint.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier comparación con LLMs es inadecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_predrnnv2_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
