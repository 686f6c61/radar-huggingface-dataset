# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF es una familia de cuantizaciones GGUF dinámicas de Unsloth (UD) publicada por el usuario CreeJee sobre el modelo Swift-Qwen4-35B-A3B de UkisAI, una variante MoE de Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El autor combina el modelo base con dos LoRA adicionales: la correccion de fuga entre idiomas (langleak-fix) de Baguvics y la correccion multilingue v3.2 de LPFchan, ambas fusionadas en una sola pasada en FP32 desde BF16 puro y cuantizadas directamente a Q8_0. El resultado es un artefacto multimodal (pipeline image-text-to-text, con proyector de vision mmproj-BF16.gguf) orientado a despliegue local en llama.cpp, LM Studio, Ollama y Strata.

La relevancia de esta ficha radica en que es un ejemplo de distribucion comunitaria: no es un modelo entrenado desde cero, sino un merge de LoRA sobre un base de terceros, con verificacion de fidelidad del merge publicada (coseno medio de pesos de 0,999977 en los 130 tensores de tronco). El repositorio ocupa 244,5 GB por incluir toda la matriz de cuantizaciones y alcanza 27.934 descargas en las dos semanas transcurridas desde el 13 de diciembre de 2026.

Los metadatos del Hub declaran 56.376.690.560 parametros de pesos completos, un dato que no concilia con la nomenclatura "35B-A3B" del nombre y las tallas de los GGUF; la discrepancia no esta explicada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) con proyecciones GDN (attention linear) y modulo MTP (`blk.40`); etiqueta de arquitectura `qwen4exp` en GGUF |
| Parametros totales | 35B segun la nomenclatura del modelo; los metadatos del Hub declaran 56.376.690.560 parametros de pesos completos (discrepancia no aclarada) |
| Parametros activos | No disponible de forma explicita; la nomenclatura "A3B" indica aproximadamente 3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q5_K_M, UD-Q6_K_XL, UD-Q8_K_XL, con PLE en IQ4_NL/Q5_1/Q8_0 segun tier; proyector de vision mmproj-BF16; drafters DFlash2 en Q8_0 y Q4_K_M |
| Idiomas soportados | No disponibles de forma declarativa; el sufijo Multilingual-Fix indica correccion multilingue y el tag `korean` sugiere focalizacion en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama, Strata), con particionado en dos shards y `mmproj-BF16.gguf` para vision |

Tallas por variante (sin proyector de vision):

| Variante | Shard 1 (tronco, expertos y MTP `blk.40`) | Shard 2 (PLE) | Total |
|---|---:|---:|---:|
| UD-IQ4_XS | 19,49 GiB | IQ4_NL: 10,73 GiB | 30,21 GiB |
| UD-Q4_K_M | 22,04 GiB | IQ4_NL: 10,73 GiB | 32,77 GiB |
| UD-Q4_K_XL | 23,14 GiB | IQ4_NL: 10,73 GiB | 33,87 GiB |
| UD-Q5_K_XL | 25,93 GiB | Q5_1: 14,31 GiB | 40,23 GiB |
| UD-Q6_K_XL | 28,36 GiB | Q8_0: 20,27 GiB | 48,63 GiB |
| UD-Q8_K_XL | 36,63 GiB | Q8_0: 20,27 GiB | 56,90 GiB |
| mmproj-BF16.gguf | — | — | 0,84 GiB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B en su variante `qwen4exp`: un transformer de tipo MoE con unidades GDN (proyecciones de atencion linear en la reorganizacion `PERM32`/`gdn_index` del layout GGUF) y un modulo de prediccion multi-token (MTP, `blk.40`, fechado el 7 de diciembre) que actua como draft head para decodificacion especulativa. Incluye ademas una capa de Per-Layer Embedding (PLE) separada del tronco, que en los tiers altos se almacena en Q8_0 y reside en memoria del sistema en lugar de VRAM. El autor anade drafters DFlash2 empaquetados en `MTP/` (`dflash-Qwen4-35B-A3B-Q8_0.gguf`, 431 MB, y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf`, 240 MB). Se desconoce el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO; no hay informacion disponible.

Lo distintivo de este release es el procedimiento de fusion cuantizada en una sola pasada: los 190 modulos de proyeccion de atencion/GDN del tronco (130 tensores GGUF) y `lm_head.weight` (`output.weight`, de 248.320 x 2.048) se obtuvieron en BF16 puro desde `ukisai/Swift-Qwen4-35B-A3B`, se fusionaron las deltas de Baguvics langleak-fix (escala 1,0, 190 modulos de tronco) y LPFchan Multilingual-Fix v3.2 (rango 37, escala 0,80, `lm_head`) en FP32, se transformaron al layout `qwen4exp` y se cuantizaron una unica vez a Q8_0, evitando el doble error de cuantificar tras el merge en BF16. El informe de fidelidad publicado indica un coseno de pesos medio de 0,999977 (minimo 0,999943) frente al objetivo FP32 en los 130 tensores de tronco, una relacion de proyeccion direccional media de 1,000207 (minimo 0,985433), un coseno minimo de subespacio de entrada LoRA de 0,970685 en las capas muestreadas `blk.0, 3, 20, 39`, y para `output.weight` un coseno de 0,999984 con relacion de proyeccion de 0,999999 y coseno por filas (sobre 223.789 filas activas) medio de 0,999490.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`) y razonamiento multi-turno.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`) mediante el proyector `mmproj-BF16.gguf` de 0,84 GiB.
- Decodificacion especulativa con modulo MTP propio y drafters DFlash2 empaquetados.
- Cuantizacion dinamica por capas (Unsloth Dynamic) que permite intercambiar el shard de PLE entre tiers (por ejemplo, emparejar un tronco de 4 bits con un PLE Q8_0 si el sistema dispone de 64 GB o mas de RAM).
- Soporte de ejecucion en llama.cpp, LM Studio, Ollama y Strata, con compatibilidad de endpoints declarada.
- Correcciones aplicadas orientadas a mitigar fuga entre idiomas (`langleak-fix`) y mejorar comportamiento multilingue (Multilingual-Fix v3.2), con foco declarado en coreano.
- No se documentan en la informacion disponible capacidades de tool calling/function calling, uso como agente, matematicas o audio; no constan datos al respecto.

## Casos de uso

- Asistencia conversacional local multilingue: el modelo incorpora dos LoRA orientadas a corregir fuga de idioma y comportamiento multilingue, lo que lo hace adecuado para desplegar un asistente en estaciones de trabajo sin GPU dedicada de gran formato, sirviendo el tronco en 4 bits desde VRAM y el PLE desde RAM.
- Analisis documental con imagenes: el proyector `mmproj-BF16.gguf` permite pasar capturas, diagramas o paginas escaneadas junto con texto en llama.cpp para extraer y resumir informacion, un flujo verificable en LM Studio con la variante UD-Q4_K_XL.
- Generacion asistida por decodificacion especulativa: los drafters DFlash2 empaquetados en `MTP/` permiten activar speculative decoding para reducir la latencia por token en tareas de generacion larga, algo relevante en servidores con un solo usuario o poca concurrencia.
- Entorno de escritorio con Ollama o LM Studio: la matriz de cuantizaciones cubre desde 30,21 GiB (UD-IQ4_XS) hasta 56,90 GiB (UD-Q8_K_XL), de modo que un mismo modelo sirve para portatiles con 32 GB de RAM unificada y para estaciones con GPU de 48 GB.
- Evaluacion comparativa de merges: al publicarse el informe de fidelidad con SHA-256 por tier y auditorias de tensores en `verification/`, este repositorio sirve como referencia metodologica para validar fusiones de LoRA cuantizadas en una sola pasada.
- Desarrollo y depuracion offline de pipelines GGUF: la convivencia de `qwen4exp`, MTP y PLE en un repositorio con dos shards permite reproducir y probar el soporte de estas funciones en versiones de llama.cpp o forks (por ejemplo, Strata) sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrologia publicada es el informe de fidelidad del merge (`verification/fidelity_report.json`), que mide el error de fusion frente al objetivo FP32 y no el rendimiento de la tarea:

| Ambito | Metrica | Valor |
|---|---|---|
| 130 tensores de tronco GGUF | Coseno de pesos (vs objetivo FP32) | medio 0,999977 / minimo 0,999943 |
| 130 tensores de tronco GGUF | Relacion de proyeccion direccional | medio 1,000207 / minimo 0,985433 |
| Capas muestreadas (`blk.0, 3, 20, 39`) | Coseno de subespacio de entrada LoRA | minimo 0,970685 |
| `output.weight` (248.320 x 2.048) | Coseno de pesos / relacion de proyeccion | 0,999984 / 0,999999 |
| `output.weight` filas activas (223.789) | Coseno de delta por filas | medio 0,999490 |

## Requisitos de hardware

- VRAM estimada segun tier (sin contar el proyector de vision de 0,84 GiB): 30,21 GiB (UD-IQ4_XS), 32,77 GiB (UD-Q4_K_M), 33,87 GiB (UD-Q4_K_XL), 40,23 GiB (UD-Q5_K_XL), 48,63 GiB (UD-Q6_K_XL) y 56,90 GiB (UD-Q8_K_XL). La model card senala explicitamente que UD-Q5_K_XL encaja en 32 GB de VRAM.
- Particion en dos shards: el Shard 2 contiene el Per-Layer Embedding y permanece en RAM de host, no en VRAM. Con 64 GB o mas de RAM se puede emparejar el PLE Q8_0 (20,27 GiB) con cualquier tronco de 4 o 5 bits renombrando `...-00002-of-00002.gguf`.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible. Por tamano, los tiers de 4 bits (30,21-33,87 GiB) requieren GPUs de 32 GB o mas; Q6 y Q8 requieren 48 GB o 64 GB respectivamente.
- Cabe en GPU de consumo: no disponible con certeza; las variantes de 4 bits solo caben en tarjetas consumer de mayor capacidad (32 GB) o mediante offload parcial a RAM.
- Opciones de despliegue confirmadas: llama.cpp, LM Studio, Ollama y Strata (compatible con endpoints).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF (esta ficha) | 35B / ~3B activos (metadatos Hub: 56,38B) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 27.934 descargas, GGUF en 6 tiers UD |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B / ~3B activos | No disponible | No disponible | No disponible | Hugging Face; modelo base de esta familia |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B / ~3B activos | No disponible | No disponible | No disponible | Hugging Face; cuantizaciones de origen sin los LoRA de correccion multilingue ni la fusion Q8_0 en una pasada |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF (hub alternativo del mismo autor) | 35B / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face; matriz GGUF con cuantizaciones GSQ-RCO en lugar de Unsloth Dynamic |

## Limitaciones y advertencias

- Es un merge comunitario de terceros, no un modelo entrenado por el autor original: el comportamiento final depende de la calidad de los LoRA de Baguvics y LPFchan, cuya evaluacion numerica no se publica.
- La discrepancia entre el nombre (35B) y los metadatos del Hub (56.376.690.560 parametros) no esta resuelta; conviene verificar el modelo equivalente en el repositorio base antes de dimensionar infraestructura.
- No se incluuye una comparacion directa con el modelo base en benchmarks, por lo que no se puede cuantificar la mejora real del multilingue o de la correccion de fuga entre idiomas.
- La evaluacion de fidelidad del merge documenta cosenos altos, pero las metricas de subspace con minimo 0,970685 indican que algunas capas muestreadas no reproducen de forma exacta la delta LoRA.
- Riesgo de alucinacion: no disponible; no hay evaluaciones publicadas.
- Sesgos: no disponibles; el foco declarado en coreano y la ausencia de datos de idiomas impedian estimar cobertura fuera de esa lengua.
- Contexto maximo no documentado: no se puede asumir ninguna ventana concreta; el procedimiento de merge y la PLE no informan del limite.
- Licencia Apache 2.0 declarada en el repositorio, pero los modelos base, LoRA y los drafters DFlash2 incluidos en `MTP/` tienen ficheros de licencia y avisos propios (`DFLASH_LICENSE`, `DFLASH_NOTICE`) cuya compatibilidad conviene revisar antes de uso comercial.
- El uso del shard 2 de PLE en RAM exige 64 GB o mas y el renombrado manual de ficheros; un error de emparejamiento entre tiers produce un modelo incoherente.
- Trombosis de tamano: 244,5 GB de repositorio; la descarga completa no es practica, debe descargarse unicamente el tier deseado.
- El soporte de MTP y del layout `qwen4exp` depende de versiones recientes o forks de llama.cpp; en compilaciones antiguas puede fallar la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizaciones del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA de correccion de fuga entre idiomas: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingue v3.2: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Hub alternativo GSQ-RCO-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante Unificada oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante Heretic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante Heretic Cyber GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
