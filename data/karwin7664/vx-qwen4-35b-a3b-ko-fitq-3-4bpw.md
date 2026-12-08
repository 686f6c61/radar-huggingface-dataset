# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw es una cuantizacion GGUF nativa del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario karwin7664 bajo el paraguas del proyecto VoltaXceed. Se trata de una variante optimizada especificamente para GPUs Nvidia Volta (V100) y orientada al idioma coreano, que aplica una receta de cuantizacion propietaria denominada FITQ-128 (sin calibracion, sin imatrix) sobre una arquitectura Mixture-of-Experts.

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, dimension oculta de 2048, 256 expertos enrutados (8 activos) mas 1 experto compartido y una dimension de feed-forward de 512. El repositorio declara 56.376 millones de parametros totales en safetensors, aunque el nombre comercial indica 35B, probablemente por diferencias entre parametros totales y efectivos o por la inclusion de capas auxiliares como el drafter MTP.

La relevancia de esta ficha radica en su enfoque de ingenieria: combina cuantizacion agresiva a 3.4 bits por peso con un shard PLE (probablemente "Per-Layer Embedding" o similar) residente en RAM, un drafter MTP oficial embebido para decodificacion especulativa y una adaptacion LoRA coreana que reduce la fuga de tokens extranjeros. El resultado es un modelo que cabe en configuraciones de 1x V100-32GB o 4x V100-16GB y alcanza hasta 262 tok/s en decodificacion especulativa, algo poco habitual en hardware Volta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), 40 capas, H=2048, 256 expertos enrutados (8 activos) + 1 compartido, d.ff=512 |
| Parametros totales | 56.376.690.560 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | 8 expertos enrutados + 1 compartido de 256 totales (A3B en el nombre sugiere ~3B activos) |
| Longitud de contexto | Hasta 128K con KV f16 (segun la tabla de tiers para 4.5bpw); para 3.4bpw no se especifica explicitamente, pero el modelo base soporta contexto largo |
| Tipos de cuantizacion | FITQ_T2..FITQ_T5 (tipos GGUF nativos 58..63), FITQ_T3 (gate/up), FITQ_T3P5 (down), Q8_0 densas, BF16 routers, IQ4_NL expertos del drafter |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 archivos: -00001-of-00002.gguf y -00002-of-00002.gguf) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas MoE de tipo fine-grained: 256 expertos enrutados por capa con 8 activos por token, mas un experto compartido que procesa todos los tokens. La dimension oculta es 2048 y la dimension de feed-forward por experto es 512, lo que da una relacion de expansion relativamente baja por experto pero compensada por el gran numero de expertos. El modelo incorpora un modulo MTP (Multi-Token Prediction) en la capa blk.40, que actua como drafter para decodificacion especulativa.

La cuantizacion FITQ-128 aplicada por karwin7664 es una receta sin calibracion (zero-imatrix) que asigna tipos de tensor diferenciados por tipo de capa: FITQ_T3 para proyecciones gate y up, FITQ_T3P5 para down, Q8_0 para proyecciones densas y BF16 para routers. Los routers mantienen precision BF16 con SQNR de 15.88 y 19.19 dB, lo que preserva la capacidad de enrutamiento del MoE. La adaptacion coreana se implementa mediante una LoRA con magnitud m=0.15 fusionada en las proyecciones densas Q8_0, que segun el autor reduce la probabilidad de fuga de tokens extranjeros de 1.9206% a 0.0219% (factor 87.7x).

El drafter MTP oficial (actualizacion del 7 de diciembre de 2026, commit e45bb95) se incluye embebido con Q8_0 en capas densas e IQ4_NL en expertos, sin requerir GPUs adicionales. Opcionalmente se puede combinar con un drafter auxiliar DMTP-v3 de 770 MiB que anade taps attn_mix en las capas L20/24/28/32/36 sobre una V100 auxiliar.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino, con adaptacion especifica al coreano mediante LoRA fusionada.
- Razonamiento multi-paso y cadenas de pensamiento (el modelo base Qwen4 incorpora capacidades de razonamiento).
- Generacion de codigo y soporte de tool calling / function calling (heredado del modelo base).
- Decodificacion especulativa con drafter MTP embebido y opcion de drafter auxiliar DMTP-v3.
- Soporte de peticiones estructuradas JSON/GBNF sin interferencia del language guard.
- Language guard automatico (`--lang-guard auto`) que filtra fugas de tokens CJK no deseados.
- Capacidades multilingues limitadas a ko/en/zh (no se declaran otros idiomas).
- Compatibilidad con endpoints OpenAI y Ollama mediante el servidor HTTP de VoltaXceed.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 128K en variantes superiores) y el language guard evita respuestas en otros idiomas, algo critico para empresas coreanas que atienden publico local.
- Generacion de codigo en produccion: hereda el soporte de tool calling del modelo base Qwen4 y puede integrarse en pipelines de CI/CD mediante el servidor compatible con OpenAI que expone VoltaXceed.
- Despliegue en infraestructura Volta heredada: organizaciones con V100-32GB o clusters de V100-16GB pueden ejecutar un modelo MoE de 35B a 3.4bpw sin necesidad de migrar a Ampere o Hopper, con throughput de hasta 262 tok/s en decodificacion especulativa.
- Traduccion y localizacion ko-en-zh: el modelo maneja los tres idiomas declarados y la LoRA coreana mejora la fidelidad en la generacion en coreano, util para herramientas de traduccion asistida.
- Procesamiento de documentos largos en coreano: con contexto extendido y el shard PLE en RAM, se pueden procesar contratos, informes o articulos largos manteniendo coherencia idiomatica.
- Asistentes conversacionales con requisitos de baja latencia: la decodificacion especulativa con drafter MTP embebido alcanza 220.94 tok/s en 4x V100-16GB, adecuado para chat interactivo en tiempo real.
- Investigacion en cuantizacion: el modelo sirve como referencia para estudiar el impacto de FITQ-128 en calidad (KL vs Q8_0) y para comparar tiers de la escalera de 7 niveles publicada por el autor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs KO-Q8_0 (N=27 prompts, n_pos=4.946) | 0.17944 [0.1566, 0.2062] IC 95% bootstrap |
| KL_med vs KO-Q8_0 | 0.04414 |
| p95 KL | 0.68834 |
| Argmax agreement | 85.83% (4.245/4.946) |
| Throughput sin MTP (4x V100-16GB NVLink, 877.5 MHz) | 134.97 tok/s |
| Throughput con MTP @embedded (strict) | 220.94 tok/s |
| Throughput con 4+1 DMTP-v3 (strict) | 257.42 tok/s (τ=2.604, 1.91x) |
| Throughput con 4+1 DMTP-v3 (relax) | 262.66 tok/s (τ=2.928, 1.95x) |
| Prefill 4K (S4 chunked) | 4.437,8 / 6.329,7 tok/s |
| Prefill 32K (S4 chunked) | 5.157,7 tok/s (def hi+lo) / 8.054,3 tok/s (pf_hi) |
| Post-PR #8 + MTP Dec 7 (4+1 DMTP-v3, no-relax) | τ=2.569 (233.93 tok/s, pico 295.95 tok/s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son metricas de calidad de cuantizacion (KL divergence) y de rendimiento en hardware V100.

## Requisitos de hardware

- VRAM estimada: 17.16 GB para el nucleo del modelo en GPU, mas 11.52 GB de shard PLE IQ4_NL residente en RAM del host.
- GPU recomendadas: 1x V100-32GB, 2x V100-16GB o 4x V100-16GB (configuracion con 0 misses verificada).
- Cabe en consumer GPU: no se declara compatibilidad con RTX 4090 u otras consumer; el modelo esta optimizado para Volta (V100) y requiere VoltaXceed, no llama.cpp estandar.
- Opciones de despliegue: VoltaXceed (chat interactivo y servidor HTTP compatible con OpenAI y Ollama). Para llama.cpp estandar se ofrece la variante Q8_0 (VX-Qwen4-35B-A3B-KO-Q8_0).
- Latencia y throughput: 134.97 tok/s sin MTP, 220.94 tok/s con MTP embebido y hasta 262.66 tok/s con drafter auxiliar DMTP-v3 en 4x V100-16GB NVLink a 877.5 MHz.
- El drafter auxiliar DMTP-v3 (770 MiB) requiere una V100 adicional si se usa la configuracion 4+1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Hardware objetivo |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw | 56.376M totales (MoE, ~3B activos) | Hasta 128K (segun tier) | Apache 2.0 | GGUF FITQ | V100-32GB / 4x V100-16GB |
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw (mismo autor) | 56.376M totales | 128K f16 KV | Apache 2.0 | GGUF FITQ | 4x V100-16GB / 1x V100-32GB |
| VX-Qwen4-35B-A3B-KO-Q8_0 (referencia) | 56.376M totales | No especificado | Apache 2.0 | GGUF Q8_0 | 4x V100-16GB / 2x V100-32GB |
| Qwen4-35B-A3B (base) | 56.376M totales | No especificado | Apache 2.0 | safetensors | Multiples GPU |

No se dispone de datos de benchmarks estandar para comparar rendimiento de tarea con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3.4bpw introduce perdida de calidad medible: KL_mean de 0.17944 y argmax agreement del 85.83% frente a Q8_0, lo que puede afectar a tareas sensibles a la precision.
- El modelo esta optimizado exclusivamente para VoltaXceed; no es compatible con llama.cpp estandar ni con la mayoria de runtimes de inferencia convencionales (vLLM, TGI, Ollama nativo). La compatibilidad con endpoints OpenAI/Ollama es a traves del servidor propio de VoltaXceed.
- Requiere hardware Volta (V100); no se declara soporte para Ampere, Hopper ni consumer GPUs.
- El shard PLE de 11.52 GB debe residir en RAM del host, lo que anade requisitos de memoria del sistema no reflejados en la VRAM.
- Idiomas limitados a coreano, ingles y chino; el language guard puede filtrar respuestas en otros idiomas, lo que es una limitacion para uso multilingue amplio.
- Riesgo de alucinacion inherente al modelo base Qwen4, no mitigado por la cuantizacion.
- La LoRA coreana con m=0.15 modifica el comportamiento del modelo en proyecciones densas; puede introducir sesgos especificos del corpus coreano usado para su entrenamiento (no documentado en la informacion disponible).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que deben verificarse en su propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Tier 3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
