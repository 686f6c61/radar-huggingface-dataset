# dronefreak/OpenSTL-mmnist_predrnnv2_one_ep200

## Resumen

OpenSTL-mmnist_predrnnv2_one_ep200 es un checkpoint de predicción espacio-temporal entrenado con la arquitectura PredRNN.V2 dentro del framework de benchmarking OpenSTL. Lo publica el usuario dronefreak como espejo no oficial del peso original `mmnist_predrnnv2_one_ep200.pth` publicado por el equipo de OpenSTL (CAIRI AI Lab, Westlake University) en su release de GitHub. No es un modelo de lenguaje: es un modelo de visión por vídeo que predice los 10 fotogramas siguientes a partir de 10 fotogramas observados de secuencias Moving MNIST de 64x64 píxeles en escala de grises.

El modelo resuelve la tarea de forecasting espacio-temporal sobre un benchmark sintético controlado (Moving MNIST), lo que lo convierte en una pieza útil para validar y comparar arquitecturas recurrentes convolucionales frente a alternativas como SimVP, ConvLSTM o SwinLSTM. Con 23,86 millones de parámetros y 116,6 GFLOPs por inferencia, es un modelo compacto pensado para experimentación académica, no para producción comercial.

Su relevancia actual es la de servir como referencia reproducible: el autor verifica que la conversión a safetensors es bit-exacta, incluye el log de entrenamiento original y un loader (`openstl_hub.py`) que reconstruye la configuración estricta desde el log. Es, por tanto, un artefacto de investigación con trazabilidad completa, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (recurrente convolucional espacio-temporal, reimplementación de OpenSTL) |
| Parametros totales | 23.855.104 (23,86 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| FLOPs por inferencia | 116,6 G |
| FPS reportado | 52 |
| Tamano del repo | 0,2 GB |
| Entrenamiento | 200 épocas, schedule OneCycle |

## Arquitectura y entrenamiento

PredRNN.V2 es una red recurrente convolucional que mantiene dos estados ocultos: uno temporal, que se propaga entre pasos de tiempo, y otro espacial, que se propaga entre capas dentro del mismo paso. Esta doble circulación (la innovación central frente a ConvLSTM) permite modelar dependencias de largo plazo sin perder información espacial entre niveles. OpenSTL reimplementa el método original dentro de una API unificada de benchmarking, de modo que este checkpoint es la versión OpenSTL, no el código de los autores originales de PredRNN.V2.

El entrenamiento se realizó sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que rebotan dentro de un marco de 64x64. Se entrenó durante 200 épocas con schedule OneCycle. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de su origen sintético, ni si hubo técnicas de refinamiento posteriores (RLHF, DPO u otras), que en este dominio no aplican.

La innovación práctica del artefacto es de ingeniería de reproducibilidad: el autor incluye el log de entrenamiento original, reconstruye los hiperparámetros desde él, verifica carga estricta con OpenSTL v0.3.0, comprueba un forward pass en CPU y publica el SHA-256 de cada fichero. La conversión a safetensors es bit-idéntica al `.pth` original.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 observados, con resolución fija de 64x64 en escala de grises.
- Forecasting espacio-temporal sobre secuencias sintéticas de dígitos en movimiento.
- Modelado de dinámicas de movimiento continuo y oclusiones parciales entre dígitos.
- Inferencia determinista (no muestrea múltiples futuros; produce una única trayectoria predicha).
- Carga estricta y reproducible mediante `openstl_hub.load_openstl`.
- Ejecución en CPU y GPU (verificado forward pass en CPU).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo.

## Casos de uso

- Benchmarking de arquitecturas espacio-temporales: sirve como línea base PredRNN.V2 frente a SimVP, ConvLSTM, SwinLSTM u otros métodos de OpenSTL sobre el mismo split de Moving MNIST, con métricas MSE, MAE, SSIM y PSNR directamente comparables.
- Validación de pipelines de conversión de pesos: al ser un checkpoint pequeño con conversión safetensors bit-exacta verificada, es útil para probar herramientas de carga, serialización y despliegue sin arriesgar recursos.
- Docencia e investigación en predicción de vídeo: el dataset sintético y la resolución reducida permiten experimentar con arquitecturas recurrentes en una sola GPU consumer y con tiempos de iteración cortos.
- Pruebas de integración de OpenSTL: el loader `openstl_hub.py` y el `config.json` reconstruido permiten verificar que una instalación de OpenSTL v0.3.0 funciona correctamente antes de escalar a datasets reales.
- Estudio de dinámicas de oclusión y trayectorias: Moving MNIST contiene dígitos que se cruzan y se solapan, lo que permite analizar cómo el modelo maneja la desambiguación temporal en un entorno controlado.
- Reproducibilidad de resultados publicados: al incluir log y SHA-256, permite replicar las métricas reportadas (MSE 24,13; SSIM 0,9453) y auditar la cadena de custodia del checkpoint.

## Benchmarks y rendimiento

Resultados reportados en la model card, procedentes de la documentación de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 23,9 M | 116,6 G | 52 | 24,13 | 73,73 | 0,9453 | 23,21 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos de OpenSTL en este repositorio concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (23,86 M de parámetros ≈ 95 MB de pesos, más activaciones de la secuencia de 10 fotogramas a 64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobradamente suficientes. El cuello de botella no es la memoria sino el número de pasos recurrentes.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 o RTX 3050 portátiles.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`) y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput reportado: 52 FPS según la documentación de OpenSTL. La latencia por inferencia no se detalla, pero a 52 FPS el orden de magnitud es de decenas de milisegundos por muestra en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN.V2 (este checkpoint) | 23,86 M | 10 → 10 fotogramas 64x64 | Moving MNIST | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP (OpenSTL) | no disponible en esta ficha | 10 → 10 fotogramas 64x64 | Moving MNIST | Apache-2.0 | Release OpenSTL |
| ConvLSTM (OpenSTL) | no disponible en esta ficha | 10 → 10 fotogramas 64x64 | Moving MNIST | Apache-2.0 | Release OpenSTL |
| SwinLSTM (OpenSTL) | no disponible en esta ficha | 10 → 10 fotogramas 64x64 | Moving MNIST | Apache-2.0 | Release OpenSTL |

No se dispone en la información proporcionada de los recuentos de parámetros ni de las métricas exactas de los métodos alternativos, por lo que la comparación cuantitativa detallada queda como no disponible. Para una comparación rigurosa debe consultarse la tabla completa del paper de OpenSTL (NeurIPS 2023 Datasets and Benchmarks).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST sintético; no generaliza a vídeo real, escenas naturales ni otras resoluciones.
- Resolución y formato fijos: solo acepta 10 fotogramas de 64x64 en escala de grises y devuelve exactamente 10 fotogramas; no admite otras longitudes ni tamaños sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta instrucciones ni diálogo.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas: al ser determinista, puede producir trayectorias suaves que no reflejan colisiones u oclusiones reales.
- Sesgos: hereda los sesgos de MNIST y del generador sintético de Moving MNIST (estilo de dígitos, distribución de velocidades y trayectorias).
- Licencia Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (MNIST y Moving MNIST) tienen sus propios términos, que pueden restringir ciertos usos; la model card lo advierte explícitamente.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; para citas académicas debe citarse el paper de OpenSTL y el paper original de PredRNN.V2.
- Las métricas no han sido re-evaluadas por el autor del espejo; se toman de la documentación de OpenSTL.
- No apto para producción comercial de predicción de vídeo real sin un reentrenamiento sustancial sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_predrnnv2_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper de OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código de OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
