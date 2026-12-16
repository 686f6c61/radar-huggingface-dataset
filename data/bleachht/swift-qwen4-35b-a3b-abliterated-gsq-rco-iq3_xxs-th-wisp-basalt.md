# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt es un empaquetado en formato Basalt del modelo Swift-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B orientado a razonamiento eficiente (consume aproximadamente la mitad de tokens de pensamiento que el modelo original). Lo publica el usuario bleachht combinando pesos de ukisai (fine-tune Swift en cuantización GSQ-RCO), la ablación de huihui-ai, un parche de cabeza de salida para tailandés (Wisp v3.5 de centillex) y un empaquetado específico para GPUs Ada Lovelace (sm_89, RTX 40) mediante el fork Basalt-RTX40.

El modelo es un MoE de 35B parámetros totales con 3B activos, con torre de visión, drafter MTP, drafter DFlash 2 y tabla n-gram incluidos en un único archivo autocontenido. Su relevancia radica en que permite ejecutar un MoE de 35B en GPUs consumer de 12 GB mediante cuantización IQ3_XXS (28,56 GiB en disco) con offload de expertos a RAM del sistema, manteniendo contexto de hasta 262.144 tokens y API compatible con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), con torre de visión y drafters MTP/DFlash 2 |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | 262.144 tokens (configurado con `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_XXS (28,56 GiB), IQ2_S (26,62 GiB); expertos en i-quants GSQ-RCO mixtos; cabeza de salida Q8_0; tabla n-gram IQ4_NL |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt model file v2 (`.basalt`); también disponible en GGUF en otro repositorio del mismo autor |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura MoE de 35B parámetros totales y 3B activos. Sobre él, ukisai aplicó un fine-tune denominado Swift orientado a reducir el número de tokens de razonamiento a aproximadamente la mitad. Posteriormente, huihui-ai aplicó una ablación (proyección fuera de la dirección de rechazo en 82 tensores de las capas 3 a 31), y centillex sustituyó la cabeza de salida (`output.weight`) por un parche Wisp v3.5 para mejorar la generación en tailandés, calculado desde el `lm_head` en BF16 y almacenado en Q8_0.

El empaquetado Basalt v2 incluye en un solo archivo el tokenizador, la parte densa, los expertos cuantizados (GSQ-RCO con i-quants mixtos), un bloque GGUF con la tabla n-gram IQ4_NL, los drafters MTP y DFlash 2 (copiados byte a byte de un empaquetado anterior), la torre de visión y metadatos. La verificación con `convert.py --verify` frente al GGUF oficial de huihui-ai confirma que los 1021 tensores no-cabeza son idénticos byte a byte, y solo difiere `output.weight` (Q6_K original frente a Q8_0 con parche tailandés). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (aproximadamente la mitad de tokens de pensamiento que Qwen4-35B-A3B original).
- Capacidades de visión: torre de visión incluida en el archivo, cargada dinámicamente con `--vision dynamic`.
- Decodificación especulativa mediante drafter MTP y drafter DFlash 2 incluidos en el empaquetado.
- Soporte de contexto largo: hasta 262.144 tokens con KV en int8 y 20.480 tokens de KV residentes en VRAM.
- Capacidades multilingües limitadas a tailandés e inglés, con mejora específica en tailandés gracias al parche Wisp v3.5 en la cabeza de salida.
- Servidor con API compatible con OpenAI y Anthropic (mediante Basalt-RTX40).
- Modelo abliterado: responde a solicitudes que el original rechaza (ver limitaciones).

## Casos de uso

- Asistente en tailandés para atención al cliente: el parche Wisp v3.5 en la cabeza de salida mejora la calidad de generación en tailandés, y el contexto de 262.144 tokens permite gestionar conversaciones multi-turno con historial extenso.
- Procesamiento de documentos largos con imagen: la torre de visión integrada y el contexto de 256K permiten analizar documentos escaneados o capturas con texto extenso en una sola pasada.
- Despliegue en estación de trabajo con RTX 40 de 12 GB: el empaquetado IQ3_XXS (28,56 GiB) con offload de expertos a RAM (unos 30 GB de RAM libre) permite servir el modelo localmente en una GPU consumer.
- Generación de código y razonamiento técnico en inglés: el fine-tune Swift reduce los tokens de pensamiento a la mitad, lo que abarata el coste por respuesta en tareas de razonamiento.
- Investigación sobre modelos abliterados: útil para estudiar el efecto de la ablación en el comportamiento de rechazo y en la calidad de las respuestas.
- Servidor local compatible con OpenAI/Anthropic: el servidor de Basalt-RTX40 expone APIs compatibles, lo que facilita integrar el modelo en pipelines existentes sin adaptadores adicionales.
- Evaluación de decodificación especulativa: los drafters MTP y DFlash 2 incluidos permiten medir ganancias de velocidad en inferencia especulativa sobre GPUs Ada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta mediciones de rendimiento de inferencia: con `--kv-resident 20480` se obtiene aproximadamente un +43 % de velocidad de decodificación a 233K tokens en una GPU de 12 GB; `k8v4` no aportó ganancia de decodificación y ralentizó el prefill a 233K en unos 8 segundos; `--vram-reserve-mib 1536` no penalizó el rendimiento frente a 1024 en una prueba A/B intercalada.

## Requisitos de hardware

- VRAM estimada: IQ3_XXS requiere una GPU de 12 GB o más junto con unos 30 GB de RAM del sistema libre (expertos fuera de VRAM más la tabla n-gram de 10,7 GiB con `--ple-io ram`). IQ2_S está pensado para GPUs de 8 GB, como una RTX 4070 de portátil con 32 GB de RAM.
- GPU recomendadas: RTX 40 (Ada Lovelace, sm_89) por el fork Basalt-RTX40; el autor probó IQ3_XXS en una tarjeta de 12 GB que además controla el escritorio (Windows).
- Cabe en GPU consumer: sí, en RTX 40 de 12 GB (IQ3_XXS) y de 8 GB (IQ2_S, no benchmarkeado).
- Opciones de despliegue: servidor `bin/basalt serve` de Basalt-RTX40 v0.3.10 o superior (requiere CUDA Toolkit 13 y Python 3.12+); versión GGUF para llama.cpp y LM Studio en el repositorio hermano.
- Latencia y throughput: no disponibles cifras absolutas; solo la ganancia relativa del +43 % de decodificación a 233K tokens con `--kv-resident 20480`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este empaquetado (Swift-Qwen4-35B-A3B abliterated IQ3_XXS TH-Wisp Basalt) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face, formato Basalt | Abliterado, parche tailandés, empaquetado para RTX 40 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base original, sin ablación ni parche tailandés |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, GGUF | Abliteración oficial de huihui-ai; pesos idénticos salvo la cabeza de salida |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Fine-tune Swift de razonamiento eficiente, sin ablación |

## Limitaciones y advertencias

- Modelo abliterado: se proyectó fuera la dirección de rechazo, por lo que responde a solicitudes que el original rechaza. El autor advierte explícitamente de la responsabilidad de uso y recomienda añadir salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinación: no hay datos de benchmarks que permitan cuantificarlo; la ablación y el fine-tune Swift pueden afectar a la fiabilidad.
- Idiomas: solo tailandés e inglés; no se declara soporte de español.
- Licencia Apache 2.0: permite uso comercial, pero la ablación puede implicar riesgos de contenido que conviene mitigar.
- El empaquetado Basalt solo funciona con el fork Basalt-RTX40 (v0.3.10 o superior) y GPUs Ada (sm_89); para otras GPUs hay que usar la versión GGUF.
- IQ2_S no está benchmarkeado; solo se verificó con `--verify`.
- Requiere unos 30 GB de RAM del sistema además de la VRAM en el caso IQ3_XXS.
- El servidor necesita CUDA Toolkit 13 y Python 3.12+.

## Enlaces

- Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Versión GGUF del mismo autor: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Swift GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliteración de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parche tailandés de centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Empaquetado previo TH-Wisp: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- Repositorio Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
