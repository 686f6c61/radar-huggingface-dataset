# karwin7664/VX-P6-NL3-XXS

## Resumen
VX-P6-NL3-XXS es una cuantización de 3 bits no lineal (NL3_32), especifica para el motor VoltaXceed, del modelo Qwen3.8-Flash-Next (arquitectura qwen4exp con 48 capas y MoE). Desarrollado por el usuario karwin7664, el modelo compacta pesos de aproximadamente 177.000 millones de parametros totales en un shard de GPU de 46,5 GB (2,96 bpw sin PLE) y un shard de 28,8 GB que se mapea en RAM como tabla PLE (page-cache), pensado para setups con 48 GB de VRAM (por ejemplo, tres V100 de 16 GB, dos GPU de 24 GB o una de 48 GB).

Su relevancia radica en que permite ejecutar un MoE de gran escala en GPUs Volta (V100) y arquitecturas modernas mediante kernels CUDA nativos de VoltaXceed (y sus forks Turing/Ampere/Ada/Blackwell), e incluye un drafter especulativo Multi-Token Prediction (mtp.vxd) que promete hasta ~2,5× de aceleración en decodificación sin GPU extra. La licencia es Qwen Community License 1.0 (etiquetada como "other" en el Hub). No es compatible con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE qwen4exp (48 capas, 512E-K10; datos exactos de cabezas y dimensiones no disponibles) |
| Parametros totales | 176.943.899.520 (metadatos Hub, pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NL3_32 (3 bits no lineal, tipo 51, empaquetado L4); 2,96 bpw no PLE en shard GPU; shard PLE en RAM |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0; etiqueta "other") |
| Formato de pesos | GGUF (split en 2 shards: 46,52 GB GPU + 28,80 GB PLE) + mtp.vxd (1,89 GB) |

## Arquitectura y entrenamiento
El modelo base subyacente es Qwen/Qwen3.8-Flash-Next, un transformer de tipo Mixture of Experts (MoE) con 48 capas y topología 512E-K10 (512 expertos, 10 activos por token, segun la nomenclatura de la model card). La cuantización NL3_32 almacena los pesos de expertos en 3 bits no lineales empaquetados en formato L4, decodificados por kernels nativos de VoltaXceed; el shard 1 contiene todas las capas densas, de atención y de MoE enrutado (19 capas en NL3_32) y el shard 2 contiene la tabla PLE (probablemente "Per-Layer Embeddings" / embeddings por capa) que se reside en RAM y se mapea por page-cache.

No se especifican datos de entrenamiento originales del base (numero de tokens, composicion del dataset, RLHF/DPO) en la información proporcionada. Como innovaciones tecnicas de este release destacan la cuantización no lineal de 3 bits compatible con tensor cores de Volta, la inclusion de un drafter Multi-Token Prediction (MTP) de 1 capa (`mtp.vxd`, fingerprint `5a393b88a1ee86be`) detectable automaticamente por VoltaXceed para decodificación especulativa sin perdida (reportado 0 mismatches, ~2,5× de velocidad), y la compatibilidad con el ecosistema CUDAXceed (forks para sm_61 a sm_121a).

## Capacidades
- Generacion de texto conversacional (pipeline text-generation; tag `conversational`).
- Modelo base, no instruct/chat afinado; no se reportan capacidades de razonamiento o matemáticas en modo thinking.
- Capacidad de decodificacion especulativa mediante Multi-Token Prediction (MTP) con el drafter incluido `mtp.vxd`.
- Multilingue limitado a ingles, coreano y chino (en, ko, zh).
- MoE con enrutamiento de 10 expertos activos por token (segun topologia 512E-K10).
- Soporte de `endpoints_compatible` (compatible con endpoints de texto tipo OpenAI, segun tags).
- No se mencionan tool calling, function calling, agentes, vision ni audio en la información disponible.

## Casos de uso
- Despliegue de LLM MoE de gran escala en clusters de GPU Volta (V100): su diseno de 48 GB VRAM (46,5 GB GPU + 28,8 GB PLE en RAM) permite servir el modelo en tres V100 16 GB o dos tarjetas de 24 GB, escenarios donde los LLM de ~177B parametros no caben en precisiones habituales.
- Servicio de chat en self-hosted con HTTP API: el modo `vx serve` de VoltaXceed expone el modelo en el puerto 8080, util para integraciones internas en ingles, coreano o chino.
- Aplicaciones multilingues en ingles/coreano/chino: es adecuado para asistentes conversacionales o generacion de contenido en esos tres idiomas, que son los unicos declarados por el modelo.
- Aceleracion de inferencia con decodificacion especulativa: el `mtp.vxd` incluido permite reducir la latencia de generacion en produccion (~2,5× sin perdida segun el autor), siendo adecuado para casos sensibles a latencia en GPU Volta/consumer.
- Investigacion en cuantizacion extrema: puede usarse como banco de pruebas para evaluar el efecto de la cuantizacion NL3_32 (3 bits no lineales) sobre un MoE de 512 expertos frente a sus variantes CNY256 (3,55 bpw) de mayor precision.
- Fine-tuning o evaluacion experimental sobre modelos base cuantizados: al ser un modelo base (no instruido), es apropiado como punto de partida para tareas de preentrenamiento continuado o evaluacion de perplejidad en benchmarks academicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta cifras de throughput de inferencia para la familia: `187.24 tok/s` con 3 GPU y `272.70 tok/s` con 4 GPU para la variante uncensored, y `295.50 / 318.64 tok/s` para la variant CNY256.

## Requisitos de hardware
- VRAM estimada: shard GPU de 46,52 GB + shard PLE de 28,80 GB en RAM (mapeado por page-cache); cabe en setups de 48 GB de VRAM como tres V100 16 GB, dos GPU de 24 GB o una GPU de 48 GB.
- GPU recomendadas: V100 (principal, `sm_70`, VoltaXceed nativo), Titan V, Quadro RTX 6000/8000, RTX 2080 Ti, T4 (TuringXceed), A100 / CMP 170HX / RTX 30 (AmpereXceed), RTX 40 / L40S (AdaXceed), B200 / RTX 50 / DGX Spark (BlackwellXceed), mediante el hub CUDAXceed.
- No cabe en una consumer GPU de menos de 48 GB (por ejemplo, RTX 4090 de 24 GB) en su configuración completa; requerirá al menos dos GPU o el uso de la variante de menor precision, no disponible.
- Opciones de despliegue: VoltaXceed (`./build-volta/vx chat` o `./build-volta/vx serve --stages auto`) o el hub CUDAXceed y forks por arquitectura. No es compatible con llama.cpp estandar debido al tipo NL3_32 personalizado.
- Latencia y throughput: ~2,5× de aceleracion con el drafter `mtp.vxd` (0 mismatches); cifras concretas de tok/s para esta variante XXS no disponibles (solo para uncensored/CNY256 en la familia).

## Comparativa con modelos similares

| Modelo | Parametros totales | Cuantizacion | VRAM requerida | Contexto | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|
| VX-P6-NL3-XXS (este) | ~176.943.899.520 | NL3_32, 2,96 bpw | 46,5 GB GPU + 28,8 GB RAM | No disponible | Qwen Community License 1.0 | Solo VoltaXceed / CUDAXceed (no llama.cpp) |
| VX-P6-NL3-CNY256 | No disponible (base ~177B) | 3,55 bpw | 55,5 GB GPU + 28,8 GB RAM | No disponible | Qwen Community License 1.0 | VoltaXceed / CUDAXceed (DFlash2 soportado) |
| VX-P6-Uncensored-NL3-XXS | No disponible (base ~177B) | NL3_32, 2,96 bpw | 46,5 GB GPU + 28,8 GB RAM | No disponible | Qwen Community License 1.0 | VoltaXceed / CUDAXceed |
| Qwen3.8-Flash-Next (base) | No disponible | No cuantizado | No disponible | No disponible | Qwen Community License 1.0 | Transformers / vLLM / otros (no datos confirmados) |

## Limitaciones y advertencias
- Es un modelo base (no instruct/chat); no esta optimizado para seguir instrucciones ni para conversacion directa sin ajuste previo.
- Compatibilidad restringida: los pesos NL3_32 no funcionan en llama.cpp estandar; solo en VoltaXceed (>= v0.1.1) o forks CUDAXceed compatibles.
- Idiomas limitados a ingles, coreano y chino; no se declara soporte para castellano.
- Licencia Qwen Community License 1.0 (etiqueta "other"): las condiciones de uso comercial, redistribucion y atribucion deben revisarse en el fichero LICENSE del repo; no es una licencia estandar como Apache o MIT.
- Riesgo de alucinacion propio de un modelo base de ~177B con cuantizacion agresiva de 3 bits: la perdida de precision frente a pesos completos puede degradar tareas largas o de razonamiento, aunque el autor recomienda la variante CNY256 para mayor precision.
- El modelo depende de una tabla PLE de 28,8 GB en RAM: es necesaria RAM fisica suficiente en la maquina anfitriona además de la VRAM, lo que condiciona el despliegue en servidores.
- El drafter `mtp.vxd` tiene un fingerprint concreto (`5a393b88a1ee86be`) y requiere deteccion por el motor; versiones de VoltaXceed anteriores a v0.1.1 no lo soportaran.
- No se han publicado benchmarks independientes ni resultados de evaluacion estandar; las cifras de velocidad son del autor y no verificadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador/configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Variante CNY256: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Variante uncensored: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
