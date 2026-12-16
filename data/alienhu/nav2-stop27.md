# AlienHu/nav2-stop27

## Resumen

`AlienHu/nav2-stop27` es un conjunto de checkpoints de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-4B`, orientado a navegacion visual-lenguaje (visual-language navigation) en el entorno de navegacion ROS 2 Nav2. No es un modelo de proposito general, sino un artefacto de investigacion que anade al backbone de Qwen3.5-4B tres cabezas especificas: un clasificador independiente de STOP, 27 puntuaciones de calor (heat scores) para endpoints de navegacion y predicciones de cuatro pasos F/L/R/S (forward, left, right, stop) por cada endpoint.

El modelo se entrena con 648.572 ventanas expertas originales, excluyendo 100.000 ventanas de correccion, y anade 116.228 exposiciones de acciones especificas por punto, totalizando 764.800 exposiciones por epoca en 1.195 actualizaciones. El repositorio publica checkpoints intermedios en las actualizaciones 1, 200, 400, 600, 800, 1000 y 1195, seleccionando el final por numero de actualizacion y no por rendimiento en validacion.

Es relevante como ejemplo de adaptacion de un LLM multimodal a una tarea de robotica concreta mediante LoRA y cabezas auxiliares, pero debe tratarse como un artefacto experimental: el propio autor indica que no se ha evaluado el rendimiento en navegacion en bucle cerrado y que el umbral por defecto de STOP (0,5) aun requiere calibracion sobre datos de validacion independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-4B con cabezas auxiliares (STOP, heat, accion) |
| Parametros totales | No disponible (el repo pesa 14,3 GB, incluyendo estado del optimizador) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con adaptadores LoRA, cabezas y metadatos de entrenamiento |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) y le anade adaptadores LoRA de lenguaje, una cabeza de navegacion, una proyeccion de entrada y una cabeza STOP independiente. Cada checkpoint incluye ademas el estado del optimizador y metadatos de entrenamiento. La carga requiere el modelo base Qwen3.5-4B y el codigo Stop27 correspondiente; los checkpoints anteriores de dos cabezas no incluyen esta rama STOP.

El entrenamiento usa 648.572 ventanas expertas originales (excluyendo 100.000 ventanas de correccion) mas 116.228 exposiciones de acciones especificas por punto, lo que da 764.800 exposiciones por epoca procesadas en 1.195 actualizaciones con un batch efectivo fijo de 640 distribuido en cuatro GPU. El objetivo STOP vale 1 cuando el experto ejecuta S en las siguientes cuatro acciones; hay 30.752 ventanas positivas y 617.820 negativas. Las 19 ventanas terminales sin etiqueta de accion por punto siguen supervisando el clasificador STOP independiente. Las exposiciones de accion especificas por punto supervisan solo su accion seleccionada, con las perdidas de heat y STOP enmascaradas.

En inferencia, la puntuacion STOP se calcula como `sigmoid(logit - log(pos_weight))` con un peso positivo de referencia de 4 y coeficiente de perdida 1. Por encima del umbral seleccionado, la decodificacion solo admite secuencias del catalogo que contienen S; por debajo, solo secuencias sin S. El ranking de candidatos combina el log-score de heat del endpoint y la log-probabilidad media de acciones validas. El entorno de entrenamiento usa Python 3.12, PyTorch 2.6.0+cu124, torchvision 0.21.0+cu124, transformers 5.20.2, fla-core 0.4.0, einops 0.8.1 y causal-conv1d 1.5.0.post8.

## Capacidades

- Prediccion de navegacion visual-lenguaje: 27 puntuaciones de heat para endpoints de navegacion.
- Clasificacion binaria independiente de STOP (ejecutar S en las siguientes cuatro acciones).
- Prediccion de cuatro pasos de accion F/L/R/S (forward, left, right, stop) por cada endpoint.
- Decodificacion restringida por umbral STOP: admite solo secuencias con o sin S segun la puntuacion.
- Ranking de candidatos combinando heat log-score y log-probabilidad media de acciones validas.
- Adaptacion LoRA sobre el backbone de lenguaje Qwen3.5-4B, con proyeccion de entrada para las entradas visuales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso generico ni multilingueismo mas alla del ingles.

## Casos de uso

- Investigacion en navegacion visual-lenguaje: el modelo sirve como punto de partida para experimentos de navegacion basada en instrucciones en entornos Nav2, gracias a sus 27 heat scores de endpoint y predicciones F/L/R/S por endpoint.
- Estudio de integracion LoRA + cabezas auxiliares en LLM: util como referencia de como anadir cabezas de tarea especifica (STOP, heat) a un backbone Qwen3.5-4B sin reentrenar el modelo completo.
- Analisis de calibracion de umbrales de parada: el clasificador STOP independiente y su formula `sigmoid(logit - log(pos_weight))` permiten estudiar el efecto del umbral 0,5 sobre la tasa de falsos positivos y negativos en datos de validacion.
- Generacion de candidatos de trayectoria en bucle abierto: los 27 heat scores y las predicciones F/L/R/S permiten generar y rankear secuencias candidatas para evaluacion offline frente a trayectorias expertas.
- Reproduccion de pipelines de entrenamiento: el repositorio incluye `training-config.json`, `training-changes.patch` y hashes SHA256 de manifiestos, lo que facilita reproducir el entrenamiento con 764.800 exposiciones y batch efectivo 640.
- Evaluacion de seguridad de parada en robotica: la rama STOP permite medir si el modelo identifica correctamente ventanas donde el experto ejecuta S en las siguientes cuatro acciones (30.752 positivas frente a 617.820 negativas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento en navegacion en bucle cerrado no ha sido evaluado y que ningun checkpoint se ha seleccionado por rendimiento en el conjunto de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 14,3 GB, pero incluye estado del optimizador y checkpoints intermedios; el peso real de inferencia no se detalla.
- GPU recomendadas: no disponible. El entrenamiento uso cuatro GPU con batch efectivo 640, pero no se especifica el modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. La carga requiere el modelo base Qwen3.5-4B y el codigo Stop27 del repositorio `WaltzZ105/nav2-stop27`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (navegacion visual-lenguaje con cabezas STOP y heat sobre un LLM) en la informacion disponible.

## Limitaciones y advertencias

- El rendimiento en navegacion en bucle cerrado no ha sido evaluado.
- El umbral por defecto de STOP (0,5) aun necesita calibracion sobre datos de validacion independientes.
- Ningun checkpoint se ha seleccionado por rendimiento en validacion; la seleccion es por numero de actualizacion.
- Las etiquetas temporales de STOP del experto no establecen exito dentro del radio del objetivo de navegacion.
- La geometria del catalogo no establece seguridad frente a colisiones en la escena.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Solo se declara soporte de ingles.
- La carga requiere el modelo base Qwen3.5-4B y el codigo Stop27; los checkpoints anteriores de dos cabezas no incluyen la rama STOP.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/AlienHu/nav2-stop27
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo: https://github.com/WaltzZ105/nav2-stop27/tree/cd3e2026c6a7ad7f22faf7f4c43bb8978ad72e68
- Dataset: https://huggingface.co/datasets/WaltzZ105/nav2-expert-chunk4-20261211/tree/c667440f0e37a401ebabda4552bf335af0468b7a
