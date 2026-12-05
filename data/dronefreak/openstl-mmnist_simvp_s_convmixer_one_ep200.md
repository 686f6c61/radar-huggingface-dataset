# dronefreak/OpenSTL-mmnist_simvp_s_convmixer_one_ep200

## Resumen

OpenSTL SimVP + ConvMixer sobre Moving MNIST es un checkpoint de investigación para predicción espacio-temporal de vídeo, no un modelo de lenguaje. Lo publica el usuario dronefreak en Hugging Face como espejo no oficial del checkpoint `mmnist_simvp_s_convmixer_one_ep200.pth` del repositorio OpenSTL (CAIRI AI Lab, Westlake University), presentado en el track de datasets y benchmarks de NeurIPS 2023. El modelo recibe 10 fotogramas de 64x64 píxeles en escala de grises y predice los 10 siguientes, con 3,92 millones de parámetros y 5,5 GFLOPs por inferencia.

La arquitectura combina SimVP (un marco de predicción espacio-temporal con encoder, traductor y decoder) con bloques ConvMixer en el traductor, una variante que sustituye la atención por convoluciones de profundidad y punto para capturar dependencias espaciales y temporales. Se entrenó durante 200 épocas con un schedule OneCycle sobre Moving MNIST, un dataset sintético generado a partir de dígitos MNIST que se mueven por el plano con rebotes.

Su relevancia es acotada y muy específica: sirve como referencia reproducible y ligera para comparar métodos de predicción de vídeo, validar pipelines de OpenSTL y experimentar con arquitecturas convolucionales en tareas espacio-temporales. No es un modelo de propósito general ni debe confundirse con un LLM o un VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvMixer (encoder, traductor con bloques ConvMixer, decoder) |
| Parametros totales | 3.936.257 (3,92 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de visión, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` (ambos incluidos) |

## Arquitectura y entrenamiento

SimVP es un marco de predicción espacio-temporal que divide el modelo en tres componentes: un encoder que comprime cada fotograma a una representación latente, un traductor que modela la evolución temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante, el traductor emplea bloques ConvMixer, que combinan convoluciones de profundidad con convoluciones de punto 1x1 para mezclar información espacial y de canales sin usar mecanismos de atención. El resultado es un modelo totalmente convolucional, con 3,92 M de parámetros y 5,5 GFLOPs por pasada.

El entrenamiento se realizó durante 200 épocas con un schedule OneCycle sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético de secuencias de dígitos MNIST que se desplazan y rebotan dentro del encuadre. La entrada es un tensor de forma 10 x 1 x 64 x 64 y la salida otra secuencia de 10 x 1 x 64 x 64. No se documentan fases de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de predicción de vídeo. El checkpoint es un espejo bit a bit del `.pth` original, verificado con carga estricta y forward en CPU sobre OpenSTL v0.3.0.

## Capacidades

- Predicción de fotogramas futuros: dado un vídeo de 10 fotogramas en escala de grises de 64x64, genera los 10 siguientes.
- Modelado espacio-temporal convolucional mediante bloques ConvMixer en el traductor.
- Inferencia rápida: 658 FPS según la documentación de OpenSTL.
- Reproducibilidad: incluye `config.json` con hiperparámetros y `openstl_hub.py` para carga estricta.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la secuencia de vídeo sintética.

## Casos de uso

- Evaluación comparativa de métodos de predicción de vídeo: sirve como baseline ligero y reproducible frente a otras variantes de OpenSTL (PredRNN, MIM, PhyDNet, etc.) sobre el mismo benchmark Moving MNIST.
- Validación de pipelines de OpenSTL: el `openstl_hub.py` y el `config.json` permiten cargar el modelo con carga estricta y verificar que un entorno con OpenSTL v0.3.0 y `timm<=0.6.11` funciona correctamente antes de escalar a modelos mayores.
- Docencia y divulgación: con 3,92 M de parámetros y un dataset sintético, es un ejemplo asequible para explicar predicción espacio-temporal, schedules de entrenamiento y arquitecturas convolucionales en el aula.
- Experimentos de ablación: al ser totalmente convolucional, permite estudiar el efecto de sustituir atención por ConvMixer en el traductor de SimVP sin el coste de modelos grandes.
- Pruebas de integración en CPU: el forward en CPU está verificado, por lo que puede usarse en tests de CI que validen la carga de safetensors y la forma de salida sin necesidad de GPU.
- Generación de datos sintéticos de vídeo para aumentar datasets de juguete: las predicciones pueden servir como secuencias sintéticas adicionales en prototipos de detección de movimiento o seguimiento de objetos simples.
- Referencia para investigación en forecasting espacio-temporal: útil como punto de partida para trasladar ideas de ConvMixer a dominios como predicción meteorológica o tráfico, siempre con reentrenamiento.

## Benchmarks y rendimiento

Datos tomados de la documentación de OpenSTL, no re-evaluados por el autor del espejo:

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epochs | 3,9 M | 5,5 G | 658 | 32,09 | 88,93 | 0,9259 | 21,93 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para un batch de 1 con entrada 10 x 1 x 64 x 64; el modelo pesa unos 16 MB en fp32.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU (forward verificado).
- Opciones de despliegue: el loader oficial es `openstl_hub.py` sobre OpenSTL v0.3.0 con PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: 658 FPS según la documentación de OpenSTL; la latencia por inferencia es del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ConvMixer (este) | 3,92 M | 10 x 1 x 64 x 64 | Moving MNIST 10→10 | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes OpenSTL (SimVP, PredRNN, MIM, PhyDNet) | variable, del orden de millones | 10 x 1 x 64 x 64 | Moving MNIST 10→10 | Apache-2.0 | GitHub OpenSTL |
| Video prediction genérica (p. ej. modelos tipo diffusion) | cientos de millones a miles de millones | variable | vídeo real | variable | según modelo |

La comparación directa con modelos de vídeo de propósito general no es significativa: este checkpoint está especializado en un dataset sintético de 64x64 en escala de grises y no generaliza a vídeo real. Dentro de OpenSTL, es una de las variantes más ligeras del benchmark.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con Moving MNIST sintético; no generaliza a vídeo real, color, alta resolución ni escenas naturales.
- Resolución y formato fijos: entrada 10 x 1 x 64 x 64; no admite otras resoluciones ni número de canales sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas: al ser un modelo generativo de fotogramas, puede producir dígitos borrosos o trayectorias inconsistentes, especialmente en secuencias largas.
- Sesgos: limitados al dataset sintético de dígitos MNIST; no se han documentado sesgos demográficos, pero el dataset original tiene sus propios términos de uso.
- Licencia Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propias condiciones que pueden restringir algunos usos.
- Es un espejo no oficial: el autor no está afiliado a OpenSTL y no se han re-evaluado las métricas; los números proceden de la documentación original.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- Sin mantenimiento ni soporte documentado: 0 descargas y 0 likes en el momento de la ficha; no hay garantía de actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_convmixer_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
