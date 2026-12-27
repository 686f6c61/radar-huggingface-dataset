# gopi87/T-NemoChonk-Flash-422B-MTP

## Resumen

T-NemoChonk-Flash-422B-MTP es una cabeza (head) de predicción multi-token (Multi-Token Prediction, MTP) independiente, publicada por el usuario gopi87, que se extrae y convierte a partir del repositorio `mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp` para su uso con el motor nativo `strata-nemochonk` en el modo `--mtp-dir`. No es un modelo generativo completo: es únicamente el cabezal borrador (draft head) que se combina con un checkpoint objetivo compatible de NemoChonk-Flash-422B-A24B-Preview (por ejemplo, el GGUF de TernaryNet) para acelerar la inferencia mediante decodificación especulativa.

La relevancia actual radica en que permite aplicar decodificación especulativa sobre un modelo base de gran escala (tag `mistral_large5`, arquitectura MoE con 512 expertos enrutados top-10) liberando el cabezal como artefacto reutilizable, tanto en safetensors como en GGUF cuantizado (BF16, Q8_0 y Q4_K), sin necesidad de convertir ni redistribuir el modelo objetivo entero.

El repositorio ocupa 48,4 GB en total y el cabezal MTP contiene un único bloque (1 capa DSA + MoE) con proyección lineal `[2H, H]` y 512 expertos enrutados, cuyos tensores de expertos conservan los bytes MXFP4 originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capa DSA + MoE (cabeza MTP independiente, 1 capa) |
| Parámetros totales | No disponible (el recuento es «sin verificar» según el autor; no se debe inferir del tamaño de los pesos) |
| Parámetros activos | No disponible (MoE con 512 expertos enrutados, top-10; sin cifra oficial) |
| Longitud de contexto | No disponible (en el ejemplo de uso del motor se emplea `--ctx 8192`) |
| Tipos de cuantización | Safetensors original (afines a 8 bits con `switch_mlp`MXFP4 nativo); GGUF BF16, Q8_0 y Q4_K |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | safetensors, GGUF (BF16, Q8_0, Q4_K) |

## Arquitectura y entrenamiento

La cabeza MTP replica la geometría original del draft head de Mistral: 1 capa compuesta por un bloque DSA (atención con 8 cabezas × 128) más un bloque MoE con 512 expertos enrutados top-10, dimensión oculta `H=5632`, dimensión intermedia `I=7168` y una proyección lineal adicional `[2H, H]` de 11264 × 5632 en BF16. Los tensores de norma (`mtp_norm_e`, `mtp_norm_h` y `mtp_norm`) tienen tamaño `[5632]`.

La conversión procede del repositorio MLX de origen, descargando únicamente los 40 tensores MTP. Las proyecciones densas (afines de 8 bits con grupo 64) se descomprimen a BF16, mientras que los expertos enrutados de `switch_mlp` conservan sus bytes MXFP4 nativos, reorganizados en 512 tensores `U8` por experto (`w1.weight` de `[7168, 768]` con escala `[7168, 48]`, y `w2.weight` de `[1536, 3584]` con escala `[1536, 224]`). No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Predicción multi-token (MTP) usada como cabezal borrador para decodificación especulativa junto a un modelo objetivo NemoChonk-Flash-422B-A24B-Preview.
- Compatible con el motor `strata-nemochonk` mediante los parámetros `--mtp 1`, `--mtp-dir` y `--mtp-depth 1`.
- Distribución en dos formatos: directorio de safetensors con 2072 tensores y ficheros GGUF únicos (BF16, Q8_0 y Q4_K).
- Participación en promoción Aged-LFU de expertos con `--promote 4` y préstamo/recuperación del arenado T3 de VRAM (requiere `--borrow 1`).
- No es un modelo que responda peticiones por sí mismo: no genera texto, código, razonamiento ni tiene capacidades multilingües, de visión o de tool calling documentadas.

## Casos de uso

- Despliegue de inferencia especulativa de baja latencia: combinando este cabezal con un GGUF objetivo de TernaryNet y el motor `strata-nemochonk`, se reduce el coste por token en generación autoregresiva de una sola secuencia.
- Servicio de chat o asistentes de dominio general: al acelerar el modelo base NemoChonk-Flash-422B-A24B-Preview, se obtiene menor tiempo hasta el primer token y mayor throughput en escenarios conversacionales.
- Evaluación comparativa de motores: el par cabezal + objetivo permite medir la ganancia real de la decodificación especulativa frente a la generación estándar sin modificar el checkpoint principal.
- Instalaciones con GPU heterogéneas: el cabezal se ejecuta en la última GPU y permite aprovechar una tarjeta de mayor VRAM colocada al final del rig.
- Pipelines de prefill con contexto largo: el ejemplo del autor contempla `--ctx 8192` y partición de chunk de 4096, útil para reducir el tiempo de arranque en tareas de resumen o clasificación de documentos extensos.
- Investigación sobre cuantización de cabezales MTP: las variantes Q8_0 y Q4_K permiten analizar el impacto de la cuantización del borrador en la tasa de aceptación de la decodificación especulativa.
- Formación de stacks propios en la familia Mistral: al mantener la licencia y la arquitectura originales, el cabezal se puede integrar en despliegues de modelos Mistral Large 5 sin necesidad de redistribuir el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye cifras de MMLU, HumanEval, GSM8K ni métricas de tasa de aceptación o aceleración.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Como referencia, el cabezal ocupa 6,49 GB en Q4_K, 12,26 GB en Q8_0 y aproximadamente 6,52 GB en safetensors de origen, mientras que el GGUF BF16 alcanza 23,08 GB. El modelo objetivo añade requisitos propios muy superiores.
- GPU recomendadas: no disponibles. El autor indica que el cabezal MTP se ejecuta en la última GPU del sistema, y que en configuraciones heterogéneas debe colocarse la GPU de mayor VRAM al final.
- Encaje en GPU de consumo: no confirmado. Las variantes Q4_K y safetensors (~6,5 GB) podrían caber en tarjetas consumer de 8 GB o superiores para el cabezal aislado, pero el despliegue completo requiere además el modelo objetivo.
- Opciones de despliegue: motor `strata-nemochonk` con `--mtp 1 --mtp-dir <ruta> --mtp-depth 1`. Compatible con safetensors y GGUF (BF16, Q8_0, Q4_K). No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor indica que `--mtp-depth 1` ofrece el mejor equilibrio medido en flujo de una sola secuencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Formato |
|---|---|---|---|---|
| T-NemoChonk-Flash-422B-MTP | Cabezal MTP (1 capa DSA+MoE) | No disponible | Mistral 5 Ecosystem Open-Weight | safetensors, GGUF BF16/Q8_0/Q4_K |
| mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp | Cabezal MTP de origen en MLX | No disponible | No disponible en la información | MLX (oQ4e) |
| T-NemoChonk-Flash-422B-A24B-Preview-GGUF (TernaryNet) | Modelo objetivo completo cuantizado | No disponible | No disponible en la información | GGUF |

No se dispone de datos de rendimiento para comparar entre alternativas.

## Limitaciones y advertencias

- No es un modelo completo: sin un checkpoint objetivo compatible se vuelve inutilizable.
- Los sesgos conocidos, la tasa de alucinación y el comportamiento multilingüe no están documentados.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones específicas para uso comercial; conviene revisar `LICENSE.md` antes de producción.
- Los parámetros totales y activos no están verificados por el autor y no deben inferirse del tamaño de los archivos.
- El recuento de descargas (139) y los likes (0) son muy bajos; el proyecto es de creación reciente (24 de diciembre de 2026).
- El soporte de cuantización y despliegue está atado al motor `strata-nemochonk`; no hay confirmación de compatibilidad con otros motores.
- Con directorios que contengan a la vez safetensors y GGUF, el autor recomienda pasar explícitamente la ruta del `.gguf` o un directorio solo con safetensors.
- El GGUF BF16 ocupa 23,08 GB, por lo que su carga completa puede exceder la VRAM disponible en muchas GPU.
- No se han publicado datos de entrenamiento, idiomas ni benchmarks asociados.

## Enlaces

- Hugging Face: https://huggingface.co/gopi87/T-NemoChonk-Flash-422B-MTP
- Modelo MTP de origen: https://huggingface.co/mlx-community/NemoChonk-Flash-422B-A24B-Preview-oQ4e-mtp
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo objetivo GGUF (TernaryNet): https://huggingface.co/TernaryNet/T-NemoChonk-Flash-422B-A24B-Preview-GGUF
- Script de conversión a safetensors: https://github.com/gopinath87607/fast-multi-gpu-cpu-maya/blob/main/tools/nc/convert_mlx_mtp.py
- Script de conversión a GGUF: https://github.com/gopinath87607/fast-multi-gpu-cpu-maya/blob/main/tools/nc/convert_mtp_gguf.py
