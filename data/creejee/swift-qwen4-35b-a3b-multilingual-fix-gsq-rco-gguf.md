# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF es una familia de cuantizaciones GGUF de un modelo Qwen4 de arquitectura MoE (35B de parametros totales, 3B activos) publicado por CreeJee. El paquete integra en un unico merge el modelo base ukisai/Swift-Qwen4-35B-A3B, la metodologia de asignacion de bits GSQ-RCO de ISTA-DASLab y dos LoRA: langleak-fix de Baguvics y Multilingual-Fix v3.2 de LPFchan. El resultado es un modelo multimodal (image-text-to-text) con soporte de vision, etiquetas think y decodificacion especulativa MTP.

La relevancia tecnica del repositorio esta en como se construye: los deltas de las dos LoRA se aplican en FP32 sobre pesos BF16 puros y se cuantizan una sola vez a Q8_0, evitando la doble cuantizacion que degrada los modelos de 2 y 3 bits. El autor publica un informe de fidelidad con coseno medio de pesos de 0,999977 frente al objetivo FP32. Se ofrecen cuatro niveles de cuantizacion (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) entre 23,91 y 26,75 GiB, mas un shard PLE opcional en Q8_0 de 20,27 GiB para equipos con 64 GB o mas de RAM.

El modelo esta pensado para despliegue local en llama.cpp, LM Studio, Ollama, Unsloth, Strata y Basalt, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4exp) con atencion y capas GDN; bloque MTP de borrador (`blk.40`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B-A3B segun el nombre del modelo |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S; PLE en IQ4_NL o Q8_0; mmproj en BF16; borradores MTP en Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible (incluye un parche Multilingual-Fix y etiqueta korean) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en los modelos base) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de tipo MoE con 35B de parametros totales y 3B activos, con un bloque de decodificacion especulativa MTP (multi-token prediction) conservado del checkpoint del 7 de diciembre (`blk.40`). Segun la model card, incorpora capas GDN y proyecciones de atencion en el tronco, y se distribuye en dos shards: el shard 1 contiene tronco, expertos y bloque MTP, y el shard 2 contiene los embeddings por capa (PLE / Engram). La parte de vision se sirve en un fichero `mmproj` separado en BF16 de 0,84 GiB.

El entrenamiento original del Qwen4 no se detalla en la informacion disponible. Lo que si se documenta es el proceso de merge: 190 modulos del tronco (130 tensores GGUF) y `output.weight` (131 tensores Q8_0 en total) se obtienen en BF16 puro, se les suman los deltas de Baguvics langleak-fix (escala 1.0) y LPFchan Multilingual-Fix v3.2 (rank 37, escala 0.80, sobre `lm_head`) en FP32, se mapean al layout GGUF de qwen4exp (PERM32 / gdn_index) y se cuantizan una sola vez a Q8_0. Los tensores `attn_k.weight`, `attn_v.weight` y `ssm_beta_alpha.weight` tambien pasan a Q8_0. La asignacion de bits por experto sigue el esquema GSQ-RCO de ISTA-DASLab, con 2,75 bpw en IQ2_S, 3,00 bpw en Q2_K_XL, 3,25 bpw en IQ3_XXS y 3,50 bpw en IQ3_S.

Los borradores DFlash2 para decodificacion especulativa se incluyen en la carpeta `MTP/`: `dflash-Qwen4-35B-A3B-Q8_0.gguf` (431 MB) y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` (240 MB).

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento con etiquetas think (modo de pensamiento).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el `mmproj` BF16.
- Capacidades multilingues mejoradas por el parche Multilingual-Fix v3.2, con etiqueta korean que sugiere soporte reforzado de coreano.
- Decodificacion especulativa mediante bloque MTP y borradores DFlash2, que acelera la generacion.
- Compatibilidad con llama.cpp, LM Studio, Ollama, Unsloth, Strata (v0.2.29+) y Basalt.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en equipos de consumo: con IQ2_S (23,91 GiB totales) o Q2_K_XL (24,85 GiB) el modelo cabe en configuraciones de 8-12 GB de VRAM mas 32 GB de RAM manteniendo el PLE en memoria del host, lo que permite ejecutar un MoE de 35B en un PC de gama alta sin GPU de datacenter.
- Asistente conversacional multimodal: el pipeline image-text-to-text con `mmproj` BF16 permite describir imagenes, responder preguntas sobre capturas o documentos escaneados y mantener conversaciones multi-turno en local.
- Razonamiento con modo think: las etiquetas think permiten separar la cadena de razonamiento de la respuesta final, util para tareas de analisis, matematicas o planificacion donde se quiere auditar el proceso.
- Generacion acelerada con decodificacion especulativa: los borradores DFlash2 incluidos en `MTP/` se cargan junto al modelo para reducir la latencia por token en llama.cpp, adecuado para chat interactivo en local.
- Procesamiento multilingue en produccion: el parche Multilingual-Fix corrige fugas de idioma (langleak) y mejora el rendimiento multilingue, lo que lo hace apto para atencion al cliente o traduccion en entornos con varios idiomas, incluido el coreano.
- Integracion en pipelines de datos y agentes locales: al ser GGUF compatible con Ollama y LM Studio, se puede exponer como endpoint local para tareas de extraccion, resumen o clasificacion sin enviar datos a la nube.
- Evaluacion de cuantizaciones de bajo bit: el repositorio publica informe de fidelidad y cuatro tiers de bpw, lo que permite a investigadores comparar el impacto de la cuantizacion GSQ-RCO en un MoE real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de benchmarks upstream de GSQ-RCO (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) pero no se proporcionan los valores numericos.

Si se documenta la fidelidad del merge frente al objetivo FP32:

| Ambito | Metrica | Valor |
|---|---|---|
| 130 tensores del tronco | Coseno de pesos | medio 0,999977 / minimo 0,999943 |
| 130 tensores del tronco | Ratio de proyeccion direccional | medio 1,000207 / minimo 0,985433 |
| Capas muestreadas (blk.0, 3, 20, 39) | Coseno del subespacio de entrada LoRA | minimo 0,970685 |
| `output.weight` (248.320 x 2.048) | Coseno de pesos / ratio de proyeccion | 0,999984 / 0,999999 |
| `output.weight`, filas activas (223.789) | Coseno de delta por fila | medio 0,999490 |

## Requisitos de hardware

- VRAM/RAM estimada por tier (shard 1 + shard 2 PLE):
  - IQ2_S: 13,19 GiB + 10,73 GiB = 23,91 GiB totales.
  - Q2_K_XL: 14,12 GiB + 10,73 GiB = 24,85 GiB totales.
  - IQ3_XXS: 15,08 GiB + 10,73 GiB = 25,81 GiB totales.
  - IQ3_S: 16,02 GiB + 10,73 GiB = 26,75 GiB totales.
  - PLE opcional Q8_0: 20,27 GiB (sustituye al shard 2 IQ4_NL en equipos de 64 GB o mas de RAM).
  - mmproj de vision: 0,84 GiB.
- Escenario recomendado por el autor: 8-12 GB de GPU mas 32 GB de RAM con IQ2_S o Q2_K_XL, manteniendo el PLE en RAM del host si la VRAM es ajustada.
- GPU recomendadas: no disponible de forma explicita; el modelo esta orientado a despliegue local en GPU de consumo con offload de PLE a RAM.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, Unsloth, Strata (v0.2.29+) y Basalt.
- Latencia y throughput: no disponible. La decodificacion especulativa con los borradores DFlash2 y el bloque MTP esta prevista para reducir la latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 35B-A3B (56,4B en metadatos) | no disponible | Apache 2.0 | GGUF | Merge con langleak-fix y Multilingual-Fix, vision y MTP |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | safetensors | Modelo base del merge |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B-A3B | no disponible | no disponible | GGUF | Cuantizaciones GSQ-RCO sin los parches LoRA |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA | no disponible | no disponible | LoRA | Parche multilingue v3.2 (rank 37, escala 0.80) |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA | no disponible | no disponible | LoRA | Correccion de fugas de idioma (escala 1.0) |

## Limitaciones y advertencias

- Los tiers IQ2_S y Q2_K_XL (2,75 y 3,00 bpw) implican perdida de precision notable en los expertos; el autor recomienda IQ3_S (3,50 bpw) como el de mayor precision GSQ.
- El modelo requiere cargar dos shards mas el `mmproj` de vision; el shard 2 (PLE) puede residir en RAM del host, por lo que el rendimiento depende del ancho de banda de memoria del sistema.
- Licencia Apache 2.0, pero los modelos base y las LoRA tienen licencias propias que conviene verificar antes de uso comercial en produccion.
- El modelo hereda los sesgos y riesgos de alucinacion del Qwen4 base; no se documentan evaluaciones de seguridad en la informacion disponible.
- El parche langleak-fix y el Multilingual-Fix estan orientados a mitigar fugas de idioma, pero no se publican metricas de idiomas soportados ni de calidad por idioma.
- La longitud de contexto no esta documentada en la ficha; no debe asumirse un valor concreto sin consultar la model card del modelo base.
- Los borradores DFlash2 y el bloque MTP requieren versiones de llama.cpp compatibles con decodificacion especulativa; versiones antiguas pueden ignorarlos o fallar al cargarlos.
- El informe de fidelidad mide la fidelidad del merge frente al objetivo FP32, no la calidad final del modelo frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizaciones GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
