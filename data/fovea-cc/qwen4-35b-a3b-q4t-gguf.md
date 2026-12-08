# fovea-cc/Qwen4-35B-A3B-Q4T-GGUF

## Resumen

Qwen4-35B-A3B-Q4T-GGUF es una cuantización de 4 bits del modelo Qwen4-35B-A3B, publicada por el usuario fovea-cc. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint GGUF Q8_0 de unsloth a un formato propietario denominado `GGML_Q4T` (tipo 200, versión 1), diseñado específicamente para el motor de inferencia Gwenedeg de fovea.cc. El modelo base es un transformer de tipo Mixture-of-Experts con 56.376.690.560 parámetros totales (aproximadamente 56,4 mil millones) y 35 mil millones de parámetros activos por token, según indica el nombre.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización poco habitual —tablas de búsqueda Lloyd-Max de 16 entradas por tensor, con refinamiento de escalas por grupos de 32 mediante mínimos cuadrados— aplicada exclusivamente a los tensores de expertos MoE, mientras el tronco sensible se conserva en Q8_0, BF16 o F32. Por otro, advierte de una incompatibilidad crítica: el formato Q4T no es legible por llama.cpp estándar, que reportará un tipo de tensor desconocido (200), y requiere el runtime Gwenedeg.

El resultado declarado es un shard principal de 20,23 GiB que cabe en 32 GiB de RAM y que, según el autor, obtiene una perplejidad de 9,187 frente a 9,474 del Q8_0 de referencia en una muestra de 590 posiciones del capítulo 1 de Beagle. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con atención, Gated DeltaNet, Hyper-Connections y cabecera MTP; detalles completos del modelo base no disponibles |
| Parametros totales | 56.376.690.560 (56,4 mil millones) |
| Parametros activos | 35 mil millones (según denominación del modelo; no verificado en la información disponible) |
| Longitud de contexto | 131.072 tokens (128K) en la configuración de ejemplo del autor |
| Tipos de cuantizacion | `GGML_Q4T` v1 (4,50 bpw) para los 123 tensores 3D de expertos MoE; tronco en Q8_0, BF16 y F32; tabla Engram en Q8_0; KV cache en q8-dot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con tipo de tensor propietario `GGML_Q4T` (tipo 200, versión 1), dividido en 2 shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts. La model card de esta cuantización menciona explícitamente componentes internos: tensores de atención, capas Gated DeltaNet, Hyper-Connections, expertos compartidos, un indexador QSA (atención dispersa) y una cabecera MTP (multi-token prediction) en el bloque `blk.40`. También existe una tabla n-gram denominada Engram, almacenada en el shard 2 y paginada bajo demanda desde SSD NVMe. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original, ya que la model card proporcionada corresponde únicamente a la cuantización.

La innovación técnica destacable es el esquema de cuantización `Q4T-v1`: los 123 tensores de expertos se cuantizan a 4,50 bits por peso con una tabla de búsqueda Lloyd-Max óptima de 16 entradas int8 por tensor, más dos iteraciones de refinamiento de escala por grupos de 32 mediante mínimos cuadrados. Los 788 tensores sensibles del tronco se preservan en Q8_0, BF16 o F32. El formato está pre-tiled para un desempaquetado de una sola instrucción `vpshufb` en AVX-512 VNNI y AVX2+F16C, con repacking en tiempo de carga de 0 ms. El autor declara determinismo bit-exacto entre distintos tamaños de batch (`-b 1`, `-b 7`, `-b 64`) y entre AVX-512 VNNI, AVX2+F16C y escalar.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento multi-paso y decodificación especulativa mediante la cabecera MTP del modelo base, activable con `-D mtp -G 6 --tau 0.5`.
- Prefill con atención dispersa QSA, que el autor documenta con una medición específica (`pp2587`).
- Inferencia en CPU con soporte de AVX-512 VNNI y AVX2+F16C.
- Servidor HTTP compatible con la API de OpenAI a través del runtime Gwenedeg (`gwenedeg serve`).
- Capacidades de código, matemáticas, visión, tool calling o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en CPU sin GPU: el shard principal de 20,23 GiB cabe en equipos con 32 GiB de RAM, lo que permite ejecutar un modelo de 56 mil millones de parámetros totales en servidores sin acelerador dedicado. Es el escenario principal para el que se publicó esta cuantización.
- Despliegue de servidor compatible con OpenAI: mediante `gwenedeg serve` se expone un endpoint HTTP en el puerto 8080 que puede integrarse con clientes existentes que hablen el protocolo de OpenAI, sin reescribir la capa de aplicación.
- Procesamiento de documentos largos: la ventana de 131.072 tokens con KV cache q8-dot permite resumir, extraer o clasificar documentos extensos en una sola pasada, aunque la velocidad de generación en CPU (del orden de 10 tok/s) limita la interactividad.
- Chat interactivo local con decodificación especulativa: la cabecera MTP eleva el throughput de generación de 9,4 a 10,7 tok/s en el banco de pruebas Haswell del autor, lo que hace viable un asistente conversacional en hardware de escritorio antiguo.
- Evaluación de técnicas de cuantización: investigadores que estudien formatos de cuantización por tablas de búsqueda pueden usar este repositorio como referencia reproducible, con métricas de perplejidad, KL y coseno medio frente a Q8_0.
- Entornos con requisitos de determinismo: el autor declara resultados bit-exactos entre configuraciones de batch y rutas SIMD, lo que resulta útil en pipelines de evaluación o auditoría donde la reproducibilidad exacta es un requisito.
- Recuperación aumentada con tabla Engram: el shard 2 contiene una tabla de búsqueda n-gram paginada desde NVMe, lo que permite mantener en RAM solo el tronco y los expertos y delegar el resto a almacenamiento.

## Benchmarks y rendimiento

Calidad de cuantización (Beagle capítulo 1, 590 posiciones, frente a Q8_0):

| Variante | Tamano shard 1 | Perplejidad | Delta PPL vs Q8_0 | KL vs Q8_0 | Top-1 vs Q8_0 | Coseno medio |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-Q8_0 (ref.) | 35,61 GiB | 9,474 | — | 0,0000 | 100,0 % | 1,00000 |
| Qwen4-35B-A3B-Q4T-v1 (Lloyd-Max) | 20,23 GiB | 9,187 | -0,287 | 0,2189 | 82,7 % | 0,96341 |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,47 GiB | 10,149 | +0,675 | 0,4291 | 77,5 % | 0,92879 |

Velocidad declarada por el autor:

| Escenario | Metrica | Valor |
|---|---|---|
| Haswell AVX2, Xeon E5-1650 v3, 6C/12T | pp504 | 56,9 tok/s (Q8_0: 57,8 tok/s) |
| Haswell AVX2 | pp2587 con QSA sparse prefill | 41,4 tok/s |
| Haswell AVX2 | tg128 sin MTP | 9,4 tok/s (Q8_0: 8,5 tok/s) |
| Haswell AVX2 | tg128 con MTP | 10,7 tok/s |
| Zen 4 AVX-512 VNNI, 16 vCPU | Kernel Q4T | hasta 7,23 TOPS (5,13x frente a IQ4_XS) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: el shard 1 ocupa 20,23 GiB y el autor indica que cabe en 32 GiB de RAM. El shard 2 (20,27 GiB) se pagina bajo demanda desde SSD NVMe, por lo que se recomienda almacenamiento NVMe rápido.
- CPU: se requieren extensiones AVX-512 VNNI o AVX2+F16C para el rendimiento declarado. El banco de pruebas del autor es un Xeon E5-1650 v3 (Haswell, 6 núcleos y 12 hilos) y un sistema Zen 4 con 16 vCPU.
- GPU: no aplica; el formato está orientado a inferencia en CPU. No se dispone de datos de soporte en GPU.
- Despliegue: exclusivamente mediante el runtime Gwenedeg (CLI nativa o imagen Docker `jeko/gwenedeg`). llama.cpp estándar no puede cargar el formato.
- Contexto: la configuración de ejemplo usa `-c 131072` con KV cache q8-dot, lo que incrementa el consumo de memoria respecto a la configuración sin contexto extendido.
- Latencia y throughput: 9,4 a 10,7 tok/s de generación y 56,9 tok/s de prefill en el hardware Haswell citado; valores orientativos, no verificados de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4T-v1 (este) | 56,4 mil millones | 131.072 | GGUF `GGML_Q4T` propietario | Apache 2.0 | Gwenedeg |
| Qwen4-35B-A3B-Q8_0 (referencia) | 56,4 mil millones | no disponible | GGUF estándar | Apache 2.0 | llama.cpp y compatibles |
| ISTA-DASLab GSQ-RCO IQ3_XXS | no disponible | no disponible | GGUF estándar | no disponible | llama.cpp |

La comparación con modelos de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de runtime: el tipo de tensor `GGML_Q4T` (200) no es reconocido por llama.cpp estándar ni por sus derivados habituales (Ollama, LM Studio, vLLM). Solo funciona con Gwenedeg.
- Dependencia de un proyecto propietario: el runtime y el formato los mantiene un único autor (fovea.cc), lo que introduce riesgo de continuidad, soporte y auditoría independiente.
- Métricas de calidad limitadas: el único dato de calidad es la perplejidad sobre 590 posiciones de un solo capítulo de Beagle. No hay evaluaciones en MMLU, HumanEval, GSM8K ni en tareas multilingües.
- Caída de Top-1 del 17,3 % frente a Q8_0: aunque la perplejidad mejora ligeramente, el acuerdo de token más probable es del 82,7 %, lo que puede afectar a tareas sensibles a la elección exacta del token.
- Idiomas soportados no documentados: la model card no especifica cobertura lingüística; no se puede asumir un rendimiento correcto en castellano sin evaluación previa.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Uso comercial: la licencia Apache 2.0 del repositorio permite uso comercial, pero conviene verificar que la licencia del modelo base Qwen4-35B-A3B sea compatible y que el uso del runtime Gwenedeg no añada restricciones adicionales.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por terceros.
- Requisito de SSD NVMe para el shard 2: el rendimiento real dependerá de la latencia de paginación de la tabla Engram.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fovea-cc/Qwen4-35B-A3B-Q4T-GGUF
- Modelo base en GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime Gwenedeg: https://fovea.cc/gwenedeg/
- Imagen Docker: `jeko/gwenedeg`
