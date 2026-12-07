# lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en dos shards del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen. La particularidad de esta publicacion es que no se trata de una cuantizacion generica, sino de una version "parcheada quirurgicamente" por el usuario lethalbeats sobre la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab, con el objetivo de que funcione de forma nativa en el motor de inferencia Strata (Niko1221/Strata) sin perder compatibilidad con llama.cpp y LM Studio.

El problema que resuelve es concreto: la cuantizacion original de ISTA-DASLab asigna tipos de cuantizacion mixtos por capa (IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S) que los kernels CUDA de expertos de Strata (strata-q4-lite v0.2.26) no soportan. En lugar de recuantizar todo el modelo (lo que destruiria la calibracion GSQ-RCO), el autor promociona solo 8 tensores de expertos MoE incompatibles a Q8_0, manteniendo los 903 tensores restantes del shard 1 bit a bit identicos al original.

El resultado es un paquete de aproximadamente 26,76 GiB repartido en dos ficheros GGUF, con metadatos de split consistentes (split.count = 2, split.tensors.count = 912) y un incremento de tamano de solo +1,56 GiB (+6,2% total) respecto al original. Es relevante para quienes quieran ejecutar Qwen4-35B-A3B en hardware de consumo (12 GB de VRAM) con el motor Strata y decodificacion especulativa MTP opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con capa MTP (multi-token prediction) en blk.40 |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | 35B-A3B indica ~3 B activos por token (segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens en Strata (flag --max-context); 32.768 en el ejemplo de llama.cpp |
| Tipos de cuantizacion | IQ3_XXS mixta original + 8 tensores de expertos promocionados a Q8_0; shard 2 en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards, split.count = 2) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen (serie Qwen4, variante experimental "qwen4exp" segun los tags) con 40 capas de tronco mas una capa MTP adicional (blk.40) destinada a decodificacion especulativa. La nomenclatura 35B-A3B indica aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token, aunque el recuento real de parametros en safetensors es de 56,4 B (posiblemente incluyendo embeddings por capa y la capa MTP). La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion no esta en el modelo sino en el proceso de cuantizacion: se parte de la cuantizacion GSQ-RCO (calibrada por ISTA-DASLab, con 100,2% de recuperacion de calidad) y se aplica un parche quirurgico sobre 8 tensores de expertos MoE cuyos tipos mixtos carecen de kernels CUDA en Strata. Esos 8 tensores se dequantizan y repackan a Q8_0 con un error relativo RMSE de 0,0032 a 0,0054 frente a los pesos originales. El resto de tensores (incluidos los 115 de 123 tensores de expertos MoE, todas las capas de atencion, normalizacion y expertos compartidos) se copian bit a bit. El shard 2 incluye el tensor per_layer_token_embd.weight en IQ4_NL, tomado de unsloth/Qwen4-35B-A3B-GGUF.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y procesamiento de lenguaje natural heredados del modelo base Qwen4-35B-A3B.
- Soporte de contexto largo: hasta 131.072 tokens en Strata con KV cache k8v4 y crecimiento progresivo (--kv-grow).
- Decodificacion especulativa MTP opcional en Strata (flags --mtp mtp-rt --spec 3 --spec-min-p 0.5) usando la capa blk.40 y un perfil de expertos expert-profile-40x256.bin.
- Compatibilidad con llama.cpp y LM Studio para inferencia estandar (sin las optimizaciones especificas de Strata).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 12 GB: el autor disena explicitamente el parche para mantener altas tasas de acierto de cache de expertos en GPUs de 12 GB, de modo que un usuario con una RTX 3060/4070 puede servir un MoE de 56 B con cuantizacion agresiva y offload de expertos.
- Servidor de chat con contexto largo: con --max-context 131072 en Strata se pueden gestionar conversaciones multi-turno o documentos extensos (por ejemplo, analisis de contratos o bases de codigo) sin truncar.
- Investigacion en cuantizacion: sirve como caso de estudio reproducible de parcheo quirurgico de tensores incompatibles con kernels CUDA, con auditoria de RMSE y checksums SHA-256 por fichero.
- Inferencia local con llama.cpp / LM Studio: al mantener compatibilidad total, se puede usar como modelo de proposito general en entornos de escritorio sin necesidad de instalar Strata.
- Decodificacion especulativa en produccion: con los artefactos MTP y el perfil de expertos, se puede activar especulacion de 3 tokens para reducir latencia en tareas de generacion larga.
- Benchmarking de motores de inferencia: permite comparar Strata frente a llama.cpp sobre los mismos pesos, aislando el efecto del motor en throughput y latencia.
- Prototipado de asistentes conversacionales: el tag conversational y la licencia Apache 2.0 facilitan integrarlo en demos y productos internos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de calidad reportada es la recuperacion de la cuantizacion (100,2% en el original GSQ-RCO IQ3_XXS) y el error de reconstruccion de los 8 tensores parcheados (rel_rmse entre 0,003269 y 0,005413; max abs error entre 0,002030 y 0,005698). No hay datos de MMLU, HumanEval, GSM8K ni latencia/throughput medidos.

## Requisitos de hardware

- VRAM estimada: el paquete completo son ~26,76 GiB en disco; en inferencia, con offload de expertos y cache automatica, el autor apunta a GPUs de 12 GB como objetivo de diseno (expert-cache auto).
- GPU recomendadas: no hay lista oficial; por tamano, cabria completo en A100 40/80 GB, H100, RTX 4090 (24 GB) y RTX 3090 (24 GB). En 12 GB (RTX 3060, 4070) requiere offload de expertos a RAM/CPU.
- Cabe en consumer GPU: si, con cuantizacion IQ3_XXS mixta y gestion de cache de expertos; en 12 GB con offload parcial.
- Opciones de despliegue: Strata (nativo, con MTP y especulacion), llama.cpp (llama-server, llama-cli), LM Studio.
- Latencia y throughput: no disponibles; dependen del motor, del hardware y de si se activa especulacion MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF | 56,4 B (MoE) | hasta 131.072 en Strata | IQ3_XXS mixta + Q8_0 en 8 tensores | Apache 2.0 | GGUF 2 shards, ~26,76 GiB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4 B (MoE) | no disponible | IQ3_XXS mixta original | Apache 2.0 | GGUF, base de este repo |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4 B (MoE) | no disponible | varias (fuente del shard 2 en IQ4_NL) | Apache 2.0 | GGUF |

La diferencia clave frente a ISTA-DASLab es la compatibilidad con Strata (8 tensores promocionados a Q8_0) y el empaquetado all-in-one con el shard 2 ya incluido. Frente a unsloth, este repo reutiliza su tensor de embeddings por capa pero mantiene la calibracion GSQ-RCO en el resto del modelo.

## Limitaciones y advertencias

- El parche solo cubre los kernels CUDA de Strata v0.2.26; futuras versiones de Strata podrian cambiar los tipos aceptados y dejar el parche obsoleto o redundante.
- Los 8 tensores promocionados a Q8_0 introducen un error de reconstruccion medible (rel_rmse hasta 0,0054); no es bit a bit fiel en esos puntos concretos.
- El shard 2 (per_layer_token_embd.weight en IQ4_NL) proviene de unsloth, no de ISTA-DASLab, por lo que la mezcla de fuentes debe tenerse en cuenta en auditorias de reproducibilidad.
- Sin datos de benchmarks publicados: no se puede verificar el rendimiento real en tareas downstream (razonamiento, codigo, matematicas) ni comparar con el modelo sin cuantizar.
- Idiomas soportados no declarados: riesgo de comportamiento degradado en idiomas distintos del ingles o del chino, que suelen dominar los datasets de Qwen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva (IQ3_XXS con tipos mixtos IQ1_M e IQ2_*) puede amplificarlo en tareas de recuperacion precisa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y las condiciones de Qwen deben verificarse por separado.
- Requiere descargar ambos shards y mantenerlos en la misma carpeta; el uso de un solo fichero provocara errores de carga.
- La decodificacion especulativa MTP requiere artefactos adicionales (mtp-rt, expert-profile-40x256.bin) que no se incluyen en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lethalbeats/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Strata-GGUF
- Modelo base de cuantizacion (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Fuente del shard 2 (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo original Qwen: https://huggingface.co/Qwen
