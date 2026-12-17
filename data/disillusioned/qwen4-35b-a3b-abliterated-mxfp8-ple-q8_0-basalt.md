# disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt

## Resumen

Esta ficha describe el paquete cuantizado `disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt`, una conversión en formato Basalt del modelo base `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez es una versión "abliterated" (con el comportamiento de rechazo reducido mediante edición de pesos) de la familia Qwen4 de 35.000 millones de parámetros totales con 3.000 millones activos por token, es decir, una arquitectura de mezcla de expertos (MoE). El paquete está orientado a GPU NVIDIA Blackwell y combina expertos enrutados en MXFP8 (E4M3 con escala UE8M0 cada 32 valores) con una tabla n-gram por capa en Q8_0, proyecciones densas y cabeza de salida en int8, y hyper-connections en FP8.

El modelo resuelve el problema de desplegar un MoE de 35B en tarjetas de 32 GB (como la RTX 5090) con contexto de hasta 1.048.576 tokens, manteniendo una fidelidad al BF16 original notablemente superior a la de los paquetes NVFP4 del mismo autor: la divergencia KL media frente a BF16 baja de 0,0697 a 0,0448 y la concordancia top-1 sube del 93,55 % al 94,96 %. La contrapartida es un mayor tamaño (30,9 GiB solo en expertos enrutados) y una penalización de velocidad en tarjetas de 32 GB, porque parte de los expertos debe residir en memoria del host.

Es relevante ahora porque el autor publica mediciones reproducibles con el runtime Basalt 0.8.0 sobre una única RTX 5090, incluyendo decodificación especulativa con DFlash 2 y un MTP head actualizado, y porque documenta explícitamente el compromiso entre fidelidad numérica, memoria y rendimiento, algo poco habitual en cuantizaciones de MoE. El modelo base está etiquetado como `image-text-to-text`, por lo que conserva torre de visión y plantilla de chat del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con 40 capas, hyper-connections y torre de visión |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | 1.048.576 tokens (configurado en las pruebas con `--max-context 1048576`) |
| Tipos de cuantizacion | MXFP8 (E4M3, escala UE8M0 cada 32 valores) en expertos enrutados; Q8_0 en tabla n-gram por capa; int8 en proyecciones densas y cabeza de salida; FP8 en hyper-connections; KV cache NVFP4 opcional |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete `.basalt` (Basalt 0.8.0), 59,7 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 35B de parámetros totales y 3B activos, distribuidos en 40 capas con expertos enrutados (proyecciones gate, up y down). Sobre esa base, el paquete Basalt aplica una cuantización por partes: los expertos enrutados se redondean una sola vez desde los pesos BF16 de OrcaRouter (revisión `4ef6fe6d`) a MXFP8 con valores E4M3 al más cercano y una escala de potencia de dos (UE8M0) por cada 32 valores, sin calibración; la tabla n-gram por capa se guarda en Q8_0 con bloques de 32; las proyecciones densas y la cabeza de salida en int8; y las hyper-connections en FP8. La torre de visión, el tokenizador y la plantilla de chat se conservan tal cual del modelo fuente.

El paquete incluye dos drafters para decodificación especulativa: el MTP head actualizado de OrcaRouter (`e21b34a6`) y DFlash 2 de `RadixArk/Qwen4-35B-A3B-Dflash2`, que es el predeterminado. La salida greedy de Basalt es bit a bit idéntica con cualquiera de los drafters o sin ellos, de modo que el drafter solo afecta a la velocidad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; los datos de entrenamiento no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno, con separación de razonamiento en la API.
- Razonamiento y modo de pensamiento (reasoning split expuesto por el servidor).
- Generación de código y tareas de programación, según las etiquetas del modelo (`coding`).
- Capacidades agénticas y de razonamiento multi-paso (`agentic`).
- Soporte de tool calling / function calling a través de la API compatible con OpenAI (`/v1/chat/completions`, tool calls).
- Capacidades multimodales de imagen a texto (`image-text-to-text`, torre de visión conservada).
- Multilingüe limitado a inglés y chino.
- Comportamiento "uncensored" por abliteración, orientado a red teaming de IA (`ai-red-team`).
- Decodificación especulativa con DFlash 2 o MTP head para acelerar la inferencia.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Generación de código en producción: soporta tool calling y la API compatible con OpenAI, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas.
- Agentes autónomos multi-paso: las etiquetas `agentic` y el soporte de tool calls permiten construir bucles de planificación y ejecución con llamadas a funciones, revisando las salidas antes de actuar por el riesgo de la abliteración.
- Análisis de documentos e imágenes: al conservar la torre de visión y el pipeline `image-text-to-text`, sirve para extracción de información de capturas, formularios o diagramas combinada con texto.
- Red teaming y evaluación de seguridad: la versión abliterated reduce el comportamiento de rechazo, lo que la hace útil para probar defensas y generar casos adversarios en entornos controlados.
- Despliegue local en estación de trabajo con RTX 5090: con el runtime Basalt 0.8.0 y los flags documentados (`--kv nvfp4 --max-context 1048576 --ple-io direct --mmap-experts --max-running 64 --spec 8`) se puede servir un MoE de 35B en 32 GB con contexto de 1M tokens.
- Servicio compatible con Anthropic Messages API: el servidor Basalt habla tanto OpenAI como Anthropic Messages, lo que facilita sustituir proveedores en aplicaciones existentes.
- Razonamiento con separación de trazas: el servidor expone el razonamiento separado del texto final, útil para auditoría y para pipelines que solo consumen la respuesta.

## Benchmarks y rendimiento

Fidelidad al BF16 de OrcaRouter (revisión `4ef6fe6d`), suite de calidad de Basalt, 205.011 filas de tokens de asistente sobre 410 conversaciones, con `--kv int8 --spec 0 --max-context 5120`:

| Metrica | Original (IQ4_NL table) | Q8_0 table | MXFP8 experts, Q8_0 table |
|---|---:|---:|---:|
| Divergencia KL media frente a BF16 | 0,0711 ± 0,0037 | 0,0697 ± 0,0036 | 0,0448 ± 0,0024 |
| Divergencia KL, percentil 99 | 1,135 | 1,121 | 0,722 |
| Concordancia top-1 con BF16 | 93,46 ± 0,27 % | 93,55 ± 0,27 % | 94,96 ± 0,21 % |
| Ratio de perplejidad frente a BF16 | 1,0472 ± 0,0027 | 1,0466 ± 0,0026 | 1,0192 ± 0,0012 |

Rendimiento en una RTX 5090 (32 GB, 600 W, driver 621.40, Windows 11) con Basalt 0.8.0, contexto de 1.048.576 tokens, 64 slots y DFlash 2:

| Metrica | MXFP8 frente a NVFP4 |
|---|---|
| Decodificación | 31 % a 44 % más lenta |
| Lectura de prompt largo | 66 % más lenta |
| 32 peticiones concurrentes | 62 % a 72 % más lentas |

Mejoras de calidad reportadas frente al paquete Q8_0-table: MMLU-Pro sube 3,4 puntos (p = 0,012) y GPQA Diamond 7,6 puntos (p = 0,053); frente al paquete original, GPQA Diamond sube 13,7 puntos (p = 0,0007). Los conjuntos de seguridad no cambian de forma significativa. No se han publicado resultados completos de benchmarks del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 59,7 GB en disco; solo los expertos enrutados en MXFP8 suman 30,9 GiB (frente a 16,9 GiB en los paquetes NVFP4).
- GPU recomendadas: NVIDIA Blackwell. El autor indica que una RTX PRO Blackwell de 48 GB o 96 GB debería alojar todos los pesos en GPU, aunque no está probado.
- En RTX 5090 (32 GB) con los flags documentados, 1.910 de los 10.240 expertos enrutados permanecen en memoria del host desde el inicio, y hasta 4.261 cuando el contexto completo está en uso.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB, con expertos parcialmente en host memory; reducir `--max-context` y `--max-running` libera VRAM para más expertos.
- Opciones de despliegue: runtime Basalt 0.8.0 (binario `basalt.exe serve` para Windows), con API OpenAI y Anthropic Messages; `--drafter mtp` selecciona el MTP head en lugar de DFlash 2. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo las penalizaciones relativas frente a los paquetes NVFP4 indicadas en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt | 35B totales, 3B activos | 1.048.576 tokens | KL 0,0448; top-1 94,96 %; 31-44 % más lento en decode que NVFP4 | Apache 2.0 | Hugging Face, formato Basalt |
| disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt | 35B totales, 3B activos | 1.048.576 tokens | Expertos en 16,9 GiB; más rápido en RTX 5090, menor fidelidad | Apache 2.0 | Hugging Face, formato Basalt |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | No disponible | Referencia BF16 del paquete | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | Drafter para decodificación especulativa | No disponible | Hugging Face |

## Limitaciones y advertencias

- La abliteración reduce sustancialmente el comportamiento de rechazo; el modelo puede producir respuestas dañinas o inexactas. Revisar las salidas antes de actuar sobre ellas, especialmente las llamadas a herramientas.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan evaluaciones específicas de factualidad en la información disponible.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" traslada al usuario la responsabilidad sobre el filtrado y la moderación en producción.
- En tarjetas de 32 GB, parte de los expertos reside en memoria del host, con penalizaciones de velocidad de hasta el 72 % en concurrencia alta frente a los paquetes NVFP4.
- El soporte completo en GPU de 48 GB o 96 GB no está probado por el autor.
- El formato `.basalt` requiere el runtime Basalt; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- El paquete está orientado a GPU NVIDIA Blackwell; no se documenta funcionamiento en arquitecturas anteriores.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-MXFP8-PLE-Q8_0-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Model card del modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/blob/e21b34a6b62ace7287f2473efb86c395f5bc1823/README.md
- Paquete NVFP4 del mismo autor: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-NVFP4-PLE-Q8_0-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.8.0: https://github.com/jesdga95/basalt/releases/tag/v0.8.0
- Suite de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
