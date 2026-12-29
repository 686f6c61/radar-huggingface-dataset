# forge18/coalesce-models

## Resumen

Coalesce Models (`forge18/coalesce-models`) es un paquete de artefactos ONNX publicados por el usuario `forge18` para el sistema Coalesce, orientado a juicio visual embebido (visual-question answering) en CPU y multiplataforma (macOS, Windows y Linux). El paquete deriva de `Valen-Team/Valen-Decision-1.5-0.8B`, un modelo base de aproximadamente 0,8B de parametros segun indica su nombre, aunque no se publica el detalle exacto de su arquitectura.

La release disponible, denominada `decider/v5` o `stage_v5`, es un empaquetado de 996,8 MiB con 14 ficheros mas `checksums.sha256`, sin pesos de 4 bits. Incluye un backbone Q8 (`decision-q8-all.onnx`) con una cabeza `MixerHead` en FP32, un codificador de vision Q8 con atencion multi-cabeza fusionada, un decodificador de grounding en FP32 y una tabla de embeddings int8 por filas. El modelo se distribuye con licencia Apache 2.0.

Su relevancia es limitada pero concreta: no es un modelo de proposito general, sino un pack de inferencia cuantizado y verificado pensado para desplegar un juez visual en entornos sin GPU. La metadata publica es muy escasa (0 descargas, 0 likes, sin idiomas declarados y sin pipeline asignado), por lo que la evaluacion debe apoyarse casi exclusivamente en la distribucion de ficheros y los tags.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Baseline segun `Valen-Decision-1.5-0.8B`: no disponible; el pack combina backbone transformer Q8, `MixerHead`, codificador de vision atencion multi-cabeza y decodificador de grounding |
| Parametros totales | Aproximadamente 0,8B segun el nombre del modelo base (cifra no desglosada en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8 (MatMulNBits), embeddings int8 por filas, FP32 en `MixerHead` y en el decodificador de grounding; sin pesos de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnxruntime`), con ficheros `.onnx` y `.data`, tabla `embedding_q8.bin` y `checksums.sha256` |

## Arquitectura y entrenamiento

La model card no documenta proceso de entrenamiento, datos utilizados ni etapas de alineacion. Lo que se puede reconstruir es la arquitectura de inferencia empaquetada: un backbone cuantizado en Q8 mediante `MatMulNBits`, seguido de una cabeza `MixerHead` en FP32; un codificador de vision en Q8 que emplea el operador fusionado `com.microsoft::MultiHeadAttention`; un decodificador de grounding en FP32; y una tabla de embeddings int8 con cuantizacion simetrica por fila que se carga bajo demanda. Todo se ejecuta con ONNX Runtime sobre CPU.

La innovacion tecnica destacable es de ingenieria de despliegue, no de modelado: particionado de precision mixta (int8 en las capas pesadas, FP32 en las cabezas criticas de fusion y grounding), ficheros `.data` separados para los pesos onnx, carga en streaming de la tabla de embeddings y verificacion de integridad mediante `checksums.sha256`. La ausencia de pesos de 4 bits sugiere que el objetivo de precision se ha priorizado frente a la reduccion de tamano.

## Capacidades

- Visual-question answering: el tag `visual-qa` y la presencia de un codificador de vision indican capacidad de responder preguntas sobre imagenes.
- Grounding visual: el decodificador `grounding.onnx` apunta a localizacion de elementos o regiones en la imagen, aunque la model card no detalla el formato de salida.
- Juicio o decision multimodal: la liberacion se etiqueta como `decider/v5` y se describe como "core embedded visual judge", es decir, un component que emite una decision a partir de entrada visual.
- Ejecucion en CPU con ONNX Runtime, multiplataforma en macOS, Windows y Linux.
- No se documenta soporte de tool calling, agentes, modo de razonamiento explicito ni capacidades de audio.
- Cobertura multilingue: no disponible (ningun idioma declarado en la metadata).

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el pack esta pensado para ejecutarse en CPU con ONNX Runtime, de modo que puede integrarse en dispositivos y sistemas sin GPU para tareas de validacion visual de baja latencia.
- Verificacion de calidad en linea de produccion: un juez visual embebido permite descartar productos o piezas defectuosas a partir de una captura, evitando subir imagenes a la nube.
- Revision de capturas en aplicaciones de escritorio: al soportar macOS, Windows y Linux con el mismo artefacto ONNX, encaja en aplicaciones nativas que necesitan evaluar imagenes localmente.
- Localizacion de elementos en pantalla (grounding): el decodificador de grounding puede alimentar automatizacion de interfaz, como identificar el control sobre el que actuar en una captura.
- Prefiltrado en pipelines de datos etiquetados: ejecutando el juez en CPU se pueden descartar o priorizar imagenes antes de un paso de etiquetado humano o de inferencia con modelos mayores.
- Despliegue reproducible con integridad verificable: los checksums permiten auditar el binario en entornos regulados o en cadenas de suministro de modelos, un requisito frecuente en despliegues embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplicable en el modo previsto, ya que el pack se describe para ejecucion en CPU con ONNX Runtime. La huella en disco del reparto es de 996,8 MiB repartidos en 14 ficheros, y la memoria RAM necesaria no se especifica.
- GPU recomendadas: no disponible; la model card no menciona ejecucion en GPU ni proveedores CUDA, DirectML o CoreML.
- Consumer GPU: no disponible; el objetivo declarado es CPU.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`) es la unica ruta documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `forge18/coalesce-models` (decider/v5) | Aproximadamente 0,8B (base) | No disponible | Sin benchmarks publicados | Apache 2.0 | ONNX, 14 ficheros, 996,8 MiB |
| `Valen-Team/Valen-Decision-1.5-0.8B` | Aproximadamente 0,8B | No disponible | No disponible en esta informacion | No disponible | Modelo base declarado por el autor del pack |
| Alternativas de visual-qa en CPU (orden 0,5B-1B) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion solida es con el modelo base del que deriva. El pack aporta cuantizacion Q8, particionado en varios grafos ONNX y verificacion por checksums, pero no publica metricas que permitan afirmar que iguala o pierde precision frente al base.

## Limitaciones y advertencias

- La model card es minima: no hay datos de entrenamiento, idiomas, contexto, ni evaluacion. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.
- Sin benchmarks publicados, no es posible estimar la precision del juez visual ni su tasa de alucinacion.
- Al derivar de un modelo de aproximadamente 0,8B, la capacidad de razonamiento y de seguir instrucciones complejas es previsiblemente limitada; no se documenta ninguna mejora en ese sentido.
- El pack es especifico del sistema Coalesce (`stage_v5`, `decider/v5`): los grafos pueden esperar entradas y componentes propios, por lo que no es un modelo general de chat.
- El repo `forge18/coalesce-models` registra 0 descargas y 0 likes, y no tiene pipeline asignado; no existe evidencia externa de uso o validacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Valen-Team/Valen-Decision-1.5-0.8B` no tiene licencia declarada en la informacion disponible, lo que introduce una incertidumbre contractual que conviene resolver antes de un despliegue comercial.
- Debe verificarse la integridad de los ficheros con `checksums.sha256` antes de sustituir artefactos existentes en un despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/forge18/coalesce-models
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- ONNX Runtime: https://onnxruntime.ai/
