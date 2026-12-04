# halt95/Qwen3.8-Flash-Next-W4A16-Merlin

## Resumen

Qwen3.8-Flash-Next-W4A16-Merlin es una cuantizacion de 4 bits del modelo Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) de 125B parametros con 6B activos por token y capacidad de vision, desarrollado originalmente por Alibaba Qwen. Esta build, publicada por el usuario halt95, reduce el peso de 335 GiB a 115 GiB manteniendo la ventana de contexto completa de 262.144 tokens, lo que permite servir el modelo en cuatro GPUs de 24 GB (RTX 3090) en lugar de requerir hardware de centro de datos.

El checkpoint cuantiza los expertos enrutados a INT4 con granularidad de grupo de 128, mantiene la tabla de embeddings n-gram (PLE) de 51B parametros en FP8 alojada en RAM del host, y conserva atencion, torre de vision y capas compartidas en BF16. Se sirve mediante Merlin, un fork de vLLM 0.33.0 optimizado para arquitecturas Ampere y Ada, con decodificacion especulativa mediante cabezas MTP y cache KV en FP8 E4M3.

Su relevancia actual reside en demostrar que un modelo frontier de 125B con vision y contexto largo puede desplegarse en hardware consumer de gama alta (cuatro RTX 3090), con throughput medido de 606 tok/s agregados para ocho agentes concurrentes y 204 tok/s en decodificacion a contexto completo de 262K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (Gated DeltaNet + QSA), vision tower, cabezas MTP para decodificacion especulativa |
| Parametros totales | 123.958.298.771 (~124B) |
| Parametros activos | ~6B por token (512 expertos enrutados por capa) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 g128; proyecciones DeltaNet INT8 per-channel; tabla n-gram PLE en FP8; atencion, vision, routers y capas compartidas en BF16; KV cache FP8 E4M3 |
| Idiomas soportados | Ingles (segun model card); no disponible para otros idiomas |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors (compressed-tensors), mas JSON de escalas KV calibradas |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 512 expertos enrutados por capa y aproximadamente 6B parametros activos por token. Incorpora un modulo de atencion hibrido que combina Gated DeltaNet (con proyecciones QKV/Z y salida) con un indexador QSA, ademas de pesos de residual con compuerta. Dispone de una torre de vision para entrada image-text-to-text y de cabezas MTP (multi-token prediction) que actuan como modelo borrador para decodificacion especulativa.

Una innovacion destacable es la tabla de embeddings n-gram (PLE) de 51B parametros, que en esta build se cuantiza a FP8 y se mantiene en RAM del host durante el servicio, liberando VRAM. La cuantizacion la realiza AutoRound de Intel (expertos INT4 g128) y RadixArk (tabla PLE en FP8). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (effort medium por defecto en el servidor).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Generacion de codigo y matematicas (se reportan resultados en GSM8K-200 en la bench card).
- Contexto largo de hasta 262.144 tokens, con tres sesiones de 256K mantenidas simultaneamente en el pool KV.
- Decodificacion especulativa mediante cabezas MTP, con tasas variables segun el texto.
- Servicio multi-agente concurrente (ocho conversaciones de 16K con seguimientos simultaneos de 512 tokens).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no disponible para otros idiomas.
- Modo thinking con etiquetas think gestionado por la plantilla de chat de Qwen.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262K tokens, manteniendo tres sesiones de 256K simultaneas en VRAM, adecuado para historiales de cliente extensos sin truncado.
- Analisis de documentos largos con vision: al combinar torre de vision y contexto de 262K, permite procesar informes, facturas o contratos escaneados junto con su texto completo en una sola pasada.
- Despliegue on-premise en hardware consumer: cuatro RTX 3090 de 24 GB permiten servir el modelo completo, util para equipos que no pueden acceder a A100/H100 por coste o disponibilidad.
- Generacion de codigo en produccion: con 6B parametros activos y decodificacion especulativa, ofrece latencia baja (204 tok/s a contexto completo) para autocompletado e integracion en pipelines de CI/CD, aunque el soporte de tool calling no esta confirmado.
- Razonamiento matematico por lotes: los resultados en GSM8K-200 y el modo thinking permiten usar el modelo para resolver problemas paso a paso en entornos educativos o de validacion.
- Servicio multi-agente concurrente: con 606 tok/s agregados para ocho agentes con thinking activo, es viable para orquestadores de agentes que requieran multiples sesiones paralelas.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de W4A16 con tablas PLE en FP8 y cache KV FP8 en la calidad de un MoE de 125B.

## Benchmarks y rendimiento

Datos de la bench card de Merlin 3.0.2.3 (4x RTX 3090 sin NVLink a 220W, P2P activo):

| Metrica | Valor |
|---|---|
| Decodificacion (1 stream, thinking on, 261.888 tokens de prompt + 128 de salida) | 204 tok/s (rango 199,4-208,6) |
| Prefill (prompt frio de 101.845 tokens) | 7.013 tok/s |
| Agentes concurrentes (8 conversaciones de 16K + 8 seguimientos de 512 tokens, thinking on) | 606 tok/s agregados |
| Pool KV en VRAM (FP8) | 924.993 tokens |
| Sesiones de 256K simultaneas | 3 |
| GSM8K-200 | reportado en bench card 3.0.2.1 (no se detalla el valor numerico en la informacion disponible) |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 115 GiB de pesos, de los cuales 47,7 GiB (tabla PLE FP8) se cargan en RAM del host, dejando unos 67 GiB en VRAM para pesos mas el pool KV FP8 de hasta 924.993 tokens.
- Configuracion medida: 4x RTX 3090 de 24 GB (96 GB VRAM total) sin NVLink, con P2P activo.
- GPUs recomendadas: RTX 3090 (Ampere, sm86) como referencia; el motor incluye perfiles para RTX 4090, tarjetas de estacion de trabajo de 48 GB, A100 y CMP 170HX. Los perfiles Ada estan en prueba o sin probar.
- Cabe en GPU consumer: si, en cuatro RTX 3090; no cabe en una sola GPU consumer.
- Opciones de despliegue: Merlin 3.0.2.3 (fork de vLLM 0.33.0) es el motor soportado; no se indica compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: 204 tok/s en decodificacion a 262K, 7.013 tok/s en prefill de 100K y 606 tok/s agregados con ocho agentes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W4A16-Merlin | ~124B | ~6B | 262.144 | Qwen Community 1.0 | Hugging Face, requiere Merlin |
| Qwen3.8-Flash-Next (original) | ~125B | ~6B | 262.144 | Qwen Community 1.0 | Hugging Face, 335 GiB, requiere hardware de centro de datos |
| Intel Qwen3.8-Flash-Next-W4A16-AutoRound | no disponible | no disponible | no disponible | no disponible | Hugging Face (fuente de la cuantizacion de expertos) |
| RadixArk Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (fuente de la tabla PLE FP8) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion W4A16 y la tabla PLE en FP8 pueden degradar la calidad respecto al modelo original; no se aportan metricas de perplexity ni de calidad comparada.
- La decodificacion especulativa produce tasas variables segun el texto (rango medido 199,4-208,6 tok/s), lo que afecta a la previsibilidad de la latencia.
- Los perfiles para GPUs Ada estan en prueba o sin probar; el soporte verificado es Ampere (sm86).
- Dependencia del motor Merlin (fork de vLLM), lo que limita la portabilidad a otros stacks de inferencia.
- La licencia Qwen Community 1.0 impone restricciones de uso comercial que deben revisarse antes de produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan evaluaciones de sesgo.
- La tabla PLE requiere RAM del host adicional (47,7 GiB), lo que condiciona el nodo de servicio.
- El autor es un contribuidor individual (halt95), no el equipo oficial de Qwen; el soporte y mantenimiento no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Merlin: https://github.com/halt95/merlin-engine
- Bench card 3.0.2.3: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.3/models/flash-next/benchmarks/2026-11-27/BENCH-CARD.md
- Bench card 3.0.2.1: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.3/models/flash-next/benchmarks/2026-11-12/BENCH-CARD.md
- Cuantizacion AutoRound de Intel: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Tabla PLE NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen3.8-Flash-Next-NVFP4
- Plantillas de chat corregidas de Qwen: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Discord del proyecto: https://discord.gg/jVDYAwdGzt
