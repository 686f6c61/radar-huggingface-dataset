# mobilint/Qwen3-4B-aries-rb

## Resumen

Qwen3-4B-aries-rb es una versión compilada y cuantizada del modelo Qwen3-4B de Qwen, preparada por Mobilint para ejecutarse sobre su acelerador NPU aries-rb. No es un modelo nuevo: es un artefacto de despliegue que empaqueta el checkpoint upstream (commit `1cfa9a7208912126459214e8b04321603b3df60c`) en un formato propietario (`.mxq`) junto con los ficheros de runtime necesarios para cargarlo con las librerías `transformers-mblt` y `vllm-mblt`.

El interés de esta ficha radica en que documenta un caso de compilación hardware-específica con cuantización mixta por proyección (4 y 8 bits en pesos, 8 y 16 bits en activaciones) y una evaluación de retención frente al modelo en coma flotante. La ventana de contexto operativa en el dispositivo es de 1024 tokens de secuencia con una caché máxima de 16384 tokens, lo que condiciona fuertemente los casos de uso reales.

El modelo base Qwen3-4B es un transformer denso de la familia Qwen3, orientado a generación de texto, razonamiento y código, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), compilado para NPU aries-rb |
| Parametros totales | 388.956.160 (metadatos del Hub); el modelo base Qwen3-4B se anuncia como 4B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens de secuencia (`maxSequenceLength`); caché máxima 16384 tokens (`maxCacheLength`); longitudes de caché de prefill: 4096, 8192 y 12288 |
| Tipos de cuantizacion | Cuantización mixta por proyección: pesos de 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output y query; pesos de 8 bits en router y value. Activaciones de 16 bits en ffn.*, output y value; de 8 bits en head, key, query y router. Sin override por capa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo upstream; el repositorio no concede derechos adicionales) |
| Formato de pesos | `model.safetensors` (1.555.824.776 bytes) y `decoder.mxq` (2.319.571.352 bytes), más `HF_RUNTIME_MANIFEST.json`, tokenizer y `proxy_qwen3.py` |

Otros parámetros del despliegue: tamaño de batch en runtime igual a 1; modos de núcleo `single`, `global4` y `global8` (todos compilados, `global8` por defecto); tamaño de chunk de prefill de 128, 256 y 512 tokens según el modo de núcleo; `maxCoreDataLength` de 256.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer denso de decodificación autorregresiva. Mobilint no entrena el modelo: toma el checkpoint upstream y lo compila para su NPU aries-rb mediante un pipeline propio (variante `llm-s1024-c16k-cut3-all`, ejecución `20261219T055617Z-fa12aec9`). Durante la compilación se aplica cuantización post-entrenamiento con anchos de bit distintos según la proyección, calibrada con el dataset `mobilint/Qwen3-4B_CalibrationDataset` (commit `8b2f1a768d261702b41980ae71c97ef9feda13e1`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card de Qwen3-4B, no incluida en la información proporcionada. La innovación técnica destacable de este repositorio es la compilación multi-modo de núcleo (`single`, `global4`, `global8`) con salidas bit-exactas entre las celdas de despliegue y de batch, lo que permite reutilizar la misma métrica de precisión en ambos escenarios.

## Capacidades

- Generación de texto conversacional en modo autorregresivo, con batch fijo de 1.
- Razonamiento y matemáticas heredados del modelo base Qwen3-4B (no verificados de forma independiente en esta ficha).
- Generación de código, sujeta a la ventana efectiva de 1024 tokens de secuencia.
- Soporte de etiquetas think del modelo base (modo de razonamiento), siempre que el runtime las procese correctamente.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no documentado en esta model card; debe verificarse contra el modelo base.
- Ejecución en agentes multi-paso: posible en teoría, pero limitada por la ventana de 1024 tokens de secuencia.
- Capacidades de visión o audio: no disponibles (pipeline `text-generation`).

## Casos de uso

- Inferencia en borde sobre NPU aries-rb: el caso principal del repositorio. Se carga con `transformers-mblt==0.8.0` o `vllm-mblt==0.11.0` y se ejecuta con batch 1, aprovechando la cuantización mixta para reducir el ancho de banda de memoria.
- Clasificación y extracción de información en documentos cortos: con 1024 tokens de secuencia, el modelo es adecuado para resumir, etiquetar o extraer campos de fragmentos breves en un dispositivo empotrado.
- Asistentes conversacionales de turno corto: la caché de hasta 16384 tokens permite mantener historial entre turnos siempre que cada secuencia individual no exceda 1024 tokens, útil en diálogos de atención al cliente con respuestas breves.
- Generación de código en entornos con restricciones de hardware: el modelo base Qwen3-4B tiene buen desempeño en código; en esta variante se puede usar para autocompletado o generación de funciones cortas en un dispositivo sin GPU dedicada.
- Preprocesado y enrutado en pipelines de agentes: usar el modelo como clasificador de intención o generador de llamadas a herramientas antes de delegar en un modelo mayor en la nube, reduciendo coste y latencia de red.
- Evaluación comparativa de cuantización: el repositorio publica retención frente al modelo float (95,35 % en MMLU), lo que lo convierte en una referencia útil para medir el impacto de la cuantización 4/8 bits en NPU.
- Despliegue en modo batch para evaluación offline: la celda `llm-b16-s1024-c4k-cut3-global8` permite procesar lotes de 16 con contexto de 4096 tokens y salidas bit-exactas respecto a la celda de despliegue.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Accuracy | 0.6558 | 0.6878 | 95,35 % |

La evaluación se realizó sobre conjuntos completos, con el modelo en coma flotante puntuado sobre el mismo conjunto, protocolo y selección de muestras. La retención se define como NPU / float. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb. No está pensado para GPU convencional; el fichero `decoder.mxq` es un artefacto propietario del compilador de Mobilint.
- Tamaño en disco: repositorio de 22,5 GB en total; los pesos principales suman aproximadamente 3,88 GB (`model.safetensors` 1,56 GB y `decoder.mxq` 2,32 GB).
- VRAM estimada: no disponible para GPU; en NPU depende de la configuración de memoria del dispositivo aries-rb, no especificada en la model card.
- GPU recomendadas: no aplica. El modelo no está compilado para CUDA ni ROCm.
- ¿Cabe en GPU de consumo? No en su formato actual. Para ejecutar Qwen3-4B en GPU de consumo habría que usar el checkpoint upstream en GGUF o safetensors con llama.cpp, vLLM o Ollama, no este repositorio.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`, o `vllm-mblt==0.11.0` con `LLM(model=..., trust_remote_code=True)`. Requiere `trust_remote_code=True` por el uso de `proxy_qwen3.py`.
- Latencia y throughput: no disponibles. El batch en runtime es 1; el chunk de prefill varía entre 128 y 512 tokens según el modo de núcleo (`single`, `global4`, `global8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mobilint/Qwen3-4B-aries-rb | 388.956.160 (metadatos); base 4B | 1024 secuencia / 16384 caché | Apache 2.0 | Hugging Face, runtime Mobilint | Compilado para NPU aries-rb, cuantización mixta 4/8 bits |
| Qwen/Qwen3-4B | 4B (aproximado, según nomenclatura) | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base en coma flotante; contexto y benchmarks no incluidos en la información proporcionada |
| Otras variantes cuantizadas de Qwen3-4B (GGUF, AWQ, GPTQ) | 4B | Depende del runtime | Apache 2.0 (heredada) | Hugging Face, Ollama, llama.cpp | No se dispone de datos concretos en la información proporcionada |

La comparación directa con alternativas de la misma categoría (modelos de 4B para despliegue en borde) no está soportada por datos en la información disponible; solo se conoce el modelo base upstream y la retención medida frente a él.

## Limitaciones y advertencias

- Ventana de secuencia efectiva de 1024 tokens: aunque la caché llega a 16384 tokens, cada secuencia individual no puede superar 1024 tokens, lo que limita tareas de contexto largo.
- Batch fijo de 1 en runtime: no apto para servir a múltiples usuarios concurrentes en el mismo proceso; la celda de batch 16 es solo para evaluación offline.
- Dependencia de código remoto: requiere `trust_remote_code=True` y el fichero `proxy_qwen3.py`, lo que implica revisar el código antes de ejecutarlo en producción.
- Dependencia de hardware propietario: el formato `.mxq` y las librerías `transformers-mblt` / `vllm-mblt` atan el modelo a la NPU aries-rb; no es portable a GPU sin volver al checkpoint upstream.
- Licencia: Apache 2.0 heredada del modelo base; el repositorio no concede derechos adicionales. Es apta para uso comercial, pero conviene verificar las condiciones del modelo upstream.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base Qwen3-4B es un modelo pequeño y puede alucinar en tareas factuales.
- Sesgos conocidos: no documentados en la model card; deben evaluarse de forma independiente.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe sin verificación.
- Retención del 95,35 % en MMLU frente al float: implica una pérdida de precisión de aproximadamente 3,2 puntos porcentuales en esa tarea, aceptable pero no despreciable en aplicaciones sensibles.
- No se documentan capacidades de tool calling ni de agentes en esta variante; deben validarse antes de usarla en pipelines con llamadas a funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-4B-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint upstream: `Qwen/Qwen3-4B@1cfa9a7208912126459214e8b04321603b3df60c`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-4B_CalibrationDataset/tree/8b2f1a768d261702b41980ae71c97ef9feda13e1
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-4B
- Librerías en PyPI: `transformers-mblt==0.8.0` y `vllm-mblt==0.11.0`
