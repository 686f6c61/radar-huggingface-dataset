# dronefreak/OpenSTL-mmnist_cifar_simvp_uniformer_one_ep200

## Resumen

OpenSTL SimVP + UniFormer es un checkpoint de investigación para predicción espacio-temporal de vídeo, publicado como espejo no oficial dentro del ecosistema OpenSTL. No es un modelo de lenguaje: es una red convolucional y de atención para forecasting de fotogramas, entrenada específicamente sobre el benchmark sintético Moving MNIST-CIFAR. El checkpoint original procede del release `mmnist-cifar-weights` del repositorio OpenSTL del CAIRI AI Lab (Westlake University), y este repositorio de Hugging Face lo redistribuye con pesos en safetensors bit-idénticos, un `config.json` con los hiperparámetros y un cargador propio.

El modelo resuelve una tarea muy acotada: dado un clip de 10 fotogramas de 64x64 píxeles RGB (3 canales), predecir los 10 fotogramas siguientes. Combina la arquitectura SimVP (un encoder-decoder convolucional con módulos de translación) con bloques UniFormer (atención espacio-temporal eficiente). Con 44,84 millones de parámetros y 16,5 GFLOPs por inferencia, es un modelo ligero pensado para experimentación académica, no para despliegue en producción.

Su relevancia es la de un artefacto de reproducibilidad: permite cargar el checkpoint con OpenSTL v0.3.0 y verificar resultados del paper NeurIPS 2023 Datasets and Benchmarks Track sin depender del `.pth` original. No tiene capacidades generativas de texto, tool calling ni multilingüismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (encoder-decoder convolucional con atención espacio-temporal) |
| Parámetros totales | 44.840.707 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 3 x 64 x 64 |
| Tipos de cuantización | no disponible (pesos en safetensors y `.pth` en FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch `.pth` |
| FLOPs por inferencia | 16,5 GFLOPs |
| FPS reportados | 296 |
| Entrada / salida | 10 x 3 x 64 x 64 → 10 x 3 x 64 x 64 |
| Dataset de entrenamiento | Moving MNIST-CIFAR (sintético, generado por OpenSTL) |
| Épocas de entrenamiento | 200, schedule OneCycle |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puro convolucional que sustituye los componentes recurrentes por un encoder, un translator y un decoder, lo que reduce coste y facilita el entrenamiento estable. En esta variante, el translator incorpora bloques UniFormer, que combinan atención local y global para modelar dependencias espacio-temporales con menor coste que la atención completa. La entrada es un tensor `(B, 10, 3, 64, 64)` y la salida otro tensor del mismo shape con los 10 fotogramas predichos.

El entrenamiento se realizó durante 200 épocas con schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintético generado por OpenSTL a partir de dígitos MNIST y clases de CIFAR-10, lo que obliga al modelo a modelar movimiento y contenido simultáneamente. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica en este tipo de modelo). El checkpoint se distribuye con el log de entrenamiento original y un `config.json` reconstruido a partir de dicho log; el autor verifica carga estricta y forward en CPU con OpenSTL v0.3.0, pero no re-evalúa las métricas.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 observados, con resolución fija de 64x64 y 3 canales.
- Forecasting espacio-temporal en dominios sintéticos con objetos en movimiento y fondo variable.
- Carga estricta de pesos con OpenSTL v0.3.0 mediante el helper `openstl_hub.load_openstl`.
- Ejecución en CPU y GPU (verificado forward en CPU por el autor).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de thinking mode, visión general, audio ni otras modalidades fuera del vídeo.

## Casos de uso

- Reproducción de benchmarks académicos: cargar el checkpoint con OpenSTL v0.3.0 y comparar MSE, MAE, SSIM y PSNR frente a otros métodos del benchmark sin depender del `.pth` original.
- Docencia e investigación en predicción de vídeo: usar el par SimVP + UniFormer como línea base ligera (44,8M parámetros) en cursos o experimentos de forecasting espacio-temporal.
- Validación de pipelines de carga de pesos: el repo incluye `config.json` y `openstl_hub.py`, útiles para probar flujos de safetensors, carga estricta y verificación bit-exacta.
- Estudio de arquitecturas híbridas conv + atención: comparar el rendimiento de UniFormer dentro del translator de SimVP frente a variantes puramente convolucionales del mismo benchmark.
- Prototipado de sistemas de predicción de movimiento en entornos controlados: con entrada 10x3x64x64 y 296 FPS, sirve para validar pipelines de inferencia antes de escalar a datasets reales.
- Análisis de robustez en datasets sintéticos: Moving MNIST-CIFAR mezcla dígitos y objetos CIFAR, lo que permite estudiar cómo el modelo maneja contenido heterogéneo en movimiento.
- Referencia para despliegues de bajo coste: al ser un modelo pequeño y con forward determinista, puede integrarse en scripts de evaluación por lotes en CPU.

## Benchmarks y rendimiento

Resultados reportados en la documentación de OpenSTL para el checkpoint de 200 épocas (no re-medidos por el autor del espejo):

| Configuración | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 épocas | 44,8M | 16,5G | 296 | 56,96 | 207,51 | 0,9442 | 24,38 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 44,8M parámetros en FP32 los pesos ocupan aproximadamente 180 MB, y un batch pequeño de entrada 10x3x64x64 añade pocos cientos de MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradas. El forward en CPU también está verificado.
- Cabe en GPU consumer: sí, en cualquier modelo moderno e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje). El despliegue se realiza con PyTorch y OpenSTL v0.3.0, usando `openstl_hub.load_openstl` y `method._predict`.
- Latencia y throughput: 296 FPS reportados en la documentación de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | Métricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + UniFormer (este) | 44,8M | 10x3x64x64 → 10x3x64x64 | MSE 56,96 · SSIM 0,9442 | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes OpenSTL en Moving MNIST-CIFAR | no disponible | 10x3x64x64 → 10x3x64x64 | no disponible | Apache-2.0 | Repo OpenSTL |
| SimVP original (paper) | no disponible en la información | no disponible | no disponible | Apache-2.0 | Repo OpenSTL |

No se dispone en la información proporcionada de métricas de modelos comparables para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general ni un LLM; no genera texto, código ni responde a instrucciones.
- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST-CIFAR sintético; el rendimiento en vídeo real no está validado.
- Resolución y horizonte fijos: entrada y salida de 10x3x64x64; no admite otras resoluciones ni longitudes sin reentrenamiento.
- Espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Métricas no re-evaluadas: los valores de MSE, MAE, SSIM y PSNR proceden de la documentación de OpenSTL, no de una evaluación independiente de este repo.
- Licencia Apache-2.0 para el código y pesos, pero los datos de entrenamiento (MNIST, CIFAR-10) tienen sus propios términos que pueden restringir ciertos usos.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser un modelo de predicción de vídeo, el riesgo principal es la degradación de la predicción en escenarios distintos al sintético.
- Dependencia de versiones concretas: OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- No apto para producción en visión por computador real sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_uniformer_one_ep200
- Repo benchmark OpenSTL-MovingMNIST-CIFAR: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
