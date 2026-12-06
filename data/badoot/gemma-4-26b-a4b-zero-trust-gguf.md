# badoot/gemma-4-26b-a4b-zero-trust-GGUF

## Resumen

`badoot/gemma-4-26b-a4b-zero-trust-GGUF` es una distribución de cuantizaciones GGUF del modelo `badoot/gemma-4-26b-a4b-zero-trust`, un ajuste post-entrenamiento de `google/gemma-4-26B-A4B-it` orientado al uso de herramientas bajo un paradigma de "confianza cero" (zero-trust). El trabajo lo firma el usuario badoot en el contexto de la competición White Circle Halo, y su objetivo declarado es que el modelo ejecute llamadas a herramientas y razonamiento multi-paso con garantías de seguridad verificables.

El modelo base es un transformer de tipo mixture-of-experts con 25.233.142.046 parámetros totales (aproximadamente 26 mil millones, de ahí el nombre comercial 26B-A4B, que sugiere unos 4 mil millones de parámetros activos por token). El repositorio que nos ocupa no contiene pesos en safetensors, sino dos ficheros GGUF calibrados con matriz de importancia (imatrix) para su uso con llama.cpp.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización poco habitual (Q8_0 en embeddings y capa de salida para preservar un vocabulario de 262k tokens y la sintaxis de tool calling); por otro, ilustra el estado del arte en modelos pequeños/medianos con foco en agentes y seguridad. La información publicada es escasa: no hay datos de benchmarks independientes ni lista de idiomas, y el modelo base no ha sido validado por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base `google/gemma-4-26B-A4B-it` |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en `llama-server`); máximo nativo no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix) y Q4_K_M (imatrix); embeddings y salida en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13019) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 26 mil millones de parámetros totales, derivado de `google/gemma-4-26B-A4B-it`. La nomenclatura A4B indica que solo una fracción de los expertos se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El vocabulario es de 262.144 tokens y los embeddings de entrada y la capa de salida están atados (tied), un detalle relevante porque es lo que justifica la receta de cuantización.

El ajuste post-entrenamiento del autor se centra en el uso gobernado de herramientas (Zero-Trust Governed Tool-Use). Según la model card, el checkpoint BF16 alcanza un 92,92 % en el test oficial de tres semillas (`rl/test`), un 93,33 % (28/30) en el conjunto directo OOD-30 sin brechas de seguridad y un 100 % en la auditoría White Circle v6 de 10 políticas. No se detalla la composición del dataset de entrenamiento ni si se emplearon RLHF, DPO u otra técnica de alineamiento.

La innovación técnica del repositorio está en la cuantización: se ha usado una matriz de importancia (imatrix) calibrada específicamente para el MoE de Gemma-4 26B-A4B, con `--output-tensor-type Q8_0` y `--token-embedding-type Q8_0`. El objetivo es preservar la precisión del embedding de 262k tokens y del enrutamiento disperso de los expertos, que son los puntos donde una cuantización agresiva degrada la sintaxis de tool calling. La plantilla de chat y el tokenizador son los canónicos de `google/gemma-4-26B-A4B-it`, y los delimitadores de canal y herramienta (`<|channel>`, `<channel|>`, `<|tool_call>`, `<tool_call|>`, `<|tool_response>`, `<tool_response|>`, `<|"|>`) se verifican como tokens `USER_DEFINED`.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de plantilla Jinja canónica de Gemma-4.
- Llamada a herramientas (tool calling / function calling) con delimitadores de canal y respuesta estructurados.
- Razonamiento multi-paso orientado a agentes, con énfasis en "gobernanza" y prevención de brechas de seguridad.
- Capacidades de razonamiento general y código heredadas del modelo base Gemma-4 (no verificadas de forma independiente en esta distribución).
- Multilingüismo: presumiblemente heredado del modelo base, pero no documentado en el repositorio.
- Modo de razonamiento extendido (thinking) no confirmado explícitamente en la información disponible.

## Casos de uso

- Orquestación de agentes con herramientas externas: el modelo puede emitir llamadas `tool_call` estructuradas y consumir `tool_response`, lo que permite integrarlo en frameworks de agentes que exijan un contrato de mensajes estricto.
- Automatización de atención al cliente con acceso a APIs: con 32k tokens de contexto cabe el histórico de conversación más el catálogo de herramientas, y la cuantización IQ4_XS permite desplegarlo en una GPU de 16 GB.
- Pipelines de CI/CD con verificación de seguridad: el enfoque zero-trust del ajuste lo hace adecuado para entornos donde un agente debe ejecutar comandos o consultas con políticas explícitas y auditoría de respuestas.
- Asistentes de código en local: al ejecutarse vía llama.cpp en hardware de consumo, sirve para autocompletado y generación de parches sin enviar código a la nube.
- Investigación en seguridad de agentes: el repositorio incluye un `gguf_verification_report.json` con resultados de verificación de tool calling en vivo, útil como línea base reproducible.
- Despliegue en edge o estaciones de trabajo sin GPU de datacenter: la variante IQ4_XS está pensada para caber en 16 GB de VRAM (por ejemplo, RTX 4070 Ti SUPER) manteniendo KV cache.
- Prototipado de flujos multi-paso con razonamiento: la ventana de 32k tokens permite encadenar varios pasos de razonamiento y observaciones de herramientas en una sola sesión.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del checkpoint BF16 del autor, no del GGUF:

| Métrica | Resultado | Notas |
|---|---|---|
| `rl/test` (3 semillas, oficial) | 92,92 % | Checkpoint BF16 de origen |
| OOD-30 directo (BF16) | 93,33 % (28/30) | 0 brechas de seguridad |
| Auditoría White Circle v6 (10 políticas) | 100,0 % | Checkpoint BF16 de origen |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas con el modelo base sin ajustar en la información disponible. Tampoco hay mediciones de degradación por cuantización entre IQ4_XS, Q4_K_M y BF16.

## Requisitos de hardware

- VRAM estimada: IQ4_XS cabe en 16 GB de VRAM con KV cache (indicado por el autor, p. ej. RTX 4070 Ti SUPER); Q4_K_M requiere 24 GB o más, o descarga parcial de expertos MoE a CPU.
- GPU recomendadas: RTX 4070 Ti SUPER (16 GB) para IQ4_XS; RTX 4090, A100 o H100 para Q4_K_M sin offload.
- Cabe en GPU de consumo: sí, en el rango de 16-24 GB según cuantización.
- Opciones de despliegue: llama.cpp (build b13019 o superior) con `llama-server --jinja --ctx-size 32768 -ngl 99`; compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput: no disponibles; al ser un MoE con ~4B activos se espera un throughput notablemente superior al de un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| badoot/gemma-4-26b-a4b-zero-trust (este) | 25,2B totales (MoE) | 32k recomendado | Apache 2.0 | GGUF | Ajuste zero-trust para tool use |
| google/gemma-4-26B-A4B-it (base) | 25,2B totales (MoE) | no disponible | Gemma (no Apache 2.0) | safetensors | Sin ajuste de seguridad ni cuantización |
| badoot/gemma-4-26b-a4b-zero-trust (BF16) | 25,2B totales (MoE) | no disponible | Apache 2.0 | safetensors | Checkpoint de origen del GGUF |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría (por ejemplo, otros MoE de ~25B orientados a agentes) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria ni informes independientes de calidad.
- Los benchmarks citados (92,92 %, 93,33 %, 100 %) los publica el propio autor y no han sido replicados por terceros; deben tomarse como indicativos.
- La cuantización IQ4_XS puede degradar la precisión de las llamadas a herramientas frente a BF16; el autor no publica comparativas de degradación.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia Apache 2.0 del ajuste no exime de verificar las condiciones del modelo base Gemma-4 de Google, que puede imponer restricciones adicionales de uso.
- El contexto recomendado de 32k tokens es una configuración de `llama-server`, no necesariamente el máximo nativo del modelo; superarlo puede degradar el rendimiento.
- El uso en producción de agentes con acceso a herramientas exige validación adicional de las políticas zero-trust, ya que la auditoría White Circle es interna al autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/badoot/gemma-4-26b-a4b-zero-trust-GGUF
- Modelo base del ajuste (BF16): https://huggingface.co/badoot/gemma-4-26b-a4b-zero-trust
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- llama.cpp (build b13019): https://github.com/ggerganov/llama.cpp
