# ALDRISE/DeepSeek-V4.1-Flash-1214-ALDRISE-SM121

## Resumen

ALDRISE/DeepSeek-V4.1-Flash-1214-ALDRISE-SM121 es un conjunto de overlays de decodificacion especulativa (MTP, multi-token prediction) para el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario ALDRISE. No es un modelo completo, sino ficheros safetensors de aproximadamente 7,39 GiB cada uno que actuan como drafters especulativos intercambiables en caliente sobre el checkpoint original, que permanece intacto en disco.

Estos overlays estan disenados especificamente para el motor propietario ALDRISE Engine DSV41 en sus ramas V2.1 Quant (v2.1.0) y V2 Strict-Native / Legacy (v2.0.1 / v2.0.0), ejecutandose sobre un cluster de 4x NVIDIA DGX Spark con GPU GB10 (arquitectura Blackwell, sm_121a). La propuesta relevante es la verificacion sin perdida (lossless draft-only verification): los overlays solo generan propuestas de borrador que el modelo base verifica, sin modificar los pesos del checkpoint ni invalidar la cache empaquetada FastBoot.

Al tratarse de un artefacto de infraestructura de inferencia y no de un modelo de proposito general, la informacion publicada se limita a los ficheros, checksums, comandos de despliegue y requisitos de entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay de drafter especulativo MTP (multi-token prediction) para DeepSeek-V4.1-Flash-1214; no disponible la arquitectura interna del modelo base |
| Parametros totales | no disponible (los overlays pesan 7,39 GiB cada uno en FP8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (variantes u12, u11 y u9 segun la rama del motor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Ficheros incluidos en el repositorio (tamano del repo: 23,8 GB):

| Rama del motor | Release | Fichero | Tamano | SHA-256 |
|---|---|---|---:|---|
| ALDRISE Engine DSV41 V2.1 Quant | v2.1.0 | fp8_u12_spark_super.safetensors | 7.933.131.648 B (7,39 GiB) | e1c02ccf88f3486431f4da1b8c38b787b99789435601b17f225041951bb85a68 |
| ALDRISE Engine DSV41 V2 (Strict-Native) | v2.0.1 | fp8_u11_spark_super.safetensors | 7.933.131.648 B (7,39 GiB) | 59c4db4dbc3ea2b8bbf80710b3646a1e9f1d1f21ad84a05a29df285cb84d8fc8 |
| ALDRISE Engine DSV41 V2 (Legacy) | v2.0.0 | fp8_u9_spark_think.safetensors | 7.933.131.648 B (7,39 GiB) | 3cb9eacc7885291ad9da028e42a1f1b5fd80dbfc80abb3a3a767c0a926214b37 |

## Arquitectura y entrenamiento

Los overlays implementan un mecanismo de decodificacion especulativa basado en MTP (multi-token prediction): el drafter propone varios tokens candidatos por paso y el modelo base DeepSeek-V4.1-Flash-1214 los verifica, de modo que la salida final coincide con la del modelo sin overlay (verificacion "draft-only", sin perdida). Los pesos del overlay se cargan en caliente al arrancar (`DSV41_MTP_OVERLAY_HOT`) sin reconstruir la cache `.pack` de FastBoot, lo que permite alternar entre variantes u12, u11 y u9 segun la rama del motor (V2.1 Quant, V2 Strict-Native o V2 Legacy).

No se publica informacion sobre el entrenamiento de estos overlays (datos, numero de tokens, composicion del dataset, tecnicas de optimizacion como RLHF o DPO) ni sobre la arquitectura interna del modelo base mas alla de su nombre. Las variantes se distinguen por su nivel de cuantizacion FP8 (u12, u11, u9) y por estar orientadas a configuraciones concretas de flags del motor (`golden_w73_v21_flags.json`, `golden_w72_flags.json`) y a un fichero auxiliar `assets/cfmlp_u12_w73.bin`, cuyo contenido no se detalla.

## Capacidades

- Aceleracion por decodificacion especulativa: el overlay actua como draft speculative drafter para el modelo base, no como generador autonomo.
- Intercambio en caliente (hot-swap) entre variantes FP8 segun la rama del motor.
- Verificacion sin perdida: la salida final se valida contra el modelo base, por lo que hereda exactamente las capacidades de DeepSeek-V4.1-Flash-1214 (generacion de texto, razonamiento, codigo, etc., segun lo publicado para el modelo base; no disponible en esta ficha el detalle).
- Compatibilidad con FastBoot: carga sin invalidar la cache empaquetada `.pack`.
- Orientado a despliegue en cluster: scripts `aldrise_cluster.sh` para arranque multi-nodo (4 nodos con IPs `10.77.x.x`).
- Capacidades de tool calling, agentes, vision o audio: no disponibles como informacion propia de estos overlays; dependen del modelo base.

## Casos de uso

- Aceleracion de inferencia de DeepSeek-V4.1-Flash-1214 en produccion: desplegar el overlay u12 con la rama V2.1 Quant para reducir la latencia de generacion mediante MTP, manteniendo salidas identicas al modelo base.
- Pruebas comparativas de motores de inferencia: alternar entre las variantes u12/u11/u9 y medir throughput y aceptacion de borradores con las distintas configuraciones `golden_w73_v21_flags.json` y `golden_w72_flags.json`.
- Clusters DGX Spark / GB10 (sm_121a): uso previsto en entornos Blackwell de NVIDIA; el overlay esta optimizado para esta plataforma y no se documentan otros destinos.
- Despliegue multi-nodo en laboratorio o servidor interno: el script `aldrise_cluster.sh` admite arranque con 4 nodos especificando IPs, puerto (21888) y directorio de modelo.
- Integracion con la rama estricta (Strict-Native v2.0.1): entornos donde se exige el comportamiento nativo del modelo sin modificacion de checkpoint, usando `fp8_u11_spark_super.safetensors`.
- Reproducibilidad de artefactos: los checksums SHA-256 publicados permiten verificar integridad de los ficheros descargados con `hf download` antes de desplegarlos en el cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA DGX Spark con GB10 (sm_121a, Blackwell); diseno orientado a cluster de 4 nodos.
- VRAM: no disponible de forma oficial; el overlay FP8 pesa 7,39 GiB por fichero, adicional al checkpoint base DeepSeek-V4.1-Flash-1214 cargado por el motor.
- GPU consumer (RTX 4090, etc.): no documentado; el soporte indicado es especificamente para GB10/sm_121a.
- Despliegue: motor propietario ALDRISE Engine DSV41 (ramas V2.1 Quant, V2 Strict-Native y V2 Legacy) con `aldrise_cluster.sh`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no se publican tasas de aceptacion de los borradores ni ganancias medidas).

## Comparativa con modelos similares

| Modelo / overlay | Base | Tamano | Formato | Licencia | Hardware objetivo |
|---|---|---:|---|---|---|
| ALDRISE DSV41 SM121 (u12) | DeepSeek-V4.1-Flash-1214 | 7,39 GiB | safetensors FP8 | apache-2.0 | 4x DGX Spark GB10 (sm_121a) |
| ALDRISE DSV41 SM121 (u11 / u9) | DeepSeek-V4.1-Flash-1214 | 7,39 GiB | safetensors FP8 | apache-2.0 | 4x DGX Spark GB10 (sm_121a) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | — | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros overlay de drafters especulativos comparables ni de sus resultados; la comparativa cuantitativa queda "no disponible".

## Limitaciones y advertencias

- Uso restringido: los overlays solo funcionan con el motor ALDRISE Engine DSV41 y el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214; no son modelos independientes.
- Requieren el binario auxiliar `assets/cfmlp_u12_w73.bin` (para u12) y los presets `configs/golden_w73_v21_flags.json` / `configs/golden_w72_flags.json` del repositorio del motor; sin ellos no se documenta funcionamiento.
- Plataforma muy especifica (NVIDIA GB10, sm_121a): no hay garantia de compatibilidad con otras GPU (Ampere, Ada, Hopper).
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha: validacion externa nula, riesgo alto para uso en produccion.
- No se publican benchmarks, tasas de aceptacion, latencia ni requisitos exactos de memoria.
- Licencia Apache-2.0 declarada en el tag y en el README; no obstante, el motor ALDRISE Engine DSV41 y los scripts de despliegue son un proyecto independiente y su licencia no se detalla aqui.
- Riesgo de alucinacion, sesgos e idiomas: no se documentan para estos overlays; dependen del modelo base.
- Posibles etiquetas "think" mencionadas en el nombre del fichero Legacy (`fp8_u9_spark_think.safetensors`): se refieren a la variante, no se detalla comportamiento de modo pensamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ALDRISE/DeepSeek-V4.1-Flash-1214-ALDRISE-SM121
- Motor cuantizado (v2.1.0): https://github.com/Aldrise/aldrise-dsv41-spark-quant
- Motor Strict-Native (v2.0.1): https://github.com/Aldrise/aldrise-dsv41-spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
