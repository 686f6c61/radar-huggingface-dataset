# AXERA-TECH/SmolLM2-360M-Instruct-AX650-llama.cpp

## Resumen

SmolLM2-360M-Instruct-AX650-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que adapta el modelo instructivo SmolLM2-360M-Instruct de HuggingFaceTB para su ejecución íntegra en la NPU de los System-on-Chip AX650 y AX650N mediante llama.cpp con el backend `ggml-axera`. El repositorio no contiene pesos reentrenados, sino el GGUF original en cuantización Q8_0 (369 MiB), binarios ARM64 compilados para la placa y scripts de arranque y de benchmark.

El modelo base es un transformer denso de 361.821.120 parámetros (~360M) orientado a generación de texto conversacional en inglés. El interés de esta publicación reside en que demuestra una ejecución 100 % en NPU sin retorno a CPU, con 1.399,5 tok/s en prefill de 512 tokens, 46,08 tok/s en generación y 747,7 MiB de ocupación de CMM con ventana de 8192 tokens, lo que lo hace apto para placas de borde con 4 GiB de CMM.

Resulta relevante para desarrolladores de sistemas embebidos que necesitan un asistente conversacional local de baja huella de memoria sobre hardware con acelerador NPU dedicado, sin depender de GPU ni de conectividad a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base SmolLM2-360M-Instruct); ejecución mediante llama.cpp con backend ggml-axera sobre NPU AX650/AX650N |
| Parametros totales | 361.821.120 (~360M) |
| Parametros activos | No aplica: modelo denso, no es MoE |
| Longitud de contexto | 8192 tokens (configuración por defecto del script de arranque, `-c 8192`) |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits) incluido en el repositorio |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`smollm2-360m-instruct-q8_0.gguf`, 369 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente, SmolLM2-360M-Instruct de HuggingFaceTB, es un transformer denso de 361.821.120 parámetros con objetivo de generación de texto e instrucciones, afinado para conversación en inglés. Esta publicación de AXERA-TECH no documenta el entrenamiento del modelo base: no se indica en la información disponible el número de tokens, la composición del corpus ni si hubo etapas de RLHF, DPO u otras.

La aportación técnica del repositorio es el despliegue: binarios ARM64 de llama.cpp compilados con el backend genérico `ggml-axera` (build `38fc17d0e`), que ejecutan la inferencia completa en la NPU sin fallback a CPU. El paquete incluye seis ejecutables: `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`, junto con `run.sh` y `bench.sh` para arranque y reproducción de benchmarks. La prueba documentada emplea `-ngl 99 -fa 1 -b 512 -ub 512`, es decir, volcado completo de capas al acelerador y atención flash activada.

## Capacidades

- Generación de texto en inglés en formato conversacional e instrucciones, al derivar de un modelo de la familia SmolLM2-Instruct.
- Ejecución íntegra en NPU con soporte GGUF estándar de la comunidad, lo que permite usar el mismo fichero de pesos que en otras implementaciones de llama.cpp.
- Servidor HTTP compatible con la API de OpenAI (`llama-server`), expuesto por defecto en el puerto 8080, con soporte de concurrencia configurable (`NP=2` en el script documentado).
- Modo de conversación por línea de comandos mediante `sh run.sh -c`.
- Gestión de contexto largo hasta 8192 tokens en una placa con 4 GiB de CMM.
- Rol de asistente de instrucciones del modelo base; no se documentan tool calling, function calling, razonamiento en varios pasos ni capacidades multimodales en esta publicación.
- No se documenta capacidad multilingüe: la etiqueta de idioma es únicamente inglés.

## Casos de uso

- Asistente de voz o chat local en placas AX650N embebidas: el modelo cabe en 747,7 MiB de CMM con 8192 tokens de contexto y arranca con `sh run.sh -s 8080`, permitiendo un endpoint compatible con OpenAI en dispositivos sin GPU.
- Atención al cliente en kioscos o terminales industriales desconectados de la nube: la ventana de 8192 tokens permite mantener conversaciones multi-turno con historial extenso sin salir del dispositivo.
- Procesamiento de texto en el borde para resúmenes y clasificación: los 46 tok/s de decodificación y 1.399,5 tok/s de prefill hacen viable procesar lotes de peticiones cortas con latencia de decenas de milisegundos por respuesta de 64 tokens.
- Diseño de prototipos de aplicaciones de IA generativa sobre NPU: el paquete, con los seis binarios y los scripts de benchmark, sirve para caracterizar IQ y latencias en placas AX650 antes de portar modelos mayores.
- Evaluación de la cadena llama.cpp + ggml-axera: el comando `sh bench.sh` reproduce pp512, pp2048, pp4096 y tg128, útil para laboratorios que comparan backends NPU en inferencia de LLM.
- Automatización de anotaciones y extracción de datos en dispositivos industriales donde no hay conectividad ni presupuesto de GPU, siempre que el texto esté en inglés.
- Servicio de dos vías concurrentes en una placa: el arranque con `NP=2 CTX=8192` proporciona dos slots de servicio para atender peticiones simultáneas de un portal local o de varios nodos sensores.

## Benchmarks y rendimiento

Resultados publicados por el autor en placa AX650N (4 GiB CMM), GGUF oficial Q8_0, build `38fc17d0e`, un usuario, ejecución 100 % NPU:

| Prueba | Resultado |
|---|---|
| `pp512` | 1.399,5 tok/s |
| `pp2048` | 1.050,8 tok/s |
| `pp4096` | 697,3 tok/s |
| `tg128` | 46,08 tok/s |

Decodificación (`tg64`) según profundidad de contexto:

| Contexto | Velocidad | Variación |
|---|---:|---:|
| `d0` (corto) | 46,44 tok/s | Línea base |
| `d4096` | 29,18 tok/s | −37,2 % |
| `d7680` | 22,58 tok/s | −51,4 % |

Memoria con `-c 8192` y `-np 1`: 747,7 MiB de CMM y 269,0 MiB de pico `VmHWM` en el sistema anfitrión.

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas numéricas frente a otros modelos.

## Requisitos de hardware

- Plataforma objetivo: SoC de borde AX650 / AX650N con 4 GiB de CMM y 2 GiB de memoria de sistema.
- VRAM/CMM estimada: 747,7 MiB de CMM con contexto de 8192 tokens y un único slot; el propio paquete ocupa 369 MiB de disco (pesos Q8_0) y unos 480 MiB en total con binarios, con recomendación de reservar al menos 1 GiB libres.
- No se ha publicado ejecución en GPUs dedicadas (A100, H100, RTX 4090): la publicación está orientada a NPU AX650.
- Opciones de despliegue: llama-server, llama-cli, llama-completion, llama-mtmd-cli, llama-bench y llama-perplexity del paquete binario ARM64; los scripts `run.sh` y `bench.sh` configuran `LD_LIBRARY_PATH` hacia `/soc/lib` y deben invocarse con `sh`.
- Concurrencia: el script admite `NP=1` (por defecto) y `NP=2` con `CTX=8192`.
- Latencia y throughput: ver sección de benchmarks (46,08 tok/s de decodificación y 1.399,5 tok/s de prefill de 512 tokens).
- Cierre del servicio: `Ctrl+C` (SIGINT) para liberar correctamente recursos de la NPU y memoria CMM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Ejecución en NPU AX650 |
|---|---:|---:|---|---|---|
| SmolLM2-360M-Instruct-AX650-llama.cpp | 361.821.120 | 8192 tokens (script de arranque) | Apache-2.0 | GGUF Q8_0 + binarios ARM64 en Hugging Face | Sí, 100 % NPU, 1.399,5 tok/s en `pp512` |
| SmolLM2-360M-Instruct (HuggingFaceTB) | 361.821.120 | No disponible en la información proporcionada | Apache-2.0 | Transformers y cuantizaciones GGUF en Hugging Face | No documentado; requiere backend ggml-axera |
| SmolLM2-135M-Instruct (HuggingFaceTB) | No disponible | No disponible | Apache-2.0 | Hugging Face | No documentado en la información disponible |
| SmolLM2-1.7B-Instruct (HuggingFaceTB) | No disponible | No disponible | Apache-2.0 | Hugging Face | No documentado en la información disponible |

Los dos últimos se incluyen como referencia de la misma familia por licencia y disponibilidad de armazón de modelos; no se dispone en la información proporcionada de sus cifras de parámetros, contexto ni rendimiento en este hardware.

## Limitaciones y advertencias

- Modelo pequeño (360M): la capacidad de razonamiento, matemáticas y conocimiento factual es muy inferior a la de modelos de miles de millones de parámetros; no se han publicado benchmarks que respalden su rendimiento en tareas complejas.
- Solo soporta inglés según las etiquetas del repositorio; no hay declaración de otros idiomas.
- Riesgo de alucinación elevado en un modelo de este tamaño, especialmente en preguntas abiertas o con contexto poco detallado.
- Degradación medible del throughput con contexto largo: −37,2 % a 4096 tokens y −51,4 % cerca de 8K, lo que afecta a la latencia en chats extensos.
- Dependencia estricta del hardware AX650/AX650N y de las bibliotecas del sistema en `/soc/lib`; los binarios son ARM64 y no hay versión para x86 ni para GPU convencional.
- No se documenta tool calling ni orquestación de agentes en esta publicación, por lo que no debe asumirse compatibilidad con flujos de herramientas.
- El paquete no es un modelo nuevo: los pesos son los originales de SmolLM2-360M-Instruct en GGUF; cualquier limitación del modelo base se hereda íntegramente.
- El repositorio no declara garantías de soporte ni versiones actualizadas más allá del build `38fc17d0e`.
- Uso comercial permitido por Apache-2.0, pero debe cumplirse la atribución y la conservación de avisos de licencia del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/SmolLM2-360M-Instruct-AX650-llama.cpp
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Licencia Apache-2.0 del repositorio: https://huggingface.co/AXERA-TECH/SmolLM2-360M-Instruct-AX650-llama.cpp/blob/main/LICENSE
- No se han encontrado en la información disponible otros enlaces a papers, blogs o demos.
