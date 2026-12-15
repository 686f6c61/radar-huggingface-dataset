# disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G es un empaquetado en formato Basalt v3 de un modelo MoE (mixture of experts) de la familia DeepSeek-V4.1-Flash, en su variante 1214 abliterated (con el comportamiento de rechazo reducido) y cuantizado en precisión mixta por OrcaRouter. El paquete lo publica el usuario disillusioned para el motor de inferencia Basalt, orientado a ejecutar modelos de gran tamaño en hardware de consumo mediante descarga bajo demanda de expertos desde NVMe.

El modelo es solo texto: se han omitido los pesos de visión y de DSpark, y se incluye el tokenizador, la plantilla de chat y una tabla Engram de 110,6 GB en cuantización IQ4_NL. El repositorio ocupa 227,6 GB y los expertos enrutados usan formatos IQ1_S, IQ1_M e IQ2_XXS. Está pensado para investigación, con licencia MIT heredada de los pesos base de DeepSeek.

Su relevancia radica en que demuestra una vía práctica para servir un MoE de gran escala con 32 GB de VRAM y 64 GB de RAM, apoyándose en almacenamiento NVMe PCIe 5.0 para los expertos no residentes, con un contexto configurado de hasta 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, con tabla Engram de n-gramas y precisión mixta por experto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens configurados (no probado a longitud completa) |
| Tipos de cuantizacion | Precisión mixta: expertos enrutados en IQ1_S, IQ1_M e IQ2_XXS; tabla Engram en IQ4_NL; KV cache en FP8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | Basalt v3 (fichero único `.basalt`, 227,55 GB); origen GGUF |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de DeepSeek-V4.1-Flash-1214, con pesos base publicados por DeepSeek bajo licencia MIT. OrcaRouter produjo las mezclas GGUF abliterated (que reducen el comportamiento de rechazo del modelo) y acredita a Unsloth el port de la plantilla de chat. Sobre esa base, disillusioned ha generado un paquete Basalt v3 de precisión mixta con etiqueta de objetivo de memoria de 128G.

La innovación técnica principal del paquete es la gestión de memoria en capas: los pesos se reparten entre GPU (18,9 GiB), RAM del host (7,9 GiB) y expertos respaldados por NVMe (79,1 GiB), que Basalt lee bajo demanda. Además, el modelo incorpora una tabla Engram de n-gramas de 110,6 GB en IQ4_NL que excede la RAM de la máquina de pruebas (64 GB); Basalt solapa las lecturas de Engram con otro trabajo para ocultar parte de la latencia. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino, con soporte de modo de razonamiento (thinking) desactivable.
- Seguimiento de instrucciones y generación de JSON y esquemas estructurados (validado en las pruebas locales: 2/2 en JSON, 1/1 en esquema).
- Tool calling y function calling (5/5 en pruebas con fixtures) y recuperación tras errores de herramienta (2/2).
- Razonamiento multi-paso y uso en agentes, aunque las pruebas de recuperación de herramientas se hicieron sin ejecutar realmente las llamadas.
- Capacidades multilingües limitadas a inglés y chino.
- Sin visión ni audio: los pesos de visión y DSpark se omitieron en este paquete.
- Comportamiento de rechazo reducido (abliterated), lo que implica menor probabilidad de negarse a peticiones.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con un contexto configurado de hasta 131.072 tokens, siempre que se acepte que la longitud completa no está validada y que el despliegue requiera el motor Basalt.
- Generación de código en producción: soporta tool calling y salida estructurada (JSON y esquemas), lo que permite integrarlo en pipelines que necesiten invocar funciones o herramientas, aunque el rendimiento de decodificación en código es de unos 29 tok/s con offload NVMe.
- Asistentes de agentes con invocación de herramientas: las pruebas locales muestran 5/5 en llamadas a herramientas y 2/2 en recuperación de errores, adecuado para flujos multi-paso donde el agente debe encadenar funciones.
- Procesamiento de documentos largos en inglés o chino: el contexto de 131.072 tokens permite resumir o extraer información de entradas extensas, con la advertencia de que la longitud máxima no se ha probado.
- Investigación sobre alineación y seguridad: al tratarse de una variante abliterated, es útil para estudiar el comportamiento de rechazo y los sesgos de modelos sin filtros, en entornos controlados.
- Prototipado de MoE de gran escala en hardware de consumo: con 32 GB de VRAM y 64 GB de RAM más NVMe, sirve para experimentar con modelos que normalmente requerirían múltiples GPUs de datacenter.
- Evaluación de motores de inferencia: el paquete incluye checksums y pruebas de humo, útil para validar el soporte Basalt v3 y la carga de expertos desde disco.

## Benchmarks y rendimiento

Pruebas locales del autor (un cliente, un calentamiento, KV FP8, decodificación greedy, seed 42, thinking off; mediana de cinco peticiones de 128 tokens en streaming):

| Release | Workload | Valid trials | Decode (tok/s) | TTFT (s) |
|---|---|---:|---:|---:|
| 128G | Prosa | 5/5 | 30,51 [21,97–35,90] | 1,05 |
| 128G | Código | 5/5 | 29,33 [18,98–31,56] | 1,13 |

Rendimiento teórico de decodificación con la tabla Engram completa en RAM (no medido, escenarios ilustrativos):

| Workload | Sin ahorro | 1 ms ahorrado | 5 ms ahorrados |
|---|---:|---:|---:|
| Prosa | 30,51 tok/s | 31,47 tok/s | 36,00 tok/s |
| Código | 29,33 tok/s | 30,22 tok/s | 34,37 tok/s |

Comprobaciones funcionales locales (18 peticiones, límite de 128 tokens): precisión de respuesta 5/6, seguimiento de instrucciones 2/2, JSON 2/2, esquema 1/1, llamadas a herramientas 5/5, recuperación de herramientas 2/2; total 17/18. El autor advierte que estas pruebas no establecen paridad con benchmarks upstream y que no pudo confirmar el rendimiento completo ni reproducir las puntuaciones de calidad, rechazo y caveats del modelo original. No hay resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,9 GiB de pesos en GPU según la colocación de arranque del autor, más KV cache y buffers temporales (no incluidos en esa cifra).
- RAM del host: 7,9 GiB de pesos residentes; el autor recomienda reservar 6 GiB libres (parámetro `--ram-reserve-mib 6144`) y un presupuesto de expertos en host de 8 GiB (`--resident-budget-gib 8`).
- Almacenamiento: 79,1 GiB de expertos respaldados por NVMe; se recomienda SSD NVMe PCIe 5.0 (probado con Samsung 9100 PRO de 2 TB).
- Hardware probado: NVIDIA GeForce RTX 5090 de 32 GB (Blackwell, SM 120) con 64 GB de RAM.
- GPU recomendadas: no hay datos para otras GPU; por el requisito de SM 120 y CUDA 13, el motor Basalt debe compilarse para la arquitectura correspondiente.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con offload a RAM y NVMe, según la configuración probada.
- Opciones de despliegue: motor Basalt v3 (compilación en Linux con CUDA 13, GCC 13+, CMake, Ninja, Git y uv, más un parche de prefill BF16); el origen es GGUF, por lo que potencialmente es convertible a otros motores, aunque no se documenta.
- Latencia y throughput: 30,51 tok/s en prosa y 29,33 tok/s en código; TTFT de 1,05 s y 1,13 s respectivamente, con decodificación greedy y KV FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-abliterated-GGUF (OrcaRouter) | no disponible | no disponible | no disponible en esta ficha | MIT (heredada) | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G (este) | no disponible | 131.072 configurados | 30,51 tok/s prosa, 29,33 tok/s código; 17/18 en checks locales | MIT | Basalt v3, 227,55 GB |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada; la única diferencia documentada es el formato de empaquetado, la cuantización de precisión mixta y el objetivo de memoria de 128G.

## Limitaciones y advertencias

- Modelo abliterated: OrcaRouter redujo el comportamiento de rechazo, por lo que puede generar contenido dañino; el autor lo marca como uso de investigación y exige salvaguardas antes de desplegarlo.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad ni de paridad con el modelo base; las pruebas locales son de alcance reducido.
- Contexto: los 131.072 tokens están configurados pero no se han probado a longitud completa.
- Idiomas: solo inglés y chino; no hay soporte documentado de español ni de otros idiomas.
- Sin modalidades: visión y DSpark omitidos; es un modelo exclusivamente de texto.
- Licencia MIT: permite uso comercial, pero la naturaleza abliterated y la falta de evaluaciones de seguridad hacen recomendable una revisión legal y de riesgos antes de producción.
- Requisitos de despliegue: depende del motor Basalt v3 con un parche de prefill BF16 y compilación específica para SM 120; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- La tabla Engram de 110,6 GB excede los 64 GB de RAM de la máquina de pruebas, lo que limita el rendimiento y obliga a lecturas bajo demanda.
- El autor no pudo ejecutar un benchmark emparejado completo por el offload a NVMe, por lo que el rendimiento en producción puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G
- Modelo base GGUF (OrcaRouter): https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Notas de uso del origen: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF/blob/5eb4c98642af002456366f559d3b27419d2cc53b/README.md
- Pesos base DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de compilación de Basalt: https://github.com/jesdga95/basalt/blob/aaec0942c50a7c5877833cab6fc7a8b99df29564/docs/building.md
- Parche de prefill BF16: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G/blob/main/bf16-prefill.patch
- Checksums: https://huggingface.co/disillusioned/DeepSeek-V4.1-Flash-1214-abliterated-Basalt-128G/blob/main/SHA256SUMS
