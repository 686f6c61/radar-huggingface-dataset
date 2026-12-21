# Extempo/sam2.1-small

## Resumen

SAM 2.1 Small es la variante pequena del modelo Segment Anything Model 2.1 de Meta AI, un sistema de segmentacion de imagenes y video guiado por prompts (puntos, cajas o mascaras). Esta ficha corresponde a una copia sin modificaciones del export a Core ML que Apple publico en `apple/coreml-sam2.1-small`, redistribuida por Extempo para que su aplicacion de macOS pueda descargarla desde sus ajustes y ofrecer la funcion "Clean Selection" (bordes limpios al seleccionar con lazo, caja o pincel sobre una imagen).

El modelo se distribuye en formato Core ML (`.mlpackage`) con pesos en FLOAT16 y se divide en tres submodelos: codificador de imagen, codificador de prompt y decodificador de mascaras. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja el peso reducido de la variante Small. No es un modelo de lenguaje: su unica tarea es la generacion de mascaras de segmentacion.

Su relevancia practica radica en que permite segmentacion de alta calidad en local sobre hardware Apple (Neural Engine y GPU de macOS) sin depender de la nube, lo que lo hace adecuado para herramientas de edicion de imagen, anotacion de datasets y pipelines de vision por computador en escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 (encoder de imagen + prompt encoder + mask decoder), exportado a Core ML |
| Parametros totales | no disponible (pesos FLOAT16: ~81,3 MB encoder + ~10,2 MB decoder + ~2,1 MB prompt encoder, ~93,6 MB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FLOAT16 (pesos en `weight.bin` de cada `.mlpackage`) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`, `weight.bin`, `model.mlmodel`, `Manifest.json`) |

## Arquitectura y entrenamiento

SAM 2.1 sigue la arquitectura de SAM 2 de Meta AI: un codificador de imagen que extrae caracteristicas, un codificador de prompt que procesa puntos, cajas o mascaras de entrada, y un decodificador de mascaras que produce la segmentacion final. En esta distribucion los tres componentes se empaquetan como `.mlpackage` independientes en FLOAT16, pensados para ejecutarse con Core ML en macOS (Neural Engine y GPU). El codificador de imagen es con diferencia el componente mas pesado (~81,3 MB de pesos), mientras que el decodificador (~10,2 MB) y el codificador de prompt (~2,1 MB) son ligeros, lo que permite reutilizar la codificacion de imagen y ejecutar el decodificador de forma interactiva.

El modelo original fue entrenado por Meta AI con el dataset SA-V (licencia CC BY 4.0). No se dispone en la informacion proporcionada de detalles sobre numero de tokens, composicion completa del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de segmentacion). La exportacion a Core ML corre a cargo de Apple y esta copia de Extempo es byte a byte identica al commit `883f5787eb0be35ce6965907a8bc1f5320a5a02e` de `apple/coreml-sam2.1-small`, verificado por SHA-256.

## Capacidades

- Segmentacion de imagenes guiada por prompts: puntos, cajas delimitadoras y mascaras.
- Generacion de mascaras de segmentacion (pipeline `mask-generation`).
- Segmentacion de video (SAM 2.1 esta disenado para imagen y video, aunque esta exportacion Core ML se orienta a imagen en la app de escritorio).
- Refinamiento interactivo de selecciones ("Clean Selection"): bordes limpios al seleccionar con lazo, caja o pincel.
- Ejecucion local en macOS mediante Core ML (Neural Engine / GPU), sin conexion a la nube.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Edicion de imagen en escritorio macOS: la app integra el modelo para limpiar bordes de selecciones hechas con lazo, caja o pincel, reutilizando la codificacion de imagen y ejecutando el decodificador de prompt de forma interactiva.
- Herramientas de recorte y eliminacion de fondo: el modelo genera mascaras precisas a partir de un punto o una caja, adecuadas para recortes de producto, retratos o fondos complejos.
- Anotacion de datasets de vision por computador: permite preetiquetar objetos con prompts simples y acelerar el etiquetado manual en herramientas de anotacion.
- Segmentacion en pipelines de vision en local: al ejecutarse en Core ML sobre hardware Apple, encaja en flujos de procesamiento de imagenes sin enviar datos a servidores externos.
- Automatizacion de tareas de seleccion en apps de diseno: integracion como componente de seleccion inteligente en editores graficos o herramientas de maquetacion.
- Prototipado de aplicaciones de vision en macOS: util para desarrolladores que quieran validar segmentacion interactiva en local antes de escalar a modelos mayores (SAM 2.1 Base o Large).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos FLOAT16 suman aproximadamente 93,6 MB, por lo que el modelo es muy ligero y cabe holgadamente en memoria unificada de cualquier Mac moderno.
- GPU recomendadas: hardware Apple con Neural Engine (Apple Silicon: M1, M2, M3, M4 y variantes Pro/Max/Ultra); no esta pensado para GPU NVIDIA, ya que el formato es Core ML.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama de entrada; en el ecosistema NVIDIA requeriria conversion previa desde Core ML.
- Opciones de despliegue: Core ML en macOS (Vision framework / Core ML runtime); no se distribuye en GGUF, safetensors ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Extempo/sam2.1-small (esta ficha) | no disponible (~93,6 MB en FLOAT16) | no aplica | Segmentacion de imagenes (Core ML) | Apache 2.0 | Hugging Face, formato Core ML |
| apple/coreml-sam2.1-small | no disponible | no aplica | Segmentacion de imagenes (Core ML) | Apache 2.0 | Hugging Face, formato Core ML |
| SAM 2.1 Small original (Meta AI) | no disponible | no aplica | Segmentacion de imagen y video | Apache 2.0 (dataset SA-V CC BY 4.0) | Repositorio facebookresearch/sam2 |
| SAM 2.1 Base / Large (Meta AI) | no disponible | no aplica | Segmentacion de imagen y video | Apache 2.0 | Repositorio facebookresearch/sam2 |

La diferencia principal frente al modelo original de Meta es el formato: esta copia esta exportada a Core ML para ejecucion local en macOS, mientras que el original se distribuye en PyTorch. Frente a las variantes Base y Large, la variante Small reduce el tamano de pesos a costa de precision, aunque no se dispone de cifras comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una copia sin modificaciones de `apple/coreml-sam2.1-small`; cualquier limitacion del modelo original aplica igualmente aqui.
- Modelo exclusivamente de vision: no genera texto, no razona y no soporta tool calling ni agentes.
- Formato Core ML: no es directamente utilizable en entornos Linux o con GPU NVIDIA sin conversion.
- Riesgo de mascaras imprecisas en objetos muy pequenos, oclusiones severas o escenas con muchos objetos similares (limitacion habitual de SAM, no cuantificada en la informacion disponible).
- No se dispone de datos de sesgos, evaluaciones de robustez ni benchmarks en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento SA-V tiene licencia CC BY 4.0, lo que conviene revisar segun el uso previsto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una copia de conveniencia para la app de Extempo, no un modelo mantenido de forma independiente.
- Se distribuye "as is", sin garantia, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Extempo/sam2.1-small
- Modelo base (Apple): https://huggingface.co/apple/coreml-sam2.1-small
- Repositorio original SAM 2.1 (Meta AI): https://github.com/facebookresearch/sam2
