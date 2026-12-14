# bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt es un empaquetado cuantizado en formato Basalt (v2) del fine-tune Swift-Qwen4-35B-A3B de UkisAI, derivado del modelo MoE Qwen4-35B-A3B de Qwen. Lo publica el usuario de Hugging Face bleachht y combina tres modificaciones sobre el modelo base: la fine-tune de razonamiento eficiente de UkisAI (que reduce aproximadamente a la mitad los tokens de razonamiento), la abliteración de huihui-ai (proyección fuera de los pesos de la dirección de rechazo en 82 tensores de las capas 3 a 31) y un parche de cabeza de salida para tailandés denominado Wisp v3.5, obra de centillex.

El modelo está pensado para ejecutarse en GPU de consumo de la familia Ada Lovelace (RTX 40, `sm_89`) mediante el fork Basalt-RTX40, que permite cargar un MoE de 35B parámetros totales con solo unos 11 GiB de expertos activos en VRAM y el resto en RAM del sistema. Cada archivo `.basalt` es autocontenido: incluye la torre de visión, los borradores MTP y DFlash 2 para decodificación especulativa, y la tabla n-gram en IQ4_NL.

Su relevancia es acotada pero concreta: demuestra que es posible servir un MoE multimodal de 35B con contexto de 256K en tarjetas de 12 GB (o incluso 8 GB en la variante IQ2_S), a costa de requerir 30 GB de RAM libre y un runtime específico. La licencia es Apache 2.0 y los idiomas declarados son tailandés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B) con torre de visión, borradores MTP y DFlash 2 |
| Parametros totales | 35B (A3B, aproximadamente 3B activos) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ3_XXS (28,56 GiB) e IQ2_S (26,62 GiB); expertos en i-quants mixtos GSQ-RCO; cabeza de salida en Q8_0; tabla n-gram en IQ4_NL |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`); existe GGUF equivalente en otro repositorio del mismo autor |

Datos adicionales del empaquetado IQ3_XXS: 30.670.658.880 bytes, 19 secciones, SHA-256 `09d55cb164a354cb75a1c70108a90d9954798657dfb08d5b0e02fede4ab24df8`. Probado con Basalt-RTX40 v0.3.10 (release Windows x64).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35B parámetros totales con aproximadamente 3B activos por token, lo que permite un throughput alto con huella de memoria reducida. Sobre esa base, UkisAI aplicó una fine-tune orientada a eficiencia de razonamiento que, según la model card, consume aproximadamente la mitad de tokens de pensamiento que el modelo original. Posteriormente huihui-ai aplicó abliteración: se proyectó fuera de los pesos la dirección de rechazo en 82 tensores correspondientes a las capas 3 a 31.

El empaquetado de bleachht añade un parche de cabeza de salida para tailandés (Wisp v3.5, de centillex) calculado a partir del `lm_head` en BF16 y almacenado en Q8_0. La verificación con `convert.py --verify` frente al GGUF oficial abliterado de huihui-ai confirma que los 1021 tensores no-cabeza son idénticos byte a byte, y que la única diferencia es `output.weight` (cabeza Q6_K original frente a la cabeza Q8_0 parcheada para tailandés).

El runtime Basalt-RTX40 añade decodificación especulativa mediante los borradores MTP y DFlash 2 incluidos en el archivo, además de una tabla n-gram en IQ4_NL para acelerar la generación. La torre de visión se carga de forma dinámica solo cuando llega una imagen (`--vision dynamic`).

## Capacidades

- Generación de texto y razonamiento en modo thinking, con etiquetas think y consumo reducido de tokens de razonamiento respecto al Qwen4 base.
- Capacidad multimodal: torre de visión incluida en el paquete, con carga dinámica bajo demanda.
- Soporte de tool calling y function calling a través de las APIs compatibles con OpenAI y Anthropic que expone el servidor Basalt.
- Razonamiento multi-paso y uso en agentes, favorecido por la ventana de 256K tokens.
- Multilingüe limitado a tailandés e inglés, con mejora específica en la cabeza de salida para tailandés.
- Decodificación especulativa nativa (MTP y DFlash 2) y aceleración por tabla n-gram.
- Contexto largo de hasta 262.144 tokens con KV cache en int8 y opción de mantener residentes los primeros 20K tokens de KV (`--kv-resident 20480`).

## Casos de uso

- Atención al cliente en tailandés e inglés: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite arrastrar historiales largos e información de cuenta sin truncar; la cabeza parcheada Wisp v3.5 mejora la calidad de salida en tailandés.
- Asistente de código en pipelines de CI/CD: con tool calling y APIs compatibles con OpenAI, puede integrarse en flujos de revisión de código o generación de parches ejecutándose en una RTX 4090 o similar con 30 GB de RAM libre.
- Análisis de documentos con imágenes: la torre de visión permite extraer información de capturas, diagramas o documentos escaneados, cargándose solo cuando hay una imagen en la petición.
- Agentes autónomos de múltiples pasos: la ventana de 256K y el modo thinking eficiente permiten planificar tareas largas con menos tokens de razonamiento, reduciendo coste y latencia.
- Procesamiento de textos legales o administrativos en tailandés: la combinación de contexto largo y cabeza de salida específica para tailandés lo hace adecuado para resúmenes y extracción de cláusulas en documentos extensos.
- Despliegue en estaciones de trabajo con GPU de consumo: un equipo con RTX 4070 (8 GB) y 32 GB de RAM puede servir la variante IQ2_S, útil para prototipado local o entornos de desarrollo sin acceso a clúster.
- Investigación sobre abliteración y alineación: el paquete permite estudiar el efecto de la proyección de la dirección de rechazo en un MoE de 35B, con pesos verificados byte a byte frente a la release oficial de huihui-ai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta mediciones de rendimiento del runtime: con `--kv-resident 20480` en una tarjeta de 12 GB se obtuvo aproximadamente un +43 % de velocidad de decodificación a 233K tokens de contexto; `--kv int8` frente a `k8v4` no dio ganancia en decodificación y hacía el prefill a 233K unos 8 segundos más lento. La variante IQ2_S no ha sido benchmarkeada todavía (solo `--verify` correcto).

## Requisitos de hardware

- VRAM: la variante IQ3_XXS ocupa 28,56 GiB en disco con 11,28 GiB de expertos; está pensada para tarjetas de 12 GB o más con unos 30 GB de RAM libre. La variante IQ2_S ocupa 26,62 GiB con 9,39 GiB de expertos y apunta a tarjetas de 8 GB, como una RTX 4070 de portátil con 32 GB de RAM.
- GPU recomendadas: RTX 40 (Ada Lovelace, `sm_89`) por ser el objetivo del fork Basalt-RTX40; no se documenta soporte para A100, H100 ni otras arquitecturas.
- GPU de consumo: sí, cabe en RTX 4070 de 8 GB (IQ2_S) y en tarjetas de 12 GB (IQ3_XXS), compartiendo la GPU con el escritorio mediante `--vram-reserve-mib 1536`.
- Opciones de despliegue: Basalt-RTX40 v0.3.10 o superior (Windows x64, Python 3.12+, CUDA Toolkit 13); existe GGUF equivalente para llama.cpp y LM Studio en otro repositorio del autor. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo la mejora relativa del +43 % en decodificación a 233K con `--kv-resident 20480`. El uso de CPU es alto durante la generación con `--pool-workers` en automático (23 workers en el equipo de prueba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Swift-Qwen4-35B-A3B abliterated TH-Wisp Basalt) | 35B totales / 3B activos | 256K | Apache 2.0 | Basalt (RTX 40) y GGUF | Abliterado, parche tailandés, visión y borradores incluidos |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 (heredada) | Hugging Face | Fine-tune de razonamiento eficiente, sin abliterar ni parche tailandés |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 (heredada) | GGUF | Abliterado oficial; cabeza Q6_K original sin parche tailandés |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin fine-tune ni abliteración |

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado la dirección de rechazo, por lo que responde a peticiones que el original rechaza. Es responsabilidad del usuario añadir salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la degradación de calidad frente al modelo base.
- Idiomas limitados a tailandés e inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- La variante IQ2_S no está benchmarkeada; su calidad y velocidad son desconocidas más allá de que la verificación de integridad pasa.
- Dependencia de un runtime específico (Basalt-RTX40) y de CUDA 13; no hay soporte documentado para GPUs no Ada ni para servidores Linux, solo release Windows x64.
- Requiere unos 30 GB de RAM del sistema además de la VRAM, lo que excluye equipos con menos memoria aunque la GPU sea suficiente.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento derivado de la abliteración puede incumplir políticas de uso aceptable en productos expuestos al público.
- El contexto de 256K exige configuraciones específicas (`--kv int8`, `--kv-resident 20480`, `--max-context 262144`) y consume VRAM adicional; sin ellas el rendimiento cae.
- El modelo tiene 11 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-TH-Wisp-Basalt
- GGUF equivalente: https://huggingface.co/bleachht/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Abliteración oficial: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parche tailandés Wisp: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Runtime Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Paquete previo del mismo autor: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
