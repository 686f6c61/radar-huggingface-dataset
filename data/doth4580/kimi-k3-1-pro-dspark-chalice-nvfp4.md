# doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4

## Resumen

Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 es una cuantizacion NVFP4 del drafter especulativo DSpark de Kimi K3.1 Pro, publicada por el usuario doth4580. No es un modelo de lenguaje autonomo: es un modelo borrador (drafter) de 2.5B parametros en BF16 que acelera la decodificacion especulativa del modelo objetivo Kimi-K3.1-Pro mediante verificacion lossless. Esta version concreta comprime el checkpoint BF16 original (4.62 GiB) un factor de 3.04x hasta 1.52 GiB, empleando el esquema CHALICE-NVFP4 de NVIDIA ModelOpt con formato triplet estandar (pesos E2M1 empaquetados, escalas de bloque FP8 E4M3 y escalar por tensor).

El modelo esta pensado para ejecutarse junto al pack principal Kimi-K3.1-Pro-VeloQ1-1.86bpw sobre hardware Blackwell (sm_121a / sm_120), en concreto el entorno veloGB10 (gb10_inference), que en el momento de la publicacion se encontraba en estado pre-release. La relevancia de esta ficha radica en que documenta una pieza de infraestructura de inferencia de muy bajo nivel: cuantizacion PTX-legal, alineamiento a 128 en N y K para tensor parallelism TP en {1, 2, 4, 8}, y verificacion especulativa con rejection sampling exacto de Leviathan.

Arquitectonicamente es un transformer denso de 5 capas decoder con grouped-query attention, ventana deslizante de 2048 tokens en cada capa, 96 cabezas de query y 16 de KV con dimension de cabeza 64, hidden size 7168 y FFN 14336. Consume hidden states de 5 capas del modelo objetivo y produce bloques de borrador de 7 tokens por forward pass. El repositorio pesa 1.6 GB y acumula 43 descargas desde su creacion el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas decoder con GQA y sliding-window attention (2048 tokens por capa); drafter especulativo |
| Parametros totales | 1.468.428.417 (segun safetensors); la model card declara 2.5B en BF16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (cada capa de borrador atiende solo a los ultimos 2048) |
| Tipos de cuantizacion | NVFP4 (E2M1 empaquetado) con escalas de bloque FP8 E4M3 por 16 elementos y escalar F32 por tensor; tensores de normalizacion y cabezas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (other) |
| Formato de pesos | safetensors (custom_code; requiere ModelOpt NVFP4 triplet) |

## Arquitectura y entrenamiento

El drafter DSpark es un modelo auxiliar de decodificacion especulativa desarrollado conjuntamente por Inferact y el equipo Red Hat AI Speculators, construido con la libreria Speculators del proyecto vLLM. Consta de 5 capas decoder densas que reciben como entrada los hidden states de 5 capas del modelo objetivo Kimi-K3.1-Pro, y anaden dos cabezas especializadas: una Markov head de rango 512 y una confidence head. El embedding y la LM head se comparten con el modelo objetivo, lo que reduce el coste de memoria. Cada capa emplea grouped-query attention con 96 cabezas de query y 16 de KV (dimension 64) y una ventana deslizante de 2048 tokens, de modo que el coste de atencion del borrador no crece con el contexto del objetivo.

La cuantizacion aplicada en esta ficha afecta a las 36 matrices lineales (la proyeccion `fc` de 7168x35840 y las 35 proyecciones q/k/v/o/gate/up/down de las 5 capas), optimizadas conjuntamente en codigo, micro-escala y macro-escala mediante CHALICE, con W_SNR entre 21.78 y 22.49 dB y rel_l2 entre 0.0751 y 0.0815 bajo un umbral qda de 0.095. Se preservan en BF16 exacto 26 tensores: markov_w1, markov_w2, confidence_head.proj.{weight,bias}, hidden_norm, norm y las normalizaciones de capa, q_norm y k_norm. No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de borradores especulativos: propone 7 tokens por forward pass que el modelo objetivo verifica con rejection sampling exacto de Leviathan, garantizando una salida identica a la del objetivo (lossless) para T >= 0.
- Verificacion lossless con muestreo: soporta decodificacion especulativa tanto greedy como muestreada sin alterar la distribucion del modelo objetivo.
- Markov head de rango 512 para modelar dependencias entre tokens del bloque borrador.
- Confidence head para estimar la fiabilidad de cada token propuesto.
- Sliding-window attention de 2048 tokens por capa, que mantiene el coste del borrador acotado en contextos largos.
- Integracion con tensor parallelism TP en {1, 2, 4, 8} gracias al alineamiento a 128 en N y K de las 36 matrices cuantizadas.
- Compatibilidad con prefix caching, suffix drafter, history drafts y json-schema-enforce en el runtime veloGB10.
- No es un modelo conversacional: no genera texto de forma autonoma, no soporta tool calling por si mismo ni capacidades de vision o audio.

## Casos de uso

- Aceleracion de inferencia de Kimi-K3.1-Pro en clústeres Blackwell: desplegar el drafter junto al pack VeloQ1-1.86bpw y pasar `--draft-dir` a `gb10_inference` para reducir la latencia por token en decodificacion autoregresiva manteniendo la salida identica al modelo objetivo.
- Servicio de chat de contexto largo: con `--max-seq-len 262144` y ventana deslizante de 2048 en el borrador, el coste de propuesta se mantiene constante aunque el contexto crezca, lo que resulta adecuado para asistentes con documentos extensos.
- Generacion de codigo en produccion con verificacion estricta: la combinacion de `--json-schema-enforce` y verificacion lossless permite emitir JSON estructurado sin riesgo de que el borrador introduzca desviaciones en el esquema.
- Pipelines con suffix drafter y prefix caching: reutilizar prefijos largos (por ejemplo, system prompts o repositorios de codigo) y aprovechar `--suffix-drafter on` y `--history-drafts on` para maximizar la tasa de aceptacion de tokens.
- Investigacion en decodificacion especulativa: el formato triplet estandar de ModelOpt y el codigo de dequantizacion de referencia permiten reproducir experimentos de cuantizacion NVFP4 sobre drafters sin depender del runtime propietario.
- Despliegue multi-nodo con TP=8: el alineamiento a 128 en ambas dimensiones de las 36 matrices facilita repartir el drafter entre 8 GPUs GB10 en configuracion head/worker.
- Evaluacion comparativa de esquemas de cuantizacion: al conservar 26 tensores en BF16 exacto, sirve como referencia para medir el impacto de NVFP4 en la tasa de aceptacion del borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de calidad de cuantizacion (W_SNR 21.78-22.49 dB, rel_l2 0.0751-0.0815), el factor de compresion 3.04x (de 4.62 GiB a 1.52 GiB) y el tiempo de carga del drafter completo en menos de 3 segundos en veloGB10.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.52 GiB para los pesos cuantizados del drafter, mas overhead de activaciones, KV cache y grafo CUDA estatico (block=7, swa=2048, markov_r=512).
- GPU soportadas de forma nativa: Blackwell sm_121a y sm_120; el entorno de referencia es veloGB10 (GB10), con despliegue multi-nodo en TP=8.
- No se documenta compatibilidad con GPUs consumer tipo RTX 4090 (Ada, sm_89) ni con generaciones anteriores; el formato NVFP4 y las instrucciones PTX empleadas estan orientadas a Blackwell.
- Opciones de despliegue: exclusivamente `gb10_inference` (veloGB10), en estado pre-release. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este checkpoint cuantizado.
- Latencia y throughput: no disponibles; solo se indica que la carga completa del drafter se realiza en menos de 3 segundos.
- Almacenamiento: 1.6 GB de repositorio, descargable via `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4 (este) | 1.47B (2.5B declarados en BF16) | 1.048.576 (ventana 2048 por capa) | NVFP4 CHALICE, 1.52 GiB | kimi-k3.1-pro | Hugging Face, runtime pre-release |
| Inferact/Kimi-K3.1-Pro-DSpark | 2.5B BF16 | 1.048.576 (ventana 2048 por capa) | BF16, 4.62 GiB | kimi-k3.1-pro | Hugging Face |
| Kimi-K3.1-Pro-DSpark-preview | no disponible | no disponible | BF16 | kimi-k3.1-pro | Hugging Face (sustituido por DSpark) |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Kimi-K3.1-Pro y un runtime compatible (veloGB10) para funcionar; no puede usarse como chatbot ni como generador de texto independiente.
- Estado pre-release: el soporte de VeloQ1 y DSpark-CHALICE-NVFP4 en gb10_inference no esta publicado oficialmente; los binarios y flags CLI definitivos pueden cambiar.
- Dependencia de hardware Blackwell: el formato NVFP4 y las rutas PTX estan pensados para sm_121a / sm_120; no hay garantia de funcionamiento en GPUs anteriores.
- Licencia "other" con nombre kimi-k3.1-pro: es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial, ya que las condiciones no son las de una licencia open source estandar.
- Riesgo de alucinacion: aunque la verificacion especulativa es lossless respecto al objetivo, el texto final hereda los sesgos y errores del modelo Kimi-K3.1-Pro subyacente.
- Idiomas soportados no documentados: la cobertura linguistica depende enteramente del modelo objetivo.
- Sin datos de benchmarks de calidad del drafter (tasa de aceptacion, speedup medido) en la informacion disponible, por lo que el beneficio real de latencia no puede cuantificarse a priori.
- El codigo de dequantizacion de referencia es solo para inspeccion en CPU; no constituye una ruta de inferencia optimizada.
- Trazabilidad limitada: el autor es un usuario individual (doth4580) y el modelo acumula 43 descargas y 0 likes, sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Kimi-K3.1-Pro-DSpark-CHALICE-NVFP4
- Modelo base (drafter original): https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Modelo objetivo: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Pack principal para despliegue conjunto: https://huggingface.co/doth4580/Kimi-K3.1-Pro-VeloQ1-1.86bpw
- Checkpoint previo sustituido: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark-preview
- Libreria Speculators (vLLM): https://github.com/vllm-project/speculators
