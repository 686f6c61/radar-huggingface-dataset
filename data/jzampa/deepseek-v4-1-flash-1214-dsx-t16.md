# jzampa/DeepSeek-V4.1-Flash-1214-DSX-T16

## Resumen

DeepSeek-V4.1-Flash-1214-DSX-T16 es una conversión no oficial a GGUF del checkpoint DeepSeek-V4.1-Flash-1214, publicada por el usuario jzampa y orientada al runtime DSX (lxe/dsx). No se trata de una cuantización genérica para llama.cpp o Transformers: emplea tipos de tensor propietarios de DSX (codebook T16) y requiere un fichero Engram separado con las tablas de enrutamiento del modelo base. El repositorio ocupa 251,6 GB y se distribuye bajo licencia MIT, heredada del modelo original.

El modelo base es un checkpoint de tipo Flash con 1214 (denominación del checkpoint, no parámetros en miles de millones) y una arquitectura con expertos enrutados (MoE) más tablas Engram, según se deduce de la descripción de la conversión: expertos enrutados en capas 0-19 y 20-39, expertos compartidos, proyecciones de atención y cabeza de salida. La conversión está pensada para ejecutarse en dos RTX 3090 de 24 GiB más 128 GB de RAM de host, con búsquedas Engram respaldadas por fichero en SSD local.

Su relevancia es acotada pero técnica: demuestra una ruta de cuantización extrema (1,5 a 2,5 bits por peso en expertos enrutados) para un modelo grande con contexto declarado de 262.144 tokens, con verificaciones de perplejidad y acuerdo top-1 frente al checkpoint fuente. No es un release oficial de DeepSeek ni de DSX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y tablas Engram; detalles completos no disponibles |
| Parametros totales | no disponible (denominacion del checkpoint: 1214) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (limite configurado en el servidor; no es una afirmacion de precision en contexto largo) |
| Tipos de cuantizacion | GGUF con tipos DSX T16 (codebook propietario); expertos enrutados a 1,5/1,5/2 bits (capas 0-19) y 2/2/2,5 bits (capas 20-39) antes de overhead de escalas; Q8_0 en proyecciones de atencion, expertos compartidos y cabeza; F16 en embeddings de tokens; tablas Engram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos ficheros: modelo principal y Engram), mas expert-rank.json, SHA256SUMS y LICENSE |

## Arquitectura y entrenamiento

La conversión parte de deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe). El modelo base combina expertos enrutados por capas con expertos compartidos y tablas Engram; la model card describe índices de capa 0-19 con 1,5/1,5/2 bits por peso en gate/up/down y 20-39 con 2/2/2,5 bits, además de ganancias de escala de salida en gate/up de 1,13 a 1,5 bits y 1,04 a 2 bits. Las proyecciones de atención, los expertos compartidos y la cabeza se exportan en Q8_0, y los embeddings de tokens en F16. Las dos tablas Engram del checkpoint 1214 se almacenan en orden de capa como filas IQ4_NL en un GGUF separado.

La calibración usó 96 secuencias de 2.048 tokens procedentes de UltraChat 200k, GSM8K, WikiText-2 y código fuente de DSX, excluyendo una secuencia por dominio del ajuste de Hessian. El ranking de expertos cuenta rutas sobre todas las secuencias. La cuantización es con pérdida y la conversión no incluye pesos de visión, MTP ni DSpark. El tokenizador JSON va embebido y el servidor aplica su propio formato de prompt.

## Capacidades

- Generación de texto en modo solo texto (la conversión se ejecuta con --no-vision).
- Razonamiento y matemáticas: el checkpoint base se asocia a este tipo de tareas, aunque la model card no publica evaluaciones específicas.
- Generación de código: la calibración incluye código fuente de DSX, pero no hay benchmarks de código publicados para esta conversión.
- Contexto largo: el servidor admite --ctx 262144; se reporta la recuperación de una etiqueta en un prompt sintético de 262.043 tokens con límite 262.144.
- Formato de prompt propio del servidor DSX (no se garantiza compatibilidad con plantillas de chat estándar).
- No incluye visión, MTP ni DSpark en esta conversión.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de contexto largo en hardware de gama alta: con dos RTX 3090 de 24 GiB y 128 GB de RAM de host, el modelo puede atender prompts de hasta 262.144 tokens, útil para análisis de repositorios completos o documentos extensos en entornos sin acceso a la nube.
- Procesamiento de documentación técnica y código: el contexto de 262.144 tokens permite cargar varios ficheros y mantener coherencia entre ellos en tareas de resumen, extracción o reescritura.
- Experimentación en cuantización extrema: investigadores que estudian el impacto de 1,5-2,5 bits por peso en expertos enrutados pueden reproducir la conversión con el cuantizador ExLlamaV3 parcheado de DSX y comparar perplejidad y acuerdo top-1 frente al checkpoint fuente.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para DSX frente a llama.cpp o vLLM, dado que los tipos de tensor son propietarios y no compatibles con esos motores.
- Desarrollo de pipelines de razonamiento offline: en entornos aislados, el modelo puede ejecutarse como servidor local (dsx-server en 127.0.0.1:8090) para tareas de generación de texto sin dependencias externas.
- Reproducción de verificaciones de conversión: el repositorio incluye SHA256SUMS y expert-rank.json, lo que permite auditar la integridad de los ficheros y repetir las comprobaciones descritas (perplejidad 2,502 frente a 2,234 del origen y 91,4 % de acuerdo top-1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas reportadas son verificaciones de la conversión:

| Metrica | Valor |
|---|---|
| Perplejidad (conversión) | 2,502 |
| Perplejidad (checkpoint fuente) | 2,234 |
| Acuerdo top-1 | 91,4 % |
| Posiciones evaluadas | 8.188 |
| Recuperación en prompt sintético | etiqueta recuperada con 262.043 tokens y límite 262.144 |

Estas cifras son controles de conversión, no una evaluación de precisión general.

## Requisitos de hardware

- Configuración objetivo declarada: dos RTX 3090 de 24 GiB (48 GiB de VRAM total) más 128 GB de RAM de host, con búsquedas Engram respaldadas por fichero en SSD local rápido.
- No es una ejecución solo en GPU ni libre de disco: el fichero Engram y las tablas de expertos se consultan desde almacenamiento.
- Presupuestos de memoria sugeridos en el comando de ejemplo: --arena-gb 108, --main-gb=-3.8, --aux-gb=-3.5.
- Despliegue: exclusivamente mediante dsx-server con CUDA (repositorio lxe/dsx). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que los GGUF usan tipos de tensor DSX propietarios.
- Latencia y throughput: no disponibles.
- Cabe en GPU de consumo (RTX 3090) en configuración multi-GPU con apoyo de RAM de host; no cabe en una única GPU de consumo.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar esta conversión con alternativas de la misma categoría. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DSX-T16 | no disponible (checkpoint 1214) | 262.144 | MIT | GGUF DSX T16 | Conversión no oficial, solo texto |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT (según licencia heredada) | safetensors (checkpoint fuente) | Modelo base oficial |
| Otras conversiones GGUF del mismo base | no disponible | no disponible | MIT | GGUF | No disponibles en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no es un release de DeepSeek ni de DSX; el autor incluye la licencia MIT y el aviso de copyright upstream.
- Cuantización con pérdida: la perplejidad empeora de 2,234 a 2,502 y el acuerdo top-1 es del 91,4 %, lo que implica degradación medible frente al checkpoint fuente.
- Dependencia estricta de DSX: los GGUF no funcionan en llama.cpp ni en Transformers; requieren dsx-server con CUDA.
- El fichero Engram es obligatorio y no se puede sustituir por una tabla 1017 ni por otro ranking de expertos.
- El límite de contexto de 262.144 tokens es una configuración del servidor, no una garantía de precisión en contexto largo.
- Sin visión, MTP ni DSpark en esta conversión.
- Idiomas soportados no documentados; no hay evaluación multilingüe.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de precisión general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Requiere hardware específico (dos RTX 3090 y 128 GB de RAM) y SSD local rápido; el rendimiento depende del almacenamiento para las búsquedas Engram.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jzampa/DeepSeek-V4.1-Flash-1214-DSX-T16
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Runtime DSX: https://github.com/lxe/dsx
- Cambio de exportación DSX (PR 43): https://github.com/lxe/dsx/pull/43
- Revisión probada de DSX: https://github.com/lxe/dsx/commit/b626dd48282e53b375b162b07276704d6a1453c9
- Código fuente DSX usado en calibración: https://github.com/lxe/dsx/tree/60f81e22711df9edd0985a958b73018415a84c64
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
