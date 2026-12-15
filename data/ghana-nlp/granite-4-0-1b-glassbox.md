# Ghana-NLP/granite-4.0-1b-glassbox

## Resumen

Granite 4.0 1B Glass Box es una exportación a ONNX del modelo ibm-granite/granite-4.0-1b de IBM, preparada por Ghana-NLP para ejecutarse íntegramente en el navegador mediante onnxruntime-web (WebGPU o WebAssembly). No es un modelo nuevo: es un reempaquetado orientado a interpretabilidad que, además de la predicción del siguiente token, devuelve las tripas del modelo (log-probabilidades top-20, logit lens a lo largo de las 40 capas y mapas de atención del último token por capa y cabeza). 

El objetivo es alimentar Glass Box, un explicador interactivo del funcionamiento interno de un asistente de IA que muestra en vivo qué ocurre dentro del modelo sin necesidad de un servidor con GPU. El modelo base es un transformer híbrido MoE de IBM con 1B de parámetros y licencia Apache 2.0; esta build pesa 1,2 GB en el repositorio y aplica cuantización de 4 bits a los pesos MatMul y de 8 bits por fila a la tabla de vocabulario. 

Su relevancia es doble: por un lado, demuestra que un modelo de 1B puede ejecutarse y auditarse en el cliente; por otro, ofrece una herramienta docente y de depuración para inspeccionar cómo se forma una predicción capa a capa. No está pensado para producción de alta precisión, sino para ejemplos interactivos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite MoE hybrid (transformer híbrido con mezcla de expertos), 40 capas, 16 cabezas de atención |
| Parametros totales | 1B (modelo base ibm-granite/granite-4.0-1b) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (sin KV cache; cada paso relee el prompt completo, apto para ejemplos cortos) |
| Tipos de cuantizacion | MatMul a 4 bits (bloque de 32, simétrico); tabla de vocabulario a 8 bits por fila |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 20), ejecutable con onnxruntime-web |

## Arquitectura y entrenamiento

El modelo subyacente es ibm-granite/granite-4.0-1b, etiquetado en el repositorio como `granitemoehybrid`, lo que indica una arquitectura híbrida con mezcla de expertos. La exportación conserva 40 capas y 16 cabezas de atención, y expone el grafo con tres salidas adicionales calculadas sobre la última posición del prompt: `final_logprobs`/`final_ids` (top-20 de candidatos), `lens_logprobs`/`lens_ids` (logit lens, top-5 tras el embedding y tras cada una de las 40 capas) y `attention` con forma `[40, 16, seq]`.

El proceso de construcción se documenta en `pipeline/glassbox/export_web.py`: se envuelve el modelo PyTorch, se valida contra su propia salida, se exporta a ONNX opset 20 y se cuantizan los pesos MatMul a 4 bits (bloque de 32, simétrico) y la tabla de vocabulario a 8 bits por fila. No hay KV cache: cada paso relee el prompt completo, decisión deliberada para ejemplos interactivos breves. No se especifican en la información disponible detalles sobre datos de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva con predicción del siguiente token (top-20 con log-probabilidades).
- Interpretabilidad integrada: logit lens capa a capa (top-5 tras embedding y tras cada una de las 40 capas) y mapas de atención del último token por capa y cabeza.
- Ejecución en navegador con onnxruntime-web sobre WebGPU o WebAssembly, sin servidor GPU.
- Inspección de la evolución de la predicción a lo largo de la profundidad del modelo, útil para depuración y didáctica.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada (el modelo base podría tenerlas, pero esta build no las documenta).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Explicadores interactivos en el navegador: Glass Box muestra en vivo la predicción y las internals del modelo para ilustrar cómo un asistente llega a una respuesta, sin backend GPU.
- Educación y divulgación técnica: visualizar el logit lens capa a capa permite explicar cómo la representación del siguiente token se refina desde el embedding hasta la capa 40.
- Depuración de atención: los mapas `[40, 16, seq]` permiten inspeccionar qué tokens atiende el último paso en cada cabeza, útil para analizar sesgos de atención en prompts concretos.
- Prototipado de demos web sin infraestructura: al ejecutarse en WebGPU/WASM, se puede incrustar en una página estática para pruebas de concepto de asistentes.
- Investigación sobre interpretabilidad reproducible: al fijar cuantización y exportación, otros grupos pueden reproducir los mismos mapas de logit lens y atención sobre prompts de prueba.
- Validación de pipelines de exportación ONNX: sirve como referencia de un flujo completo PyTorch → ONNX opset 20 → cuantización 4/8 bits → onnxruntime-web con verificación contra el modelo original.
- Análisis de calibración de confianza: comparar las log-probabilidades top-20 del modelo cuantizado con las del modelo completo en prompts de prueba para medir el desplazamiento introducido por la compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad frente al modelo de precisión completa: en prompts de prueba con predicciones confiadas coinciden (por ejemplo, "The capital of Ghana is" → " Acc", 95% en el modelo completo frente a 88% en esta build), la correlación de patrones de atención es de aproximadamente 0,99 y el logit lens coincide con el top-1 del modelo completo en el 54–85% de las capas, con mayores discrepancias en las capas iniciales ruidosas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,2 GB en disco; al ejecutarse en navegador consume memoria del cliente (GPU vía WebGPU o RAM/CPU vía WebAssembly), sin necesidad de VRAM dedicada en servidor.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta acelerada; en su defecto, WebAssembly sobre CPU.
- Cabe en GPUs de consumo: sí, al ser un modelo de 1B cuantizado a 4 bits en MatMul y 8 bits en vocabulario, es apto para equipos de consumo con WebGPU.
- Opciones de despliegue: onnxruntime-web (WebGPU o WebAssembly); no se documentan otras rutas de despliegue en la información proporcionada.
- Latencia y throughput: no disponibles; la ausencia de KV cache implica que cada token relee el prompt completo, lo que limita su uso a ejemplos cortos e interactivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Granite 4.0 1B Glass Box (este) | 1B | no disponible | ONNX (onnxruntime-web) | Apache 2.0 | Interpretabilidad en navegador |
| ibm-granite/granite-4.0-1b | 1B | no disponible | PyTorch/safetensors (no confirmado) | Apache 2.0 | Modelo base de propósito general |
| Alternativas de 1B para navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su propio modelo base: misma arquitectura y licencia, pero el base no expone logit lens ni mapas de atención y no está empaquetado para onnxruntime-web. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits (MatMul) y 8 bits (vocabulario) desplaza las probabilidades: cuando el modelo duda, el orden de candidatos poco probables puede cambiar.
- El logit lens solo coincide con el top-1 del modelo completo en el 54–85% de las capas; las capas iniciales son ruidosas y no deben interpretarse como predicciones fiables.
- No hay KV cache: cada paso relee el prompt completo, por lo que no es adecuado para generaciones largas ni conversaciones multi-turno extensas.
- No se documentan idiomas soportados ni capacidades de tool calling, agentes o multilingüismo en esta build.
- Es un reempaquetado de terceros (Ghana-NLP) del modelo de IBM; conviene verificar la fidelidad frente al original si se usa con fines de investigación.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero el autor del repositorio no ofrece garantías adicionales.
- Riesgo de alucinación inherente al modelo base de 1B; no se han publicado evaluaciones de seguridad o sesgos en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ghana-NLP/granite-4.0-1b-glassbox
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Proyecto Glass Box: https://github.com/Lagyamfi/glass-box
