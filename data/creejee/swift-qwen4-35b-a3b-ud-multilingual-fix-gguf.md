# CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF es un paquete de cuantizaciones GGUF del modelo Swift-Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, distribuido por el usuario CreeJee a partir del trabajo de ukisai. El paquete aplica dos LoRA correctivas sobre el modelo base (una para fuga de idioma y otra multilingue, con enfasis en coreano) y las fusiona en una sola pasada FP32 desde BF16 puro directamente a Q8_0 antes de cuantizar.

El modelo es relevante porque combina una arquitectura MoE esbelta con vision (pipeline `image-text-to-text` mediante proyector `mmproj`), decodificacion especulativa mediante borradores MTP (`DFlash2`) y una matriz de cuantizaciones Dynamic de Unsloth que va de 30,21 GiB a 56,90 GiB, lo que permite desplegarlo desde un equipo con 32 GB de VRAM hasta estaciones con 64 GB o mas de memoria. El repo acumula 27.934 descargas desde el 13 de diciembre de 2026, lo que indica una adopcion activa pese a tener solo 2 me gusta.

La licencia Apache 2.0 y el formato GGUF estandar (compatible con llama.cpp, LM Studio y Ollama) lo hacen directamente utilizable en produccion local, aunque la model card no publica datos de benchmarks ni de idiomas soportados mas alla de las etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con proyecciones GDN en el tronco, expertos destilados de eficiencia de tokens, cabecera MTP (`blk.40`) y modulo de vision (`mmproj`) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre comercial indica 35B; el total de pesos almacenados incluye todas las variantes de expertos) |
| Parametros activos | 3B (indicado en el nombre del modelo, sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q5_K_M, UD-Q6_K_XL, UD-Q8_K_XL; Shard 2 en IQ4_NL, Q5_1 y Q8_0; proyector de vision en BF16 |
| Idiomas soportados | No disponible en detalle; las etiquetas mencionan correccion multilingue (Multilingual-Fix) y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded en 2 ficheros para el modelo, mas `mmproj-BF16.gguf` y borradores `DFlash2`) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de tipo transformer con proyecciones GDN en el tronco y expertos destilados por ukisai para mejorar la eficiencia en tokens, con un bloque MTP (`blk.40`, variante 1207 de diciembre) destinado a decodificacion especulativa. El paquete GGUF incorpora, ademas, borradores MTP bajo la carpeta `MTP/`: `dflash-Qwen4-35B-A3B-Q8_0.gguf` (431 MB) y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` (240 MB), con sus licencias y avisos asociados. La rama de vision se sirve mediante un proyector `mmproj-BF16.gguf` de 0,84 GiB (902.822.016 bytes).

El proceso de fusion es el elemento tecnico mas destacable. Sobre `ukisai/Swift-Qwen4-35B-A3B-GGUF` se aplican dos LoRA: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (escala 1.0, 190 modulos del tronco) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (rango 37, escala 0.80, sobre `lm_head`). Los 190 tensores modificados (130 tensores GGUF) y `output.weight` se obtienen en BF16 puro, se fusionan en FP32, se transforman al diseno GGUF de `qwen4exp` (`PERM32` / `gdn_index`) y se cuantizan una sola vez a Q8_0. El informe de fidelidad publicado en `verification/fidelity_report.json` reporta un coseno de pesos medio de 0,999977 (minimo 0,999943) en los 130 tensores del tronco, una proporcion de proyeccion direccional media de 1,000207 (minimo 0,985433), un coseno de subespacio de entrada LoRA de minimo 0,970685 en capas muestreadas (`blk.0, 3, 20, 39`), y para `output.weight` (248.320 x 2.048) un coseno de 0,999984 con proporcion de proyeccion 0,999999 y coseno fila a fila de 0,999490 de media sobre las 223.789 filas activas.

## Capacidades

- Generacion de texto conversacional en modo multi-turno (`conversational`).
- Comprension de imagen y texto: el pipeline declarado es `image-text-to-text`, con proyector de vision GGUF independiente.
- Razonamiento y codigo: capacidades esperadas del modelo base Qwen4, aunque sin benchmarks publicados en la informacion disponible.
- Multilingue, con correcciones especificas de fuga de idioma (`langleak-fix`) y de calidad multilingue (`Multilingual-Fix`), con mencion expresa al coreano.
- Decodificacion especulativa mediante borradores MTP `DFlash2` incluidos en el repositorio.
- Compatibilidad con `endpoints_compatible`, llama.cpp, LM Studio, Ollama y Unsloth.
- Capacidades de agente y tool calling: no disponibles de forma explicita en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue en local: el modelo permite conversaciones multi-turno en varios idiomas con las LoRA de correccion aplicadas, evitando las fugas de idioma tipicas de los modelos base y sin depender de una API externa.
- Analisis de documentos con imagenes: gracias al proyector `mmproj-BF16.gguf` y al pipeline `image-text-to-text`, puede procesar capturas, formularios o facturas y responder preguntas sobre su contenido.
- Despliegue en estaciones de trabajo de 32 GB de VRAM: la variante `UD-Q5_K_XL` (40,23 GiB totales, con Shard 1 de 25,93 GiB) esta pensada para encajar en GPU de 32 GB, lo que permite servir el modelo en una sola maquina.
- Servidor de inferencia economico con MoE: al activar solo 3.000 millones de parametros por token, el coste de computo por token es bajo frente a un modelo denso equivalente, adecuado para cargas de generacion sostenidas con llama.cpp.
- Aceleracion con decodificacion especulativa: los borradores `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` permiten reducir la latencia en generacion autoregresiva en configuraciones con llama.cpp que soporten MTP.
- Prototipado en Apple Silicon: la familia relacionada `CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX` cubre ejecucion en chips de Apple, util para desarrollo y evaluacion sin GPU dedicada.
- Auditoria de cuantizacion en pipelines internos: los ficheros de `verification/` (digests SHA-256, auditorias de tensores y `fidelity_report.json`) permiten verificar integridad de pesos antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos publicados son las metricas de fidelidad de la fusion:

| Ambito | Metrica | Valor |
|---|---|---|
| 130 tensores del tronco GGUF | Coseno de pesos frente a objetivo FP32 | medio 0,999977 / minimo 0,999943 |
| 130 tensores del tronco GGUF | Proporcion de proyeccion direccional | medio 1,000207 / minimo 0,985433 |
| Capas muestreadas (`blk.0, 3, 20, 39`) | Coseno del subespacio de entrada LoRA (`delta @ A.T`) | minimo 0,970685 |
| `output.weight` (248.320 x 2.048) | Coseno de pesos / proporcion de proyeccion | 0,999984 / 0,999999 |
| `output.weight`, filas activas (223.789) | Coseno delta fila a fila | medio 0,999490 |

## Requisitos de hardware

- VRAM estimada segun variante (total excluyendo vision): `UD-IQ4_XS` 30,21 GiB; `UD-Q4_K_M` 32,77 GiB; `UD-Q4_K_XL` 33,87 GiB; `UD-Q5_K_XL` 40,23 GiB; `UD-Q6_K_XL` 48,63 GiB; `UD-Q8_K_XL` 56,90 GiB. Anadir 0,84 GiB si se usa vision (`mmproj-BF16.gguf`).
- La model card indica que `UD-Q5_K_XL` esta disenado para encajar en 32 GB de VRAM, lo que sugiere offloading parcial del Shard 2 a RAM.
- Truco documentado para 64 GB o mas de RAM: en `UD-Q6_K_XL` y `UD-Q8_K_XL` el Shard 2 con embeddings por capa en `Q8_0` (20,27 GiB) permanece en RAM del host; se puede emparejar con cualquier Shard 1 de 4 o 5 bits renombrando el fichero.
- GPU recomendadas: no disponibles de forma explicita; por tamano, las variantes de 4 bits requieren del orden de 32-34 GiB, aptas para GPU profesionales de 40-48 GB o configuraciones de 2x24 GB, y no caben completas en una GPU de consumo de 24 GB salvo offloading parcial.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, Unsloth; el repo declara `endpoints_compatible`. Tambien existe la variante oMLX para Apple Silicon.
- Latencia y throughput: no disponibles. Se menciona soporte de decodificacion especulativa con borradores `DFlash2` como via para reducir latencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF (este) | ~56,38B totales / 3B activos | No disponible | Sin benchmarks; fidelidad de fusion documentada | Apache 2.0 | GGUF, llama.cpp, LM Studio, Ollama |
| ukisai/Swift-Qwen4-35B-A3B y su GGUF | ~56B totales / 3B activos | No disponible | Sin benchmarks en la informacion disponible | No disponible | BF16 y GGUF |
| Variantes Heretic y Heretic-Cyber del mismo autor | ~56B totales / 3B activos | No disponible | Sin benchmarks en la informacion disponible | Apache 2.0 | GGUF, Strata, Basalt |
| CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX | ~56B totales / 3B activos | No disponible | Sin benchmarks en la informacion disponible | Apache 2.0 | oMLX (Apple Silicon) |

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real frente a otros modelos MoE de tamano similar no esta verificado en la informacion disponible.
- Alucinacion: al ser un modelo de 3B activos por token, el riesgo de alucinacion en tareas de conocimiento factual puede ser mayor que en modelos densos de mayor activacion; no hay evaluaciones publicadas que lo cuantifiquen.
- Idioma: la model card no lista los idiomas soportados; aunque las etiquetas indican correccion multilingue y coreano, no se detalla el grado de cobertura ni la calidad por idioma.
- Las dos LoRA aplicadas (`langleak-fix` y `Multilingual-Fix`) modifican `lm_head` y 190 modulos del tronco; los efectos secundarios sobre otros dominios no estan documentados.
- Restricciones de licencia: el paquete es Apache 2.0, pero los borradores `DFlash2` incluyen ficheros `DFLASH_LICENSE` y `DFLASH_NOTICE` propios que deben revisarse antes de uso comercial.
- El tamano del repositorio es de 244,5 GB: la descarga completa de la matriz de cuantizaciones es costosa; conviene bajar solo la variante necesaria y el `mmproj`.
- Las cuantizaciones de 4 bits con Shard 2 en `IQ4_NL` implican perdida de precision en los embeddings por capa; en aplicaciones sensibles conviene usar `UD-Q6_K_XL` o `UD-Q8_K_XL` con 64 GB de RAM.
- Tasa de adopcion baja en likes (2) frente a 27.934 descargas: la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base en GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante oMLX para Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Hub GSQ-RCO-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Hub Unsloth UD GGUFs: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
