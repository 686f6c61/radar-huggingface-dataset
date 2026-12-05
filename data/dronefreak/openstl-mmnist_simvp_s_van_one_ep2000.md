# dronefreak/OpenSTL-mmnist_simvp_s_van_one_ep2000

## Resumen

Este repositorio contiene un checkpoint del modelo SimVP con backbone VAN (Visual Attention Network), entrenado para predicción de vídeo espacio-temporal sobre el conjunto de datos Moving MNIST. No es un modelo de lenguaje: es un modelo de visión por computador que recibe 10 fotogramas de entrada de 1 canal y 64x64 píxeles y predice los 10 fotogramas siguientes. Forma parte del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en NeurIPS 2023 (Datasets and Benchmarks Track).

El modelo resuelve la tarea de *spatiotemporal forecasting*: dado un vídeo parcial, generar la continuación. Con 44,52 millones de parámetros y 16,0 GFLOPs por inferencia, es un modelo compacto pensado para investigación y evaluación comparativa de arquitecturas de predicción espacio-temporal, no para despliegue comercial a gran escala.

Este repositorio concreto es un espejo no oficial del checkpoint `mmnist_simvp_s_van_one_ep2000.pth` publicado en el release `mmnist-weights` del repositorio GitHub de OpenSTL. El autor del espejo (dronefreak) ha añadido una copia bit-idéntica en safetensors, un `config.json` con los hiperparámetros registrados, un script de carga (`openstl_hub.py`) y el GIF de demostración. La relevancia actual es limitada fuera del ámbito académico: sirve como referencia reproducible para comparar métodos de predicción de vídeo y como ejemplo de empaquetado de checkpoints de investigación en el ecosistema Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone VAN (Visual Attention Network); red convolucional/atencional espacio-temporal, no transformer de lenguaje |
| Parametros totales | 44.537.729 (44,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 (10 x 1 x 64 x 64) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en safetensors y PyTorch .pth) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-idéntica) y PyTorch .pth original |
| FLOPs por inferencia | 16,0 GFLOPs |
| FPS | 288 |
| Salida | 10 x 1 x 64 x 64 (10 fotogramas predichos) |
| Entrenamiento | 2000 épocas, schedule OneCycle |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de predicción espacio-temporal que combina un encoder, un traductor y un decoder. En esta variante, el traductor emplea bloques VAN (Visual Attention Network), una arquitectura de atención visual con convoluciones de atención de kernel grande (large kernel attention) que captura dependencias de largo alcance sin la complejidad cuadrática de la autoatención estándar. El modelo procesa la secuencia de 10 fotogramas de entrada y genera los 10 fotogramas siguientes de forma directa, sin decodificación autorregresiva.

El entrenamiento se realizó sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que se mueven y rebotan dentro de un marco de 64x64 píxeles, con posibles solapamientos entre dígitos. Se entrenó durante 2000 épocas con un schedule OneCycle. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de predicción de vídeo. La innovación técnica principal es la incorporación de bloques VAN en el traductor de SimVP, que el benchmark OpenSTL evalúa frente a otras arquitecturas (ConvLSTM, PredRNN, PhyDNet, etc.) bajo condiciones controladas.

## Capacidades

- Predicción de vídeo espacio-temporal: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 1x64x64 píxeles.
- Modelado de movimiento y trayectorias: aprende dinámicas de rebote y desplazamiento de dígitos en Moving MNIST.
- Manejo de solapamientos: el dataset incluye dígitos que se cruzan, y el modelo se entrena para reconstruir esas interacciones.
- Inferencia por lotes: admite tensores de entrada con dimensión de batch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades fuera del vídeo sintético de 1 canal.

## Casos de uso

- Evaluación comparativa de arquitecturas: sirve como referencia reproducible del método SimVP+VAN en el benchmark OpenSTL para comparar MSE, MAE, SSIM y PSNR frente a otros métodos sobre Moving MNIST.
- Investigación en predicción espacio-temporal: permite reproducir experimentos del paper de OpenSTL y analizar el comportamiento del traductor VAN en secuencias sintéticas.
- Docencia y divulgación: el GIF de demostración y el script de carga facilitan explicar visualmente la diferencia entre ground truth y predicción en tareas de forecasting de vídeo.
- Pruebas de pipelines de carga de checkpoints: el `openstl_hub.py` y el `config.json` permiten validar flujos de descarga, carga estricta y forward pass en CPU con OpenSTL v0.3.0.
- Prototipado de sistemas de predicción de movimiento: aunque el dominio es sintético, el modelo puede servir como base para experimentar con arquitecturas de predicción antes de escalar a datos reales.
- Verificación de integridad de pesos: la copia safetensors bit-idéntica permite comprobar round-trips de conversión y comprobar SHA-256 de ficheros en pipelines de MLOps.
- Benchmarking de hardware: con 288 FPS y 16 GFLOPs, es útil para medir rendimiento de GPUs y CPUs en inferencia de modelos de visión compactos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epoch | 44,5 M | 16,0 G | 288 | 16,21 | 53,57 | 0,9646 | 25,49 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos del benchmark OpenSTL para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un batch pequeño; el modelo tiene 44,52 M de parámetros (unos 178 MB en fp32) y procesa tensores de 10x1x64x64, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas. También funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el script `openstl_hub.py` facilita la carga desde Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 288 FPS según la documentación de OpenSTL; 16,0 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + VAN (este) | 44,5 M | 10 x 1 x 64 x 64 | Predicción de vídeo (Moving MNIST) | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP (backbone ConvNeXt/otros) | variable según variante | 10 x 1 x 64 x 64 | Predicción de vídeo | Apache-2.0 | OpenSTL |
| ConvLSTM | no disponible en la información | 10 x 1 x 64 x 64 | Predicción de vídeo | según implementación | OpenSTL |
| PredRNN / PhyDNet | no disponible en la información | 10 x 1 x 64 x 64 | Predicción de vídeo | según implementación | OpenSTL |

No se dispone en la información proporcionada de cifras de parámetros ni de rendimiento de los métodos alternativos para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Dominio sintético: entrenado exclusivamente con Moving MNIST (dígitos generados a partir de MNIST), por lo que no generaliza a vídeo real ni a otras resoluciones o canales.
- Resolución y formato fijos: entrada de 10 fotogramas de 1x64x64 y salida de 10 fotogramas; no admite otras formas sin reentrenamiento.
- Sin capacidades lingüísticas: no es un modelo de lenguaje ni de propósito general; no debe evaluarse con benchmarks de texto.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir predicciones plausibles pero incorrectas en secuencias ambiguas o con solapamientos complejos.
- Sesgos: heredados del dataset MNIST y de la generación sintética de trayectorias; no se documenta un análisis de sesgos.
- Licencia: Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos, que pueden restringir algunos usos.
- Espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas por el autor del espejo.
- Sin mantenimiento garantizado: 0 descargas y 0 likes en el momento de la consulta; la fecha de creación (2026-12-05) es posterior a la publicación del paper, lo que sugiere un espejo reciente sin validación comunitaria.
- Sin soporte de cuantización documentado: no se ofrecen versiones GGUF, ONNX ni cuantizadas, lo que limita su uso en entornos sin PyTorch.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_van_one_ep2000
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
