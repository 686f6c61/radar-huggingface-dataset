# masahiroid/chronos-bolt-small-coreai

## Resumen

chronos-bolt-small-coreai es un checkpoint convertido del modelo de previsión de series temporales amazon/chronos-bolt-small, publicado por el usuario masahiroid. No se trata de un modelo de lenguaje: es un modelo de forecasting que genera 9 cuantiles (0,1 a 0,9) para un horizonte de 64 pasos futuros, con una ventana de contexto de hasta 2048 observaciones y sin tokenizador de texto. La conversión empaqueta los pesos originales en el formato `.aimodel` de Apple Core AI, permitiendo su ejecución en GPU bajo macOS.

El interés de esta ficha es acotado: es un artefacto de conversión reproducible, no un modelo nuevo. El autor mantiene explícitamente el baseline F32 (no es una cuantización de 4 bits), conserva la licencia apache-2.0 del modelo original y documenta un proceso de validación numérica frente a la implementación de referencia en PyTorch. El repositorio ocupa 0,2 GB y acumula 239 descargas.

Su relevancia práctica reside en la integración con el stack de Apple: permite desplegar un modelo de series temporales en macOS mediante el runtime `coreai` sin depender de PyTorch en producción. Para cualquier otra plataforma existen las variantes MLX, Core ML y GGUF publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder), segun tag del repositorio; modelo de previsión de series temporales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 2048 observaciones (forma de entrada fija `[1, 2048]` en el export Core AI) |
| Tipos de cuantizacion | F32 (baseline, no es cuantizacion de 4 bits); otras variantes en MLX, Core ML y GGUF |
| Idiomas soportados | no aplica (no tiene tokenizador de texto) |
| Licencia | apache-2.0 (pesos); MIT para el codigo de conversion/runtime |
| Formato de pesos | `.aimodel` (Apple Core AI); no es `.mlpackage` de Core ML |

## Arquitectura y entrenamiento

El modelo subyacente, amazon/chronos-bolt-small, es un transformer de tipo T5 adaptado a la previsión de series temporales. En lugar de generar texto, produce directamente una distribución predictiva: 9 cuantiles (0,1 a 0,9) para cada uno de los 64 pasos del horizonte. La entrada es una secuencia de observaciones numéricas de hasta 2048 posiciones, sin tokenización textual. La arquitectura "Bolt" de la familia Chronos se caracteriza por un enfoque de decodificación directa de cuantiles, más eficiente que la generación autorregresiva token a token de las primeras versiones de Chronos.

Este repositorio concreto no entrena nada: es una conversión del checkpoint original en la revisión `772f3d25d38aec6d914c8949dab4462e2d46f5d8`. El autor declara que no hay fine-tuning ni reemplazo de pesos, y que los derechos de autoría y licencia permanecen en los autores originales. La conversión se realizó con un entorno fijado (PyTorch 2.14.1, Transformers 4.57.3, coreai-torch 0.4.3) y se incluyen los scripts para reproducirla.

## Capacidades

- Previsión de series temporales univariadas con salida probabilística de 9 cuantiles (0,1 a 0,9).
- Horizonte de predicción fijo de 64 pasos futuros.
- Contexto de hasta 2048 observaciones históricas.
- Manejo de series con observaciones faltantes (los tests de validación incluyen un caso con huecos, rellenables con NaN en el padding izquierdo).
- Ejecución en GPU bajo macOS mediante el runtime `coreai` (probado con `coreai-core==1.0.0b3` en macOS 27.2).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No soporta visión ni audio.

## Casos de uso

- Previsión de demanda en macOS: integrar el modelo en una aplicación nativa para estimar ventas o consumo de las próximas 64 unidades temporales a partir de hasta 2048 observaciones históricas, aprovechando la ejecución en GPU local.
- Monitorización de métricas de infraestructura: predecir la evolución de latencia, CPU o tráfico con bandas de incertidumbre derivadas de los cuantiles 0,1 y 0,9, útil para alertas tempranas.
- Planificación financiera a corto plazo: generar intervalos de predicción para series de precios o volúmenes, donde la salida cuantílica permite cuantificar el riesgo mejor que una predicción puntual.
- Predicción de series industriales con datos incompletos: el soporte de NaN en la entrada permite alimentar sensores con lecturas faltantes sin imputación manual previa.
- Prototipado rápido en el ecosistema Apple: validar un pipeline de forecasting en un Mac con GPU antes de escalar a infraestructura mayor, gracias a la paridad numérica documentada frente a PyTorch.
- Investigación reproducible: usar los scripts de conversión incluidos para estudiar el proceso de exportación de modelos T5 a Core AI o para comparar la variante F32 con las versiones MLX, Core ML y GGUF del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de tarea en la informacion disponible. El autor solo documenta una validación de paridad numérica frente a la implementación original en PyTorch sobre 3 casos deterministas (tendencia más sinusoide, serie constante y serie con observaciones faltantes):

| Metrica | Valor |
|---|---|
| Diferencia absoluta maxima de salida | 3,8146973e-06 |
| Similitud coseno minima | 1 |
| Casos evaluados | 3 |

El propio autor advierte que estas son comprobaciones de paridad de conversión, no un benchmark de calidad ni de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,2 GB en F32, por lo que la huella de memoria es reducida.
- Plataforma probada: GPU bajo macOS 27.2 con el runtime `coreai-core==1.0.0b3`. No hay datos de ejecución en GPU NVIDIA, AMD ni en hardware móvil.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Despliegue: exclusivamente mediante el runtime de Apple Core AI (`AIModel.load` con `SpecializationOptions` y `ComputeUnitKind.gpu()`). Para otras plataformas existen las variantes MLX, Core ML y GGUF del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Horizonte | Formato | Licencia |
|---|---|---|---|---|---|
| chronos-bolt-small-coreai (este) | no disponible | 2048 observaciones | 64 pasos, 9 cuantiles | `.aimodel` (Core AI) | apache-2.0 |
| masahiroid/chronos-bolt-small-mlx | no disponible | contexto original maximo | 64 pasos, 9 cuantiles | MLX | apache-2.0 |
| masahiroid/chronos-bolt-small-coreml | no disponible | 2048 observaciones | 64 pasos, 9 cuantiles | `.mlpackage` (Core ML) | apache-2.0 |
| masahiroid/chronos-bolt-small-gguf | no disponible | contexto original maximo | 64 pasos, 9 cuantiles | GGUF | apache-2.0 |

Las cuatro variantes comparten pesos de origen y difieren únicamente en el formato de exportación y el runtime de destino. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- El export Core AI tiene forma de entrada fija `[1, 2048]` y batch 1; las series más cortas deben rellenarse por la izquierda con NaN.
- El horizonte queda fijado en 64 pasos; no es configurable en esta variante.
- La validación cubre solo 3 casos sintéticos; no hay evidencia publicada sobre calidad en dominios reales (finanzas, energía, retail).
- Versionado estricto: el autor no garantiza compatibilidad fuera del entorno probado (macOS 27.2, `coreai-core==1.0.0b3`, Python 3.14 para la validación).
- Licencia apache-2.0 en los pesos, con los términos upstream en `LICENSE`; el código de conversión es MIT. No se implica certificación de seguridad ni licencia comercial adicional.
- El repositorio no incluye fine-tuning ni entrenamiento nuevo; cualquier mejora de calidad debe buscarse en el modelo original de Amazon.
- Riesgo de alucinación en el sentido de predicciones mal calibradas fuera de la distribución de entrenamiento del modelo original; no hay métricas publicadas que lo cuantifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/masahiroid/chronos-bolt-small-coreai
- Modelo base: https://huggingface.co/amazon/chronos-bolt-small/tree/772f3d25d38aec6d914c8949dab4462e2d46f5d8
- Variante MLX: https://huggingface.co/masahiroid/chronos-bolt-small-mlx
- Variante Core ML: https://huggingface.co/masahiroid/chronos-bolt-small-coreml
- Variante GGUF: https://huggingface.co/masahiroid/chronos-bolt-small-gguf
