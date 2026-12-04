# Dyluhn/qwen3.8-27b-gf2-exl3-v3-nano

## Resumen

Qwen3.8-27B GF2 EXL3-V3 (Nano, 2.995 bpw) es una cuantizacion de un solo contenedor `.rad` del modelo base Qwen/Qwen3.8-27B, publicada por el usuario Dyluhn. No se trata de un modelo entrenado desde cero, sino de una compresion agresiva orientada a la inferencia en GPUs AMD RDNA4 (arquitectura `gfx1201`), empaquetada para el motor radiance. El objetivo es reducir un modelo de 27.000 millones de parametros a un plano de texto de 10,07 GB (2,9951 bits por peso) manteniendo una fidelidad alta respecto al modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de cuantizacion poco habitual (codebook GF2 con trellis, asignacion de bits por tensor y empaquetado isomorfo de MLP y KV/Q-gate) y, por otro, sirve como referencia practica para quienes quieran ejecutar modelos grandes en hardware AMD consumer o de gama profesional. El repositorio incluye tambien la torre de vision y la cabeza MTP en BF16, aunque la cuantizacion solo afecta al plano de texto.

El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye como un unico fichero `.rad` de 23,7 GB en el repositorio. No hay informacion publicada sobre idiomas soportados, pipeline ni resultados de benchmarks del modelo original en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B); cuantizacion con codebook GF2 trellis y EXL3-V3 |
| Parametros totales | 27.000 millones (modelo base); plano de texto cuantizado de 10.069.541.888 bytes a 2,9951 bpw |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el comando de ejemplo de la model card) |
| Tipos de cuantizacion | EXL3-V3 con `codebook=gf2`, `rows=r16`, asignacion de bits por tensor (`token_embd` K=2.0, `output` K=3.5); torre de vision y cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor unico `.rad` (radiance); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer de 27.000 millones de parametros; la informacion proporcionada no detalla su composicion interna (numero de capas, dimension oculta, atencion, etc.). Lo que si esta documentado es el proceso de cuantizacion: se aplica un codebook GF2 con estructura de trellis, una asignacion de bits por tensor (con `token_embd` a K=2.0 y `output` a K=3.5), empaquetado isomorfo de cero bytes para el MLP y para KV/Q-gate, y un Qronos secuencial. La calibracion se hace con pesos ponderados de la cabeza y el embedding en la capa 64 (R16), y se conservan la torre de vision y la cabeza MTP en BF16.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable es la compresion a 2,9951 bits por peso con una divergencia KL media de 0,022499 y un top-1 del 94,75% sobre 596 documentos del conjunto `golden/public` (0,020504 en 595 de 596 documentos, excluyendo `doc=93`). El repositorio incluye el dataset `StillDeadcode/qwen3.8-27b-quant-challenge`, que parece ser el conjunto de evaluacion usado para medir esa fidelidad.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.8-27B, aunque la cuantizacion a 2,9951 bpw puede degradar tareas de razonamiento largo.
- Vision: incluye la torre de vision en BF16, por lo que conserva capacidad multimodal de entrada de imagen.
- MTP (multi-token prediction): la cabeza MTP se mantiene en BF16, lo que sugiere soporte de decodificacion especulativa o prediccion multi-token.
- Contexto largo: ventana de hasta 262.144 tokens segun el comando de ejemplo.
- Tool calling y agentes: no confirmado en la informacion disponible; depende de las capacidades del modelo base.
- Capacidades multilingues: no disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en GPUs AMD RDNA4: el contenedor `.rad` esta pensado para el motor radiance en `gfx1201`, de modo que permite ejecutar un modelo de 27.000 millones de parametros en hardware AMD con 10,07 GB de plano de texto cuantizado.
- Despliegue con tensor parallelism: el comando de ejemplo usa `--tp 2`, lo que permite repartir el modelo entre dos GPUs y reducir la VRAM por dispositivo.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, se puede usar para resumir o analizar contratos, informes o codigo de gran extension en una sola pasada.
- Evaluacion de tecnicas de cuantizacion: el repositorio y el dataset asociado sirven para reproducir la medicion de KLD y top-1 frente al modelo original.
- Tareas multimodales de entrada: al conservar la torre de vision en BF16, puede usarse para describir imagenes o responder preguntas sobre ellas, siempre que el motor radiance lo soporte.
- Investigacion en decodificacion especulativa: la cabeza MTP en BF16 permite experimentar con prediccion multi-token para acelerar la generacion.
- Prototipado en entornos con VRAM limitada: al ocupar 10,07 GB el plano de texto, cabe en GPUs consumer de gama alta con suficiente memoria, aunque la compatibilidad depende de los plugins `gf2`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD media (`golden/public`, `gen.u8`) | 0,022499 |
| Top-1 (`golden/public`, 596 docs) | 94,75% |
| KLD media (595 de 596 docs, ex-`doc=93`) | 0,020504 |
| Bits por peso del plano de texto | 2,9951 bpw |
| Tamano del plano de texto | 10.069.541.888 bytes (10,070 GB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el plano de texto cuantizado ocupa 10,07 GB; a ello hay que sumar la torre de vision y la cabeza MTP en BF16, la cache KV en BF16 y el overhead del motor radiance. Con `--tp 2` se reparte entre dos GPUs.
- GPU recomendadas: AMD RDNA4 (`gfx1201`); el comando de ejemplo usa dos GPUs con tensor parallelism.
- Compatibilidad con GPU consumer: no confirmada; depende de que la GPU sea RDNA4 y de que los plugins `gf2` esten disponibles.
- Opciones de despliegue: motor radiance con los plugins `gf2` EXL3-V3 (rama `gf2-v3-q27` del repositorio de Dyluhn); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B GF2 EXL3-V3 Nano (este) | 27.000 M | 262.144 | `.rad` (radiance) | Apache 2.0 | Hugging Face, requiere plugins `gf2` |
| Qwen/Qwen3.8-27B | 27.000 M | no disponible | safetensors (presumiblemente) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | 27.000 M | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,9951 bpw: aunque el KLD medio es bajo (0,022499), la perdida de fidelidad puede ser mayor en tareas de razonamiento, codigo o matematicas que en la evaluacion de `golden/public`.
- Dependencia de hardware y software muy especificos: solo funciona con el motor radiance en AMD RDNA4 y con los plugins `gf2` de una rama concreta; no es portable a CUDA ni a otros motores sin conversion.
- Sin datos de benchmarks estandar: no hay MMLU, HumanEval ni GSM8K publicados, por lo que no se puede comparar objetivamente con el modelo base.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion; no hay evaluacion especifica en la informacion disponible.
- Idiomas: no se documenta que idiomas soporta; no se debe asumir cobertura multilingue.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base ni de la cuantizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los plugins de radiance.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por terceros.
- El SHA-256 del fichero esta publicado; conviene verificarlo tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Dyluhn/qwen3.8-27b-gf2-exl3-v3-nano
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio radiance (rama `gf2-v3-q27`): https://github.com/Dyluhn/radiance/tree/gf2-v3-q27
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Dataset de evaluacion: https://huggingface.co/datasets/StillDeadcode/qwen3.8-27b-quant-challenge
