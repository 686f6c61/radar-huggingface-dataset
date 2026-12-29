# florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-STQ-Basalt es una versión cuantizada del modelo ERNIE-5.5-Flash-Preview-BF16 de Baidu, publicada por el usuario florian862-art. Se trata de un empaquetado STQ (structured trellis quantization) con formato `PAIR1` v8, diseñado específicamente para el motor de inferencia Basalt, que permite ejecutar un modelo MoE de gran tamaño en estaciones de trabajo con 128-192 GB de RAM y GPU de 16 GB o superiores, sin recurrir a almacenamiento NVMe.

El pack ocupa 108,51 GiB (2,750 bits por peso), lo que supone un 30,1 % menos que el pack oficial MXFP4 (155,27 GiB). El modelo base es un MoE de la familia ERNIE 5.5 de Baidu, con 42 capas MoE y 21.504 expertos enrutados. La cuantización se realizó desde cero sobre los pesos BF16 oficiales, con asignación de bitrate mixto por experto y calibración multi-dominio.

Su relevancia radica en que demuestra que la cuantización estructurada tipo trellis puede preservar calidad cercana al original (1,090x de ratio de perplejidad en WikiText-2, 93,58 % de Top-1 multi-dominio) reduciendo el tamaño lo suficiente para caber en hardware de escritorio y mejorar el rendimiento de decodificación en modelos MoE, donde el ancho de banda de memoria es el cuello de botella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer; 42 capas MoE, 21.504 expertos enrutados |
| Parametros totales | No disponible explícitamente (modelo de clase 300B según la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ PAIR1 v8 a 2,750 bpw; backbone Q8_0/BF16; drafter DSpark en 3 etapas |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Basalt (librería `basalt`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es ERNIE-5.5-Flash-Preview, un transformer MoE de Baidu con 42 capas MoE y 21.504 expertos enrutados. No dispone de tabla Engram/PLE (a diferencia de DeepSeek o Hy4), por lo que los 108,51 GiB del pack constituyen el modelo activo completo: 87,12 GiB de expertos enrutados, el tronco (trunk) en Q8_0/BF16 y 10,28 GiB de un drafter DSpark de 3 etapas.

La cuantización se realizó directamente desde los pesos BF16 puros de `baidu/ERNIE-5.5-Flash-Preview-BF16` mediante un pipeline de calibración multi-dominio, asignación de bitrate mixto por experto, codificación trellis estructurada sobre tiles de pesos rotados con Hadamard y compensación de error consciente de activaciones. Se evitó el doble redondeo asociado a partir de pesos de 4 bits, y el backbone no experto se preservó bit a bit en Q8_0/BF16. No se dispone de información sobre los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en inglés, chino y multilingüe.
- Modelo de tipo MoE con enrutamiento a expertos por capa.
- Decodificación especulativa integrada mediante el drafter DSpark de 3 etapas (99,4 % de aceptación estructural según la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de texto de alta velocidad en local: el pack permite ejecutar un modelo MoE de gran tamaño en una estación de trabajo de 128-192 GB de RAM con GPU de 16 GB, sin desbordamiento a NVMe, con velocidades de 266 t/s estructurado y 108 t/s en conversación y prosa según la model card.
- Asistentes de chat multilingües (inglés/chino): el modelo soporta ambos idiomas de forma nativa y la cuantización mantiene calidad medida de 93,58 % de Top-1 multi-dominio y ratio de perplejidad de 1,090x sobre WikiText-2.
- Despliegue en estaciones de trabajo con decodificación especulativa: el drafter DSpark de 3 etapas integrado acelera la generación con 99,4 % de aceptación estructural, adecuado para aplicaciones interactivas con baja latencia percibida.
- Casos de uso con presupuestos de memoria estrictos: al ser un 30,1 % más pequeño que el pack MXFP4 (108,51 GiB frente a 155,27 GiB), permite ejecutar el modelo en configuraciones de escritorio de gama alta sin recurrir a servidores.
- Flujos de trabajo de generación de código y razonamiento: la model card reporta KLD mediana de 0,000016 en 36 conversaciones de código, razonamiento y chat, lo que indica preservación de calidad en dominios técnicos.
- Entornos de investigación y evaluación local: el formato Basalt y el soporte en main upstream permiten integrar el modelo en pipelines propios de evaluación sin necesidad de ramas personalizadas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Ratio de perplejidad WikiText-2 | 1,090x (+0,086 Nats, referencia independiente) |
| Top-1 multi-dominio | 93,58 % |
| KLD mediana (36 conversaciones) | 0,000016 |
| Bucles severos de degeneración | 0 |
| Aceptación estructural DSpark | 99,4 % |
| Velocidad de decodificación (estructurado) | 266 t/s |
| Velocidad de decodificación (conversación y prosa) | 108 t/s |
| Prefill en dual-GPU | 3.039 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: la model card indica una GPU de ≥ 16 GB junto con 128-192 GB de RAM del sistema, con 0 % de desbordamiento a NVMe.
- GPU recomendadas: no se especifican modelos concretos; la documentación menciona "dual-GPU workstations" para prefill y `--gpu-mode peer` para múltiples GPU.
- Consumer GPU: cabe con el requisito mínimo de 16 GB de VRAM asumiendo 128-192 GB de RAM de sistema; el offload parcial a RAM es necesario dado el tamaño de 108,51 GiB.
- Opciones de despliegue: motor Basalt (`jesdga95/basalt`, rama main con soporte nativo `ernie55` STQ-Trellis `# experts v8`); no hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 266 t/s en modo estructurado, 108 t/s en conversación y prosa, 3.039 t/s de prefill en estaciones con doble GPU (datos de la model card).

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Bitrate/Formato | Licencia | Motor |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-STQ-Basalt (PAIR1 v8) | 108,51 GiB | 2,750 bpw STQ | Apache 2.0 | Basalt |
| ERNIE-5.5-Flash-Preview MXFP4 | 155,27 GiB | MXFP4 | Apache 2.0 | No disponible |
| ERNIE-5.5-Flash-Preview-BF16 | No disponible en el repo (modelo base) | BF16 | Apache 2.0 | No disponible |

No se dispone de datos comparativos de benchmarks frente a modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El formato de pesos es propietario de la librería Basalt, lo que limita la portabilidad a vLLM, llama.cpp, Ollama o TGI.
- El requisito de 128-192 GB de RAM más GPU de ≥ 16 GB excluye la mayoría de equipos de consumo y requiere estaciones de trabajo de gama alta.
- La información de entrenamiento original del modelo base (tokens, composición del dataset, alineamiento RLHF/DPO) no está disponible.
- La licencia Apache 2.0 aplica a este pack cuantizado; el modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16` declara también Apache 2.0 según la model card, pero conviene verificar las condiciones del modelo original antes de uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación en la información disponible.
- El autor es un contribuidor comunitario (florian862-art), no Baidu, por lo que el soporte y mantenimiento dependen del repositorio de terceros.
- Los datos de calidad (PPL ratio, KLD) provienen de la propia model card y no están verificados por terceros.
- Longitud de contexto no disponible: no se puede confirmar el límite efectivo de contexto del modelo.

## Enlaces

- Repo Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PRs relacionados en Basalt: https://github.com/jesdga95/basalt/pull/1793, https://github.com/jesdga95/basalt/pull/1887, https://github.com/jesdga95/basalt/pull/2215, https://github.com/jesdga95/basalt/pull/2335, https://github.com/jesdga95/basalt/pull/2422
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia en el repositorio: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
