# agentionai/Qwen4-35B-A3B-AP-GGUF

## Resumen

Qwen4-35B-A3B-AP-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicada por el usuario agentionai. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo mixture-of-experts (MoE) con 35.896.231.808 parámetros totales y aproximadamente 3B de parámetros activos por token, lo que le permite tener un coste de inferencia cercano al de un modelo denso de 3B pese a su tamaño total. Esta versión GGUF está pensada para ejecutarse en llama.cpp upstream (v1.1.1 o superior) sin forks ni flags especiales.

La relevancia de esta publicación radica en su enfoque de cuantización: el autor introduce variantes "AP" (AP-Q4_K_XL, AP-Q5_K_M, AP-Q6_K) que, según sus mediciones de divergencia KL frente a Q8_0, se mantienen más cerca del modelo de referencia que las cuantizaciones UD de unsloth, con archivos de pesos más pequeños. Además, el autor separa la tabla de embeddings n-gram (PLE) del resto de pesos en archivos independientes, de modo que más de un tercio del tamaño del repo (415,4 GB en total) corresponde a esa tabla, que puede descargarse aparte y cargarse con `--ple`.

El modelo conserva las capacidades del Qwen4-35B-A3B original: generación de texto conversacional, razonamiento con modo thinking activado por defecto, tool calling con salida estructurada en `tool_calls` y una capa de multi-token prediction (MTP) que llama.cpp omite salvo que se active el drafting. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32.768 tokens (configuración de prueba documentada; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q8_0, AP-Q6_K, AP-Q5_K_M, AP-Q4_K_XL (con y sin tabla PLE separada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.896.231.808 parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por token a niveles de un modelo denso pequeño. Incluye una capa de multi-token prediction (MTP) que permite decodificación especulativa, y una tabla de embeddings n-gram (PLE) que en esta publicación GGUF se distribuye como archivo separado. La model card de esta versión no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

El trabajo de agentionai se centra en la cuantización: Q8_0 es una conversión directa de los pesos BF16 de Qwen, mientras que las variantes AP (Q4_K_XL, Q5_K_M, Q6_K) se re-codificaron para minimizar la divergencia KL respecto a Q8_0. Según las mediciones del autor, AP-Q4_K_XL queda más cerca de Q8_0 que UD-Q4_K_XL de unsloth en cinco tipos de texto (held-out, código, transcripciones de tool calls, web y out-of-domain), con un archivo de pesos 1,6 GB menor; AP-Q6_K iguala o supera ligeramente a UD-Q6_K_XL en todas las categorías. La separación de la tabla PLE permite reducir la descarga sin alterar la perplejidad, según la comprobación del autor.

## Capacidades

- Generación de texto conversacional multi-turno con modo thinking activado por defecto.
- Razonamiento y resolución de problemas en modo extendido (thinking).
- Generación de código, verificado en las pruebas del autor con prompts de código.
- Tool calling / function calling con salida estructurada en entradas `tool_calls`, probado con `--jinja`.
- Decodificación especulativa mediante la capa MTP incluida en el archivo (opcional en llama.cpp).
- Capacidades multilingües: no detalladas en la información disponible.
- Visión y audio: no disponibles en esta versión.

## Casos de uso

- Asistentes conversacionales de atención al cliente: el modelo gestiona diálogos multi-turno con 32k tokens de contexto y modo thinking, adecuado para resolver consultas que requieren razonamiento sobre historial largo.
- Generación de código en pipelines de CI/CD: con tool calling estructurado y cuantización AP-Q4_K_XL de 23,1 GB de pesos, puede integrarse en flujos automatizados de revisión y parcheo de código en servidores con GPU de 24 GB o más.
- Agentes autónomos con tool calling: la salida en `tool_calls` y el soporte de `--jinja` en llama.cpp permiten conectar el modelo a APIs externas y orquestadores de agentes.
- Despliegue en hardware de consumo: la variante AP-Q4_K_XL sin PLE (21,51 GiB) más la tabla Q8_0 (20,27 GiB) permite ejecutar el modelo en estaciones con 48 GB de VRAM combinada, o en configuraciones con offload parcial a CPU.
- Procesamiento de documentos largos: con 32k de contexto puede resumir, extraer y clasificar información de informes técnicos o contratos en una sola pasada.
- Razonamiento matemático y análisis: el modo thinking por defecto favorece tareas de cálculo y deducción paso a paso en entornos de investigación.
- Servidores de inferencia locales con llama.cpp: el formato GGUF estándar y la compatibilidad con llama-server permiten montar endpoints compatibles con la API de OpenAI sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a Q8_0 (divergencia KL de la distribución del siguiente token y coincidencia del token top-1):

| Texto | AP-Q5_K_M | AP-Q4_K_XL | unsloth UD-Q4_K_XL |
|---|---:|---:|---:|
| Held-out | 0,0250 | 0,0364 | 0,0391 |
| Código | 0,0080 | 0,0127 | 0,0130 |
| Transcripciones de tool calls | 0,1133 | 0,1258 | 0,1466 |
| Web | 0,0167 | 0,0256 | 0,0278 |
| Out-of-domain | 0,0206 | 0,0330 | 0,0346 |
| Mismo token top-1 que Q8_0 (held-out) | 92,8% | 91,7% | no disponible |
| Archivo de pesos (sin tabla n-gram) | 27,3 GB | 23,1 GB | ~24,7 GB |

| Texto | AP-Q6_K | unsloth UD-Q6_K_XL |
|---|---:|---:|
| Held-out | 0,0219 | 0,0220 |
| Código | 0,0065 | 0,0068 |
| Transcripciones de tool calls | 0,1059 | 0,1077 |
| Web | 0,0147 | 0,0147 |
| Out-of-domain | 0,0183 | 0,0185 |
| Mismo token top-1 que Q8_0 (held-out) | 93,2% | 93,1% |
| Archivo de pesos (sin tabla n-gram) | 30,2 GB | ~30,5 GB |

El autor señala que la mayor parte de la divergencia en la fila de tool calls proviene de las definiciones de herramientas del system prompt; excluyéndolas, AP-Q4_K_XL obtiene 0,0707 y AP-Q5_K_M 0,0659. Las pruebas funcionales (12 prompts para Q8_0, 3 para cada variante AP) se ejecutaron en llama.cpp upstream v1.1.1 + 16 commits y en strix-llama.cpp a 32k de contexto con `--jinja`, con respuestas correctas y tool calls bien formadas.

## Requisitos de hardware

- VRAM estimada para inferencia: Q8_0 completo ~55,86 GiB; AP-Q6_K ~48,43 GiB; AP-Q5_K_M ~45,70 GiB; AP-Q4_K_XL ~41,78 GiB. Con la tabla PLE separada, los pesos bajan a 35,59 GiB (Q8_0), 30,2 GB (AP-Q6_K), 27,3 GB (AP-Q5_K_M) y 23,1 GB (AP-Q4_K_XL), más 20,27 GiB de tabla Q8_0.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 completo; A100 40 GB o dos RTX 4090 para las variantes AP con tabla separada.
- GPU de consumo: AP-Q4_K_XL sin PLE (21,51 GiB) más tabla (20,27 GiB) requiere ~42 GiB, por lo que no cabe en una sola RTX 4090 de 24 GB; es viable con dos GPU de 24 GB o con offload parcial a CPU.
- Opciones de despliegue: llama.cpp upstream v1.1.1 o superior (llama-server, llama-cli) y strix-llama.cpp; compatible con `-hfr`/`-hff` para descarga directa desde Hugging Face. No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AP-GGUF (esta ficha) | 35,9B / ~3B | 32k (probado) | Apache 2.0 | GGUF | Cuantizaciones AP con menor divergencia KL que UD de unsloth según el autor |
| Qwen4-35B-A3B (base) | 35,9B / ~3B | no disponible | Apache 2.0 | safetensors | Pesos BF16 originales; referencia Q8_0 para las mediciones |
| Cuantizaciones UD de unsloth (Qwen4-35B-A3B) | 35,9B / ~3B | no disponible | Apache 2.0 | GGUF | Alternativa de cuantización; AP-Q4_K_XL la supera en KL con archivo 1,6 GB menor según el autor |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con otros modelos de la misma categoría.

## Limitaciones y advertencias

- No hay datos publicados de sesgos, toxicidad ni evaluación de alucinación en la información disponible; deben evaluarse antes de un despliegue en producción.
- Los idiomas soportados no están documentados en esta publicación; el modelo base puede tener cobertura multilingüe, pero no se confirma aquí.
- El contexto probado es de 32k tokens; no se especifica la ventana nativa máxima del modelo base.
- Requiere llama.cpp v1.1.1 o superior: versiones anteriores no reconocen Qwen4 y fallarán al cargar.
- El repo completo ocupa 415,4 GB; conviene descargar solo el archivo necesario. La variante sin PLE necesita cargar la tabla por separado con `--ple` o los resultados diferirán.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse por separado.
- Las métricas de fidelidad de cuantización son mediciones del propio autor, no evaluaciones independientes.
- El modo thinking está activado por defecto y aumenta la latencia y el consumo de tokens; debe desactivarse explícitamente si no se necesita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (upstream): no disponible en la información proporcionada
- strix-llama.cpp: no disponible en la información proporcionada
- Cuantizaciones UD de unsloth para Qwen4-35B-A3B: no disponible en la información proporcionada
