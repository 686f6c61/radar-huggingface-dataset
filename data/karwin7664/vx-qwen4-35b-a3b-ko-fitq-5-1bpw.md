# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw es una cuantización GGUF de tipo FITQ-128, sin calibración (zero-imatrix), del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 40 capas, dimensión oculta de 2048, 256 expertos enrutados de los cuales 8 están activos más 1 experto compartido, y dimensión de feed-forward de 512. La cuantización está pensada específicamente para el motor de inferencia VoltaXceed, del mismo autor, y para hardware Volta (Tesla V100), un nicho tradicionalmente mal cubierto por los motores de inferencia modernos.

La ficha del autor destaca tres innovaciones: una receta de cuantización FITQ propietaria que combina FITQ_T5 en las matrices gate/up/down con proyecciones densas Q8_0 y routers en BF16; una adaptación al coreano mediante una LoRA (m=0.15) integrada en las proyecciones densas que reduce la fuga de tokens de otros idiomas; y un drafter MTP oficial embebido (actualización del 7 de diciembre de 2026) para decodificación especulativa sin GPUs adicionales. El resultado es un modelo de 56.376.690.560 parámetros totales que ocupa 24,54 GB en VRAM más 11,52 GB de RAM del host para el shard PLE, y que cabe en una sola V100 de 32 GB o en configuraciones multi-GPU de 16 GB.

Es relevante porque demuestra que es posible servir un MoE de ~56B parámetros en hardware Volta con pérdida de calidad medible y acotada (KL media de 0,04593 frente a la referencia Q8_0), algo que las herramientas convencionales de cuantización no ofrecen para esta familia de GPUs. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 40 capas, H=2048, 256 expertos enrutados, 8 activos + 1 compartido, d.ff=512 |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 8 expertos enrutados + 1 compartido de 256 (fraccion activa no disponible en la informacion) |
| Longitud de contexto | 128K tokens (segun la columna "128K f16 KV" de la tabla del autor) |
| Tipos de cuantizacion | FITQ_T5 (gate/up/down), Q8_0 (proyecciones densas), BF16 (routers), IQ4_NL (expertos del drafter MTP y shard PLE), Q8_0 (parte densa del MTP) |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (3 shards, tipos nativos FITQ_T2..FITQ_T5, IDs 58..63) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, dimensión oculta de 2048 y 256 expertos enrutados de los cuales 8 están activos por token, más un experto compartido siempre activo. La dimensión de feed-forward de cada experto es de 512. Esta cuantización no entrena el modelo desde cero: parte de los pesos del modelo base y aplica una receta de cuantización post-entrenamiento denominada FITQ-128, sin imatrix (zero-imatrix), que asigna FITQ_T5 a las matrices gate, up y down, Q8_0 a las proyecciones densas y BF16 a los routers. El autor reporta un SQNR de 27,95 dB en los routers.

La adaptación al coreano se implementa mediante una LoRA con multiplicador m=0,15 aplicada a las proyecciones densas, que según el autor reduce la probabilidad de fuga de tokens de otros idiomas en un factor de 87,7 (de 1,9206% a 0,0219%). Además, el paquete incluye un drafter MTP oficial embebido (capa blk.40, actualización del 7 de diciembre de 2026) con vocabulario borrador de 64K que preserva el hangul, y opcionalmente puede combinarse con un drafter auxiliar DMTP-v3 de 770 MiB con taps attn_mix en las capas L20/24/28/32/36. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento multi-paso y conversaciones multi-turno gracias a la ventana de contexto de 128K tokens.
- Decodificación especulativa mediante drafter MTP embebido, con opción de aceleración adicional con un drafter auxiliar DMTP-v3.
- Guardia de idioma (`--lang-guard auto`) que evita fugas de tokens CJK en respuestas en coreano; según el autor, alcanza 0/15 fugas en el conjunto komix15.
- Soporte de peticiones estructuradas JSON/GBNF a través del motor VoltaXceed.
- Compatibilidad con servidor HTTP estilo OpenAI y Ollama mediante el comando `vx serve`.
- Capacidad de tool calling y function calling: no confirmada explícitamente en la información disponible.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en coreano para atención al cliente: el modelo puede mantener conversaciones multi-turno con contexto largo (128K tokens) y el guardia de idioma evita que se filtren caracteres chinos o japoneses en respuestas que deberían ser exclusivamente en hangul, un problema habitual en modelos multilingües.
- Generación de código y documentación técnica en inglés: aunque no se confirma tool calling, el modelo base Qwen4 está orientado a generación de texto y el formato GGUF permite integrarlo en pipelines de CI/CD mediante el servidor HTTP compatible con OpenAI.
- Despliegue en infraestructura Volta heredada: organizaciones con Tesla V100 de 16 o 32 GB pueden servir un MoE de ~56B parámetros sin migrar a Ampere o Hopper, gracias a la combinación de 24,54 GB de núcleo en GPU y 11,52 GB de PLE en RAM del host.
- Traducción y localización coreano-inglés-chino: el modelo soporta los tres idiomas y la LoRA coreana está específicamente ajustada para reducir mezclas no deseadas entre ellos.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Servicio de inferencia con decodificación especulativa en producción: el drafter MTP embebido acelera la generación sin necesidad de GPUs adicionales, y la opción DMTP-v3 permite añadir una V100 auxiliar para mayor throughput.
- Investigación y evaluación de técnicas de cuantización: la escalera de 7 niveles publicada por el autor (de 2,2 a 5,1 bpw) permite estudiar el compromiso entre tamaño, VRAM y divergencia KL frente a la referencia Q8_0.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estándar como MMLU, HumanEval o GSM8K. En su lugar, proporciona métricas de divergencia KL frente a la cuantización de referencia KO-Q8_0, calculadas sobre 27 prompts (bench12 + komix15) con 4.946 posiciones y bootstrap de 10.000 remuestreos por clúster de prompt.

| Metrica (vs KO-Q8_0) | Valor |
|---|---|
| KL media | 0,04593 (IC 95%: 0,0365–0,0568) |
| KL mediana | 0,00822 |
| KL p95 | 0,18318 |
| Coincidencia argmax | 92,82% (4.591/4.946) |
| Tamano del nucleo en GPU | 24,54 GB |
| RAM del host (PLE) | 11,52 GB |
| Fuga de tokens extranjeros | 1,9206% → 0,0219% (factor 87,7×) |
| Fugas CJK en komix15 | 0/15 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24,54 GB de núcleo en GPU más 11,52 GB de RAM del host para el shard PLE en IQ4_NL.
- GPU recomendadas: 1× Tesla V100 de 32 GB, o 2× V100 de 16 GB, o 4× V100 de 16 GB (el autor indica 0 misses en esta última configuración).
- Cabe en GPU de consumo: no hay datos que confirmen compatibilidad con RTX 4090 u otras GPUs consumer; el motor VoltaXceed está orientado a Volta y el tamaño del núcleo (24,54 GB) excede la VRAM de la mayoría de GPUs consumer.
- Opciones de despliegue: VoltaXceed (obligatorio para los tipos FITQ nativos, PR #7 / PR #8+); para una variante compatible con llama.cpp estándar en 8 bits, el autor remite a VX-Qwen4-35B-A3B-KO-Q8_0.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona decodificación especulativa con drafter MTP embebido y opción DMTP-v3 en una V100 auxiliar, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | 56,4B totales (MoE, 8+1 activos) | 128K | Apache-2.0 | HF (3 shards, 36,1 GB) | Requiere VoltaXceed; KL media 0,04593 vs Q8_0 |
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,4B totales | 128K | Apache-2.0 | HF | Referencia de calidad; 38,13 GB, requiere 4×16G o 2×32G |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | 56,4B totales | 128K | Apache-2.0 | HF | 21,86 GB; KL media 0,07574; opción "flagship" del autor |
| Qwen/Qwen4-35B-A3B | 56,4B totales | no disponible | Apache-2.0 | HF | Modelo base sin cuantizar |

No se dispone de datos de benchmarks estándar que permitan comparar el rendimiento cualitativo con alternativas de otros autores; la comparación se limita a las métricas de divergencia publicadas por el propio autor dentro de su escalera de cuantización.

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible frente a la referencia Q8_0: KL media de 0,04593 y coincidencia argmax del 92,82%, lo que implica que aproximadamente 1 de cada 14 predicciones de token difiere de la referencia.
- El modelo está optimizado para coreano, inglés y chino; el rendimiento en otros idiomas, incluido el castellano, no está documentado y probablemente sea inferior.
- Requiere el motor VoltaXceed y sus tipos de tensor FITQ nativos (IDs 58..63); no es directamente compatible con llama.cpp estándar. El autor ofrece una variante Q8_0 para ese caso.
- El hardware objetivo es Volta (Tesla V100); no hay confirmación de funcionamiento en arquitecturas Ampere, Hopper o GPUs consumer.
- El modelo base puede presentar sesgos y alucinaciones propios de los modelos de lenguaje; la cuantización no corrige estos comportamientos y puede amplificarlos ligeramente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de las métricas reportadas por el autor.
- La licencia Apache-2.0 permite uso comercial, pero el motor VoltaXceed también es Apache-2.0 según la información disponible; conviene verificar las condiciones de las dependencias (drafter DMTP-v3, vocabulario borrador) antes de un despliegue en producción.
- El guardia de idioma y las métricas de fuga CJK se han evaluado sobre un conjunto limitado (komix15), por lo que su comportamiento en dominios distintos no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Escalon FITQ-2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Escalon FITQ-2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Escalon FITQ-3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Escalon FITQ-3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Escalon FITQ-4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Escalon FITQ-4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
