# gpustack/Qwen4-35B-A3B-MLX-4bit-dynamic

## Resumen

gpustack/Qwen4-35B-A3B-MLX-4bit-dynamic es una cuantizacion de 4 bits con precision mixta y empaquetado afín nativo de MLX del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el equipo de GPUStack para su ejecucion en Apple Silicon. El checkpoint conserva la torre de vision en BF16 sin cuantizar, aplica overrides de precision por modulo (8 bits y 6 bits en capas sensibles) y empaqueta ademas un drafter especulativo (RadixArk/Qwen4-35B-A3B-Dflash2) bajo el directorio `speculator/`, pensado para acelerar la decodificacion en el motor de inferencia Genie.

El modelo base es un Mixture-of-Experts de la familia Qwen4 con aproximadamente 56.000 millones de parametros totales y 3.000 millones activos por token (la nomenclatura A3B lo indica), lo que permite un equilibrio entre capacidad y coste computacional. Esta version cuantizada ocupa unos 30,92 GiB de pesos repartidos en 33 shards, lo que la hace viable en equipos Mac con memoria unificada generosa, un escenario historicamente complicado para modelos de este tamano.

Su relevancia actual radica en dos factores: por un lado, demuestra una estrategia de cuantizacion dinamica por modulo que preserva calidad en componentes criticos (embeddings, lm_head, proyecciones de atencion y vision tower) mientras comprime el resto; por otro, integra decodificacion especulativa lista para usar, un patron cada vez mas comun para reducir latencia en inferencia local. La licencia Apache 2.0 del modelo base y del drafter facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con torre de vision y modulos de mezcla de entrada (input_mix_weight) |
| Parametros totales | 55.964.573.296 (~56.000 M) |
| Parametros activos | ~3.000 M (por la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits dinamica con precision mixta: Q8G64 (274 overrides), Q6G64 (252 overrides), Q4G64 (resto), BF16 preservado en vision tower, normas, routers MoE y parametros de estado (A_log, dt_bias, conv1d); group_size = 64, metodo rtn |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (modelo base y drafter) |
| Formato de pesos | safetensors (MLX affine, alineados a cabecera de 64 bytes), 33 shards, ~30,92 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), tal como indica la etiqueta `qwen4_moe` y el sufijo A3B (3.000 millones de parametros activos sobre ~56.000 millones totales). La variante cuantizada conserva la estructura completa, incluida la torre de vision que habilita el pipeline image-text-to-text. La cuantizacion aplica empaquetado afín de MLX con `group_size = 64` y metodo `rtn` (round-to-nearest), con overrides de precision por modulo definidos en `config.json`: los embeddings y `lm_head` se mantienen en 8 bits, las proyecciones de atencion y de las capas MLP en 6 bits, y el resto en 4 bits. Los routers MoE, las normas, la torre de vision y los parametros de estado como `A_log`, `dt_bias` y `conv1d` permanecen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de este checkpoint es la integracion de un drafter especulativo (RadixArk/Qwen4-35B-A3B-Dflash2, etiqueta `dflash2`) empaquetado en `speculator/`, que el motor Genie carga automaticamente para aplicar decodificacion especulativa. Ademas, el motor Genie emplea kernels Metal/Metal 4 enrutados por hardware, dimensionado automatico de contexto sobre memoria unificada y cache de prefijos radix de copia cero.

## Capacidades

- Generacion de texto y razonamiento general en el modelo base Qwen4.
- Procesamiento multimodal image-text-to-text: la torre de vision se conserva en BF16, por lo que mantiene capacidad de entender imagenes junto a texto.
- Capacidad de codigo y matematicas heredada del modelo base (sin datos de benchmark especificos en esta ficha).
- Soporte de decodificacion especulativa mediante el drafter empaquetado, que acelera la generacion en Genie.
- Ejecucion nativa en Apple Silicon mediante MLX y el motor Genie.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: un desarrollador puede servir el modelo con `genie serve` y enviar imagenes junto a preguntas de texto (por ejemplo, capturas de pantalla o diagramas) para obtener explicaciones, ya que la torre de vision se conserva en BF16 y el pipeline es image-text-to-text.
- Generacion de codigo en estacion de trabajo: con `genie generate` se pueden producir funciones, scripts o tests en local sin enviar datos a la nube; el modelo base Qwen4 esta orientado a tareas de codigo y el drafter reduce la latencia percibida.
- Prototipado rapido de aplicaciones LLM en Apple Silicon: el checkpoint se integra con Genie, que gestiona el contexto sobre memoria unificada y la cache de prefijos, lo que simplifica el desarrollo de demos y pruebas de concepto.
- Procesamiento de documentos con imagenes: al soportar entrada imagen-texto, se puede usar para extraer informacion de capturas, formularios escaneados o figuras tecnicas combinadas con instrucciones textuales.
- Inferencia con latencia reducida en equipos de sobremesa: el drafter especulativo empaquetado permite acelerar la generacion en Mac con memoria unificada suficiente, util para iteraciones interactivas de chat o edicion de codigo.
- Evaluacion de estrategias de cuantizacion: investigadores pueden comparar esta receta dinamica (Q8/Q6/Q4 con vision en BF16) frente a cuantizaciones uniformes para medir el impacto en calidad y velocidad en hardware Apple.
- Despliegue de un servicio local de asistencia tecnica: Genie permite arrancar el modelo en segundo plano (`genie start`), consultar estado y logs, y detenerlo, lo que encaja en flujos de soporte interno sobre infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan ~30,92 GiB (33 shards); se necesita ademas memoria para el contexto KV, la cache de prefijos radix y el drafter, por lo que en la practica se recomienda un Mac con 48 GB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon (macOS 14.0+ compatible, macOS 26.0+ recomendado segun la model card). No esta pensado para GPU NVIDIA/AMD.
- GPU consumer: si cabe en equipos Apple con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta); no aplica a RTX 4090 u otras GPU discretas por ser un checkpoint MLX.
- Opciones de despliegue: Genie (recomendado por el autor, instalable via `npm install -g @gpustack/genie`); requiere Node.js 18+. Tambien puede usarse con el stack MLX/MLX-VLM subyacente.
- Latencia y throughput: no disponibles en la informacion proporcionada; el drafter especulativo esta disenado para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Qwen4-35B-A3B-MLX-4bit-dynamic | ~56.000 M totales, ~3.000 M activos | no disponible | MLX safetensors 4-bit mixto | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | ~56.000 M totales, ~3.000 M activos | no disponible | BF16 original | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits, aunque sea dinamica y con overrides de mayor precision, puede degradar la calidad frente al modelo base en tareas exigentes; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El checkpoint esta empaquetado para MLX y Apple Silicon; no es directamente utilizable en entornos CUDA o en servidores x86 convencionales.
- El requisito de memoria (~31 GiB solo en pesos, mas contexto y drafter) limita su uso a Macs de gama alta con memoria unificada amplia.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base en la documentacion aportada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter en sus repositorios originales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.
- Al ser un modelo multimodal, la calidad en tareas de vision depende de la torre preservada en BF16, pero no se aportan metricas especificas.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Qwen4-35B-A3B-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Genie: https://github.com/gpustack/genie
