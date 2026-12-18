# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-WHT128-HLUT4

## Resumen

DeepSeek-V4.1-Flash-1214-WHT128-HLUT4 es una cuantizacion de 4 bits del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario kapitoshkina-ai sobre el checkpoint base de DeepSeek. El modelo original es un transformer MoE (mixture of experts) multimodal con vision encoder DeepSeek-ViT, atencion MLA/CSA2 y un modulo "Engram" de tablas de lookup, con una arquitectura logica declarada de 763B parametros y 15.744 expertos repartidos en 40 capas de backbone mas 3 etapas de draft especulativo (DSpark).

La aportacion de esta ficha es una cuantizacion W4A16 con transformada de Walsh-Hadamard de 128 puntos (WHT128) y tablas de lookup de 4 bits (HLUT4), calibrada con un metodo denominado RAREBAL-LDLQ (descomposicion de Cholesky amortiguada en FP64), que segun la model card reduce el error frente al esquema MXFP4+W4A8 por defecto del modelo base. El checkpoint mantiene en precision completa (BF16/FP32) la "spine" no experta, los routers, el LM head, el encoder de vision y las tablas Engram.

Es relevante porque combina una ventana de contexto de 1M tokens con un pipeline de inferencia orientado a entornos regulados (bare-metal C++17, sin Python, inferencia determinista, firmas NIST FIPS 205, cumplimiento ISO/IEC y normativa californiana). El repo ocupa 503,1 GB y la licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion MLA + CSA2 (CED, 40 capas), vision encoder DeepSeek-ViT (0,485B), modulo Engram y 3 etapas de decodificacion especulativa DSpark |
| Parametros totales | 763B (arquitectura logica declarada); recuento del hub: 792.461.135.340 / 779.402.431.980 (sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (prefill de 1M declarado) |
| Tipos de cuantizacion | W4A16 con WHT128-HLUT4 (4,125 bpw uniforme, acumulador FP32); spine, routers, LM head, ViT y Engram en BF16/FP32 sin perdida |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (12 shards DMA-aligned de 8.192 B para Engram; repo de 503,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 40 capas de backbone organizadas como "CED" (20 capas MLA + 20 capas CSA2), 40 expertos compartidos, routers, LM head y un modulo Engram de tablas de lookup que en el checkpoint cuantizado ocupa 196,6B parametros (188,83 GiB en MXFP8 expandidos sin error a BF16/FP32). Sobre el backbone se anaden 3 etapas DSpark (model.mtp.0/1/2) para decodificacion especulativa multi-token, con 384 expertos adicionales. El componente multimodal es DeepSeek-ViT, con 0,485B parametros.

La cuantizacion afecta al 100% de los expertos MoE (15.744/15.744) a 4,125 bits por peso con WHT128-HLUT4, usando una descomposicion de Cholesky amortiguada (RAREBAL-LDLQ) en FP64 y un acumulador FP32. La model card reporta una ventaja de +2,8802 dB de SQNR y un KLD 2,09x menor sobre un vocabulario de 129.280 tokens frente al esquema MXFP4+W4A8 por defecto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text) mediante DeepSeek-ViT.
- Razonamiento de contexto largo: ventana de 1M tokens con prefill de 1M y resultados declarados de 100% en pruebas HSI y 3/3 needles.
- Decodificacion especulativa multi-token mediante las 3 etapas DSpark integradas.
- Inferencia determinista y reproducible, con compilacion C++17 bare-metal, full RELRO, zero-egress y zero-PII segun la model card.
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de documentos clinicos de gran extension: con 1M tokens de contexto, el modelo puede ingerir historiales completos o protocolos extensos y responder preguntas sobre ellos sin troceado, en entornos con requisitos de trazabilidad (IEC 62304, ISO 13485) que la model card declara cubrir.
- Despliegue en infraestructura aislada (air-gapped): la libreria bespoke-dsv41-cpp17, la ausencia de Python y las garantias zero-egress permiten ejecutar el modelo en redes sin salida a internet, adecuado para defensa o sanidad.
- Auditoria reproducible de inferencias: la inferencia determinista y las firmas NIST FIPS 205 SLH-DSA permiten verificar que una salida concreta proviene de un peso y una configuracion dados, util en validacion regulatoria.
- Procesamiento multimodal de imagenes tecnicas: DeepSeek-ViT permite describir o extraer informacion de capturas, diagramas o documentos escaneados en pipelines documentales.
- Generacion asistida en ingles y chino: para organizaciones con documentacion bilingue en esos dos idiomas, el modelo cubre ambos sin modelos separados.
- Aceleracion de inferencia con decodificacion especulativa: las etapas DSpark integradas permiten reducir la latencia en generacion autoregresiva en servidores con GPU, relevante para aplicaciones interactivas.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este checkpoint frente al modelo base para medir el impacto de WHT128-HLUT4 en tareas de contexto largo y multilingues.

## Benchmarks y rendimiento

La model card reporta metricas de la propia cuantizacion, no benchmarks estandar de tareas:

| Metrica | Valor reportado |
|---|---|
| Ventaja SQNR vs MXFP4+W4A8 | +2,8802 dB (43/43 etapas) |
| KLD sobre vocabulario 129.280 | 0,000148 nats (2,09x menor que el esquema por defecto) |
| Top-1 agreement | 100,00% |
| HSI a 1M de contexto | 100,000% |
| Needles | 3/3 |
| DeepSeek-ViT | 266 tensores verificados, cos GPU vs FP32 = 0,99962383, repeat_cos = 1,00000000, 422,06 ms E2E |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repo pesa 503,1 GB en disco; el recuento de parametros del hub no esta verificado y la model card advierte de no inferir tamano de pesos ni VRAM a partir de el. Como referencia, 763B parametros a 4,125 bpw implicarian del orden de 390 GB solo en pesos cuantizados, mas la spine en BF16/FP32.
- GPU recomendadas: la model card menciona soporte para NVIDIA Blackwell (sm120, sm121a) con CUDA, AMD ROCm gfx906, Tenstorrent Blackhole P150A por PCIe Gen4 y Google Cloud TPU v6e-8 con Pallas. No se especifican configuraciones minimas.
- GPU de consumo: no hay confirmacion de que quepa en GPU consumer; por el tamano del repo es improbable en una sola tarjeta.
- Opciones de despliegue: libreria propietaria bespoke-dsv41-cpp17 (C++17 bare-metal, sin Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo los 422,06 ms E2E reportados para la verificacion del encoder de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-WHT128-HLUT4 | 763B (logicos, sin verificar) | 1M | MIT | Hugging Face, 78 descargas |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4 | no disponible | no disponible | MIT | Hugging Face (kapitoshkina-ai) |
| DeepSeek-V4.1-Flash-1214-Applied-Ontology-HLUT4 | no disponible | no disponible | MIT | Hugging Face (kapitoshkina-ai) |

No se dispone de datos de rendimiento comparativo con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del hub no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- Solo se declaran idiomas en y zh; el rendimiento en castellano no esta documentado.
- La cuantizacion a 4,125 bpw introduce perdida frente al modelo base, aunque la model card reporta KLD de 0,000148 nats; no hay evaluacion independiente de esa cifra.
- La libreria de inferencia es propietaria (bespoke-dsv41-cpp17) y exige C++17 bare-metal; no es compatible con los ecosistemas habituales (transformers, vLLM, llama.cpp).
- El repo ocupa 503,1 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- La model card incluye numerosas afirmaciones de cumplimiento normativo (22 estandares ISO/IEC, normativa californiana, ordenes ejecutivas federales) que no han sido verificadas de forma independiente.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero las dependencias de la libreria propietaria y las afirmaciones regulatorias deben revisarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-WHT128-HLUT4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Hub RAREBAL-HLUT4: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-HLUT4
- Hub Applied-Ontology-HLUT4: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-Applied-Ontology-HLUT4
- Executive Order 14363 (Genesis Mission): https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/
