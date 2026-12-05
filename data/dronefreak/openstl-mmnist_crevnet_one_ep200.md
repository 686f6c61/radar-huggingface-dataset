# dronefreak/OpenSTL-mmnist_crevnet_one_ep200

## Resumen

Este repositorio contiene un checkpoint de CrevNet para predicción espacio-temporal de vídeo, entrenado sobre el benchmark Moving MNIST en la tarea de predecir 10 fotogramas a partir de 10 fotogramas de entrada. No es un modelo de lenguaje: es una red neuronal convolucional recurrente de aproximadamente 5 millones de parámetros que genera fotogramas futuros de secuencias de dígitos en movimiento a resoluciones de 64x64 píxeles en escala de grises. El checkpoint es un espejo no oficial del peso `mmnist_crevnet_one_ep200.pth` publicado en el release `mmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track de datasets y benchmarks de NeurIPS 2023.

La relevancia de este artefacto es doble. Por un lado, sirve como referencia reproducible de un método clásico de predicción espacio-temporal dentro del ecosistema OpenSTL, que agrupa y estandariza decenas de arquitecturas bajo una misma interfaz de evaluación. Por otro, el autor del espejo ha convertido los pesos a `safetensors` de forma bit-exacta y ha añadido un cargador (`openstl_hub.py`) que reconstruye la configuración a partir del log de entrenamiento original, lo que facilita la verificación y el uso sin depender del fichero `.pth`.

El modelo está pensado exclusivamente para investigación y experimentación con datos sintéticos. No soporta texto, código, tool calling ni ninguna capacidad generativa de propósito general. Su interés práctico se limita a la reproducción de resultados, la comparación de métodos de predicción de vídeo y la docencia sobre arquitecturas recurrentes convolucionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CrevNet (convolucional recurrente, reimplementación de OpenSTL) |
| Parámetros totales | 4.997.956 (5,00 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 8 x 1 x 64 x 64 (T x C x H x W) |
| Tipos de cuantización | no disponible (pesos en safetensors y `.pth`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

CrevNet es una arquitectura convolucional recurrente diseñada para predicción de vídeo. En OpenSTL se reimplementa como un codificador convolucional que procesa la secuencia de entrada y un módulo recurrente que propaga el estado entre pasos temporales para generar los fotogramas futuros. El checkpoint aquí publicado corresponde a la variante configurada para Moving MNIST con una entrada declarada de 8 x 1 x 64 x 64 y una salida de 12 x 1 x 64 x 64, según la model card. La tarea nominal es 10 → 10 fotogramas, aunque la forma de entrada/salida documentada difiere de esos conteos; conviene revisar el `config.json` y el log antes de asumir una correspondencia directa.

El entrenamiento se realizó durante 200 épocas con un scheduler OneCycle sobre Moving MNIST, un dataset sintético generado a partir de dígitos MNIST en movimiento (Srivastava et al., ICML 2015). No se documenta el número exacto de tokens ni composición detallada del dataset más allá de esa fuente. No hay información sobre RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de predicción de vídeo. La innovación técnica destacable es la propia integración en OpenSTL: una interfaz común de carga y evaluación que permite comparar CrevNet con otras arquitecturas bajo las mismas condiciones.

Un detalle crítico documentado por el autor del espejo es que el checkpoint original lee el clip completo de 20 fotogramas y debe ejecutarse con lotes de tamaño 16. Además, CrevNet llama internamente a `.cuda()`, por lo que el cargador proporcionado envuelve la inferencia en un contexto `cuda_to_cpu()` para permitir ejecución en CPU.

## Capacidades

- Predicción de fotogramas futuros en secuencias de vídeo sintéticas de Moving MNIST (dígitos en movimiento, 64x64, escala de grises).
- Generación de secuencias espacio-temporales condicionada a un clip de entrada, con salida de varios fotogramas.
- Evaluación reproducible mediante métricas estándar de predicción de vídeo (MSE, MAE, SSIM, PSNR).
- Integración con el framework OpenSTL v0.3.0 para carga estricta y forward pass en CPU o GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni ninguna modalidad fuera del vídeo sintético.

## Casos de uso

- Reproducción de resultados de investigación: cargar el checkpoint con `openstl_hub.py` y verificar las métricas publicadas (MSE 30,15, MAE 86,28, SSIM 0,9350) sobre Moving MNIST para validar pipelines experimentales.
- Comparación de arquitecturas de predicción de vídeo: usar este CrevNet como línea base frente a otros métodos de OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) bajo la misma interfaz y el mismo dataset.
- Docencia sobre modelos recurrentes convolucionales: ilustrar cómo un estado recurrente propaga información temporal en secuencias sintéticas de bajo coste computacional.
- Pruebas de integración de `safetensors`: el round trip bit-exacto y la carga estricta sirven como caso de test para herramientas de conversión y verificación de pesos.
- Experimentos de bajo presupuesto: con 5 M de parámetros y entradas de 64x64, el modelo cabe en cualquier GPU consumer e incluso en CPU, lo que permite iterar rápido en entornos limitados.
- Desarrollo de demos de predicción de vídeo: generar fotogramas futuros de dígitos en movimiento para prototipos visuales o material divulgativo, siempre con datos sintéticos.
- Validación de pipelines de inferencia en CPU: el contexto `cuda_to_cpu()` permite ejecutar el forward pass sin GPU, útil en CI o entornos sin acelerador.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del espejo):

| Configuración | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 épocas | 5,0 M | 270,7 G | 10 | 30,15 | 86,28 | 0,9350 | no disponible |

No se han publicado resultados comparativos adicionales en la información disponible. El valor de PSNR no aparece en la tabla original.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para lotes pequeños; el modelo tiene 5 M de parámetros y entradas de 64x64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobradas para esta carga. El cuello de botella es la recurrencia, no la memoria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Ejecución en CPU: posible mediante el contexto `cuda_to_cpu()` del cargador, aunque CrevNet invoca `.cuda()` internamente y requiere ese envoltorio.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0, `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 10 FPS según la documentación de OpenSTL; no se dispone de medidas adicionales de latencia por lote.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrevNet (este checkpoint) | 5,0 M | 8 x 1 x 64 x 64 | Moving MNIST 10→10 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros métodos OpenSTL (SimVP, PredRNN, ConvLSTM) | no disponible en la información | no disponible | Predicción espacio-temporal | Apache-2.0 (OpenSTL) | Release `mmnist-weights` de OpenSTL |
| Modelos de predicción de vídeo de propósito general | no disponible | no disponible | Predicción de vídeo real | variable | no disponible |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas concretas en la información proporcionada. La comparación más directa es con el resto de checkpoints del release `mmnist-weights` de OpenSTL, que comparten dataset y protocolo de evaluación.

## Limitaciones y advertencias

- El modelo solo funciona con Moving MNIST: dígitos en movimiento, 64x64, escala de grises. No generaliza a vídeo real ni a otras resoluciones sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones. Cualquier uso en esos dominios es inválido.
- El checkpoint original lee el clip completo de 20 fotogramas y exige lotes de tamaño 16; ignorar esta restricción provoca errores o resultados incorrectos.
- CrevNet llama internamente a `.cuda()`, por lo que la ejecución en CPU requiere el envoltorio `cuda_to_cpu()` del cargador; sin él, el forward pass falla en entornos sin GPU.
- Las métricas publicadas proceden de la documentación de OpenSTL y no han sido re-medidas por el autor del espejo; deben tratarse como referencia, no como validación independiente.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL, y el autor puede solicitar cambios o retirada.
- La licencia Apache-2.0 cubre el código y los pesos de OpenSTL, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos, que pueden restringir ciertos usos.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de lo esperable en un modelo sintético de predicción de vídeo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción nula y ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_crevnet_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Moving MNIST (Srivastava et al., ICML 2015): no disponible en la información proporcionada
