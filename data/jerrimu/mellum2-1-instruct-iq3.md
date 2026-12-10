# jerrimu/Mellum2.1-Instruct-IQ3

## Resumen

Mellum2.1-Instruct-IQ3 es una cuantización GGUF en formato IQ3_M del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct-MTP, publicada por el usuario jerrimu. Se trata de un modelo de arquitectura Mixture of Experts (MoE) orientado a código, con 12B parámetros totales y 2,5B activos, que conserva la capa MTP (Multi-Token Prediction) del modelo original para permitir decodificación especulativa en motores que la soportan. La cuantización se ha generado con una importance matrix calculada sobre 400 fragmentos de texto de calibración centrados en código, lo que preserva mejor la calidad en tareas de programación que una cuantización genérica.

El interés principal de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 12B en hardware muy limitado: el autor la ha optimizado explícitamente para "ministrata-1034", una GPU de portátil AMD RDNA2 de 4 GB (RX 6500M, gfx1034), y reporta métricas medidas en ese entorno con el motor PolyStrata a 64k de contexto. Esto la convierte en una opción relevante para desarrolladores con equipos de gama baja que quieran un modelo especializado en código con ventana de contexto amplia.

El archivo principal ocupa 6,22 GB, lo que excede los 4 GB de VRAM de la GPU objetivo y obliga a descargar parte de las capas a RAM del sistema (el autor reporta 14 GB de RAM en su equipo de pruebas). La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con capa MTP (Multi-Token Prediction) integrada en el archivo |
| Parametros totales | 12B (modelo base); el dato de safetensors del repo (20.480.012) no es coherente con el nombre del modelo y se considera no fiable |
| Parametros activos | 2,5B |
| Longitud de contexto | 64k tokens (según pruebas del autor con PolyStrata) |
| Tipos de cuantizacion | IQ3_M (3 bits, con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo Mellum2.1-Instruct-MTP-IQ3_M-imat.gguf, 6,22 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 12B parámetros totales y 2,5B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 2,5B pese a la capacidad total de 12B. Incorpora una capa MTP (Multi-Token Prediction) que el autor de la cuantización ha conservado en el archivo GGUF, de modo que los motores compatibles pueden usarla para decodificación especulativa y aumentar el throughput. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de esta publicación concreta es la importance matrix: se calculó sobre 400 fragmentos de texto de calibración centrados en código (archivo imatrix-mellum21-instruct-code.gguf, 82 MB), lo que ajusta la cuantización a 3 bits para minimizar la pérdida de calidad en tareas de programación. El resultado es un GGUF de 6,22 GB que, según el autor, mantiene un rendimiento razonable en HumanEval y GSM8K a pesar de la compresión agresiva.

## Capacidades

- Generación de código: especialización principal del modelo, reforzada por la calibración de la importance matrix sobre texto de código.
- Razonamiento matemático: evaluado por el autor con GSM8K (60 problemas), con resultado de 58 aciertos.
- Tool calling / function calling: el autor reporta 16 llamadas a herramientas correctas sobre 16 en su evaluación corta.
- Decodificación especulativa mediante la capa MTP conservada en el archivo, en motores que la soporten.
- Ventana de contexto larga de hasta 64k tokens, útil para repositorios y conversaciones extensas.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia de código en portátiles con GPU AMD de gama baja: el modelo está optimizado para una RX 6500M de 4 GB con 14 GB de RAM, por lo que permite autocompletado y generación de código local sin depender de la nube en equipos modestos.
- Revisión y refactorización de repositorios: con 64k de contexto se pueden cargar varios archivos de un proyecto y pedir cambios coherentes entre ellos, algo viable gracias al prefill de 591 tok/s medido a 32k.
- Generación de tests unitarios y documentación: el modelo puede producir pruebas y docstrings a partir de funciones existentes, integrándose en un pipeline local de CI para pre-commit hooks.
- Agentes de código con tool calling: los 16/16 en llamadas a herramientas reportados lo hacen adecuado para flujos de agente que invocan compiladores, linters o APIs.
- Prototipado rápido en entornos sin GPU dedicada: al ser GGUF, puede ejecutarse con llama.cpp u Ollama en CPU, aunque con latencia mayor.
- Educación y experimentación con MoE: sirve para estudiar el comportamiento de un MoE de 12B/2,5B activos en hardware de consumo y comparar cuantizaciones IQ3_M frente a otras.
- Procesamiento de documentación técnica extensa: la ventana de 64k permite resumir manuales o especificaciones largas en una sola pasada.

## Benchmarks y rendimiento

Evaluaciones cortas reportadas por el autor en RX 6500M 4 GB + Ryzen 5 7535HS, 14 GB RAM, motor PolyStrata:

| Prueba | Muestras | Resultado |
|---|---|---|
| HumanEval | 40 | 37 correctos |
| GSM8K | 60 | 58 correctos |
| Tool calls | 16 | 16 correctos |

Rendimiento de inferencia medido:

| Contexto | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|
| 32k tokens | 591 | 56 |
| 61k tokens | 477 | 48 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 6,22 GB; con una GPU de 4 GB es necesario descargar capas a RAM del sistema (el autor usa 14 GB de RAM). Para mantener todo en VRAM se recomienda al menos 8 GB.
- GPU recomendadas: RX 6500M (objetivo del autor, gfx1034), cualquier GPU RDNA2 con 4 GB o más; en NVIDIA, RTX 3060 12 GB o superior para evitar offload.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más sin offload; en 4 GB funciona con offload parcial a RAM.
- Opciones de despliegue: PolyStrata (motor usado por el autor, con soporte MTP y 64k de contexto), llama.cpp, Ollama; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: 56 tok/s de decode a 32k y 48 tok/s a 61k en el hardware de referencia; el prefill cae de 591 a 477 tok/s al pasar de 32k a 61k.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mellum2.1-Instruct-IQ3 (esta ficha) | 12B | 2,5B | 64k | Apache-2.0 | GGUF IQ3_M |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct-MTP | 12B | 2,5B | no disponible | Apache-2.0 | safetensors |
| Otras cuantizaciones del mismo base | 12B | 2,5B | no disponible | Apache-2.0 | GGUF (varios) |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento se limita a los resultados del propio autor.

## Limitaciones y advertencias

- La cuantización IQ3_M a 3 bits introduce pérdida de calidad respecto al modelo base en precisión numérica y fidelidad de código; los benchmarks del autor son de muestra pequeña (40, 60 y 16 ejemplos) y no tienen significación estadística robusta.
- El dato de parámetros totales de safetensors (20.480.012) es inconsistente con el nombre del modelo (12B) y probablemente erróneo; conviene verificar contra el modelo base.
- El archivo de 6,22 GB no cabe en la GPU de 4 GB para la que está optimizado, por lo que el rendimiento depende del ancho de banda de la RAM del sistema y del offload.
- No se especifican idiomas soportados; el comportamiento multilingüe es desconocido y podría degradarse fuera del inglés.
- Riesgo de alucinación inherente a modelos de 12B, agravado por la cuantización a 3 bits en tareas de razonamiento complejo.
- La capa MTP solo aporta ventaja en motores que la soportan (PolyStrata); en llama.cpp u Ollama se ignora.
- Licencia Apache-2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del modelo cuantizado.
- El modelo tiene 109 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/jerrimu/Mellum2.1-Instruct-IQ3
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct-MTP
