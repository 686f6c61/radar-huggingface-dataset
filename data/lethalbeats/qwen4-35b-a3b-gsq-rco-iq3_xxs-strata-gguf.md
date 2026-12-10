# lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF es una cuantizacion GGUF de tipo mixto publicada por el usuario lethalbeats sobre el modelo base ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, que a su vez deriva del Qwen4-35B-A3B de Alibaba. Se trata de una distribucion "todo en uno" en dos shards pensada para ejecutarse de forma nativa en el motor Strata (Niko1221/Strata) y, a la vez, mantener compatibilidad total con llama.cpp y LM Studio.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parametros totales y aproximadamente 3B activos por token (denominacion A3B), orientado a generacion de texto conversacional. La innovacion de esta ficha concreta no es el modelo en si, sino el parche quirurgico de 8 tensores que permite que los kernels CUDA de expertos MoE de Strata acepten la cuantizacion mixta original sin recalibrar todo el modelo.

Es relevante porque demuestra una practica de empaquetado reproducible: preserva bit a bit 903 de 911 tensores del shard 1, anade capa MTP (blk.40) con pesos del 7 de diciembre de 2026 y ofrece checksums SHA-256, lo que facilita la evaluacion y el despliegue en GPUs de consumo con 12 GB o mas de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4, con capa MTP (blk.40) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS mixto (GSQ-RCO) con 8 tensores promovidos a Q8_0; shard 2 en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, split.count = 2, split.tensors.count = 912) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 56.376 millones de parametros totales y unos 3B activos, lo que implica enrutamiento disperso hacia expertos por capa. La cuantizacion GSQ-RCO de ISTA-DASLab asigna tipos de precision mixta por capa (IQ1_M en gate/up, IQ2_XXS, IQ2_XS e IQ2_S en down) para lograr un 100,2 % de recuperacion de calidad con huella minima. Incluye una capa MTP (multi-token prediction) en blk.40 con pesos actualizados el 7 de diciembre de 2026, verificados 30 de 30 tensores.

Esta distribucion concreta no reentrena ni recalibra el modelo: copia bit a bit 903 de 911 tensores del shard 1 (incluidos 115 de 123 tensores de expertos MoE, todas las capas de atencion, normalizacion y expertos compartidos) y solo dequantiza y reempaqueta 8 tensores de expertos a Q8_0 para que los kernels CUDA de strata-q4-lite los acepten. El error relativo RMSE del parche oscila entre 0,0032 y 0,0054, y el incremento de tamano del shard 1 es de 14,47 GiB a 16,03 GiB (+1,56 GiB, +10,8 %). El shard 2 (per_layer_token_embd.weight en IQ4_NL, 10,73 GiB) procede de unsloth/Qwen4-35B-A3B-GGUF y se empareja automaticamente mediante metadatos split.*. No se dispone de informacion sobre el volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en formato GGUF.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Soporte de la capa MTP (blk.40) para decodificacion multi-token, con extraccion a formato mtp-rt mediante extract_mtp_rt.py.
- Compatibilidad con control vectors: el script install_cvec.py descarga y verifica qwen4-35b-a3b-cvec-nht.gguf de alesha-pro.
- Ejecucion nativa en Strata (v0.2.29 / engine 0.1.77+) y en versiones anteriores (<= 0.1.74) mediante el parche Q8_0.
- Compatibilidad con llama.cpp y LM Studio como descarga unica de dos shards.
- Soporte de endpoints compatibles (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo de 12 GB o mas: el parche mantiene altas tasas de acierto de cache de expertos en VRAM, permitiendo servir un MoE de 56B totales con aproximadamente 3B activos en hardware asequible.
- Evaluacion de cuantizaciones mixtas: util para investigadores que quieran comparar GSQ-RCO IQ3_XXS frente a otras cuantizaciones del mismo modelo base sin recalibrar, ya que solo 8 tensores difieren del original.
- Integracion en pipelines llama.cpp existentes: al ser compatible con llama.cpp y LM Studio, se puede incorporar como backend de generacion en herramientas ya desplegadas sin cambiar de motor.
- Decodificacion especulativa con MTP: la capa blk.40 extraida a mtp-rt permite acelerar la generacion en Strata mediante prediccion multi-token.
- Experimentacion con control vectors: el script install_cvec.py facilita aplicar vectores de control sobre el modelo para modificar estilo o comportamiento en estudios de alineacion.
- Reproducibilidad y auditoria de artefactos: los checksums SHA-256 por shard y la tabla de auditoria del parche permiten verificar la integridad de la descarga en entornos de produccion regulados.
- Servicio conversacional de bajo coste: con licencia Apache 2.0 y formato GGUF, se puede ofrecer atencion al cliente o asistentes internos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad del parche (rel_rmse 0,0032-0,0054 y max abs error 0,0020-0,0057 por tensor) y el tamano de cada shard, no resultados de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el shard 1 ocupa 16,03 GiB y el shard 2 10,73 GiB; la descarga total ronda los 26,76 GiB. Para inferencia completa se necesita espacio para ambos shards mas cache de expertos.
- El autor menciona explicitamente GPUs de 12 GB como objetivo del parche (altas tasas de acierto de cache de expertos en VRAM), lo que sugiere que con offloading de expertos puede ejecutarse en tarjetas de 12 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajan A100, H100 y RTX 4090 para ejecucion completa en VRAM; RTX 3060/4070 de 12 GB requeririan offloading parcial.
- Opciones de despliegue: Strata (v0.2.29 / engine 0.1.77+ nativo; <= 0.1.74 con el parche Q8_0), llama.cpp y LM Studio.
- Herramientas auxiliares incluidas: strata_example_config.json, extract_mtp_rt.py e install_cvec.py.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF | 56,4B totales / ~3B activos | no disponible | IQ3_XXS mixto + 8 tensores Q8_0 | Apache 2.0 | Parche para Strata, compatible con llama.cpp |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales / ~3B activos | no disponible | IQ3_XXS mixto (GSQ-RCO) | Apache 2.0 | Modelo base de esta distribucion, sin parche |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / ~3B activos | no disponible | Varias cuantizaciones GGUF | Apache 2.0 | Origen del shard 2 (IQ4_NL) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los 8 tensores promovidos a Q8_0 introducen un error relativo RMSE de hasta 0,0054 respecto a los pesos cuantizados originales; no es una copia exacta del GSQ-RCO de ISTA-DASLab.
- El parche Q8_0 solo es estrictamente necesario en Strata <= 0.1.74; en versiones 0.1.77+ el modelo funciona igualmente, pero la distribucion no es identica al original.
- La capa MTP blk.40 requiere extraccion manual con extract_mtp_rt.py para usarse en el runtime mtp-rt de Strata.
- El shard 2 procede de otro repositorio (unsloth) y se empareja por metadatos split.*; una descarga incompleta o corrupta rompe la carga en ambos motores.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue sin evaluacion.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los pesos de unsloth por separado.
- Modelo publicado el 7 de diciembre de 2026 con actualizacion al dia siguiente; es un artefacto muy reciente y con poca validacion independiente (8 likes, 5974 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Origen del shard 2: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Release Strata v0.2.29: https://github.com/Niko1221/Strata/releases/tag/v0.2.29
- Control vector (alesha-pro): qwen4-35b-a3b-cvec-nht.gguf (referenciado en la model card)
- Mencion en agregador de noticias: http://hype.replicate.dev/?filter=past_three_days&sources=GitHub%2CHuggingFace%2CReddit%2CReplicate
