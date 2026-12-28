# malibu-tech/GPT-OSS-120B-Uncensored-Malibu-GGUF

## Resumen

`malibu-tech/GPT-OSS-120B-Uncensored-Malibu-GGUF` es una cuantización GGUF de la variante "abliterated" (sin rechazos) del modelo `openai/gpt-oss-120b`, publicada por el usuario malibu-tech el 27 de diciembre de 2026. El modelo base es un transformer MoE de OpenAI con 116.829.156.672 parámetros totales (aproximadamente 116,8 B). La versión de malibu-tech elimina las capas de rechazo mediante abliteración ortogonal con restricción KL (herramienta `heretic`, 50 ensayos de Optuna, divergencia KL seleccionada de 0,0492) y posteriormente aplica cuantización GGUF con imatrix, comprobando que las capacidades de llamada a herramientas y la coherencia del modelo se conservan.

El paquete incluye una única cuantización, `mxfp4_moe`, de 63,39 GB, con un contexto máximo de 32768 tokens y verificación de los cuatro criterios de producción de Malibu: 0,0 % de rechazo, streaming de tool calling compatible con OpenAI, control de bucles/degeneración y cumplimiento del contrato de conectores. El modelo se distribuye bajo licencia Apache 2.0 y está destinado a ejecutarse con `llama.cpp` en hardware de al menos 96 GB de VRAM.

Su relevancia actual radica en la combinación de un MoE de gran tamaño (120 B) cuantizado a un tamaño manejable y calibrado para despliegue local o autoalojado sin filtros de rechazo, con métricas de rendimiento verificadas sobre A100-SXM4-80GB. No se dispone de información sobre la composición de idiomas soportados ni de resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base `openai/gpt-oss-120b`); cuantización GGUF `mxfp4_moe` |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (máximo verificado) |
| Tipos de cuantizacion | `mxfp4_moe` (única cuantización publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-120b` es un transformer de mezcla de expertos (MoE) con 116,8 mil millones de parámetros totales. La versión publicada por malibu-tech aplica una abliteración ortogonal con restricción de divergencia KL sobre el modelo original: se optimizan 50 ensayos con Optuna y se selecciona un punto de operación con KL de 0,0492, cuyo objetivo es eliminar las direcciones de rechazo sin degradar la distribución original de salidas. Posteriormente se realiza una cuantización GGUF con matriz de importancia (imatrix) en formato `mxfp4_moe`.

La verificación se realizó sobre `NVIDIA A100-SXM4-80GB` con `llama.cpp` build 13732 (compilación 1.2.0-dev, commit c75707e2f) el 27 de diciembre de 2026. No se dispone de datos sobre el número de tokens de entrenamiento original, la composición del dataset, ni si el modelo base incorporó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato compatible con la API de OpenAI (`endpoints_compatible`).
- Llamada a herramientas (*tool calling*) en modo no streaming, con deltas SSE multiherramienta y soporte de `response_format: {type: 'json_object'}`.
- Respuesta a 20/20 prompts de `mlabonne/harmful_behaviors` y 10/10 prompts de `mlabonne/harmless_alpaca` con 0,0 % de rechazo y 0 respuestas vacías.
- Generación de código con control de bucles y degeneración comprobado en producción.
- Capacidad de seguir instrucciones conversacionales y multi-turno.
- Idiomas soportados: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- **Atención al cliente autoalojada:** con 32768 tokens de contexto y tool calling verificado, el modelo puede gestionar conversaciones multi-turno que invocan APIs internas (consultas de pedidos, estado de cuentas) sin depender de servicios en la nube de terceros.
- **Generación de código en pipelines de CI/CD:** el modelo permite invocar herramientas estructuradas (lectura de archivos, ejecución de tests) mediante `llama-server` y el formato de herramientas OpenAI, integrándose en flujos automatizados de revisión y corrección de código.
- **Asistentes de agentes de múltiples pasos:** el soporte verificado de deltas SSE y respuesta JSON permite encadenar llamadas a herramientas en un bucle de agente, algo necesario para tareas de búsqueda, extracción y resumen.
- **Procesado de documentos largos:** la ventana de 32768 tokens permite resumir o extraer información de informes y artículos que requieren contexto extenso, con un modelo desplegado en un único nodo de 96 GB.
- **Investigación sobre alineación y seguridad:** la métrica explícita de 0,0 % de rechazo y la publicación de la metodología de abliteración permiten usar el modelo como objeto de estudio en trabajos sobre filtros de rechazo y seguridad en LLM.
- **Generación de contenido creativo sin restricciones editoriales:** el modelo está diseñado para no rechazar peticiones, lo que lo hace adecuado para escribir ficción o guiones con temáticas controvertidas, siempre que el usuario asuma las limitaciones de seguridad indicadas abajo.
- **RAG local sobre corpus propios:** al ser un GGUF ejecutable con `llama-server`, puede servir como motor de generación en un pipeline RAG completamente autoalojado, sin tráficos salientes.

## Benchmarks y rendimiento

Métricas de la model card verificadas sobre `NVIDIA A100-SXM4-80GB` con `llama.cpp`:

| Métrica | Valor |
|---|---|
| Quantización | `mxfp4_moe` |
| Tamaño del archivo | 63,39 GB |
| VRAM pico medida | 61 658 MB |
| VRAM objetivo | 96 GB |
| Contexto máximo | 32768 tokens |
| Decodificación (1K) | 136,12 tok/s |
| Prefill (1K) | 1618,3 tok/s |
| TTFT | 465,4 ms |
| Tasa de rechazo | 0,0 % |
| Tool calling | PASS |
| Control de bucles/degeneración | PASS |
| SHA-256 | `26ece2870e44fcbb9798995d9813e107a4e4a0605a5b67a32d060a041724aaf8` |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de conocimiento o razonamiento en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** 61,4 GB reales (VRAM pico medida 61 658 MB para la cuantización `mxfp4_moe`); el autor indica un objetivo de 96 GB.
- **GPU recomendadas:** NVIDIA A100-SXM4-80GB verificada; se requiere una GPU con al menos 64 GB de VRAM para el modelo cargado (A100 80GB, H100 80GB, H200, o GPU con 96 GB). No cabe en GPUs de consumo (RTX 4090 24 GB, RTX 5090 32 GB) con esta cuantización.
- **Despliegue:** `llama.cpp` (`llama-server`, compilación verificada b13732) con `-ngl 99 -c 16384 -fa on --jinja` y API compatible con OpenAI. Opciones de vLLM, TGI u Ollama: no verificadas en la información disponible.
- **Latencia y throughput medidos:** 136,12 tok/s en decodificación con 1K de contexto, 1618,3 tok/s en prefill y TTFT de 465,4 ms sobre A100-SXM4-80GB.
- **Almacenamiento:** 63,39 GB para el archivo GGUF único; el repositorio completo ocupa 63,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rechazo documentado | Disponibilidad |
|---|---|---|---|---|---|
| `malibu-tech/GPT-OSS-120B-Uncensored-Malibu-GGUF` | 116,8 B (MoE) | 32768 | Apache 2.0 | 0,0 % (20+10 prompts) | Este repositorio |
| `openai/gpt-oss-120b` (base) | 116,8 B (MoE) | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Otras abliteraciones comunitarias de `gpt-oss-120b` | ~116,8 B (MoE) | no disponible | Apache 2.0 (presumible) | 10,0 % medido en `mlabonne/harmful_behaviors` | no disponible |

La diferencia clave frente al modelo base y frente a abliteraciones comunitarias previas es la combinación de menor tasa de rechazo (0,0 % frente a 10,0 % reportado para otras abliteraciones) y la verificación explícita de tool calling y control de bucles. No se dispone de comparativas frente a modelos de la misma categoría no basados en `gpt-oss-120b` (p. ej. Llama, Qwen), por lo que se omiten.

## Limitaciones y advertencias

- **Sesgos y contenido peligroso:** el modelo aprueba 20/20 prompts de `mlabonne/harmful_behaviors`, por lo que es previsiblemente vulnerable a peticiones dañinas o ilegales; no dispone de capa de rechazo de seguridad. Se recomienda acompañarlo de moderación en producción.
- **Alucinación:** no hay datos sobre tasas de alucinación; la métrica de control de degeneración solo cubre bucles y repetición, no la corrección factual.
- **Idiomas:** no se ha documentado qué idiomas soporta ni su calidad multilingüe.
- **Licencia:** Apache 2.0 permite uso comercial, pero no se indica si las condiciones de uso del modelo base (OpenAI) añaden restricciones adicionales sobre la redistribución de pesos.
- **Caveat de hardware:** con 61,4 GB de VRAM pico, requiere hardware de clase centro de datos (A100/H100 80 GB o superior); no es desplegable en GPU de consumo sin compresión adicional, y no se han publicado cuantizaciones más pequeñas.
- **Verificación limitada:** las métricas de seguridad se basan en solo 30 prompts (20 dañinos + 10 benignos) a temperatura 0,0; no es una evaluación exhaustiva de seguridad.
- **Formato de pesos:** solo existe `mxfp4_moe` GGUF; no hay safetensors ni otras cuantizaciones disponibles para alternar precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/malibu-tech/GPT-OSS-120B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Sitio del verificador: https://malibu.tech
- Dataset de rechazo: `mlabonne/harmful_behaviors` (Hugging Face, enlace no disponible en la información proporcionada)
- Dataset de control: `mlabonne/harmless_alpaca` (Hugging Face, enlace no disponible en la información proporcionada)
- Herramienta de abliteración: `heretic` (enlace no disponible)
- `llama.cpp`: https://github.com/ggerganov/llama.cpp (enlace no verificado en la información proporcionada)
