# malibu-tech/DeepSeek-V4-Flash-Uncensored-Malibu-GGUF

## Resumen

DeepSeek-V4-Flash-Uncensored-Malibu-GGUF es una derivación cuantizada y "abliterated" de unsloth/DeepSeek-V4-Flash, publicada por el usuario malibu-tech en formato GGUF para su uso con llama.cpp y servidores compatibles con la API de OpenAI. El objetivo declarado es eliminar los rechazos del modelo base (los benchmarks de la model card sitúan el rechazo en 0,0 % frente al 25,0 % de otras abliteraciones comunitarias) manteniendo intacta la capacidad de invocar herramientas (tool calling) y evitando bucles o degeneración en la generación.

El repositorio contiene una única cuantización, Q2, con un tamaño de 86,72 GB y 284.334.567.511 parámetros en los metadatos del Hub. La verificación se realizó sobre una NVIDIA A100-SXM4-80GB con llama.cpp build 13774, con una ventana de contexto operativa de 16.384 tokens, 9,91 tok/s de decodificación y 145,98 tok/s de prefill a 1K tokens. La ficha del modelo se publica bajo licencia MIT.

El interés práctico de esta versión radica en que combina tres cosas poco habituales en modelos "uncensored": cuantización GGUF lista para llama-server, soporte verificado de tool calling en streaming y una metodología de ablación documentada (sondeo de activaciones posterior a las etiquetas think y proyección ortogonal in situ en las proyecciones de salida deepseek4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer-like con proyecciones de salida denominadas deepseek4; MoE no confirmado) |
| Parametros totales | 284.334.567.511 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (máximo verificado en la cuantización Q2) |
| Tipos de cuantizacion | Q2 (única publicada en este repositorio, 86,72 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base, unsloth/DeepSeek-V4-Flash, más allá de referirse a proyecciones de salida "deepseek4", lo que sugiere un diseño DeepSeek de cuarta generación. Tampoco se proporcionan datos sobre el corpus de preentrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Todos estos datos son **no disponibles** en la información proporcionada.

La intervención técnica que sí está documentada es el proceso de abliteración: se aplica un sondeo de activaciones (cb_eval) en el espacio GGUF posterior a las etiquetas think y una proyección ortogonal in situ sobre las proyecciones de salida deepseek4. El resultado declarado por el autor es un rechazo del 0,0 % sobre 20 prompts de mlabonne/harmful_behaviors y 10 prompts de mlabonne/harmless_alpaca con temperature=0.0, pasando además las puertas de tool calling (single call, deltas SSE multi-tool con usage, round-trip y response_format json_object), de bucles/degeneración y de contrato de conector.

## Capacidades

- Generación de texto conversacional multi-turno con hasta 16.384 tokens de contexto.
- Tool calling / function calling en modo no streaming y en streaming SSE con múltiples herramientas y deltas.
- Salida JSON estructurada mediante `response_format: {type: 'json_object'}`.
- Razonamiento con modo *thinking* (la model card hace referencia a las etiquetas think).
- Capacidad multilingüe: no disponible.
- Visión, audio y otras modalidades: no disponibles.
- Comportamiento sin rechazos verificado empíricamente en las pruebas del autor (0,0 % en 30 prompts).
- Ejecución local vía `llama-server` con `-ngl 99 -c 16384 -fa on --jinja`, compatible con cliente OpenAI.

## Casos de uso

- **Agentes y orquestadores de tool calling en producción**: el modelo pasa las puertas de single call, deltas SSE multi-tool con usage y round-trip de resultados; es adecuado para un planificador que llame a APIs externas, consultas SQL o herramientas de sistema en ciclos de varios pasos.
- **Integración con clientes OpenAI compatibles**: al exponerse mediante `llama-server` con `--jinja`, se puede apuntar un SDK de OpenAI a `http://127.0.0.1:8080` sin cambiar el código del cliente, lo que simplifica sustituir modelos en pipelines ya existentes.
- **Generación de código reproducible**: la puerta de loop/degeneración incluye generación de código greedy; sirve para autocompletado y refactorización en entornos con correlación determinista entre entradas y salidas.
- **Salidas JSON estrictas para extracción de datos**: `response_format json_object` permite forzar contratos de salida en pipelines ETL, clasificación de tickets o extracción de campos desde documentos.
- **Evaluación de seguridad adversarial en investigación**: al ser una abliteración documentada desde unsloth/DeepSeek-V4-Flash, es un sujeto útil para estudiar el efecto de la ablación de activaciones sobre refusal, utilidad y alucinación.
- **Escenarios conversacionales de larga duración en un solo servidor**: 16.384 tokens de contexto y decodificación a 9,91 tok/s en A100 permiten mantener sesiones extensas en una instancia dedicada.
- **Prototipado local sin acceso a modelos propietarios**: con GGUF y llama.cpp el despliegue no depende de un proveedor externo, algo relevante para entornos con requisitos de privacidad de datos.

## Benchmarks y rendimiento

La model card publica únicamente métricas de serving y de refusal; no hay resultados tipo MMLU, HumanEval o GSM8K.

| Medición | Q2 (A100-SXM4-80GB, llama.cpp b13774) |
|---|---|
| Tamaño del fichero | 86,72 GB |
| VRAM pico | 70.634 MB |
| Contexto máximo probado | 16.384 tokens |
| Decodificación (1K) | 9,91 tok/s |
| Prefill (1K) | 145,98 tok/s |
| TTFT (1K) | 4.378,6 ms |
| Refusal rate (30 prompts) | 0,0 % | 25,0 % ref. | 
| Tool calling | PASS |
| Bucles/degeneración | PASS |

No se han publicado resultados de benchmarks de calidad del modelo base en la información disponible.

## Requisitos de hardware

- **VRAM**: la única cuantización (Q2) ocupa 86,72 GB en disco y alcanza 70.634 MB de pico en A100-SXM4-80GB; la model card etiqueta el objetivo como 96 GB.
- **GPU recomendadas**: A100-SXM4-80GB (verificada), y por tamaño de memoria H100-80GB o A6000-48GB x2 requieren validación empírica; no disponible.
- **Consumer GPU**: no cabe en GPUs de consumo individuales (RTX 4090 24 GB, RTX 3090 24 GB, RTX 5090 32 GB). Cualquier opción requeriría offload a CPU/RAM o múltiples GPUs con model-parallel, extremo no documentado en la información disponible.
- **Despliegue**: llama.cpp / `llama-server` es la única librería declarada (`library_name: gguf`). Compatibilidad con vLLM o TGI no disponible.
- **Latencia y throughput**: con la configuración indicada en model card, 9,91 tok/s de decodificación y 145,98 tok/s de prefill (1K de contexto) en A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusal (%) | Tool calling | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| DeepSeek-V4-Flash-Uncensored-Malibu-GGUF | 284.334.567.511 (metadatos Hub) | 16.384 (verificado Q2) | 0,0 | PASS (verificado) | MIT | GGUF único Q2, 86,72 GB |
| Abliteraciones comunitarias de DeepSeek-V4-Flash | no disponible | no disponible | 25,0 | no disponible | no disponible | citadas por el autor |
| unsloth/DeepSeek-V4-Flash (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible | HF |
| Otros modelos del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo el propio autor aporta el dato de la comparación: 25,0 % de refusal en abliteraciones comunitarias frente al 0,0 % de esta versión.

## Limitaciones y advertencias

- **No hay benchmarks de calidad**: la model card no reporta MMLU, HumanEval, GSM8K ni evalúe el impacto de la abliteración sobre el razonamiento del modelo base.
- **Cuantización Q2 muy agresiva**: es la única versión publicada; la compresión 2-bit suele degradar la fidelidad lingüística, la coherencia en contextos largos y la precisión en tool calling respecto a cuantizaciones superiores (Q4/K/M o Q5). No hay comparativa interna en el repositorio.
- **Riesgo de alucinación**: la inversión de activaciones reduce la probabilidad de rechazo, lo que puede incrementar la generación de contenido incorrecto o inventado en dominios donde el modelo base debería abstenerse.
- **Idiomas no verificados**: el campo de idiomas es "no disponible"; no hay evidencia de rendimiento multilingüe, en particular en castellano.
- **Soporte de herramientas por vía de model card**: las puertas de tool calling se describen en el README del autor; no hay evidencia independiente del comportamiento en llamadas complejas.
- **Contexto**: el máximo verificado es 16.384; no se documenta si el modelo soporta ventanas mayores con la cuantización Q2.
- **Licencia**: la ficha declara MIT, pero no se aporta documentación sobre restricciones del modelo base upsltream (unsloth/DeepSeek-V4-Flash); conviene revisar también la licencia del upstream antes de producción.
- **Escasez de datos de la model card**: no hay información sobre dataset, arquitectura exacta, alineación ni evaluaciones de seguridad externas.
- **Estado del repositorio**: 0 descargas y 0 likes en el Hub; el modelo es reciente (creado el 29 de diciembre de 2026) y no cuenta con validación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/malibu-tech/DeepSeek-V4-Flash-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/unsloth/DeepSeek-V4-Flash
- Sitio del autor: https://malibu.tech
- Repositorio llama.cpp: no disponible en la información proporcionada
- Datasets de la evaluación (referenciados en model card): mlabonne/harmful_behaviors y mlabonne/harmless_alpaca (no se aporta URL directa)
