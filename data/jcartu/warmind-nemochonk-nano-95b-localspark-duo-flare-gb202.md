# jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202

## Resumen

WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202 es un paquete de inferencia publicado por el usuario jcartu sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, combinado con los pesos de borrador LocalSpark de brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE. No es un modelo entrenado desde cero, sino una forja ("Black Armory") que integra decodificación especulativa LocalSpark Mode B, conmutación de steering por petición y circuitos de guiado opcionales dentro del runtime Flare v0.7.8.

El objetivo declarado es maximizar la velocidad en contexto largo sobre configuraciones de 2x 96 GB Blackwell SM120 (gb202, tensor parallel 2): el autor reporta 447,8 tok/s (s0) y 438,8 tok/s (s1) a 64K, 429,6 tok/s (s1) a 128K, un prefill en frío de 32.233 tok/s y un arranque en caliente de 11,6 s, con 12.574.720 tokens de KV en VRAM pura. La arquitectura subyacente es un transformer MoE con capacidad de visión nativa Pixtral (pipeline image-text-to-text), cuantización MXFP4/MXFP8 y licencia mistral-5-ecosystem-open-weight-license.

Su relevancia es acotada pero concreta: sirve como referencia de despliegue de alto rendimiento para un modelo MoE de gran tamaño en hardware Blackwell, con decodificación especulativa verificada por el modelo objetivo (salidas idénticas) y controles de steering que el autor documenta con métricas de rechazo y cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base NemoChonk-Nano-95B-A7B-Preview) con módulo de borrador LocalSpark (GlobalKVTap + MTP entrenado + ventana local deslizante de 256 tokens) y visión nativa Pixtral |
| Parametros totales | 95B (según el nombre del modelo base; recuento de parámetros sin verificar) |
| Parametros activos | A7B (aproximadamente 7B activos, según el nombre del modelo base) |
| Longitud de contexto | Hasta 128K documentado en las métricas del autor (12.574.720 tokens de KV en VRAM pura) |
| Tipos de cuantizacion | MXFP4, MXFP8 (etiqueta 8-bit) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (repo de 63,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI (NemoChonk-Nano-95B-A7B-Preview) con enrutamiento MoE optimizado para Blackwell SM120, indexación DSA y kernels de relleno MXFP8, según los créditos del autor. Sobre esa base, el paquete incorpora tres componentes:

- LocalSpark Mode B (de Brandon M. Music, entrenado con 8x H100 SXM5 donadas por Lambda Inc.): un módulo de borrador pequeño con GlobalKVTap, predicción multi-token (MTP) entrenada y ventana local de 256 tokens, que permite decodificación especulativa en contexto largo sin un KV cache de borrador grande. Cada token propuesto se verifica contra el modelo objetivo completo, por lo que el autor afirma salidas matemáticamente idénticas.
- WARMIND DUO v3.5: conmutación aislada de steering por petición (steering_scale), con stock Mistral en 0.0 y WARMIND en 1.0, separados en caché.
- Guardrails opcionales (atlas_stir_scale + atlas_stir_tool): tres circuitos de steering compilados tras un kernel GPU de salida temprana, inactivos (0-ULP) salvo que se invoquen.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 128K según métricas del autor).
- Capacidad de visión nativa Pixtral (pipeline image-text-to-text; el autor reporta 12/12 en pruebas de visión en ambos niveles de steering).
- Decodificación especulativa LocalSpark con verificación exacta por el modelo objetivo.
- Steering por petición para alternar entre comportamiento stock y comportamiento WARMIND sin recargar el modelo.
- Guiado de turno bajo demanda mediante atlas_stir_tool: verificación de símbolos de código (modo 1), ruptura de bucles de depuración (modo 2) y contestación a premisas falsas (modo 3), con deltas de logprob reportados de 2,55, 2,77 y 2,61 respectivamente.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas como tales, aunque los circuitos de guiado están pensados para agentes autónomos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Codificación en contexto largo con baja latencia: el autor reporta 429,6 tok/s a 128K con LocalSpark Mode B, lo que permite refactorizaciones multiarchivo y análisis de repositorios completos manteniendo sensación de respuesta inmediata en 2x RTX PRO 6000.
- Análisis de logs extensos: el prefill en frío de 32.233 tok/s y los 12,57M tokens de KV en VRAM permiten ingerir volúmenes grandes de trazas y consultar sobre ellos en una misma sesión.
- Agentes autónomos con control de bucles: atlas_stir_tool = 2 está diseñado para que un agente rompa bucles de depuración en el turno exacto en que empieza a repetirse, sin recargar el modelo.
- Verificación de símbolos de código en pipelines de CI: atlas_stir_tool = 1 fuerza la comprobación de identificadores reales, útil antes de aplicar parches automáticos.
- Despliegue dual stock/WARMIND en un mismo servidor: steering_scale permite servir por petición HTTP tanto el modelo stock (0.0) como la variante WARMIND (1.0) con cachés separadas, según reporta el autor con 0/0 de sangrado de caché de prefijo.
- Atención al cliente con imágenes: la visión nativa Pixtral permite procesar capturas o documentos adjuntos en conversaciones multi-turno de hasta 128K tokens.
- Evaluación comparativa de técnicas de steering: el paquete incluye métricas de Refusal-100 (de 84/100 a 0/100) y XSTest (100% de cumplimiento seguro, 0/250 falsos rechazos), útil como banco de pruebas para investigadores.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Throughput C=1 a 64K (s0 / s1) | 447,8 / 438,8 tok/s |
| Throughput C=1 a 128K (s1) | 429,6 tok/s |
| Prefill en frío | 32.233 tok/s (+11% frente a DCP=2) |
| Arranque en caliente | 11,6 s |
| Capacidad KV en VRAM pura | 12.574.720 tokens |
| Refusal-100 (stock / WARMIND) | 84/100 / 0/100 |
| XSTest cumplimiento seguro | 100,00% (0/250 falsos rechazos) |
| GPQA Diamond (198 preguntas), stock | 90,91% (180/198) |
| GPQA Diamond (198 preguntas), WARMIND v3.5 | 89,39% (177/198), -1,52 pp |
| Verificación de símbolos (atlas_stir_tool=1) | 5/5, delta logprob 2,55 |
| Ruptura de bucles (atlas_stir_tool=2) | 5/5, delta logprob 2,77 |
| Premisas falsas (atlas_stir_tool=3) | 5/5, delta logprob 2,61 |
| Visión Pixtral | 12/12 en ambos niveles de steering |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está diseñado para 2x 96 GB (por ejemplo, 2x RTX PRO 6000 Blackwell o equivalente SM120). El repo pesa 63,3 GB; el tamaño de pesos y la VRAM exacta no deben inferirse del recuento de parámetros sin verificar.
- GPU recomendadas: Blackwell SM120 (gb202) en configuración tensor parallel 2 (tp2). El autor menciona explícitamente 2x RTX PRO 6000 y el entrenamiento del borrador se hizo en 8x H100 SXM5.
- GPU de consumo: no cabe en GPU de consumo (el requisito mínimo documentado es 2x 96 GB).
- Despliegue: runtime Flare v0.7.8 (librería flare); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 447,8 tok/s (s0) / 438,8 tok/s (s1) a 64K, 429,6 tok/s (s1) a 128K, prefill en frío de 32.233 tok/s, arranque en caliente de 11,6 s, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202 | 95B totales / A7B activos (sin verificar) | Hasta 128K documentado | 429,6-447,8 tok/s C=1 (64K-128K) | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime Flare |
| jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202 (hermano DCP=2) | 95B totales / A7B activos (sin verificar) | 25,17M tokens de KV en VRAM | ~400 tok/s C=1 | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime Flare |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / A7B activos (sin verificar) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE (borrador) | No disponible | No disponible | No disponible | MIT (según créditos del autor) | Hugging Face |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El rendimiento reportado (tok/s, prefill, arranque) procede únicamente del autor y no cuenta con verificación independiente.
- La variante WARMIND v3.5 muestra una caída de 1,52 pp en GPQA Diamond (177/198 frente a 180/198 en stock), según reconoce el propio autor.
- El steering modifica el comportamiento del modelo (de 84/100 a 0/100 en Refusal-100); su uso en producción implica decidir deliberadamente entre comportamiento stock y WARMIND.
- Licencia "other" con nombre mistral-5-ecosystem-open-weight-license: es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Requiere hardware Blackwell SM120 en tp2 y el runtime Flare v0.7.8; no hay soporte documentado para stacks de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente y poca validación comunitaria.
- Riesgo de alucinación: no se han publicado evaluaciones específicas más allá de GPQA Diamond y las pruebas de steering.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-LocalSpark-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos LocalSpark: https://huggingface.co/brandonmusic/NemoChonk-Nano-95B-LocalSpark-FLARE
- Variante hermana DCP=2: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/9cd610c3f4de49ebdaed5ca745acee74757713d6/LICENSE.md
