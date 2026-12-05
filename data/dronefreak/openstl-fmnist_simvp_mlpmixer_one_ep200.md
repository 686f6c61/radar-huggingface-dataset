# dronefreak/OpenSTL-fmnist_simvp_mlpmixer_one_ep200

## Resumen

Este repositorio contiene un checkpoint del modelo SimVP con bloque MLP-Mixer, entrenado para predicción espacio-temporal de vídeo sobre el conjunto sintético Moving Fashion-MNIST. No es un modelo de lenguaje: es un modelo de visión que, dada una secuencia de 10 fotogramas de 64x64 en escala de grises, predice los 10 fotogramas siguientes. El checkpoint original procede del release oficial `mfmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University, y este repositorio es un espejo no oficial que añade pesos en safetensors, un `config.json` con los hiperparámetros registrados y un script de carga.

El modelo resuelve una tarea acotada de forecasting espacio-temporal: aprender la dinámica de movimiento de prendas de vestir desplazándose sobre un lienzo y extrapolarla en el tiempo. Con 38,19 millones de parámetros y un coste de 14,7 GFLOPs por muestra, es un modelo pequeño pensado como referencia de benchmark, no como sistema de producción de vídeo general.

Su relevancia es metodológica: forma parte del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), que compara de forma homogénea decenas de métodos de predicción espacio-temporal bajo protocolos idénticos. Este checkpoint concreto corresponde a la configuración de 200 épocas con schedule OneCycle sobre la variante Moving Fashion-MNIST con horizonte 10 a 10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloque MLP-Mixer (encoder-decoder convolucional con mezcladores MLP espacio-temporales) |
| Parametros totales | 38.192.449 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 y salida de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos en safetensors y PyTorch en precisión original) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` (PyTorch) |

## Arquitectura y entrenamiento

SimVP es una arquitectura encoder-decoder totalmente convolucional en la que el encoder comprime la secuencia de entrada y el decoder la expande hasta el horizonte de predicción; el núcleo de traducción entre ambos se implementa aquí con bloques MLP-Mixer, que sustituyen la atención por mezcladores de tokens y canales basados en perceptrones multicapa. La entrada es un tensor de forma `(batch, 10, 1, 64, 64)` con valores en [0, 1] y la salida tiene la misma forma para los 10 fotogramas futuros.

El entrenamiento se realizó durante 200 épocas con schedule OneCycle sobre Moving Fashion-MNIST, un conjunto sintético generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las imágenes se desplazan para crear secuencias con dinámica conocida. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de su origen sintético, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). El repositorio no reentrena ni reevalúa: copia los pesos del release oficial y verifica que la conversión a safetensors es bit a bit idéntica, con carga estricta y forward en CPU comprobados contra OpenSTL v0.3.0.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 64x64 en escala de grises.
- Forecasting espacio-temporal sobre secuencias sintéticas con movimiento controlado.
- Reconstrucción de la dinámica de traslación de objetos (prendas de vestir) sobre un fondo.
- Inferencia en CPU y GPU sin dependencias de kernels especializados, al ser un modelo convolucional y MLP puro.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades fuera del vídeo en escala de grises.

## Casos de uso

- Referencia de benchmark en investigación: sirve para reproducir la fila de SimVP + MLP-Mixer en Moving Fashion-MNIST y comparar nuevos métodos de predicción espacio-temporal bajo el mismo protocolo de 10 a 10 fotogramas.
- Validación de pipelines de entrenamiento: al ser un checkpoint con hiperparámetros registrados en `config.json`, permite comprobar que una instalación de OpenSTL v0.3.0 carga y ejecuta correctamente el modelo antes de lanzar experimentos propios.
- Docencia y divulgación: la tarea de movimiento sintético y el GIF comparativo de ground truth frente a predicción hacen visible de forma inmediata qué aprende un modelo de forecasting espacio-temporal.
- Pruebas de integración de safetensors: el repo verifica la conversión bit a bit, por lo que es útil como caso de prueba para herramientas de carga y serialización de pesos.
- Prototipado de sistemas de predicción de vídeo de bajo coste: con 14,7 GFLOPs y 334 FPS, sirve para estimar latencias y requisitos en etapas tempranas de diseño antes de escalar a modelos mayores.
- Experimentos de ablación sobre arquitectura: al estar aislado el bloque MLP-Mixer, se puede usar como línea base para medir el efecto de sustituir el núcleo por atención u otros mecanismos.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentación de OpenSTL y no remedidos en este repositorio:

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 38,2M | 14,7G | 334 | 28,83 | 109,51 | 0,8803 | 22,01 |

No se han publicado en la información disponible resultados comparativos frente a otros métodos del benchmark OpenSTL para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 38,19 millones de parámetros en fp32 los pesos ocupan aproximadamente 153 MB, y el coste de activaciones para un batch de 1 con entrada 10x1x64x64 es reducido, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o barridos de evaluación, una RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 334 FPS según la documentación de OpenSTL, no remedidos en este repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SimVP + MLP-Mixer) | 38,2M | 10 a 10 fotogramas, 1x64x64 | Moving Fashion-MNIST | Apache-2.0 | Hugging Face (espejo) y release oficial de OpenSTL |
| Otros métodos de OpenSTL (PredRNN, ConvLSTM, PhyDNet, etc.) | no disponible en la información proporcionada | mismo protocolo 10 a 10 | mismo benchmark | Apache-2.0 en el proyecto | release oficial de OpenSTL |
| SimVP sin MLP-Mixer | no disponible en la información proporcionada | mismo protocolo 10 a 10 | mismo benchmark | Apache-2.0 en el proyecto | release oficial de OpenSTL |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado exclusivamente sobre Moving Fashion-MNIST sintético; no generaliza a vídeo real, color, otras resoluciones ni otras dinámicas.
- Entrada y salida fijas: 10 fotogramas de 1x64x64; no admite otras formas sin reentrenamiento.
- No es un modelo de lenguaje ni un modelo multimodal general; no debe evaluarse con métricas de texto.
- Riesgo de degradación rápida en horizontes largos: el modelo predice exactamente 10 fotogramas y no está diseñado para extrapolaciones mayores.
- Sesgos: los derivados del dataset Fashion-MNIST subyacente (categorías de prendas, estilos de representación) y de la síntesis de movimiento, que puede no reflejar dinámicas reales.
- Alucinación en sentido figurado: puede generar fotogramas plausibles pero incorrectos cuando la dinámica de entrada se aleja de la distribución de entrenamiento.
- Licencia Apache-2.0 permite uso comercial del código y los pesos, pero los datos de entrenamiento tienen sus propios términos, que pueden restringir algunos usos.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no se han reevaluado en este repositorio.
- Requiere la rama OpenSTLv0.3.0 y `timm<=0.6.11` para la carga estricta; versiones distintas pueden romper la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_mlpmixer_one_ep200
- Repo agregado del benchmark: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
