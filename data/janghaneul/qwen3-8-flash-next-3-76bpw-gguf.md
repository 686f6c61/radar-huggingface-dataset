# janghaneul/Qwen3.8-Flash-Next-3.76bpw-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado por el equipo Qwen de Alibaba. Esta ficha documenta una cuantización GGUF de precisión mixta publicada por el usuario janghaneul bajo el identificador `Qwen3.8-Flash-Next-3.76bpw-GGUF`, derivada directamente de los pesos originales en BF16 del modelo base. El modelo cuenta con 176.943.899.520 parámetros totales (aproximadamente 177 mil millones), lo que lo sitúa en la categoría de modelos de gran escala con activación dispersa.

La cuantización emplea una estrategia inspirada en EXL3 de asignación de bits por capa y por rol, adaptada específicamente para GGUF y para motores de inferencia MoE de alta velocidad como Strata y llama.cpp. Se distribuye en tres shards e incluye un encoder de visión `mmproj` en F16 y un shard PLE independiente en `Q8_0`. El objetivo es ofrecer una alternativa compacta (en torno a 3.8 bits por peso de media) que preserve la fidelidad en razonamiento y código sin caer en capas de 2 bits que degradan notablemente el rendimiento.

El modelo base incorpora atención híbrida (36 capas GDN y 12 capas QSA según la model card de la cuantización), conexiones de hiperconexión (`hc_*`) y expertos enrutados. La licencia es `qwen-community-1.0`, lo que condiciona el uso comercial. La relevancia actual radica en que permite ejecutar un modelo de ~177B parámetros en hardware más modesto que el requerido por los pesos BF16 originales, manteniendo supuestamente la calidad gracias a la preservación de pesos críticos en alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (36 capas GDN + 12 capas QSA) y conexiones de hiperconexión (`hc_*`) |
| Parametros totales | 176.943.899.520 (~177B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta: `IQ3_XXS`, `IQ3_S`, `IQ4_NL`, `Q8_0`, `Q6_K`, `BF16` (pesos `hc_*` y PLE) |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (3 shards) + `mmproj` F16 para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con atención híbrida: 36 capas de atención GDN (gated delta network, presumiblemente una variante de atención lineal/SSM) y 12 capas de atención QSA, según la especificación de cuantización. Incorpora conexiones de hiperconexión (`hc_*`, 290 tensores) que actúan como residuales con compuerta, y una tabla PLE (probablemente positional/language embedding) separada en un shard propio. Los expertos enrutados (`ffn_down_exps`) se distribuyen en 48 capas.

El entrenamiento del modelo base no está documentado en la información disponible: no se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La cuantización sí documenta su proceso: se realizó desde los pesos BF16 originales con una importance matrix de 4.000 chunks (procedente de `AtomicChat/Qwen3.8-Flash-Next-GGUF`), preservando en BF16 exacto los 290 tensores de hiperconexión y los pesos `blk.1.ple_key`/`ple_value`, y manteniendo en `Q8_0` las 48 capas de atención y expertos compartidos. Los expertos enrutados `down` se cuantizan a `IQ4_NL` en las 48 capas para proteger la proyección del flujo residual. La innovación destacable es la asignación simétrica de precisión: capas de borde (`L00–L03` y `L44–L47`) reciben mayor bits que las 40 capas centrales, evitando el cuello de botella de 2 bits presente en otras cuantizaciones compactas.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso y resolución de problemas.
- Generación de código en múltiples lenguajes (la model card reporta evaluación en MBPP y HumanEval-C++).
- Capacidades de visión gracias al encoder `mmproj` F16 incluido.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes: no confirmado explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Generación de código en producción: el modelo se ha evaluado en suites de código (MBPP y HumanEval-C++) con resultados competitivos frente a la versión cloud original, por lo que puede integrarse en pipelines de generación y revisión de código donde se requiera ejecución local.
- Asistente de programación en IDE: al ejecutarse en llama.cpp o Strata, permite autocompletado y explicación de código sin enviar datos a servicios externos.
- Análisis de documentos con imágenes: el encoder `mmproj` F16 habilita tareas de visión-lenguaje como descripción de capturas, extracción de información de diagramas o respuesta a preguntas sobre imágenes.
- Prototipado de agentes autónomos: la ventana de contexto (no confirmada) y el tamaño del modelo permiten mantener conversaciones y cadenas de razonamiento largas en entornos controlados.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de la asignación de bits por capa en modelos MoE de gran escala, comparando las variantes `3.82bpw` y `4.13bpw`.
- Despliegue en infraestructura propia con requisitos de privacidad: al ser GGUF y ejecutable en llama.cpp, puede alojarse en servidores on-premise sin dependencia de APIs externas.
- Generación de contenido web interactivo: la model card muestra un ejemplo de escena HTML/WebGL (voxel pagoda) generada en un solo disparo, lo que ilustra su uso para generar artefactos front-end autocontenidos.

## Benchmarks y rendimiento

La model card reporta resultados en una suite de código MultiPL-E de 85 problemas (MBPP 41 + HumanEval-C++ 44, 5 ejecuciones por problema, temperatura 1.0, máximo 32.768 tokens). Los datos corresponden a la variante baseline `q376` (3.76 bpw), previa a la actualización de `hc_*` a BF16 sin pérdida; las variantes `3.82bpw` y `4.13bpw` añaden esa mejora sobre la misma base.

| Modelo | Max tokens | MBPP (%) | HE-C++ (%) | Global (%) | Tokens medios | Tiempo medio (mediana) |
|---|---:|---:|---:|---:|---:|---:|
| `q376` baseline (3.76 bpw) | 32.768 | 76,6 | 94,1 | 85,6 | 7.400 | 109,9 s (48,8 s) |
| Build previa `AD-404bpw` / `at530hc` | 32.768 | 69,8 | 84,5 | 77,4 | 7.392 | 120,2 s (62,7 s) |
| Qwen Cloud Original (`xhigh`) | 32.768 | 66,3 | 80,5 | 73,6 | 8.002 | 134,0 s (54,7 s) |

El bootstrap pareado por problema (10.000 remuestreos, IC 95%) indica una ventaja estadísticamente significativa de `q376` frente a la build previa (+8,2 pp, IC [+4,0, +12,5]) y frente a Qwen Cloud Original (+12,0 pp, IC [+6,1, +18,1]). No se han publicado resultados de benchmarks generales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 310,3 GB, pero los shards descargables suman 106,60 GiB (`3.82bpw`) y 111,19 GiB (`4.13bpw`). Para inferencia se necesita cargar el cuerpo (shards 1+2: 55,94 GiB y 60,53 GiB respectivamente) más el shard PLE `Q8_0` (50,66 GiB), por lo que el requisito de memoria ronda los 106–111 GiB en total.
- GPU recomendadas: configuraciones multi-GPU con memoria agregada superior a 110 GiB, como 2× A100 80GB, 2× H100 80GB o 4× RTX 4090 24GB (con offload parcial).
- No cabe en una única GPU de consumo: la RTX 4090 (24 GB) o RTX 3090 (24 GB) no pueden alojar el modelo completo; requeriría offload a RAM/CPU con penalización de latencia.
- Opciones de despliegue: llama.cpp y Strata (motores mencionados explícitamente en la model card); Ollama y vLLM no se confirman para este formato GGUF concreto.
- Latencia y throughput: la model card reporta tiempos medios de 109,9 s (mediana 48,8 s) para generar hasta 32.768 tokens en la suite de evaluación, con una media de 7.400 tokens generados por problema. No se especifica el hardware empleado en esas mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next 3.76bpw (esta ficha) | ~177B (MoE) | no disponible | GGUF mixto | `qwen-community-1.0` | Hugging Face (janghaneul) |
| Qwen3.8-Flash-Next 4.13bpw IQ3_S_XL | ~177B (MoE) | no disponible | GGUF mixto | `qwen-community-1.0` | Hugging Face (janghaneul) |
| Qwen3.8-Flash-Next EXL3 `3.18bpw_h6_ng8` | ~177B (MoE) | no disponible | EXL3 | `qwen-community-1.0` | Hugging Face (turboderp) |
| Qwen3.8-Flash-Next BF16 (base) | ~177B (MoE) | no disponible | safetensors | `qwen-community-1.0` | Hugging Face (Qwen) |

Las alternativas son variantes de cuantización del mismo modelo base, no modelos distintos; la comparación relevante es de formato, tamaño y fidelidad. La variante EXL3 prioriza menor tamaño (3,18 bpw) a costa de un formato menos portable; la BF16 ofrece la máxima fidelidad con el mayor requisito de memoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de un modelo base de Qwen, pueden heredarse sesgos del entrenamiento original no especificados.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: la licencia `qwen-community-1.0` puede imponer condiciones al uso comercial; es necesario revisar el texto completo en el enlace de licencia antes de desplegar en producción.
- La cuantización introduce pérdida de precisión respecto a BF16; aunque se preservan los pesos `hc_*` y PLE en BF16 exacto, los expertos enrutados y otras capas están cuantizados.
- Los benchmarks reportados corresponden a la variante `q376` baseline, no directamente a las variantes `3.82bpw` y `4.13bpw` publicadas, por lo que los números pueden no reflejar exactamente el rendimiento de los shards actuales.
- El tamaño del modelo (~107–111 GiB) exige infraestructura multi-GPU; no es apto para entornos de una sola GPU de consumo.
- El autor de la cuantización es un tercero (janghaneul), no el equipo oficial de Qwen; la calidad y el soporte dependen de ese publicador.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/janghaneul/Qwen3.8-Flash-Next-3.76bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Importance matrix de referencia: https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-GGUF
- Cuantización EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Build previa del mismo autor: https://huggingface.co/janghaneul/Qwen3.8-Flash-Next-AD-gateup-GGUF
- Demo interactiva (voxel pagoda): `demos/voxel-pagoda-q376.html` (referenciada en la model card, sin URL absoluta disponible)
