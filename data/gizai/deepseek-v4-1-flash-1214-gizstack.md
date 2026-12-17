# gizai/DeepSeek-V4.1-Flash-1214-GizStack

## Resumen

DeepSeek-V4.1-Flash-1214-GizStack es una conversión cuantizada en precisión mixta del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario gizai para el motor de inferencia GizStack. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de solo texto: omite el codificador de visión del modelo base y conserva los 384 expertos enrutados por capa, con pesos de experto en 2 bits, otros pesos seleccionados en FP4 y la cabeza de salida en FP8. El paquete completo ocupa 356,9 GB en disco, con dos ficheros safetensors principales que suman 352,9 GB y un conjunto opcional de pesos draft de 4,0 GB para decodificación especulativa.

La relevancia de esta ficha radica en que ilustra un patrón de despliegue poco habitual: un modelo MoE de gran tamaño servido en una única GPU de consumo (RTX 5090 de 32 GB) apoyándose en memoria de sistema (249 GiB de RAM) y en un runtime propietario. El modelo base pertenece a la familia DeepSeek V4.1 y la conversión mantiene la licencia MIT del original, lo que facilita su uso comercial, aunque el formato de pesos es incompatible con los cargadores estándar (Transformers, vLLM, llama.cpp) y exige el CLI Giz 0.3.6 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 384 expertos enrutados por capa; transformer de solo texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--context 16384` |
| Tipos de cuantizacion | Precisión mixta: expertos enrutados en 2 bits, otros pesos seleccionados en FP4, cabeza de salida en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato GizStack (dos ficheros principales: 150,1 GB y 202,8 GB) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del base DeepSeek-V4.1-Flash-1214, no un entrenamiento nuevo. La arquitectura es de tipo Mixture-of-Experts con 384 expertos enrutados por capa, según indica la model card. La conversión aplica precisión mixta por tensor: los pesos de los expertos enrutados se almacenan en 2 bits, un subconjunto de otros pesos en FP4 y la cabeza de salida en FP8. El codificador de visión del modelo base se ha eliminado, por lo que el resultado es estrictamente de texto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento, ya que la model card no los detalla.

La innovación técnica destacable de este paquete no está en el entrenamiento sino en el formato de pesos y el motor de ejecución: GizStack permite cargar un MoE de este tamaño repartiendo la inferencia entre VRAM y memoria de sistema, algo que los cargadores convencionales no hacen con estos pesos. El repositorio incluye además pesos draft opcionales (4,0 GB) para decodificación especulativa, aunque las pruebas publicadas indican que activarla degrada el rendimiento en la configuración medida.

## Capacidades

- Generación de texto conversacional y de prosa, con plantilla de chat incluida en el repositorio.
- Generación de código, con rendimiento medido en el benchmark de carga de trabajo "Code" (53,5 tokens/s en decodificación).
- Generación de JSON estructurado, con la tasa de decodificación más alta de las cuatro cargas medidas (60,8 tokens/s).
- Procesamiento de prompts largos: 2.407 tokens de entrada procesados a 594 tokens/s (TTFT de 4,05 s).
- Servicio concurrente: el motor soporta múltiples slots (`--slots 32`) con procesamiento por lotes.
- Capacidad multimodal: no disponible; el codificador de visión se omite explícitamente y el arranque de ejemplo usa `--no-vision`.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con una ventana configurable de 16.384 tokens y una latencia de primer token de 753 ms en carga de chat, adecuada para respuestas interactivas.
- Generación de código asistida en IDE: la carga de trabajo de código alcanza 53,5 tokens/s en decodificación, suficiente para autocompletado y generación de funciones en un flujo de desarrollo individual.
- Producción de JSON estructurado para integraciones: con 60,8 tokens/s y un TTFT de 948 ms, el modelo es apto para extracción de datos y rellenado de esquemas en pipelines internos.
- Procesamiento por lotes de documentos: con 32 slots concurrentes el motor sostiene 84 tokens/s agregados, útil para tareas de resumen o clasificación en segundo plano donde la latencia por petición no es crítica.
- Análisis de prompts largos en una sola máquina: 2.407 tokens de entrada a 594 tokens/s permiten resumir o responder sobre documentos extensos sin infraestructura de servidor dedicada.
- Prototipado e investigación en una estación de trabajo: al ejecutarse en una RTX 5090 con RAM de sistema, permite evaluar un MoE de gran tamaño sin clúster, siempre que se acepte el runtime propietario.
- Evaluación comparativa de cuantizaciones: el paquete sirve como referencia para estudiar el impacto de 2 bits en expertos y FP4/FP8 en el resto de pesos sobre calidad y velocidad.

## Benchmarks y rendimiento

Los datos siguientes son autoinformados por el autor en GizBench, con una RTX 5090 (32 GB, límite de 400 W), PCIe 5.0 x16, Ryzen 9 9950X y 249 GiB de RAM de sistema. Cada fila es una ejecución sobre servidor caliente, sin contar el arranque.

| Carga | Tokens entrada | Tokens salida | TTFT | Decodificación (tokens/s) | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Chat | 53 | 392 | 753 ms | 46,5 | 9,16 s |
| Prosa | 47 | 512 | 596 ms | 51,1 | 10,60 s |
| Código | 42 | 512 | 686 ms | 53,5 | 10,23 s |
| JSON | 57 | 512 | 948 ms | 60,8 | 9,36 s |

Con un prompt de 2.407 tokens, el primer token llegó en 4,05 s (594 tokens/s de entrada incluyendo sobrecarga). El servidor informó de cero tokens de entrada en caché en las cinco ejecuciones.

Rendimiento concurrente con `--slots 32 --rows 2048` y límite de 256 tokens de salida por petición:

| Peticiones | Tokens salida | Tiempo total | TTFT mediana | Lote (tokens/s) | Tasa por petición |
|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 11,60 s | 938 ms | 44,1 | 22,1 |
| 4 | 1.024 | 17,41 s | 989 ms | 58,8 | 14,7 |
| 8 | 2.048 | 31,45 s | 1.314 ms | 65,1 | 8,1 |
| 32 | 8.064 | 96,00 s | 2.146 ms | 84,0 | 2,6 |

Con decodificación especulativa de hasta cuatro tokens draft, el rendimiento de chat bajó a 32,5 tokens/s. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090 según la configuración probada; el motor reparte la inferencia entre GPU y memoria de sistema, por lo que la VRAM sola no determina la viabilidad.
- Memoria de sistema: 249 GiB de RAM en la configuración de referencia; el requisito mínimo no está medido.
- Almacenamiento: 356,9 GB para el paquete completo más espacio temporal, sobre SSD rápido.
- GPU recomendadas: RTX 5090 (32 GB) es la única configuración verificada; otras GPU no están validadas.
- Cabe en GPU de consumo: sí, en RTX 5090, pero solo con el motor GizStack y suficiente RAM de sistema.
- Opciones de despliegue: exclusivamente Giz CLI 0.3.6 o superior con el motor GizStack; Transformers, vLLM y llama.cpp no pueden leer estos pesos directamente. El servidor expone una API compatible con OpenAI.
- Latencia y throughput estimados: TTFT de 596-948 ms en cargas cortas, 4,05 s con 2.407 tokens de entrada; decodificación de 46,5 a 60,8 tokens/s en petición única y hasta 84 tokens/s agregados con 32 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GizStack | no disponible (MoE, 384 expertos/capa) | no disponible (ejemplo con 16.384) | 46,5-60,8 tokens/s en RTX 5090 con 249 GiB RAM | MIT | HF, requiere GizStack |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | HF |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparación se limita al modelo base y a la propia conversión.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los pesos solo se cargan con Giz CLI 0.3.6 o superior y el motor GizStack; no hay soporte en Transformers, vLLM ni llama.cpp.
- Requisito de memoria poco documentado: el mínimo de RAM de sistema no está medido y la configuración probada usa 249 GiB, lo que excluye la mayoría de estaciones de trabajo.
- Sin visión: el codificador de visión se omite, de modo que el modelo no puede procesar imágenes aunque el base sí pudiera.
- Cuantización agresiva: expertos en 2 bits y pesos en FP4 implican una pérdida de calidad no cuantificada en la model card; no hay benchmarks de calidad publicados.
- Decodificación especulativa contraproducente en la configuración medida: baja de 46,5 a 32,5 tokens/s en chat.
- Rendimiento autoinformado: todos los datos de GizBench son del propio autor y no han sido replicados de forma independiente.
- Idiomas no declarados: la model card no especifica qué idiomas soporta.
- Licencia MIT: permite uso comercial, pero el formato de pesos y el runtime propietario pueden condicionar el despliegue en producción.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama fp4: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack/tree/fp4
- Lista de ficheros: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack/tree/main
- Documentación del formato GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Guía de instalación: https://gizstack.com/download
- Catálogo de releases: https://gizstack.com/api/releases
- Benchmarks GizBench del modelo: https://bench.gizstack.com/models/deepseek-v4.1-flash-1214
- Ejecución de benchmark (chat): https://bench.gizstack.com/runs/run-01a275195e36d61c80fd
- Ejecución de benchmark (prosa): https://bench.gizstack.com/runs/run-01a275195e38d84024cc
- Ejecución de benchmark (código): https://bench.gizstack.com/runs/run-01a275195e39cc66738a
- Ejecución de benchmark (JSON): https://bench.gizstack.com/runs/run-01a275195e3a4ffee220
- Ejecución de benchmark (prompt largo): https://bench.gizstack.com/runs/run-01a275195e3be0e7758d
- Ejecución de benchmark (especulativa): https://bench.gizstack.com/runs/run-01a275149e1faba9788d
