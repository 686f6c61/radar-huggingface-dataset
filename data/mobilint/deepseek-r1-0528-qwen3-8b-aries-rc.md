# mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rc

## Resumen

DeepSeek-R1-0528-Qwen3-8B-aries-rc es una compilacion y cuantizacion del modelo deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (desarrollado por DeepSeek) realizada por Mobilint para ejecutarse exclusivamente en su NPU aries-rc. El modelo original es un transformer de ~8.000 millones de parametros, destilado del DeepSeek-R1-0528 sobre la base arquitectonica de Qwen3-8B, orientado a generacion de texto y razonamiento con cadenas de pensamiento.

El paquete publicado no contiene pesos en formato generico para GPU o CPU: incluye un binario compilado (`decoder.mxq`) junto a artefactos de runtime (`HF_RUNTIME_MANIFEST.json`, `proxy_qwen3.py`) y un `model.safetensors` cuyos metadatos del Hub suman 622.329.856 parametros. Su interes radica en mostrar el flujo de despliegue de un modelo de razonamiento de clase 8B sobre acelerador dedicado, con cuantizacion mixta de 4 y 8 bits y limites de secuencia fijados por la compilacion.

La relevancia es acotada pero tecnica: permite evaluar el coste en fidelidad que introduce la compilacion para NPU (`maxSequenceLength` 1024, `maxCoreDataLength` 256, batch size 1) frente al modelo ascendente sin cuantizar, y ofrece una alternativa de ejecucion en hardware de bajo consumo para entornos donde no hay GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B), compilado para NPU movilint aries-rc |
| Parametros totales | 622.329.856 segun metadatos de pesos del Hub; modelo base de ~8.000 millones de parametros (no disponible el desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | maxSequenceLength 1024; maxCacheLength 16384; maxCoreDataLength 256 en la compilacion |
| Tipos de cuantizacion | Mixta: pesos de 4 bits en ffn.down, ffn.gate, ffn.up, head, key, output y query; pesos de 8 bits en router y value; activaciones de 16 bits (ffn.down, ffn.gate, ffn.up, output) y de 8 bits (head, key, query, router, value). Sin anulaciones por capa |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo ascendente) |
| Formato de pesos | Safetensors (`model.safetensors`, 2,49 GB) mas binario compilado `decoder.mxq` (4,03 GB); repo de 6,5 GB |
| Dispositivo objetivo | NPU Mobilint aries-rc |
| Variante | aries-rc-all-nopair-rk |
| Runtime | transformers-mblt 0.8.0, vllm-mblt, qb Runtime y driver compatibles con aries-rc |
| Modos de nucleo | single, global4, global8 (por defecto global8) |
| Tamano de chunk de prefill | 128 (single), 256 (global4), 512 (global8) |
| Tamano de batch | 1 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo ascendente DeepSeek-R1-0528-Qwen3-8B, un transformer decoder-only derivado de Qwen3-8B y destilado a partir de DeepSeek-R1-0528, con capacidad de generar razonamiento explicito mediante etiquetas think. La compilacion para aries-rc conserva la topologia pero reorganiza las proyecciones en bloques con precision de peso y activacion diferenciada: las proyecciones del bloque FFN, la proyeccion de salida y las de atencion query, key y head trabajan con pesos de 4 bits, mientras que value y router mantienen 8 bits para proteger el calculo de atencion y el enrutado.

En la compilacion destacan tres decisiones de ingenieria. Primero, el limite de datos por nucleo (`maxCoreDataLength` 256) y el del prefijo (`maxSequenceLength` 1024) restringen el uso practico del contexto frente a los 16K de cache maxima, de modo que el prefijo procesado de una vez queda acotado y el resto se gestiona como cache. Segundo, el chunk de prefill escala con el modo de nucleos (128, 256 y 512 tokens), lo que permite ajustar latencia y paralelismo. Tercero, la variante `nopair` sugiere la ausencia de fusiones de pares de proyecciones en el grafo compilado, algo habitual al exportar transformers a aceleradores con kernels fijos. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni el uso de RLHF o DPO en el modelo ascendente segun la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en bucle de un solo turno o multi-turno, con el pipeline `text-generation`.
- Razonamiento explicito con cadenas de pensamiento mediante etiquetas think, heredado de DeepSeek-R1.
- Soporte de tool calling y function calling: no disponible como afirmacion verificada en la documentacion de este paquete.
- Modo agente y razonamiento multi-paso: plausible por el modelo ascendente, pero no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub esta vacio).
- Vision o audio: no disponibles; el paquete es exclusivamente de texto.
- Integracion con transformers (`AutoModelForCausalLM` con `trust_remote_code=True`) y con vLLM mediante `vllm-mblt`.
- Seleccion de modo de nucleos en tiempo de carga via `core_mode` en `config.json` (single, global4, global8).
- Ejecucion con batch size 1 y cache de hasta 16384 tokens.

## Casos de uso

- Despliegue en borde con acelerador NPU: uso principal del paquete, pensado para dispositivos con aries-rc y sin GPU, donde el binario `decoder.mxq` permite servir un modelo de razonamiento de ~8B con un presupuesto de energia reducido.
- Asistente de razonamiento en sistemas empotrados: preguntas de matematicas, logica y explicaciones paso a paso con contexto de hasta 1024 tokens de prefijo y cache ampliada, adecuado para consultas acotadas en kioscos, paneles o equipos industriales.
- Evaluacion de impacto de cuantizacion: comparar las respuestas del modelo ascendente sin cuantizar frente a la variante aries-rc con pesos de 4 y 8 bits para decidir si la perdida de fidelidad es aceptable en una aplicacion concreta.
- Generacion asistida en entornos con restricciones de memoria: el `model.safetensors` de 2,49 GB y el binario compilado permiten desplegar en kits con 6,5 GB de almacenamiento y memoria unificada, sin depender de VRAM dedicada.
- Filtrado y clasificacion con razonamiento breve: procesar tickets o incidencias con secuencias cortas (por debajo de 1024 tokens) y producir una justificacion estructurada antes de la respuesta final.
- Prototipado de pipelines de generacion con vLLM: usar `vllm-mblt` para validar integraciones tipo servidor OpenAI-compatible antes de pasar a produccion en hardware aries-rc.
- Investigacion sobre destilacion y compilacion de modelos de razonamiento: analizar la variante `aries-rc-all-nopair-rk` como ejemplo reproducible de exportacion de un modelo R1 destilado a NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas frente al modelo ascendente sin cuantizar.

## Requisitos de hardware

- Unidad de ejecucion obligatoria: NPU Mobilint aries-rc. El modelo no funciona en GPU ni CPU convencionales con los artefactos publicados.
- Software: `transformers-mblt` 0.8.0, `qb` Runtime y driver que soporte aries-rc; `vllm-mblt` para despliegue con vLLM.
- Almacenamiento: 6,5 GB de repositorio; 4,03 GB corresponden a `decoder.mxq` y 2,49 GB a `model.safetensors`.
- Memoria: no disponible la cifra oficial de VRAM o memoria unificada del dispositivo; la cache admite hasta 16384 tokens y el prefijo hasta 1024 tokens.
- Configuracion de ejecucion: batch size 1; chunk de prefill de 128, 256 o 512 tokens segun modo de nucleos (single, global4, global8).
- GPUs recomendadas: no aplica; el paquete no esta compilado para CUDA ni ROCm.
- Cabe en GPU de consumo: no aplica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rc | ~8B en el base; 622.329.856 segun pesos del Hub | Prefijo 1024, cache 16384 | NPU aries-rc (decoder.mxq + safetensors) | MIT | Hugging Face, repo mobilint |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B | ~8B | No disponible en la informacion | GPU/CPU estandar | MIT | Hugging Face, repo deepseek-ai |
| Otros destilados R1 de clase 8B | No disponible | No disponible | GPU/CPU estandar | No disponible | no disponible |
| Modelos Qwen3-8B base | ~8B | No disponible | GPU/CPU estandar | No disponible | no disponible |

La diferencia clave frente al ascendente es el publico objetivo: el original se ejecuta en hardware generalista, mientras que la variante aries-rc esta atada a la NPU de Mobilint y a un runtime propietario. No hay datos de rendimiento comparado disponibles.

## Limitaciones y advertencias

- Atado al hardware: exige una NPU Mobilint aries-rc y runtime `qb` con driver compatible; no puede usarse en GPU estandar aunque exista el `model.safetensors`.
- Contexto de prefijo reducido: `maxSequenceLength` 1024 con `maxCoreDataLength` 256 limita las entradas largas, muy por debajo de la capacidad del modelo ascendente.
- Batch size 1: no soporta procesamiento por lotes, lo que penaliza el throughput en servicios concurrentes.
- Cuantizacion agresiva: pesos de 4 bits en casi todas las proyecciones introducen perdida de fidelidad; se recomienda evaluar frente al modelo original antes de usos sensibles.
- Idiomas no declarados: el repositorio no lista idiomas, por lo que el multilingue no esta verificado.
- Riesgo de alucinacion: los modelos destilados con razonamiento explicito pueden producir cadenas correctas en forma pero erroneas en contenido; no hay datos de evaluacion para esta compilacion.
- Sesgos: no hay documentacion sobre sesgos en la informacion disponible.
- Confusion de tamano: los metadatos del Hub reportan 622.329.856 parametros frente a los ~8.000 millones del base; conviene verificar el desglose antes de asumir parametros o memoria.
- Requiere `trust_remote_code=True` y codigo personalizado (`proxy_qwen3.py`), lo que añade superficie de revision en auditorias de seguridad.
- Licencia MIT heredada sin derechos adicionales: permite uso comercial segun la licencia, pero la model card indica explicitamente que este repositorio no concede permisos extra.
- Sin benchmarks publicados: no hay evidencia numerica de calidad para decidir su adopcion en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rc
- Modelo ascendente: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Checkpoint ascendente referenciado: deepseek-ai/DeepSeek-R1-0528-Qwen3-8B@6e8885a6ff5c1dc5201574c8fd700323f23c25fa
- License text: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Repositorio de Mobilint: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
