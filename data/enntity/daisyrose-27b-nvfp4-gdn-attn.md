# Enntity/DaisyRose-27B-NVFP4-GDN-Attn

## Resumen

DaisyRose-27B-NVFP4-GDN-Attn es un conjunto de pesos cuantizados en NVFP4 publicado por Enntity que cubre las proyecciones de Gated DeltaNet y de atencion del modelo RadixArk/DaisyRose-27B, un finetune de Qwen/Qwen3.8-27B. No es un checkpoint autonomo, sino un overlay: la herramienta SparkQwen lo superpone sobre RadixArk/DaisyRose-27B-NVFP4 sustituyendo sus proyecciones FP8, de modo que cada paso de decodificacion en una DGX Spark lee 2,4 GB menos de memoria.

El repositorio ocupa 4,1 GB y contiene dos ficheros safetensors: `gdn.safetensors` (3,11 GB, proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las 48 capas Gated DeltaNet) y `attn.safetensors` (0,94 GB, proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 16 capas de atencion). El resto del modelo (MLP, embeddings, head, normas, convoluciones, `in_proj_a`/`in_proj_b`, torre de vision y cabeza MTP) se mantiene tal como lo publico RadixArk.

Su relevancia es practica: demuestra que una cuantizacion GPTQ sobre rejilla NVFP4 de un modelo hibrido Gated DeltaNet + atencion puede reducir el ancho de banda de memoria por token sin degradar apreciablemente la calidad (NLL +0,0020 nats/token en datos fuera de calibracion) y mejorando el throughput de decodificacion un 15 % en una sola DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 48 capas Gated DeltaNet + 16 capas de atencion (capas 3, 7, ..., 63); base Qwen3.8-27B |
| Parametros totales | 27B (modelo base DaisyRose-27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base soporta al menos ~24K segun la prueba de needles) |
| Tipos de cuantizacion | NVFP4 (E2M1, dos valores por byte) con escalas E4M3 por grupo de 16 y escala F32 por tensor; GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout ModelOpt NVFP4, solo pesos; activaciones en BF16) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura hibrida que combina 48 capas de Gated DeltaNet (una atencion lineal con estado recurrente) con 16 capas de atencion estandar, al estilo de los modelos Qwen3.8. Este repositorio solo contiene las proyecciones cuantizadas de ambas familias: `in_proj_qkv`, `in_proj_z` y `out_proj` en las capas Gated DeltaNet, y `q_proj`, `k_proj`, `v_proj` y `o_proj` en las capas de atencion.

La cuantizacion se realizo con GPTQ sobre la rejilla NVFP4 partiendo del release BF16 de RadixArk/DaisyRose-27B (commit `293a7a2ab54aaea78098ee917c546390667521dc`). La calibracion uso 620.477 tokens en 497 secuencias de hasta 2.048 tokens, con el tokenizador y la plantilla de chat propios del modelo: chat con razonamiento (OpenThoughts-114k, 183K), chat (UltraChat 200k, 90K), tool calling (glaive-function-calling-v2, 72K), codigo fuente en doce lenguajes (94K), prosa de Wikipedia, arXiv y PubMed en ingles (63K), Wikipedia en otros diez idiomas (86K) y MATH (32K). Se registro la matriz H = XᵀX por proyeccion en una pasada del modelo BF16 y se aplico GPTQ con damping de 0,1 x media de la diagonal de H, ordenacion de columnas descendente por diagonal de H y bloques de 128. Cada grupo de 16 recibe la escala E4M3 de minimo error cuadratico entre 0,80 y 1,75 x amax_g/6. El error relativo medio de salida fue 0,0017. El proceso completo consumio unos 25 minutos en una DGX Spark.

## Capacidades

- Generacion de texto, razonamiento con modo thinking (etiquetas think) y explicaciones.
- Generacion de codigo en multiples lenguajes (la calibracion cubre doce lenguajes, incluido Go y Python).
- Matematicas y aritmetica: la prueba de calidad interna puntua 40/40 en items aritmeticos.
- Tool calling y function calling: la calibracion incluye 72K tokens de glaive-function-calling-v2.
- Recuperacion de agujas de dos saltos en contexto largo (~24K tokens, 12/12 aciertos).
- Capacidades multimodales heredadas del modelo base (torre de vision intacta, no cuantizada aqui).
- Decodificacion especulativa con verificacion exacta mediante DFlash2 en el motor SparkQwen.

## Casos de uso

- Servicio local en DGX Spark: desplegar DaisyRose-27B en un unico equipo con SparkQwen y estas proyecciones reduce la lectura de pesos en 2,4 GB por paso de decodificacion, subiendo el throughput de 43,7 a 50,2 tok/s en el perfil `27b-saver`.
- Atencion al cliente multi-turno: el modelo base mantiene conversaciones largas con contexto de decenas de miles de tokens; la cuantizacion no degrada la recuperacion de informacion en ventanas de ~24K.
- Generacion de codigo asistida: el modo thinking y el soporte de tool calling permiten integrarlo en pipelines de CI/CD para generar tests (la prueba de decodificacion incluye tests de Go) y revisar codigo.
- Agentes con razonamiento multi-paso: la combinacion de tool calling calibrado y contexto largo lo hace apto para agentes que encadenan llamadas a herramientas.
- Analisis de documentos extensos: la prueba de needles de dos saltos a ~24K indica capacidad de extraer datos combinados de pasajes distantes.
- Inferencia en produccion con requisitos de latencia: el formato NVFP4 con escalas por grupo de 16 permite servir el modelo en GPUs con soporte NVFP4 sin perder calidad apreciable (NLL +0,0020 nats/token).
- Evaluacion comparativa de cuantizaciones: sirve como referencia reproducible de GPTQ sobre rejilla NVFP4 para arquitecturas hibridas.

## Benchmarks y rendimiento

Datos medidos en una DGX Spark con el motor SparkQwen 27B (imagen Atlas 0.7.0-27b, perfil `27b-saver`, borrador DFlash2 con verificacion exacta):

| Metrica | DaisyRose-27B-NVFP4 publicado | Con estas proyecciones |
|---|---|---|
| Decodificacion (6 prompts, 1 peticion) | 43,7 tok/s | 50,2 tok/s |
| NLL en datos fuera de calibracion | referencia | +0,0020 nats/token (codigo +0,0026, prosa +0,0014) |
| Aritmetica | 40/40 | 40/40 |
| Needles de dos saltos (~24K) | 12/12 | 12/12 |

La NLL se calculo con 32 fragmentos fijos (48.264 tokens) de codigo Python y prosa de licencias/documentacion, ninguno en el conjunto de calibracion. Como referencia, las proyecciones de TandemLLM sobre Qwen3.8-27B costaron +0,0039 nats/token con el mismo motor. Una primera version con damping 0,01 y escalas 0,80-1,00 x amax_g/6 costo +0,0045 nats/token y fallo un item aritmetico; no se publico. No hay benchmarks de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el modelo completo de 27B en NVFP4 ocupa aproximadamente 14-15 GB de pesos; este overlay sustituye proyecciones FP8 por NVFP4 y ahorra 2,4 GB de lectura por paso de decodificacion.
- GPU recomendadas: DGX Spark (probado); cualquier GPU con soporte NVFP4 (Blackwell, B200, RTX 50xx) o con emulacion de NVFP4 en el runtime.
- Cabe en GPU consumer: si, en GPUs con suficiente memoria (24 GB o mas) siempre que el runtime soporte el layout ModelOpt NVFP4; en GPUs Ampere/Ada requiere conversion o emulacion.
- Opciones de despliegue: SparkQwen (`./start.sh --model daisyrose-27b`), que descarga RadixArk/DaisyRose-27B-NVFP4, estos ficheros y el borrador DFlash2, verifica sha256 y sirve en `127.0.0.1:8893`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este overlay.
- Latencia y throughput: 50,2 tok/s de decodificacion en una DGX Spark con seis prompts greedy de 1.024 tokens de salida, thinking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-NVFP4-GDN-Attn (este) | 27B (overlay de proyecciones) | no disponible (~24K probado) | 50,2 tok/s, NLL +0,0020 | Apache-2.0 | Hugging Face, 4,1 GB |
| RadixArk/DaisyRose-27B-NVFP4 | 27B | no disponible | 43,7 tok/s, NLL referencia | Apache-2.0 | Hugging Face |
| 0xBakeer/TandemLLM-Qwen3.8-27B-NVFP4 | 27B | no disponible | NLL +0,0039 sobre Qwen3.8-27B | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | referencia BF16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un checkpoint autonomo: requiere RadixArk/DaisyRose-27B-NVFP4 y un loader compatible con el layout ModelOpt NVFP4 (mismos nombres de tensor que 0xBakeer/TandemLLM-Qwen3.8-27B-NVFP4).
- Solo se cuantizan las proyecciones Gated DeltaNet y de atencion; MLP, embeddings, head, normas, convoluciones, `in_proj_a`/`in_proj_b`, torre de vision y cabeza MTP permanecen en el formato original.
- Las activaciones permanecen en BF16; no hay cuantizacion de activaciones.
- Los resultados publicados son perdida (NLL) y pruebas exactas cortas, no benchmarks de tarea; las puntuaciones de RadixArk corresponden a los pesos BF16 y FP8 de DaisyRose, no a este overlay.
- Riesgo de alucinacion y sesgos: no hay evaluacion especifica en la informacion disponible; hereda los del modelo base.
- Idiomas soportados: no disponible; la calibracion incluye once idiomas de Wikipedia ademas del ingles, pero no se documenta cobertura oficial.
- Requiere GPU con soporte NVFP4 o runtime con emulacion; en hardware sin esa capacidad el beneficio de memoria y velocidad no se materializa.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; el fichero LICENSE es el del origen sin cambios.

## Enlaces

- Hugging Face: https://huggingface.co/Enntity/DaisyRose-27B-NVFP4-GDN-Attn
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Base NVFP4: https://huggingface.co/RadixArk/DaisyRose-27B-NVFP4
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio SparkQwen: https://github.com/Enntity/sparkqwen
- Referencia de layout NVFP4: https://huggingface.co/0xBakeer/TandemLLM-Qwen3.8-27B-NVFP4
