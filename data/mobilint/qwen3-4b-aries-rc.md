# mobilint/Qwen3-4B-aries-rc

## Resumen

Qwen3-4B-aries-rc es una compilación del modelo Qwen/Qwen3-4B de Alibaba Qwen preparada por Mobilint para su acelerador NPU aries-rc. El repositorio no contiene pesos entrenados por Mobilint: mantiene la licencia y la atribución del checkpoint upstream y añade los artefactos de cuantización y compilación que carga el runtime de la NPU (`decoder.mxq`, manifiesto de runtime, proxy de configuración y scripts de carga).

El interés práctico reside en que moviliza un transformer de 4.000 millones de parámetros en un NPU de baja potencia con cuantización int4/int8 selectiva por proyección y tres modos de núcleo compilados (`single`, `global4`, `global8`). La versión sobre `transformers` requiere el paquete `transformers-mblt` y `trust_remote_code=True`, y sobre vLLM requiere `vllm-mblt`. Los límites de compilación son restrictivos: longitud máxima de secuencia 1024 tokens y longitud máxima de caché 16384, con tamaño de lote 1 en tiempo de ejecución.

Es relevante ahora porque muestra el patrón creciente de redistribución de modelos open source en formatos específicos para NPU, que permite desplegar un modelo de 4B en hardware dedicado sin GPU, a costa de quedar ligado a un fabricante y a un conjunto concreto de drivers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), compilado para NPU aries-rc; modo MoE no indicado |
| Parametros totales | 3.889.560.160 (metadatos del Hub; el modelo base se denomina Qwen3-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | `maxSequenceLength` 1024; `maxCacheLength` 16384; `maxCoreDataLength` 256 |
| Tipos de cuantizacion | Pesos int4 en ffn.down, ffn.gate, ffn.up, head, key, output, query; int8 en router y value; activaciones int16 en ffn y output, int8 en head, key, query, router y value; sin override por capa |
| Idiomas soportados | no disponible (la model card no lista idiomas; hereda los del modelo base Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (1.555.824.776 bytes) y `decoder.mxq` (3.117.757.070 bytes) para la NPU; repo total 4,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo decoder-only derivado de Qwen/Qwen3-4B (commit `1cfa9a7208912126459214e8b04321603b3df60c`), con 3.889.560.160 parámetros en los metadatos del Hub. Mobilint no entrena el modelo: la variante `aries-rc-all-nopair-rk` consiste en cuantización y compilación extremo a extremo para el NPU aries-rc, generada con `transformers-mblt` 0.8.0 y un cuantizador con asignación de bits por proyección.

La asignación de precisión es asimétrica: las proyecciones de alimentación y la salida trabajan con pesos int4 y activaciones int16, las proyecciones de atención Q/K y la cabeza de salida usan pesos int4 con activaciones int8, el router usa int8/int8 y la proyección de valor int8/int8. El esquema de inferencia se registra como `all` y hay tres modos de núcleo compilados en el binario (`single`, `global4`, `global8`, por defecto `global8`), con tamaños de chunk de prefill de 128, 256 y 512 respectivamente. Los detalles de la composición del dataset de entrenamiento, el número de tokens y si hubo RLHF/DPO corresponden al modelo base y no se documentan en esta model card.

## Capacidades

- Generación de texto conversacional en modo decoder-only, con el tokenizador y el vocabulario de Qwen3 (`tokenizer.json`, `vocab.json`, `merges.txt`).
- Herencia del comportamiento del modelo base Qwen3-4B, incluida la capacidad de razonamiento con etiquetas think declarada en el modelo original; la model card de esta variante no documenta un modo de control explícito.
- Ejecución en cuantización ibrida int4/int8 con activaciones de 8 o 16 bits, pensada para inferencia de baja precisión en NPU.
- Compatibilidad con `transformers` mediante `transformers-mblt` y con vLLM mediante `vllm-mblt`.
- Atención con caché de hasta 16384 posiciones y secuencia de entrada de 1024 tokens (`maxSequenceLength`, `maxCoreDataLength` 256).
- Capacidades de tool calling, uso de agentes, visión, audio o multilingüismo declarado: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada en kioscos o terminales con NPU: conversaciones multi-turno cortas, con prompts de hasta 1024 tokens y caché de hasta 16384 posiciones, sin depender de GPU ni de conectividad de red.
- Asistente local embebido en hardware de borde (electrodoméstico, panel industrial, terminal de punto de venta): generación de respuestas o resúmenes de texto a partir de formularios y registros, aprovechando que el modelo cabe en un NPU dedicado.
- Clasificación y etiquetado de texto en tiempo real: el modelo se usa como base conversacional para resúmenes y extracción con plantillas fijas, con lote 1 y baja latencia de prefill (chunks de 128 a 512 según el modo de núcleo).
- Prototipado de pipelines de inferencia sobre `transformers-mblt` y `vllm-mblt`: validación de que un flujo vLLM existente funciona sobre la NPU aries-rc antes de portar modelos propios.
- Investigación en cuantización int4/int8 por proyección: la asignación publicada (int4 para FFN y attention Q/K, int8 para value y router, int8/int16 en activaciones) sirve como referencia reproducible para estudiar degradación de calidad en modelos de 4B.
- Despliegue offline en entornos aislados: el repositorio es autocontenido (tokenizador, manifiesto de runtime, pesos y proxy) y permite instalar sin descargar pesos adicionales, útil en redes segregadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparaciones numéricas con el modelo base sin cuantizar. Tampoco hay latencias, throughput ni consumo del NPU aries-rc.

## Requisitos de hardware

- Ejecución restringida a un NPU Mobilint aries-rc con un qb Runtime y un driver que soporten aries-rc; no se puede ejecutar en GPU convencional con los ficheros compilados de este repositorio.
- VRAM/VMA estimada: no disponible. El binario compilado `decoder.mxq` ocupa 3.117.757.070 bytes (aproximadamente 2,9 GiB) y `model.safetensors` 1.555.824.776 bytes (aproximadamente 1,45 GiB), sobre un repo de 4,7 GB.
- Tamaño de lote en tiempo de ejecución: 1. No hay datos de batching superior.
- Opciones de despliegue: `transformers` con `transformers-mblt` y `trust_remote_code=True`, o vLLM con `vllm-mblt`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Modos de núcleo seleccionables en `config.json`: `single` (prefill en chunks de 128), `global4` (256) y `global8` (512, valor por defecto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-4B (Qwen/Qwen3-4B) | 4B (aprox.) | no disponible en la información manejada | Apache 2.0 | GPU convencional | Upstream del que deriva esta compilación; sin cuantización para NPU |
| Qwen3-4B-aries-rc (este modelo) | 3.889.560.160 | 1024 de secuencia, 16384 de caché | Apache 2.0 | NPU Mobilint aries-rc | Cuantización int4/int8 y compilación específica; lote 1 |
| Alternativas cuantizadas para NPU de otros fabricantes | no disponible | no disponible | no disponible | NPUs propietarios | No hay datos en la información proporcionada |

No se dispone de modelos comparables con datos verificables en la información proporcionada fuera del propio modelo base.

## Limitaciones y advertencias

- Dependencia de hardware y runtime: el modelo solo ejecuta en NPU Mobilint aries-rc con qb Runtime y driver compatibles; no es portable a GPU estándar.
- Carga con código remoto: requiere `trust_remote_code=True` y el paquete `transformers-mblt`, lo que implica ejecutar código del repositorio.
- Longitud de contexto efectiva de 1024 tokens de entrada: aunque la caché admita 16384, la secuencia máxima compilada es 1024 y la entrada por núcleo se limita a 256 elementos de datos; los prompts largos deben trocearse.
- Lote 1 en tiempo de ejecución: el throughput agregado por instancia queda limitado.
- Riesgo de degradación por cuantización: los pesos FFN, Q/K y la cabeza están en int4 y las activaciones de Q/K, router y value en int8; no hay evaluación publicada del impacto sobre calidad ni de sesgo inducido por la cuantización.
- Alucinación: igual que en el modelo base Qwen3-4B, no hay datos nuevos de evaluación en esta variante; en el rango de 4B el riesgo de alucinación en dominios técnicos se considera relevante y debe mitigarse con verificación externa.
- Idiomas soportados no declarados en la model card; la cobertura idiomática se hereda del modelo base y no está verificada aquí.
- Licencia Apache 2.0 heredada del upstream, sin derechos adicionales concedidos por Mobilint; los términos aplicables son los del repositorio Qwen/Qwen3-4B.
- Repositorio reciente y con muy poca tracción (9 descargas, 0 likes en la información del Hub): escasa validación comunitaria de la compilación.
- El README no documenta el comportamiento de las etiquetas think ni plantillas de chat; conviene consultar la model card del modelo base antes de construir prompts de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-4B-aries-rc
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint upstream referenciado: `Qwen/Qwen3-4B@1cfa9a7208912126459214e8b04321603b3df60c`
- Paquetes de runtime citados en la model card: `transformers-mblt` 0.8.0 y `vllm-mblt` (instalación mediante pip)
